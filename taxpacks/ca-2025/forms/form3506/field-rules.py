@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_1",
    type="text",
    mode="user_entry",
)
def taxpayer_name(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on tax return",
    )
    return value(name, evidence=[embedded("Name(s) as shown on tax return")])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_2",
    type="text",
    mode="user_entry",
)
def taxpayer_tin(context):
    tin = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="SSN or ITIN",
    )
    return value(tin, evidence=[embedded("SSN or ITIN")])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_3",
    type="text",
    mode="user_entry",
)
def unearned_income_source_item_1(context):
    source = fact(
        context,
        "unearned_income_source.item_1",
        type="text",
        label="Source of Income/Funds",
    )
    return value(source, evidence=[embedded("Source of Income/Funds")])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_4",
    type="money",
    mode="user_entry",
)
def unearned_income_amount_item_1(context):
    amount = fact(
        context,
        "unearned_income_amount.item_1",
        type="money",
        label="Amount",
    )
    return value(amount, evidence=[embedded("Amount")])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_5",
    type="text",
    mode="user_entry",
)
def unearned_income_source_item_2(context):
    source = fact(
        context,
        "unearned_income_source.item_2",
        type="text",
        label="Source of Income/Funds",
    )
    return value(source, evidence=[embedded("Source of Income/Funds")])

@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_6",
    type="money",
    mode="user_entry",
)
def unearned_income_amount_item_2(context):
    amount = fact(
        context,
        "unearned_income_amount.item_2",
        type="money",
        label="Amount",
    )
    return value(amount, evidence=[embedded("Amount")])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_7",
    type="text",
    mode="user_entry",
)
def unearned_income_source_item_3(context):
    source = fact(
        context,
        "unearned_income_source.item_3",
        type="text",
        label="Source of Income/Funds",
    )
    return value(source, evidence=[embedded("Source of Income/Funds")])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_8",
    type="money",
    mode="user_entry",
)
def unearned_income_amount_item_3(context):
    amount = fact(
        context,
        "unearned_income_amount.item_3",
        type="money",
        label="Amount",
    )
    return value(amount, evidence=[embedded("Amount")])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_9",
    type="text",
    mode="user_entry",
)
def unearned_income_source_item_4(context):
    source = fact(
        context,
        "unearned_income_source.item_4",
        type="text",
        label="Source of Income/Funds",
    )
    return value(source, evidence=[embedded("Source of Income/Funds")])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_10",
    type="money",
    mode="user_entry",
)
def unearned_income_amount_item_4(context):
    amount = fact(
        context,
        "unearned_income_amount.item_4",
        type="money",
        label="Amount",
    )
    return value(amount, evidence=[embedded("Amount")])

@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_11",
    type="text",
    mode="user_entry",
)
def unearned_income_source_item_5(context):
    source = fact(
        context,
        "unearned_income_source.item_5",
        type="text",
        label="Source of Income/Funds",
    )
    return value(source, evidence=[embedded("Source of Income/Funds")])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_12",
    type="money",
    mode="user_entry",
)
def unearned_income_amount_item_5(context):
    amount = fact(
        context,
        "unearned_income_amount.item_5",
        type="money",
        label="Amount",
    )
    return value(amount, evidence=[embedded("Amount")])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_13",
    type="text",
    mode="user_entry",
)
def unearned_income_source_item_6(context):
    source = fact(
        context,
        "unearned_income_source.item_6",
        type="text",
        label="Source of Income/Funds",
    )
    return value(source, evidence=[embedded("Source of Income/Funds")])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_14",
    type="money",
    mode="user_entry",
)
def unearned_income_amount_item_6(context):
    amount = fact(
        context,
        "unearned_income_amount.item_6",
        type="money",
        label="Amount",
    )
    return value(amount, evidence=[embedded("Amount")])

@field_rule(target="ca.source_documents.2025_3506.page_1.field_15", type="text", mode="user_entry")
def care_provider_1_name(context):
    name = fact(context, "care_provider_name.provider_1", type="text", label="Care provider 1 name",
                description="Complete name (or business name) of the first person or organization that provided care in California")
    return value(name, evidence=[embedded("a Care provider’s name"),
                                 instruction("ca.source_documents.2025_3506_instructions.section_0010", "Enter your California care provider’s complete name (or business name), address, and telephone number (including\nthe area code).")])


@field_rule(target="ca.source_documents.2025_3506.page_1.field_16", type="text", mode="user_entry")
def care_provider_1_address(context):
    addr = fact(context, "care_provider_address.provider_1", type="text", label="Care provider 1 address",
                description="Number, street, apt. no., city, state, and ZIP code of the first care provider")
    return value(addr, evidence=[embedded("b Care provider’s address")])


@field_rule(target="ca.source_documents.2025_3506.page_1.field_17", type="text", mode="user_entry")
def care_provider_1_phone(context):
    phone = fact(context, "care_provider_phone.provider_1", type="text", label="Care provider 1 telephone number",
                 description="Including the area code")
    return value(phone, evidence=[embedded("c Care provider’s telephone number")])


@field_rule(target="ca.source_documents.2025_3506.page_1.field_18", type="choice", mode="choice")
def care_provider_1_type_person(context):
    kind = choice(context, "care_provider_type.provider_1", label="Is care provider 1 a person or organization?",
                  options={"organization": "Organization", "person": "Person"})
    ev = embedded("Is provider a person or organization?")
    if kind == "person":
        return value("person", evidence=[ev])
    return no_value(evidence=[ev])


@field_rule(target="ca.source_documents.2025_3506.page_1.field_19", type="choice", mode="choice")
def care_provider_1_type_organization(context):
    kind = choice(context, "care_provider_type.provider_1", label="Is care provider 1 a person or organization?",
                  options={"organization": "Organization", "person": "Person"})
    ev = embedded("Is provider a person or organization?")
    if kind == "organization":
        return value("organization", evidence=[ev])
    return no_value(evidence=[ev])


@field_rule(target="ca.source_documents.2025_3506.page_1.field_20", type="text", mode="user_entry")
def care_provider_1_tin(context):
    tin = fact(context, "care_provider_tin.provider_1", type="text", label="Care provider 1 identification number",
               description="SSN or ITIN for an individual, FEIN otherwise, or \"Tax-exempt\" for a tax-exempt organization")
    return value(tin, evidence=[embedded("e Identification number (SSN, ITIN, or FEIN)")])


@field_rule(target="ca.source_documents.2025_3506.page_1.field_21", type="text", mode="user_entry")
def care_provider_1_service_address(context):
    addr = fact(context, "care_provider_service_address.provider_1", type="text",
                label="Address where care provider 1 provided care",
                description="Complete physical address in California; a PO box is not acceptable")
    return value(addr, evidence=[embedded("f Address where care was provided")])


@field_rule(target="ca.source_documents.2025_3506.page_1.field_22", type="money", mode="user_entry")
def care_provider_1_amount_paid(context):
    amt = fact(context, "care_provider_amount_paid.provider_1", type="money", label="Amount paid to care provider 1",
               description="Total amount actually paid in 2025 for care provided in California")
    return value(amt, evidence=[embedded("g Amount paid for care provided")])


@field_rule(target="ca.source_documents.2025_3506.page_1.field_23", type="text", mode="user_entry")
def care_provider_2_name(context):
    name = fact(context, "care_provider_name.provider_2", type="text", label="Care provider 2 name",
                description="Complete name (or business name) of the second person or organization that provided care in California")
    return value(name, evidence=[embedded("a Care provider’s name")])


@field_rule(target="ca.source_documents.2025_3506.page_1.field_24", type="text", mode="user_entry")
def care_provider_2_address(context):
    addr = fact(context, "care_provider_address.provider_2", type="text", label="Care provider 2 address",
                description="Number, street, apt. no., city, state, and ZIP code of the second care provider")
    return value(addr, evidence=[embedded("b Care provider’s address")])


@field_rule(target="ca.source_documents.2025_3506.page_1.field_25", type="text", mode="user_entry")
def care_provider_2_phone(context):
    phone = fact(context, "care_provider_phone.provider_2", type="text", label="Care provider 2 telephone number",
                 description="Including the area code")
    return value(phone, evidence=[embedded("c Care provider’s telephone number")])


@field_rule(target="ca.source_documents.2025_3506.page_1.field_26", type="choice", mode="choice")
def care_provider_2_type_person(context):
    kind = choice(context, "care_provider_type.provider_2", label="Is care provider 2 a person or organization?",
                  options={"organization": "Organization", "person": "Person"})
    ev = embedded("Is provider a person or organization?")
    if kind == "person":
        return value("person", evidence=[ev])
    return no_value(evidence=[ev])


@field_rule(target="ca.source_documents.2025_3506.page_1.field_27", type="choice", mode="choice")
def care_provider_2_type_organization(context):
    kind = choice(context, "care_provider_type.provider_2", label="Is care provider 2 a person or organization?",
                  options={"organization": "Organization", "person": "Person"})
    ev = embedded("Is provider a person or organization?")
    if kind == "organization":
        return value("organization", evidence=[ev])
    return no_value(evidence=[ev])


@field_rule(target="ca.source_documents.2025_3506.page_1.field_28", type="text", mode="user_entry")
def care_provider_2_tin(context):
    tin = fact(context, "care_provider_tin.provider_2", type="text", label="Care provider 2 identification number",
               description="SSN or ITIN for an individual, FEIN otherwise, or \"Tax-exempt\" for a tax-exempt organization")
    return value(tin, evidence=[embedded("e Identification number (SSN, ITIN, or FEIN)")])


@field_rule(target="ca.source_documents.2025_3506.page_1.field_29", type="text", mode="user_entry")
def care_provider_2_service_address(context):
    addr = fact(context, "care_provider_service_address.provider_2", type="text",
                label="Address where care provider 2 provided care",
                description="Complete physical address in California; a PO box is not acceptable")
    return value(addr, evidence=[embedded("f Address where care was provided")])

@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_30",
    type="money",
    mode="user_entry",
)
def care_provider_amount_paid_provider_2(context):
    amount = fact(
        context,
        "care_provider_amount_paid.provider_2",
        type="money",
        label="g Amount paid for care provided",
    )
    return value(amount, evidence=[embedded("g Amount paid for care provided")])

@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_31",
    type="text",
    mode="user_entry",
)
def qualifying_person_first_name_qualifying_person_1(context):
    first_name = fact(
        context,
        "qualifying_person_first_name.qualifying_person_1",
        type="text",
        label="Qualifying person’s name First",
    )
    return value(first_name, evidence=[embedded("Qualifying person’s name")])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_32",
    type="text",
    mode="user_entry",
)
def qualifying_person_last_name_qualifying_person_1(context):
    last_name = fact(
        context,
        "qualifying_person_last_name.qualifying_person_1",
        type="text",
        label="Qualifying person’s name Last",
    )
    return value(last_name, evidence=[embedded("Qualifying person’s name")])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_33",
    type="text",
    mode="user_entry",
)
def qualifying_person_ssn_qualifying_person_1(context):
    ssn = fact(
        context,
        "qualifying_person_ssn.qualifying_person_1",
        type="text",
        label="Qualifying person’s social security number (SSN)",
    )
    return value(ssn, evidence=[embedded("social security number (SSN)")])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_34",
    type="date",
    mode="user_entry",
)
def qualifying_person_dob_qualifying_person_1(context):
    dob = fact(
        context,
        "qualifying_person_dob.qualifying_person_1",
        type="date",
        label="Qualifying person’s date of birth (DOB – mm/dd/yyyy)",
    )
    return value(dob, evidence=[embedded("(DOB – mm/dd/yyyy)")])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_35",
    type="boolean",
    mode="user_entry",
)
def qualifying_person_is_disabled_qualifying_person_1(context):
    disabled = fact(
        context,
        "qualifying_person_is_disabled.qualifying_person_1",
        type="boolean",
        label="Disabled Yes",
    )
    return value(disabled, evidence=[embedded("or disability status")])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_36",
    type="rate",
    mode="user_entry",
)
def qualifying_person_physical_custody_percentage_qualifying_person_1(context):
    pct = fact(
        context,
        "qualifying_person_physical_custody_percentage.qualifying_person_1",
        type="rate",
        label="Percentage of physical custody",
    )
    return value(pct, evidence=[embedded("physical custody")])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_37",
    type="money",
    mode="user_entry",
)
def qualifying_person_qualified_expenses_qualifying_person_1(context):
    expenses = fact(
        context,
        "qualifying_person_qualified_expenses.qualifying_person_1",
        type="money",
        label="Qualified expenses you incurred and paid in 2025 for the qualifying person’s care in California",
    )
    return value(expenses, evidence=[embedded("care in California")])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_38",
    type="text",
    mode="user_entry",
)
def qualifying_person_first_name_qualifying_person_2(context):
    first_name = fact(
        context,
        "qualifying_person_first_name.qualifying_person_2",
        type="text",
        label="Qualifying person’s name First",
    )
    return value(first_name, evidence=[embedded("Qualifying person’s name")])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_39",
    type="text",
    mode="user_entry",
)
def qualifying_person_last_name_qualifying_person_2(context):
    last_name = fact(
        context,
        "qualifying_person_last_name.qualifying_person_2",
        type="text",
        label="Qualifying person’s name Last",
    )
    return value(last_name, evidence=[embedded("Qualifying person’s name")])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_40",
    type="text",
    mode="user_entry",
)
def qualifying_person_ssn_qualifying_person_2(context):
    ssn = fact(
        context,
        "qualifying_person_ssn.qualifying_person_2",
        type="text",
        label="Qualifying person’s social security number (SSN)",
    )
    return value(ssn, evidence=[embedded("social security number (SSN)")])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_41",
    type="date",
    mode="user_entry",
)
def qualifying_person_dob_qualifying_person_2(context):
    dob = fact(
        context,
        "qualifying_person_dob.qualifying_person_2",
        type="date",
        label="Qualifying person’s date of birth (DOB – mm/dd/yyyy)",
    )
    return value(dob, evidence=[embedded("(DOB – mm/dd/yyyy)")])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_42",
    type="boolean",
    mode="user_entry",
)
def qualifying_person_is_disabled_qualifying_person_2(context):
    disabled = fact(
        context,
        "qualifying_person_is_disabled.qualifying_person_2",
        type="boolean",
        label="Disabled Yes",
    )
    return value(disabled, evidence=[embedded("or disability status")])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_43",
    type="rate",
    mode="user_entry",
)
def qualifying_person_physical_custody_percentage_qualifying_person_2(context):
    pct = fact(
        context,
        "qualifying_person_physical_custody_percentage.qualifying_person_2",
        type="rate",
        label="Percentage of physical custody",
    )
    return value(pct, evidence=[embedded("physical custody")])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_44",
    type="money",
    mode="user_entry",
)
def qualifying_person_qualified_expenses_qualifying_person_2(context):
    expenses = fact(
        context,
        "qualifying_person_qualified_expenses.qualifying_person_2",
        type="money",
        label="Qualified expenses you incurred and paid in 2025 for the qualifying person’s care in California",
    )
    return value(expenses, evidence=[embedded("care in California")])

@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_45",
    type="text",
    mode="user_entry",
)
def qualifying_person_first_name_qualifying_person_3(context):
    first_name = fact(
        context,
        "qualifying_person_first_name.qualifying_person_3",
        type="text",
        label="Qualifying person’s name First",
    )
    return value(first_name, evidence=[embedded("Qualifying person’s name")])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_46",
    type="text",
    mode="user_entry",
)
def qualifying_person_last_name_qualifying_person_3(context):
    last_name = fact(
        context,
        "qualifying_person_last_name.qualifying_person_3",
        type="text",
        label="Qualifying person’s name Last",
    )
    return value(last_name, evidence=[embedded("Qualifying person’s name")])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_47",
    type="text",
    mode="user_entry",
)
def qualifying_person_ssn_qualifying_person_3(context):
    ssn = fact(
        context,
        "qualifying_person_ssn.qualifying_person_3",
        type="text",
        label="Qualifying person’s social security number (SSN)",
    )
    return value(ssn, evidence=[embedded("social security number (SSN)")])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_48",
    type="date",
    mode="user_entry",
)
def qualifying_person_dob_qualifying_person_3(context):
    dob = fact(
        context,
        "qualifying_person_dob.qualifying_person_3",
        type="date",
        label="Qualifying person’s date of birth (DOB – mm/dd/yyyy)",
    )
    return value(dob, evidence=[embedded("(DOB – mm/dd/yyyy)")])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_49",
    type="boolean",
    mode="user_entry",
)
def qualifying_person_is_disabled_qualifying_person_3(context):
    disabled = fact(
        context,
        "qualifying_person_is_disabled.qualifying_person_3",
        type="boolean",
        label="Disabled Yes",
    )
    return value(disabled, evidence=[embedded("or disability status")])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_50",
    type="rate",
    mode="user_entry",
)
def qualifying_person_physical_custody_percentage_qualifying_person_3(context):
    pct = fact(
        context,
        "qualifying_person_physical_custody_percentage.qualifying_person_3",
        type="rate",
        label="Percentage of physical custody",
    )
    return value(pct, evidence=[embedded("physical custody")])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_51",
    type="money",
    mode="user_entry",
)
def qualifying_person_qualified_expenses_qualifying_person_3(context):
    expenses = fact(
        context,
        "qualifying_person_qualified_expenses.qualifying_person_3",
        type="money",
        label="Qualified expenses you incurred and paid in 2025 for the qualifying person’s care in California",
    )
    return value(expenses, evidence=[embedded("care in California")])

@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_52",
    type="money",
    mode="calculated",
    provides="total_qualified_expenses",
)
def part_iii_total_qualified_expenses(context):
    line_3_ev = embedded(
        "3 Add the amounts in column (e) of line 2. Do not enter more than $3,000 for one qualifying person or $6,000 for two\n"
        "or more qualifying persons. If you completed Side 2, Part IV, enter the amount from line 33"
    )
    custody_ev = instruction(
        "ca.source_documents.2025_3506_instructions.section_0011",
        "If you have 50% or less physical custody of your child, you do not qualify for the credit.",
    )

    line_13 = field(context, "ca.source_documents.2025_3506.page_2.field_1", type="money")
    line_14 = field(context, "ca.source_documents.2025_3506.page_2.field_2", type="money")
    line_16 = field(context, "ca.source_documents.2025_3506.page_2.field_4", type="money")
    part_iv_completed = (
        line_16 is not None
        or (line_13 is not None and line_13 > dollars(0))
        or (line_14 is not None and line_14 > dollars(0))
    )
    if part_iv_completed:
        line_30 = field(context, "ca.source_documents.2025_3506.page_2.field_18", type="money")
        if line_30 is None or line_30 <= dollars(0):
            return value(dollars(0), evidence=[line_3_ev])
        line_33 = field(context, "ca.source_documents.2025_3506.page_2.field_21", type="money")
        if line_33 is None:
            return no_value(evidence=[line_3_ev])
        return value(line_33, evidence=[line_3_ev])

    p1_first = field(context, "ca.source_documents.2025_3506.page_1.field_31", type="text")
    p1_last = field(context, "ca.source_documents.2025_3506.page_1.field_32", type="text")
    p1_ssn = field(context, "ca.source_documents.2025_3506.page_1.field_33", type="text")
    p1_dob = field(context, "ca.source_documents.2025_3506.page_1.field_34", type="date")
    p1_disabled = field(context, "ca.source_documents.2025_3506.page_1.field_35", type="boolean")
    p1_custody = field(context, "ca.source_documents.2025_3506.page_1.field_36", type="rate")
    p1_exp = field(context, "ca.source_documents.2025_3506.page_1.field_37", type="money")

    p2_first = field(context, "ca.source_documents.2025_3506.page_1.field_38", type="text")
    p2_last = field(context, "ca.source_documents.2025_3506.page_1.field_39", type="text")
    p2_ssn = field(context, "ca.source_documents.2025_3506.page_1.field_40", type="text")
    p2_dob = field(context, "ca.source_documents.2025_3506.page_1.field_41", type="date")
    p2_disabled = field(context, "ca.source_documents.2025_3506.page_1.field_42", type="boolean")
    p2_custody = field(context, "ca.source_documents.2025_3506.page_1.field_43", type="rate")
    p2_exp = field(context, "ca.source_documents.2025_3506.page_1.field_44", type="money")

    p3_first = field(context, "ca.source_documents.2025_3506.page_1.field_45", type="text")
    p3_last = field(context, "ca.source_documents.2025_3506.page_1.field_46", type="text")
    p3_ssn = field(context, "ca.source_documents.2025_3506.page_1.field_47", type="text")
    p3_dob = field(context, "ca.source_documents.2025_3506.page_1.field_48", type="date")
    p3_disabled = field(context, "ca.source_documents.2025_3506.page_1.field_49", type="boolean")
    p3_custody = field(context, "ca.source_documents.2025_3506.page_1.field_50", type="rate")
    p3_exp = field(context, "ca.source_documents.2025_3506.page_1.field_51", type="money")

    p1_present = (
        (p1_first is not None and p1_first != "")
        or (p1_last is not None and p1_last != "")
        or (p1_ssn is not None and p1_ssn != "")
        or p1_dob is not None
        or p1_disabled is True
        or (p1_exp is not None and p1_exp > dollars(0))
    )
    p2_present = (
        (p2_first is not None and p2_first != "")
        or (p2_last is not None and p2_last != "")
        or (p2_ssn is not None and p2_ssn != "")
        or p2_dob is not None
        or p2_disabled is True
        or (p2_exp is not None and p2_exp > dollars(0))
    )
    p3_present = (
        (p3_first is not None and p3_first != "")
        or (p3_last is not None and p3_last != "")
        or (p3_ssn is not None and p3_ssn != "")
        or p3_dob is not None
        or p3_disabled is True
        or (p3_exp is not None and p3_exp > dollars(0))
    )

    if not p1_present and not p2_present and not p3_present:
        return no_value(evidence=[line_3_ev])

    qualifying_count = 0
    total_expenses = dollars(0)
    age_13_cutoff = date("2012-01-02")

    p1_age_ok = (p1_disabled is True) or (p1_dob is None) or (p1_dob >= age_13_cutoff)
    if p1_present and p1_age_ok and (p1_custody is None or p1_custody > 0.50):
        qualifying_count = qualifying_count + 1
        if p1_exp is not None:
            total_expenses = total_expenses + p1_exp

    p2_age_ok = (p2_disabled is True) or (p2_dob is None) or (p2_dob >= age_13_cutoff)
    if p2_present and p2_age_ok and (p2_custody is None or p2_custody > 0.50):
        qualifying_count = qualifying_count + 1
        if p2_exp is not None:
            total_expenses = total_expenses + p2_exp

    p3_age_ok = (p3_disabled is True) or (p3_dob is None) or (p3_dob >= age_13_cutoff)
    if p3_present and p3_age_ok and (p3_custody is None or p3_custody > 0.50):
        qualifying_count = qualifying_count + 1
        if p3_exp is not None:
            total_expenses = total_expenses + p3_exp

    if p1_present and p2_present and p3_present:
        extra_exp = fact(
            context,
            "additional_qualifying_persons_qualified_expenses",
            type="money",
            label="Qualified expenses for additional qualifying persons on attached statement",
        )
        if extra_exp is not None and extra_exp > dollars(0):
            total_expenses = total_expenses + extra_exp

    if qualifying_count == 0:
        return value(dollars(0), evidence=[line_3_ev, custody_ev])

    if qualifying_count > 1:
        cap = dollars(6000)
    else:
        cap = dollars(3000)

    return value(max(dollars(0), min(total_expenses, cap)), evidence=[line_3_ev, custody_ev])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_53",
    type="money",
    mode="user_entry",
)
def part_iii_taxpayer_earned_income(context):
    earned_income = fact(
        context,
        "taxpayer_earned_income",
        type="money",
        label="Your earned income",
        description="Your 2025 earned income (California-source earned income only for nonresidents; California-source while nonresident plus all earned income while resident for part-year residents)",
    )
    return value(
        earned_income,
        evidence=[embedded("4 Enter YOUR earned income. See instructions")],
    )


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_54",
    type="money",
    mode="calculated",
    provides="part_iii_spouse_earned_income",
)
def part_iii_spouse_earned_income(context):
    line_5_ev = embedded(
        "5 If married or an RDP filing a joint return, enter YOUR SPOUSE’S/RDP’s earned income. (If your spouse/RDP was a\n"
        "student or was disabled, see instructions.) If you are not filing a joint tax return, enter the amount from line 4"
    )
    student_ev = instruction(
        "ca.source_documents.2025_3506_instructions.section_0011",
        "For each month your spouse/RDP was a full-time student or disabled, enter on line 5 the larger of the following:\n\n"
        "• Your spouse’s/RDP’s actual earned income for that month.\n"
        "• $250 ($500, if you have 2 or more qualifying persons).",
    )
    custody_ev = instruction(
        "ca.source_documents.2025_3506_instructions.section_0011",
        "If you have 50% or less physical custody of your child, you do not qualify for the credit.",
    )

    is_540nr = (
        semantic_value(context, "ca.form540nr.federal_agi_less_ca_subtractions", type="money") is not None
        and semantic_value(context, "federal_agi_less_subtractions", type="money") is None
    )
    if is_540nr:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "head_of_household": "Head of household",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
                "single": "Single",
            },
        )
        if status is None:
            status = choice(
                context,
                "filing_status",
                label="Filing status",
                options={
                    "head_of_household": "Head of household",
                    "married_filing_jointly": "Married/RDP filing jointly",
                    "married_filing_separately": "Married/RDP filing separately",
                    "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
                    "single": "Single",
                },
            )
    else:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "head_of_household": "Head of household",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
                "single": "Single",
            },
        )

    if status != "married_filing_jointly":
        line_4 = field(context, "ca.source_documents.2025_3506.page_1.field_53", type="money")
        if line_4 is None:
            return no_value(evidence=[line_5_ev])
        return value(line_4, evidence=[line_5_ev])

    spouse_earned = fact(
        context,
        "spouse_earned_income",
        type="money",
        label="Spouse's/RDP's earned income",
        description="Your spouse's/RDP's 2025 earned income (California-source earned income only for nonresidents; California-source while nonresident plus all earned income while resident for part-year residents)",
    )
    student_or_disabled_months = fact(
        context,
        "spouse_student_or_disabled_months",
        type="whole_number",
        label="Months spouse/RDP was a full-time student or disabled",
        description="Number of months in 2025 your spouse/RDP was a full-time student or not capable of self-care (excluding any month both spouses qualified and you claimed the deemed earned income)",
    )

    if student_or_disabled_months is not None and student_or_disabled_months > 0:
        p1_first = field(context, "ca.source_documents.2025_3506.page_1.field_31", type="text")
        p1_last = field(context, "ca.source_documents.2025_3506.page_1.field_32", type="text")
        p1_ssn = field(context, "ca.source_documents.2025_3506.page_1.field_33", type="text")
        p1_dob = field(context, "ca.source_documents.2025_3506.page_1.field_34", type="date")
        p1_disabled = field(context, "ca.source_documents.2025_3506.page_1.field_35", type="boolean")
        p1_custody = field(context, "ca.source_documents.2025_3506.page_1.field_36", type="rate")
        p1_exp = field(context, "ca.source_documents.2025_3506.page_1.field_37", type="money")

        p2_first = field(context, "ca.source_documents.2025_3506.page_1.field_38", type="text")
        p2_last = field(context, "ca.source_documents.2025_3506.page_1.field_39", type="text")
        p2_ssn = field(context, "ca.source_documents.2025_3506.page_1.field_40", type="text")
        p2_dob = field(context, "ca.source_documents.2025_3506.page_1.field_41", type="date")
        p2_disabled = field(context, "ca.source_documents.2025_3506.page_1.field_42", type="boolean")
        p2_custody = field(context, "ca.source_documents.2025_3506.page_1.field_43", type="rate")
        p2_exp = field(context, "ca.source_documents.2025_3506.page_1.field_44", type="money")

        p3_first = field(context, "ca.source_documents.2025_3506.page_1.field_45", type="text")
        p3_last = field(context, "ca.source_documents.2025_3506.page_1.field_46", type="text")
        p3_ssn = field(context, "ca.source_documents.2025_3506.page_1.field_47", type="text")
        p3_dob = field(context, "ca.source_documents.2025_3506.page_1.field_48", type="date")
        p3_disabled = field(context, "ca.source_documents.2025_3506.page_1.field_49", type="boolean")
        p3_custody = field(context, "ca.source_documents.2025_3506.page_1.field_50", type="rate")
        p3_exp = field(context, "ca.source_documents.2025_3506.page_1.field_51", type="money")

        p1_present = (
            (p1_first is not None and p1_first != "")
            or (p1_last is not None and p1_last != "")
            or (p1_ssn is not None and p1_ssn != "")
            or p1_dob is not None
            or p1_disabled is True
            or (p1_exp is not None and p1_exp > dollars(0))
        )
        p2_present = (
            (p2_first is not None and p2_first != "")
            or (p2_last is not None and p2_last != "")
            or (p2_ssn is not None and p2_ssn != "")
            or p2_dob is not None
            or p2_disabled is True
            or (p2_exp is not None and p2_exp > dollars(0))
        )
        p3_present = (
            (p3_first is not None and p3_first != "")
            or (p3_last is not None and p3_last != "")
            or (p3_ssn is not None and p3_ssn != "")
            or p3_dob is not None
            or p3_disabled is True
            or (p3_exp is not None and p3_exp > dollars(0))
        )

        age_13_cutoff = date("2012-01-02")
        qualifying_count = 0
        if p1_present and ((p1_disabled is True) or (p1_dob is None) or (p1_dob >= age_13_cutoff)) and (p1_custody is None or p1_custody > 0.50):
            qualifying_count = qualifying_count + 1
        if p2_present and ((p2_disabled is True) or (p2_dob is None) or (p2_dob >= age_13_cutoff)) and (p2_custody is None or p2_custody > 0.50):
            qualifying_count = qualifying_count + 1
        if p3_present and ((p3_disabled is True) or (p3_dob is None) or (p3_dob >= age_13_cutoff)) and (p3_custody is None or p3_custody > 0.50):
            qualifying_count = qualifying_count + 1

        monthly_deemed = dollars(500) if qualifying_count > 1 else dollars(250)
        capped_months = min(student_or_disabled_months, whole_number(12))

        if spouse_earned is None or spouse_earned <= dollars(0):
            return value(monthly_deemed * capped_months, evidence=[line_5_ev, student_ev, custody_ev])
        under_floor_months = fact(
            context,
            "spouse_student_or_disabled_months_under_deemed_floor",
            type="whole_number",
            label="Number of student/disabled months in which spouse's/RDP's actual earned income was less than the monthly deemed amount",
        )
        if under_floor_months is None:
            under_floor_months = capped_months
        else:
            under_floor_months = max(whole_number(0), min(under_floor_months, capped_months))
        actual_in_under_floor = dollars(0)
        if under_floor_months > whole_number(0):
            actual_raw = fact(
                context,
                "spouse_earned_income_during_student_or_disabled_months",
                type="money",
                label="Spouse's/RDP's actual earned income during those student or disabled months under the monthly deemed amount",
                description="Portion of your spouse's/RDP's 2025 earned income earned during the student/disabled months in which actual monthly earned income was less than $250 ($500 for 2+ qualifying persons)",
            )
            if actual_raw is not None and actual_raw >= dollars(0):
                actual_in_under_floor = actual_raw
            elif capped_months >= whole_number(12):
                actual_in_under_floor = spouse_earned
            else:
                actual_in_under_floor = round_dollars(spouse_earned * (under_floor_months / 12))
        total_spouse_earned = max(
            spouse_earned,
            max(dollars(0), spouse_earned - actual_in_under_floor) + (monthly_deemed * under_floor_months),
        )
        return value(total_spouse_earned, evidence=[line_5_ev, student_ev, custody_ev])

    if spouse_earned is None:
        return no_value(evidence=[line_5_ev])
    return value(spouse_earned + dollars(0), evidence=[line_5_ev])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_55",
    type="money",
    mode="calculated",
    provides="smallest_of_earned_income_or_expenses",
)
def part_iii_smallest_of_expenses_or_earned_income(context):
    ev = embedded("6 Enter the smallest of line 3, line 4, or line 5")
    line_3 = field(context, "ca.source_documents.2025_3506.page_1.field_52", type="money")
    if line_3 is None:
        return no_value(evidence=[ev])
    if line_3 <= dollars(0):
        return value(dollars(0), evidence=[ev])
    line_4 = field(context, "ca.source_documents.2025_3506.page_1.field_53", type="money")
    line_5 = field(context, "ca.source_documents.2025_3506.page_1.field_54", type="money")
    if line_4 is None or line_5 is None:
        return no_value(evidence=[ev])
    return value(max(dollars(0), min(line_3, line_4, line_5)), evidence=[ev])

@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_56",
    type="rate",
    mode="calculated",
    provides="federal_agi_decimal_amount",
)
def part_iii_federal_agi_decimal_amount(context):
    form_ev = embedded(
        "7 Enter the decimal amount shown in the chart of the instructions for line 7"
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3506_instructions.section_0011",
        "Use the chart below to determine the decimal amount to enter on line 7. Your federal AGI is on Form 540, line 13 or\n"
        "Form 540NR, line 13. For military personnel domiciled outside of California, use your federal AGI less your military\n"
        "pay to determine the decimal amount to enter on line 7.",
    )

    f540_line_15 = semantic_value(
        context, "federal_agi_less_subtractions", type="money"
    )
    if f540_line_15 is not None:
        f540_line_14 = semantic_value(
            context, "ca_adjustments_subtractions", type="money", blank="zero"
        )
        federal_agi = f540_line_15 + f540_line_14
    else:
        f540nr_line_15 = semantic_value(
            context, "ca.form540nr.federal_agi_less_ca_subtractions", type="money"
        )
        if f540nr_line_15 is not None:
            f540nr_line_14 = semantic_value(
                context,
                "ca.form540nr.ca_adjustments_subtractions",
                type="money",
                blank="zero",
            )
            federal_agi = f540nr_line_15 + f540nr_line_14
        else:
            federal_agi = semantic_value(
                context, "adjusted_gross_income_federal", type="money"
            )
            if federal_agi is None:
                federal_agi = semantic_value(
                    context, "adjusted_gross_income_federal_amount", type="money"
                )
            if federal_agi is None:
                federal_agi = fact(
                    context,
                    "federal_adjusted_gross_income",
                    type="money",
                    label="Federal adjusted gross income (AGI)",
                    description="Federal adjusted gross income from Form 540, line 13 or Form 540NR, line 13 (federal Form 1040 or 1040-SR, line 11b)",
                )

    if federal_agi is None:
        return no_value(evidence=[form_ev, instr_ev])

    is_military_outside_ca = fact(
        context,
        "military_personnel_domiciled_outside_california",
        type="boolean",
        label="Military personnel domiciled outside California",
        description="Whether you (or your spouse/RDP) are military personnel domiciled outside of California",
    )
    agi_for_lookup = federal_agi
    if is_military_outside_ca is True:
        military_pay = fact(
            context,
            "military_pay_included_in_federal_agi",
            type="money",
            label="Military pay included in federal AGI",
            description="Military pay included in federal AGI for military personnel domiciled outside of California",
        )
        if military_pay is not None:
            agi_for_lookup = federal_agi - military_pay

    lookup_agi = dollars(1) if agi_for_lookup <= dollars(0) else agi_for_lookup
    decimal_amount = lookup(
        context,
        "ca.form3506.line7_decimal_amount",
        keys=[lookup_agi],
        type="rate",
        column="decimal_amount",
    )
    if decimal_amount is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(decimal_amount, evidence=[form_ev, instr_ev])

@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_57",
    type="money",
    mode="calculated",
    provides="tentative_child_and_dependent_care_credit",
)
def tentative_child_and_dependent_care_credit(context):
    line_6 = field(
        context,
        "ca.source_documents.2025_3506.page_1.field_55",
        type="money",
    )
    line_7 = field(
        context,
        "ca.source_documents.2025_3506.page_1.field_56",
        type="rate",
    )
    citation = embedded("Multiply line 6 by the decimal amount on line 7")
    if line_6 is None or line_7 is None:
        return no_value(evidence=[citation])
    result = round_dollars(line_6 * line_7)
    return value(result, evidence=[citation])

@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_58",
    type="rate",
    mode="calculated",
    provides="california_agi_decimal_amount",
)
def part_iii_california_agi_decimal_amount(context):
    form_ev = embedded(
        "9 Enter the decimal amount listed in the chart of the instructions for line 9"
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3506_instructions.section_0011",
        "Use the chart below to determine the decimal amount to enter on line 9. For military personnel domiciled outside of\n"
        "California, use your federal AGI less your military pay to determine the decimal amount to enter on line 9.\n\n"
        "If your federal AGI from Form 540, line 13 or Form 540NR, line 13 is:",
    )

    f540_line_15 = semantic_value(
        context, "federal_agi_less_subtractions", type="money"
    )
    if f540_line_15 is not None:
        f540_line_14 = semantic_value(
            context, "ca_adjustments_subtractions", type="money", blank="zero"
        )
        federal_agi = f540_line_15 + f540_line_14
    else:
        f540nr_line_15 = semantic_value(
            context, "ca.form540nr.federal_agi_less_ca_subtractions", type="money"
        )
        if f540nr_line_15 is not None:
            f540nr_line_14 = semantic_value(
                context,
                "ca.form540nr.ca_adjustments_subtractions",
                type="money",
                blank="zero",
            )
            federal_agi = f540nr_line_15 + f540nr_line_14
        else:
            federal_agi = semantic_value(
                context, "adjusted_gross_income_federal", type="money"
            )
            if federal_agi is None:
                federal_agi = semantic_value(
                    context, "adjusted_gross_income_federal_amount", type="money"
                )
            if federal_agi is None:
                federal_agi = fact(
                    context,
                    "federal_adjusted_gross_income",
                    type="money",
                    label="Federal adjusted gross income (AGI)",
                    description="Federal adjusted gross income from Form 540, line 13 or Form 540NR, line 13 (federal Form 1040 or 1040-SR, line 11b)",
                )

    if federal_agi is None:
        return no_value(evidence=[form_ev, instr_ev])

    is_military_outside_ca = fact(
        context,
        "military_personnel_domiciled_outside_california",
        type="boolean",
        label="Military personnel domiciled outside California",
        description="Whether you (or your spouse/RDP) are military personnel domiciled outside of California",
    )
    agi_for_lookup = federal_agi
    if is_military_outside_ca is True:
        military_pay = fact(
            context,
            "military_pay_included_in_federal_agi",
            type="money",
            label="Military pay included in federal AGI",
            description="Military pay included in federal AGI for military personnel domiciled outside of California",
        )
        if military_pay is not None:
            agi_for_lookup = federal_agi - military_pay

    decimal_amount = lookup(
        context,
        "ca.form3506.line9_decimal_amount",
        keys=[agi_for_lookup],
        type="rate",
        column="decimal_amount",
    )
    if decimal_amount is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(decimal_amount, evidence=[form_ev, instr_ev])

@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_59",
    type="money",
    mode="calculated",
    provides="current_year_child_and_dependent_care_credit",
)
def current_year_child_and_dependent_care_credit(context):
    line_8 = field(
        context,
        "ca.source_documents.2025_3506.page_1.field_57",
        type="money",
    )
    line_9 = field(
        context,
        "ca.source_documents.2025_3506.page_1.field_58",
        type="rate",
    )
    citation = embedded("Multiply line 8 by the decimal amount on line 9")
    if line_8 is None or line_9 is None:
        return no_value(evidence=[citation])
    return value(round_dollars(line_8 * line_9), evidence=[citation])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_60",
    type="money",
    mode="calculated",
    provides="prior_year_expenses_credit",
)
def prior_year_expenses_credit(context):
    form_ev = embedded(
        "11 Credit for prior year expenses paid in 2025. See instructions"
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3506_instructions.section_0011",
        "If you had qualified expenses for care that was provided in 2024 that you paid for in 2025, and you did not claim a\n"
        "credit on the maximum amount of qualified expenses for 2024, you may be able to increase your credit for 2025.\n"
        "Complete the Worksheet on Side 2 of form FTB 3506.",
    )
    ws_line_10 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_31",
        type="money",
    )
    ws_line_15 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_36",
        type="money",
    )
    if ws_line_10 is None or ws_line_10 <= dollars(0) or ws_line_15 is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(ws_line_15, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3506.page_1.field_61",
    type="money",
    mode="calculated",
    provides="child_and_dependent_care_credit",
)
def line_12_child_and_dependent_care_credit(context):
    form_ev = embedded(
        "Add line 10 and line 11. Enter the amount here and on Form 540, line 40; or Form 540NR, line 50"
    )
    mfs_ev = instruction(
        "ca.source_documents.2025_3506_instructions.section_0006",
        "However, you can take the\n"
        "credit on your separate tax return if:\n\n"
        "1. You meet all three requirements below:\n\n"
        "• You lived apart from your spouse/RDP at all times during the last six months of 2025.\n"
        "• The qualifying person(s) lived in your home for more than half of 2025.\n"
        "• You provided over half the cost of keeping up your home.",
    )
    agi_limit_ev = instruction(
        "ca.source_documents.2025_3506_instructions.section_0004",
        "8. Your federal adjusted gross income (AGI) is $100,000 or less.",
    )
    mil_ev = instruction(
        "ca.source_documents.2025_3506_instructions.section_0011",
        "For military personnel domiciled outside of\n"
        "California, use your federal AGI less your military pay to determine the decimal amount to enter on line 9.",
    )

    f540_line_15 = semantic_value(
        context, "federal_agi_less_subtractions", type="money"
    )
    f540nr_line_15 = semantic_value(
        context, "ca.form540nr.federal_agi_less_ca_subtractions", type="money"
    )
    is_540nr = f540nr_line_15 is not None and f540_line_15 is None

    if is_540nr:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "head_of_household": "Head of household",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
                "single": "Single",
            },
        )
        if status is None:
            status = choice(
                context,
                "filing_status",
                label="Filing status",
                options={
                    "head_of_household": "Head of household",
                    "married_filing_jointly": "Married/RDP filing jointly",
                    "married_filing_separately": "Married/RDP filing separately",
                    "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
                    "single": "Single",
                },
            )
    else:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "head_of_household": "Head of household",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
                "single": "Single",
            },
        )

    if status == "married_filing_separately":
        mfs_spouse_income_required = fact(
            context,
            "dependent_care_mfs_spouse_earned_income_required",
            type="boolean",
            label="Required to enter spouse's/RDP's earned income (married/RDP filing separately)",
            description="Whether you are married or an RDP filing separately and do not meet the Section E, item 1 exception to be treated as unmarried",
        )
        lived_apart_mfs = fact(
            context,
            "lived_apart_from_spouse_all_year",
            type="boolean",
            label="Lived apart from spouse/RDP at all times during the year",
        )
        mfs_disqualified = (mfs_spouse_income_required is True) or (
            mfs_spouse_income_required is None and lived_apart_mfs is not True
        )
        if mfs_disqualified:
            return value(dollars(0), evidence=[form_ev, mfs_ev, agi_limit_ev])

    # R&TC § 17052.6(d)(1): Care must be provided in California.
    p1_addr = fact(context, "care_provider_service_address.provider_1", type="text", label="Provider 1 service address")
    p2_addr = fact(context, "care_provider_service_address.provider_2", type="text", label="Provider 2 service address")
    has_address = False
    all_outside = True
    for address in (p1_addr, p2_addr):
        if address is not None and address.strip() != "":
            has_address = True
            addr_up = address.upper() + " "
            outside = False
            for state in (
                "AL", "AK", "AZ", "AR", "CO", "CT", "DE", "DC", "FL", "GA", "HI", "ID", "IL",
                "IN", "IA", "KS", "KY", "LA", "ME", "MD", "MA", "MI", "MN", "MS", "MO", "MT",
                "NE", "NV", "NH", "NJ", "NM", "NY", "NC", "ND", "OH", "OK", "OR", "PA", "RI",
                "SC", "SD", "TN", "TX", "UT", "VT", "VA", "WA", "WV", "WI", "WY",
            ):
                if ", " + state + " " in addr_up:
                    outside = True
            if not outside:
                all_outside = False
    if has_address and all_outside:
        return value(dollars(0), evidence=[form_ev, agi_limit_ev])

    if f540_line_15 is not None:
        f540_line_14 = semantic_value(
            context, "ca_adjustments_subtractions", type="money", blank="zero"
        )
        federal_agi = f540_line_15 + f540_line_14
    elif f540nr_line_15 is not None:
        f540nr_line_14 = semantic_value(
            context,
            "ca.form540nr.ca_adjustments_subtractions",
            type="money",
            blank="zero",
        )
        federal_agi = f540nr_line_15 + f540nr_line_14
    else:
        federal_agi = semantic_value(
            context, "adjusted_gross_income_federal", type="money"
        )
        if federal_agi is None:
            federal_agi = semantic_value(
                context, "adjusted_gross_income_federal_amount", type="money"
            )
        if federal_agi is None:
            federal_agi = fact(
                context,
                "federal_adjusted_gross_income",
                type="money",
                label="Federal adjusted gross income (AGI)",
                description="Federal adjusted gross income from Form 540, line 13 or Form 540NR, line 13 (federal Form 1040 or 1040-SR, line 11b)",
            )

    if federal_agi is not None:
        is_military_outside_ca = fact(
            context,
            "military_personnel_domiciled_outside_california",
            type="boolean",
            label="Military personnel domiciled outside California",
            description="Whether you (or your spouse/RDP) are military personnel domiciled outside of California",
        )
        agi_for_limit = federal_agi
        if is_military_outside_ca is True:
            military_pay = fact(
                context,
                "military_pay_included_in_federal_agi",
                type="money",
                label="Military pay included in federal AGI",
                description="Military pay included in federal AGI for military personnel domiciled outside of California",
            )
            if military_pay is not None:
                agi_for_limit = federal_agi - military_pay
        if agi_for_limit > dollars(100000):
            return value(dollars(0), evidence=[form_ev, agi_limit_ev, mil_ev])

    line_10_raw = field(
        context,
        "ca.source_documents.2025_3506.page_1.field_59",
        type="money",
    )
    line_11_raw = field(
        context,
        "ca.source_documents.2025_3506.page_1.field_60",
        type="money",
    )
    if line_10_raw is None and line_11_raw is None:
        return no_value(evidence=[form_ev, agi_limit_ev])

    line_10 = field(
        context,
        "ca.source_documents.2025_3506.page_1.field_59",
        type="money",
        blank="zero",
    )
    line_11 = field(
        context,
        "ca.source_documents.2025_3506.page_1.field_60",
        type="money",
        blank="zero",
    )
    return value(line_10 + line_11, evidence=[form_ev, agi_limit_ev])


@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_1",
    type="money",
    mode="user_entry",
)
def part_iv_dependent_care_benefits_received(context):
    benefits = fact(
        context,
        "dependent_care_benefits_received",
        type="money",
        label="Dependent care benefits received for 2025",
        description="Total amount of dependent care benefits received for 2025 shown in box 10 of federal Form(s) W-2 (excluding amounts reported as wages in box 1) plus amounts received under a dependent care assistance program from your sole proprietorship or partnership",
    )
    return value(
        benefits,
        evidence=[
            embedded(
                "13 Enter the total amount of dependent care benefits you received for 2025. This amount should be shown in box 10 of\n"
                "your federal Form(s) W-2. Do not include amounts that were reported to you as wages in box 1 of federal Form(s) W-2.\n"
                "If you were self-employed or a partner, include amounts you received under a dependent care assistance program from\n"
                "your sole proprietorship or partnership. See instructions."
            )
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_2",
    type="money",
    mode="user_entry",
)
def part_iv_dependent_care_prior_year_carryover(context):
    carryover = fact(
        context,
        "dependent_care_prior_year_carryover",
        type="money",
        label="Dependent care benefits carried over from 2024",
        description="Amount, if any, carried over from 2024 and used in 2025 during the grace period (from federal Form 2441, line 13)",
    )
    return value(
        carryover,
        evidence=[
            embedded(
                "14 Enter the amount, if any, you carried over from 2024 and used in 2025 during the grace period. See instructions"
            ),
            instruction(
                "ca.source_documents.2025_3506_instructions.section_0012",
                "Enter the amount from federal Form 2441, line 13.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_3",
    type="money",
    mode="user_entry",
)
def dependent_care_forfeited_or_carried_forward(context):
    ev_form = embedded(
        "15 Enter the amount, if any, you forfeited or carried forward to 2026. See instructions"
    )
    ev_instr = instruction(
        "ca.source_documents.2025_3506_instructions.section_0012",
        "If you had a flexible spending account, any amount included on line 13 that you did not receive because you did not\nincur the expense is considered forfeited. Do not include amounts you expect to receive at a future date.",
    )
    line_13 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_1",
        type="money",
    )
    line_14 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_2",
        type="money",
    )
    has_benefits = (line_13 is not None and line_13 > dollars(0)) or (
        line_14 is not None and line_14 > dollars(0)
    )
    if not has_benefits:
        return no_value(evidence=[ev_form, ev_instr])
    forfeited = fact(
        context,
        "dependent_care_forfeited_or_carried_forward",
        type="money",
        label="Dependent care benefits forfeited or carried forward to 2026",
        description="Amount forfeited or carried forward to 2026 (enter as a positive amount), including any flexible spending account amount on line 13 not received because you did not incur the expense",
    )
    if forfeited is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(forfeited, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_4",
    type="money",
    mode="calculated",
    provides="total_dependent_care_benefits",
)
def total_dependent_care_benefits(context):
    ev_form = embedded("16 Combine line 13 through line 15.")
    line_13 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_1",
        type="money",
        blank="zero",
    )
    line_14 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_2",
        type="money",
        blank="zero",
    )
    if line_13 <= dollars(0) and line_14 <= dollars(0):
        return no_value(evidence=[ev_form])
    line_15 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_3",
        type="money",
        blank="zero",
    )
    return value(max(dollars(0), line_13 + line_14 - line_15), evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_5",
    type="money",
    mode="user_entry",
)
def dependent_care_qualified_expenses_incurred(context):
    ev_form_a = embedded(
        "17 Enter the total amount of qualified expenses incurred in 2025 for the"
    )
    ev_form_b = embedded("care of the qualifying person(s). See instructions.")
    ev_instr = instruction(
        "ca.source_documents.2025_3506_instructions.section_0012",
        "Enter the total of all qualified expenses incurred in 2025. It does not matter when the expenses were paid.",
    )
    line_16 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_4",
        type="money",
    )
    if line_16 is None:
        return no_value(evidence=[ev_form_a, ev_form_b, ev_instr])
    expenses = fact(
        context,
        "dependent_care_qualified_expenses_incurred",
        type="money",
        label="Qualified expenses incurred in 2025",
        description="Total qualified expenses incurred in 2025 for the care of the qualifying person(s), regardless of when paid (excluding school tuition and amounts received through a subsidy program)",
    )
    if expenses is None:
        p1_exp = field(context, "ca.source_documents.2025_3506.page_1.field_37", type="money")
        p2_exp = field(context, "ca.source_documents.2025_3506.page_1.field_44", type="money")
        p3_exp = field(context, "ca.source_documents.2025_3506.page_1.field_51", type="money")
        if p1_exp is not None or p2_exp is not None or p3_exp is not None:
            expenses = (
                (p1_exp if p1_exp is not None else dollars(0))
                + (p2_exp if p2_exp is not None else dollars(0))
                + (p3_exp if p3_exp is not None else dollars(0))
            )
    if expenses is None:
        return no_value(evidence=[ev_form_a, ev_form_b, ev_instr])
    return value(expenses, evidence=[ev_form_a, ev_form_b, ev_instr])


@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_6",
    type="money",
    mode="calculated",
    provides="smaller_of_benefits_or_expenses",
)
def smaller_of_benefits_or_expenses(context):
    ev_form = embedded("18 Enter the smaller of line 16 or line 17")
    line_16 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_4",
        type="money",
    )
    if line_16 is None:
        return no_value(evidence=[ev_form])
    line_17 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_5",
        type="money",
    )
    if line_17 is None:
        return no_value(evidence=[ev_form])
    return value(max(dollars(0), min(line_16, line_17)), evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_7",
    type="money",
    mode="calculated",
    provides="dependent_care_taxpayer_earned_income",
)
def dependent_care_taxpayer_earned_income(context):
    ev_form = embedded("19 Enter YOUR earned income.")
    line_16 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_4",
        type="money",
    )
    if line_16 is None:
        return no_value(evidence=[ev_form])
    line_4 = field(
        context,
        "ca.source_documents.2025_3506.page_1.field_53",
        type="money",
    )
    if line_4 is None:
        return no_value(evidence=[ev_form])
    return value(line_4, evidence=[ev_form])

@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_8",
    type="money",
    mode="calculated",
    provides="dependent_care_spouse_earned_income",
)
def dependent_care_spouse_earned_income(context):
    ev_form = embedded(
        "20 If married or an RDP filing a joint return, enter YOUR SPOUSE’S/RDP’s earned\n"
        "income (if your spouse/RDP was a student or was disabled, see the instructions\n"
        "for line 5); if married or an RDP filing a separate tax return, see the instructions\n"
        "for the amount to enter; all others, enter the amount from line 19"
    )
    ev_instr = instruction(
        "ca.source_documents.2025_3506_instructions.section_0012",
        "If you are married or an RDP filing a separate return and you meet the requirements of Section E, Married Persons or\n"
        "RDPs Filing Separate Tax Returns, item 1, then enter your earned income from line 19. On line 22, enter $5,000.\n\n"
        "If you were married or an RDP and filed a separate return but did not meet the requirements of Section E, Married\n"
        "Persons or RDPs Filing Separate Tax Returns, item 1, then enter your spouse’s/RDP’s earned income. If your\n"
        "spouse/RDP was a student or disabled in 2025, see the instructions for line 5. On line 22, enter $2,500.",
    )
    student_ev = instruction(
        "ca.source_documents.2025_3506_instructions.section_0011",
        "For each month your spouse/RDP was a full-time student or disabled, enter on line 5 the larger of the following:\n\n"
        "• Your spouse’s/RDP’s actual earned income for that month.\n"
        "• $250 ($500, if you have 2 or more qualifying persons).",
    )
    custody_ev = instruction(
        "ca.source_documents.2025_3506_instructions.section_0011",
        "If you have 50% or less physical custody of your child, you do not qualify for the credit.",
    )

    line_16 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_4",
        type="money",
    )
    if line_16 is None:
        return no_value(evidence=[ev_form, ev_instr])

    is_540nr = (
        semantic_value(
            context, "ca.form540nr.federal_agi_less_ca_subtractions", type="money"
        )
        is not None
        and semantic_value(
            context, "federal_agi_less_subtractions", type="money"
        )
        is None
    )
    if is_540nr:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "head_of_household": "Head of household",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
                "single": "Single",
            },
        )
        if status is None:
            status = choice(
                context,
                "filing_status",
                label="Filing status",
                options={
                    "head_of_household": "Head of household",
                    "married_filing_jointly": "Married/RDP filing jointly",
                    "married_filing_separately": "Married/RDP filing separately",
                    "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
                    "single": "Single",
                },
            )
    else:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "head_of_household": "Head of household",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
                "single": "Single",
            },
        )

    if status == "married_filing_jointly":
        line_5 = field(
            context,
            "ca.source_documents.2025_3506.page_1.field_54",
            type="money",
        )
        if line_5 is None:
            return no_value(evidence=[ev_form])
        return value(line_5, evidence=[ev_form])

    if status == "married_filing_separately":
        mfs_spouse_income_required = fact(
            context,
            "dependent_care_mfs_spouse_earned_income_required",
            type="boolean",
            label="Required to enter spouse's/RDP's earned income (married/RDP filing separately)",
            description="Whether you are married or an RDP filing separately and do not meet the Section E, item 1 exception to be treated as unmarried",
        )
        lived_apart_mfs = fact(
            context,
            "lived_apart_from_spouse_all_year",
            type="boolean",
            label="Lived apart from spouse/RDP at all times during the year",
        )
        if mfs_spouse_income_required is True or (
            mfs_spouse_income_required is None and lived_apart_mfs is not True
        ):
            spouse_earned = fact(
                context,
                "spouse_earned_income",
                type="money",
                label="Spouse's/RDP's earned income",
                description="Your spouse's/RDP's 2025 earned income (California-source earned income only for nonresidents; California-source while nonresident plus all earned income while resident for part-year residents)",
            )
            student_or_disabled_months = fact(
                context,
                "spouse_student_or_disabled_months",
                type="whole_number",
                label="Months spouse/RDP was a full-time student or disabled",
                description="Number of months in 2025 your spouse/RDP was a full-time student or not capable of self-care (excluding any month both spouses qualified and you claimed the deemed earned income)",
            )

            if (
                student_or_disabled_months is not None
                and student_or_disabled_months > 0
            ):
                p1_first = field(
                    context, "ca.source_documents.2025_3506.page_1.field_31", type="text"
                )
                p1_last = field(
                    context, "ca.source_documents.2025_3506.page_1.field_32", type="text"
                )
                p1_ssn = field(
                    context, "ca.source_documents.2025_3506.page_1.field_33", type="text"
                )
                p1_dob = field(
                    context, "ca.source_documents.2025_3506.page_1.field_34", type="date"
                )
                p1_disabled = field(
                    context,
                    "ca.source_documents.2025_3506.page_1.field_35",
                    type="boolean",
                )
                p1_custody = field(
                    context, "ca.source_documents.2025_3506.page_1.field_36", type="rate"
                )
                p1_exp = field(
                    context,
                    "ca.source_documents.2025_3506.page_1.field_37",
                    type="money",
                )

                p2_first = field(
                    context, "ca.source_documents.2025_3506.page_1.field_38", type="text"
                )
                p2_last = field(
                    context, "ca.source_documents.2025_3506.page_1.field_39", type="text"
                )
                p2_ssn = field(
                    context, "ca.source_documents.2025_3506.page_1.field_40", type="text"
                )
                p2_dob = field(
                    context, "ca.source_documents.2025_3506.page_1.field_41", type="date"
                )
                p2_disabled = field(
                    context,
                    "ca.source_documents.2025_3506.page_1.field_42",
                    type="boolean",
                )
                p2_custody = field(
                    context, "ca.source_documents.2025_3506.page_1.field_43", type="rate"
                )
                p2_exp = field(
                    context,
                    "ca.source_documents.2025_3506.page_1.field_44",
                    type="money",
                )

                p3_first = field(
                    context, "ca.source_documents.2025_3506.page_1.field_45", type="text"
                )
                p3_last = field(
                    context, "ca.source_documents.2025_3506.page_1.field_46", type="text"
                )
                p3_ssn = field(
                    context, "ca.source_documents.2025_3506.page_1.field_47", type="text"
                )
                p3_dob = field(
                    context, "ca.source_documents.2025_3506.page_1.field_48", type="date"
                )
                p3_disabled = field(
                    context,
                    "ca.source_documents.2025_3506.page_1.field_49",
                    type="boolean",
                )
                p3_custody = field(
                    context, "ca.source_documents.2025_3506.page_1.field_50", type="rate"
                )
                p3_exp = field(
                    context,
                    "ca.source_documents.2025_3506.page_1.field_51",
                    type="money",
                )

                p1_present = (
                    (p1_first is not None and p1_first != "")
                    or (p1_last is not None and p1_last != "")
                    or (p1_ssn is not None and p1_ssn != "")
                    or p1_dob is not None
                    or p1_disabled is True
                    or (p1_exp is not None and p1_exp > dollars(0))
                )
                p2_present = (
                    (p2_first is not None and p2_first != "")
                    or (p2_last is not None and p2_last != "")
                    or (p2_ssn is not None and p2_ssn != "")
                    or p2_dob is not None
                    or p2_disabled is True
                    or (p2_exp is not None and p2_exp > dollars(0))
                )
                p3_present = (
                    (p3_first is not None and p3_first != "")
                    or (p3_last is not None and p3_last != "")
                    or (p3_ssn is not None and p3_ssn != "")
                    or p3_dob is not None
                    or p3_disabled is True
                    or (p3_exp is not None and p3_exp > dollars(0))
                )

                age_13_cutoff = date("2012-01-02")
                qualifying_count = 0
                if p1_present and ((p1_disabled is True) or (p1_dob is None) or (p1_dob >= age_13_cutoff)) and (p1_custody is None or p1_custody > 0.50):
                    qualifying_count = qualifying_count + 1
                if p2_present and ((p2_disabled is True) or (p2_dob is None) or (p2_dob >= age_13_cutoff)) and (p2_custody is None or p2_custody > 0.50):
                    qualifying_count = qualifying_count + 1
                if p3_present and ((p3_disabled is True) or (p3_dob is None) or (p3_dob >= age_13_cutoff)) and (p3_custody is None or p3_custody > 0.50):
                    qualifying_count = qualifying_count + 1

                monthly_deemed = (
                    dollars(500) if qualifying_count > 1 else dollars(250)
                )
                capped_months = min(student_or_disabled_months, whole_number(12))

                if spouse_earned is None or spouse_earned <= dollars(0):
                    return value(
                        monthly_deemed * capped_months,
                        evidence=[ev_form, ev_instr, student_ev, custody_ev],
                    )
                under_floor_months = fact(
                    context,
                    "spouse_student_or_disabled_months_under_deemed_floor",
                    type="whole_number",
                    label="Number of student/disabled months in which spouse's/RDP's actual earned income was less than the monthly deemed amount",
                )
                if under_floor_months is None:
                    under_floor_months = capped_months
                else:
                    under_floor_months = max(whole_number(0), min(under_floor_months, capped_months))
                actual_in_under_floor = dollars(0)
                if under_floor_months > whole_number(0):
                    actual_raw = fact(
                        context,
                        "spouse_earned_income_during_student_or_disabled_months",
                        type="money",
                        label="Spouse's/RDP's actual earned income during those student or disabled months under the monthly deemed amount",
                        description="Portion of your spouse's/RDP's 2025 earned income earned during the student/disabled months in which actual monthly earned income was less than $250 ($500 for 2+ qualifying persons)",
                    )
                    if actual_raw is not None and actual_raw >= dollars(0):
                        actual_in_under_floor = actual_raw
                    elif capped_months >= whole_number(12):
                        actual_in_under_floor = spouse_earned
                    else:
                        actual_in_under_floor = round_dollars(spouse_earned * (under_floor_months / 12))
                total_spouse_earned = max(
                    spouse_earned,
                    max(dollars(0), spouse_earned - actual_in_under_floor) + (monthly_deemed * under_floor_months),
                )
                return value(
                    total_spouse_earned,
                    evidence=[ev_form, ev_instr, student_ev, custody_ev],
                )

            if spouse_earned is None:
                return no_value(evidence=[ev_form, ev_instr])
            return value(
                spouse_earned + dollars(0), evidence=[ev_form, ev_instr]
            )

    line_19 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_7",
        type="money",
    )
    if line_19 is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(line_19, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_9",
    type="money",
    mode="calculated",
    provides="smallest_of_benefits_or_earned_income",
)
def smallest_of_benefits_or_earned_income(context):
    ev_form = embedded("21 Enter the smallest of line 18, line 19, or line 20")
    line_18 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_6",
        type="money",
    )
    if line_18 is None:
        return no_value(evidence=[ev_form])
    if line_18 <= dollars(0):
        return value(dollars(0), evidence=[ev_form])
    line_19 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_7",
        type="money",
    )
    line_20 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_8",
        type="money",
    )
    if line_19 is None or line_20 is None:
        return no_value(evidence=[ev_form])
    return value(
        max(dollars(0), min(line_18, line_19, line_20)), evidence=[ev_form]
    )


@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_10",
    type="money",
    mode="calculated",
    provides="dependent_care_plan_limit",
)
def dependent_care_plan_limit(context):
    ev_form = embedded(
        "22 Enter $5,000 ($2,500 if married or an RDP filing separately and you were required\n"
        "to enter your spouse’s/RDP’s earned income on line 20). However, do not enter more\n"
        "than the maximum amount allowed under your dependent care plan."
    )
    ev_instr = instruction(
        "ca.source_documents.2025_3506_instructions.section_0012",
        "If you are married or an RDP filing a separate return and you meet the requirements of Section E, Married Persons or\n"
        "RDPs Filing Separate Tax Returns, item 1, then enter your earned income from line 19. On line 22, enter $5,000.\n\n"
        "If you were married or an RDP and filed a separate return but did not meet the requirements of Section E, Married\n"
        "Persons or RDPs Filing Separate Tax Returns, item 1, then enter your spouse’s/RDP’s earned income. If your\n"
        "spouse/RDP was a student or disabled in 2025, see the instructions for line 5. On line 22, enter $2,500.",
    )

    line_16 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_4",
        type="money",
    )
    if line_16 is None:
        return no_value(evidence=[ev_form, ev_instr])

    is_540nr = (
        semantic_value(
            context, "ca.form540nr.federal_agi_less_ca_subtractions", type="money"
        )
        is not None
        and semantic_value(
            context, "federal_agi_less_subtractions", type="money"
        )
        is None
    )
    if is_540nr:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "head_of_household": "Head of household",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
                "single": "Single",
            },
        )
        if status is None:
            status = choice(
                context,
                "filing_status",
                label="Filing status",
                options={
                    "head_of_household": "Head of household",
                    "married_filing_jointly": "Married/RDP filing jointly",
                    "married_filing_separately": "Married/RDP filing separately",
                    "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
                    "single": "Single",
                },
            )
    else:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "head_of_household": "Head of household",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
                "single": "Single",
            },
        )

    statutory_limit = dollars(5000)
    if status == "married_filing_separately":
        mfs_spouse_income_required = fact(
            context,
            "dependent_care_mfs_spouse_earned_income_required",
            type="boolean",
            label="Required to enter spouse's/RDP's earned income (married/RDP filing separately)",
            description="Whether you are married or an RDP filing separately and do not meet the Section E, item 1 exception to be treated as unmarried",
        )
        lived_apart_mfs = fact(
            context,
            "lived_apart_from_spouse_all_year",
            type="boolean",
            label="Lived apart from spouse/RDP at all times during the year",
        )
        if mfs_spouse_income_required is True or (mfs_spouse_income_required is None and lived_apart_mfs is not True):
            statutory_limit = dollars(2500)

    plan_max = fact(
        context,
        "dependent_care_plan_maximum_amount",
        type="money",
        label="Maximum amount allowed under your dependent care plan",
        description="Maximum annual amount allowed under your dependent care assistance plan, if any",
    )
    if plan_max is not None:
        return value(
            max(dollars(0), min(statutory_limit, plan_max)),
            evidence=[ev_form, ev_instr],
        )
    return value(statutory_limit, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_11",
    type="money",
    mode="user_entry",
)
def dependent_care_benefits_sole_proprietorship_partnership(context):
    ev_form = embedded(
        "23 Enter the amount from line 13 that you received from your sole proprietorship or partnership.\n"
        "If you did not receive any amounts, enter -0-"
    )
    line_16 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_4",
        type="money",
    )
    if line_16 is None:
        return no_value(evidence=[ev_form])
    amount = fact(
        context,
        "dependent_care_benefits_sole_proprietorship_partnership",
        type="money",
        label="Dependent care benefits from sole proprietorship or partnership",
        description="Amount from line 13 received under a dependent care assistance program from your sole proprietorship or partnership (enter 0 if none)",
    )
    if amount is None:
        return value(dollars(0), evidence=[ev_form])
    return value(amount, evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_12",
    type="money",
    mode="calculated",
    provides="dependent_care_benefits_less_sole_proprietorship",
)
def dependent_care_benefits_less_sole_proprietorship(context):
    ev_form = embedded("24 Subtract line 23 from line 16.")
    line_16 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_4",
        type="money",
    )
    if line_16 is None:
        return no_value(evidence=[ev_form])
    line_23 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_11",
        type="money",
        blank="zero",
    )
    return value(line_16 - line_23, evidence=[ev_form])

@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_13",
    type="money",
    mode="calculated",
    provides="deductible_dependent_care_benefits",
)
def deductible_dependent_care_benefits(context):
    ev_form = embedded(
        "25 Deductible benefits. Enter the smallest of line 21, line 22, or line 23"
    )
    line_21 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_9",
        type="money",
    )
    line_22 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_10",
        type="money",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_11",
        type="money",
    )
    if line_21 is None or line_22 is None or line_23 is None:
        return no_value(evidence=[ev_form])
    return value(max(dollars(0), min(line_21, line_22, line_23)), evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_14",
    type="money",
    mode="calculated",
    provides="excluded_dependent_care_benefits",
)
def excluded_dependent_care_benefits(context):
    ev_form = embedded(
        "26 Excluded benefits. Subtract line 25 from the smaller of line 21 or line 22. If zero or less, enter -0-"
    )
    line_21 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_9",
        type="money",
    )
    line_22 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_10",
        type="money",
    )
    line_25 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_13",
        type="money",
    )
    if line_21 is None or line_22 is None or line_25 is None:
        return no_value(evidence=[ev_form])
    return value(max(dollars(0), min(line_21, line_22) - line_25), evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_15",
    type="money",
    mode="calculated",
    provides="taxable_dependent_care_benefits",
)
def taxable_dependent_care_benefits(context):
    ev_form = embedded(
        "27 Taxable benefits. Subtract line 26 from line 24. If zero or less, enter -0-."
    )
    line_24 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_12",
        type="money",
    )
    line_26 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_14",
        type="money",
    )
    if line_24 is None or line_26 is None:
        return no_value(evidence=[ev_form])
    return value(max(dollars(0), line_24 - line_26), evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_16",
    type="money",
    mode="calculated",
    provides="dependent_care_statutory_limit",
)
def dependent_care_statutory_limit(context):
    ev_form = embedded(
        "28 Enter $3,000 ($6,000 if two or more qualifying persons)"
    )
    ev_custody = instruction(
        "ca.source_documents.2025_3506_instructions.section_0011",
        "If you have 50% or less physical custody of your child, you do not qualify for the credit.",
    )
    line_16 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_4",
        type="money",
    )
    if line_16 is None:
        return no_value(evidence=[ev_form])

    p1_first = field(context, "ca.source_documents.2025_3506.page_1.field_31", type="text")
    p1_last = field(context, "ca.source_documents.2025_3506.page_1.field_32", type="text")
    p1_ssn = field(context, "ca.source_documents.2025_3506.page_1.field_33", type="text")
    p1_dob = field(context, "ca.source_documents.2025_3506.page_1.field_34", type="date")
    p1_disabled = field(
        context, "ca.source_documents.2025_3506.page_1.field_35", type="boolean"
    )
    p1_custody = field(context, "ca.source_documents.2025_3506.page_1.field_36", type="rate")
    p1_expenses = field(
        context, "ca.source_documents.2025_3506.page_1.field_37", type="money"
    )

    p2_first = field(context, "ca.source_documents.2025_3506.page_1.field_38", type="text")
    p2_last = field(context, "ca.source_documents.2025_3506.page_1.field_39", type="text")
    p2_ssn = field(context, "ca.source_documents.2025_3506.page_1.field_40", type="text")
    p2_dob = field(context, "ca.source_documents.2025_3506.page_1.field_41", type="date")
    p2_disabled = field(
        context, "ca.source_documents.2025_3506.page_1.field_42", type="boolean"
    )
    p2_custody = field(context, "ca.source_documents.2025_3506.page_1.field_43", type="rate")
    p2_expenses = field(
        context, "ca.source_documents.2025_3506.page_1.field_44", type="money"
    )

    p3_first = field(context, "ca.source_documents.2025_3506.page_1.field_45", type="text")
    p3_last = field(context, "ca.source_documents.2025_3506.page_1.field_46", type="text")
    p3_ssn = field(context, "ca.source_documents.2025_3506.page_1.field_47", type="text")
    p3_dob = field(context, "ca.source_documents.2025_3506.page_1.field_48", type="date")
    p3_disabled = field(
        context, "ca.source_documents.2025_3506.page_1.field_49", type="boolean"
    )
    p3_custody = field(context, "ca.source_documents.2025_3506.page_1.field_50", type="rate")
    p3_expenses = field(
        context, "ca.source_documents.2025_3506.page_1.field_51", type="money"
    )

    age_13_cutoff = date("2012-01-02")
    qualifying_count = 0
    any_row_entered = False

    p1_present = (
        (p1_first is not None and p1_first != "")
        or (p1_last is not None and p1_last != "")
        or (p1_ssn is not None and p1_ssn != "")
        or p1_dob is not None
        or p1_disabled is True
        or (p1_expenses is not None and p1_expenses > dollars(0))
    )
    if p1_present or p1_custody is not None:
        any_row_entered = True
        if p1_present and ((p1_disabled is True) or (p1_dob is None) or (p1_dob >= age_13_cutoff)) and (p1_custody is None or p1_custody > 0.50):
            qualifying_count = qualifying_count + 1

    p2_present = (
        (p2_first is not None and p2_first != "")
        or (p2_last is not None and p2_last != "")
        or (p2_ssn is not None and p2_ssn != "")
        or p2_dob is not None
        or p2_disabled is True
        or (p2_expenses is not None and p2_expenses > dollars(0))
    )
    if p2_present or p2_custody is not None:
        any_row_entered = True
        if p2_present and ((p2_disabled is True) or (p2_dob is None) or (p2_dob >= age_13_cutoff)) and (p2_custody is None or p2_custody > 0.50):
            qualifying_count = qualifying_count + 1

    p3_present = (
        (p3_first is not None and p3_first != "")
        or (p3_last is not None and p3_last != "")
        or (p3_ssn is not None and p3_ssn != "")
        or p3_dob is not None
        or p3_disabled is True
        or (p3_expenses is not None and p3_expenses > dollars(0))
    )
    if p3_present or p3_custody is not None:
        any_row_entered = True
        if p3_present and ((p3_disabled is True) or (p3_dob is None) or (p3_dob >= age_13_cutoff)) and (p3_custody is None or p3_custody > 0.50):
            qualifying_count = qualifying_count + 1

    if not any_row_entered:
        return no_value(evidence=[ev_form, ev_custody])
    if qualifying_count == 0:
        return value(dollars(0), evidence=[ev_form, ev_custody])
    if qualifying_count == 1:
        return value(dollars(3000), evidence=[ev_form, ev_custody])
    return value(dollars(6000), evidence=[ev_form, ev_custody])


@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_17",
    type="money",
    mode="calculated",
    provides="total_deductible_and_excluded_benefits",
)
def total_deductible_and_excluded_benefits(context):
    ev_form = embedded("29 Add line 25 and line 26")
    line_25 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_13",
        type="money",
    )
    line_26 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_14",
        type="money",
    )
    if line_25 is None or line_26 is None:
        return no_value(evidence=[ev_form])
    return value(line_25 + line_26, evidence=[ev_form])

@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_18",
    type="money",
    mode="calculated",
    provides="dependent_care_statutory_limit_less_benefits",
)
def dependent_care_statutory_limit_less_benefits(context):
    ev_form_a = embedded(
        "30 Subtract line 29 from line 28. If zero or less, stop. You do not qualify for the credit."
    )
    ev_form_b = embedded(
        "Exception – If you paid 2024 expenses in 2025, see instructions for line 11"
    )
    line_28 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_16",
        type="money",
    )
    line_29 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_17",
        type="money",
    )
    if line_28 is None or line_29 is None:
        return no_value(evidence=[ev_form_a, ev_form_b])
    return value(max(dollars(0), line_28 - line_29), evidence=[ev_form_a, ev_form_b])


@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_19",
    type="money",
    mode="calculated",
    provides="total_qualified_expenses_incurred_and_paid",
)
def total_qualified_expenses_incurred_and_paid(context):
    ev_form = embedded(
        "31 Complete Side 1, Part III, line 2. Add the amounts in column (e) and enter the total here"
    )
    ev_stop = embedded(
        "30 Subtract line 29 from line 28. If zero or less, stop. You do not qualify for the credit."
    )
    ev_custody = instruction(
        "ca.source_documents.2025_3506_instructions.section_0011",
        "If you have 50% or less physical custody of your child, you do not qualify for the credit.",
    )

    line_30 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_18",
        type="money",
    )
    if line_30 is None or line_30 <= dollars(0):
        return no_value(evidence=[ev_form, ev_stop])

    p1_dob = field(context, "ca.source_documents.2025_3506.page_1.field_34", type="date")
    p1_disabled = field(context, "ca.source_documents.2025_3506.page_1.field_35", type="boolean")
    p1_custody = field(
        context, "ca.source_documents.2025_3506.page_1.field_36", type="rate"
    )
    p1_expenses = field(
        context, "ca.source_documents.2025_3506.page_1.field_37", type="money"
    )
    p2_dob = field(context, "ca.source_documents.2025_3506.page_1.field_41", type="date")
    p2_disabled = field(context, "ca.source_documents.2025_3506.page_1.field_42", type="boolean")
    p2_custody = field(
        context, "ca.source_documents.2025_3506.page_1.field_43", type="rate"
    )
    p2_expenses = field(
        context, "ca.source_documents.2025_3506.page_1.field_44", type="money"
    )
    p3_dob = field(context, "ca.source_documents.2025_3506.page_1.field_48", type="date")
    p3_disabled = field(context, "ca.source_documents.2025_3506.page_1.field_49", type="boolean")
    p3_custody = field(
        context, "ca.source_documents.2025_3506.page_1.field_50", type="rate"
    )
    p3_expenses = field(
        context, "ca.source_documents.2025_3506.page_1.field_51", type="money"
    )

    age_13_cutoff = date("2012-01-02")
    total_expenses = dollars(0)
    if ((p1_disabled is True) or (p1_dob is None) or (p1_dob >= age_13_cutoff)) and (p1_custody is None or p1_custody > 0.50) and p1_expenses is not None and p1_expenses > dollars(0):
        total_expenses = total_expenses + p1_expenses
    if ((p2_disabled is True) or (p2_dob is None) or (p2_dob >= age_13_cutoff)) and (p2_custody is None or p2_custody > 0.50) and p2_expenses is not None and p2_expenses > dollars(0):
        total_expenses = total_expenses + p2_expenses
    if ((p3_disabled is True) or (p3_dob is None) or (p3_dob >= age_13_cutoff)) and (p3_custody is None or p3_custody > 0.50) and p3_expenses is not None and p3_expenses > dollars(0):
        total_expenses = total_expenses + p3_expenses

    if (
        p1_expenses is not None and p1_expenses > dollars(0)
        and p2_expenses is not None and p2_expenses > dollars(0)
        and p3_expenses is not None and p3_expenses > dollars(0)
    ):
        extra_exp = fact(
            context,
            "additional_qualifying_persons_qualified_expenses",
            type="money",
            label="Qualified expenses for additional qualifying persons on attached statement",
        )
        if extra_exp is not None and extra_exp > dollars(0):
            total_expenses = total_expenses + extra_exp

    return value(total_expenses, evidence=[ev_form, ev_custody])


@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_20",
    type="money",
    mode="user_entry",
)
def federal_form_2441_part_iii_line_31(context):
    ev_form = embedded(
        "32 Enter the amount from your federal Form 2441, Part III, line 31."
    )
    ev_stop = embedded(
        "30 Subtract line 29 from line 28. If zero or less, stop. You do not qualify for the credit."
    )

    line_30 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_18",
        type="money",
    )
    if line_30 is None or line_30 <= dollars(0):
        return no_value(evidence=[ev_form, ev_stop])

    amount = fact(
        context,
        "federal_form_2441_part_iii_line_31",
        type="money",
        label="Federal Form 2441, Part III, line 31",
        description="Amount from your 2025 federal Form 2441, Part III, line 31",
    )
    if amount is None:
        return no_value(evidence=[ev_form])
    return value(amount, evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_21",
    type="money",
    mode="calculated",
    provides="allowable_dependent_care_expenses",
)
def allowable_dependent_care_expenses(context):
    ev_form_a = embedded(
        "33 Enter the smallest of line 30, line 31, or line 32. Also, enter this amount on Side 1, Part III, line 3 and"
    )
    ev_form_b = embedded("complete Part III, line 4 through line 12")

    line_30 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_18",
        type="money",
    )
    if line_30 is None or line_30 <= dollars(0):
        return no_value(evidence=[ev_form_a, ev_form_b])

    line_31 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_19",
        type="money",
    )
    line_32 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_20",
        type="money",
    )
    if line_31 is None or line_32 is None:
        return no_value(evidence=[ev_form_a, ev_form_b])

    return value(
        max(dollars(0), min(line_30, line_31, line_32)),
        evidence=[ev_form_a, ev_form_b],
    )


@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_22",
    type="money",
    mode="user_entry",
)
def prior_year_qualified_expenses_paid_in_prior_year(context):
    ev_form_a = embedded(
        "Enter your 2024 qualified expenses paid in 2024. If you did not claim the credit for these expenses on your 2024"
    )
    ev_form_b = embedded(
        "tax return, get and complete a 2024 form FTB 3506 for these expenses. You may need to amend your 2024 tax return"
    )
    ev_instr = instruction(
        "ca.source_documents.2025_3506_instructions.section_0011",
        "If you had qualified expenses for care that was provided in 2024 that you paid for in 2025, and you did not claim a\ncredit on the maximum amount of qualified expenses for 2024, you may be able to increase your credit for 2025.\nComplete the Worksheet on Side 2 of form FTB 3506.",
    )

    worksheet_line_2 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_23",
        type="money",
    )
    if worksheet_line_2 is None or worksheet_line_2 <= dollars(0):
        return no_value(evidence=[ev_form_a, ev_form_b, ev_instr])

    prior_expenses = fact(
        context,
        "prior_year_qualified_expenses_paid_in_prior_year",
        type="money",
        label="2024 qualified expenses paid in 2024",
        description="Your 2024 qualified expenses paid in 2024 (from your 2024 form FTB 3506)",
    )
    if prior_expenses is None:
        return no_value(evidence=[ev_form_a, ev_form_b, ev_instr])
    return value(prior_expenses, evidence=[ev_form_a, ev_form_b, ev_instr])

@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_23",
    type="money",
    mode="user_entry",
)
def prior_year_qualified_expenses_paid_in_current_year(context):
    ev_form = embedded("Enter your 2024 qualified expenses paid in 2025")
    ev_instr = instruction(
        "ca.source_documents.2025_3506_instructions.section_0011",
        "If you had qualified expenses for care that was provided in 2024 that you paid for in 2025, and you did not claim a\ncredit on the maximum amount of qualified expenses for 2024, you may be able to increase your credit for 2025.\nComplete the Worksheet on Side 2 of form FTB 3506.",
    )
    expenses = fact(
        context,
        "prior_year_qualified_expenses_paid_in_current_year",
        type="money",
        label="2024 qualified expenses paid in 2025",
        description="Qualified child and dependent care expenses incurred in 2024 and paid in 2025",
    )
    if expenses is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(expenses, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_24",
    type="money",
    mode="calculated",
    provides="total_prior_year_qualified_expenses",
)
def total_prior_year_qualified_expenses(context):
    ev_form = embedded("3. Add line 1 and line 2")
    ev_instr = instruction(
        "ca.source_documents.2025_3506_instructions.section_0011",
        "If you had qualified expenses for care that was provided in 2024 that you paid for in 2025, and you did not claim a\ncredit on the maximum amount of qualified expenses for 2024, you may be able to increase your credit for 2025.\nComplete the Worksheet on Side 2 of form FTB 3506.",
    )
    line_2 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_23",
        type="money",
    )
    if line_2 is None or line_2 <= dollars(0):
        return no_value(evidence=[ev_form, ev_instr])
    line_1 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_22",
        type="money",
        blank="zero",
    )
    return value(line_1 + line_2, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_25",
    type="money",
    mode="calculated",
    provides="prior_year_statutory_limit",
)
def prior_year_statutory_limit(context):
    ev_form = embedded(
        "4. Enter $3,000 if care was for one qualifying person ($6,000 for two or more)"
    )
    line_3 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_24",
        type="money",
    )
    if line_3 is None:
        return no_value(evidence=[ev_form])
    qualifying_persons = fact(
        context,
        "prior_year_qualifying_person_count",
        type="whole_number",
        label="Number of qualifying persons for 2024 care",
        description="Number of qualifying persons who received the 2024 care whose expenses are entered on Worksheet lines 1 and 2",
    )
    if qualifying_persons is None:
        return no_value(evidence=[ev_form])
    if qualifying_persons <= 0:
        return value(dollars(0), evidence=[ev_form])
    if qualifying_persons == 1:
        return value(dollars(3000), evidence=[ev_form])
    return value(dollars(6000), evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_26",
    type="money",
    mode="user_entry",
)
def prior_year_excluded_dependent_care_benefits(context):
    ev_form_a = embedded(
        "Enter any dependent care benefits received for 2024 and excluded from your income"
    )
    ev_form_b = embedded("(from your 2024 form FTB 3506, Part IV, line 26)")
    line_3 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_24",
        type="money",
    )
    if line_3 is None:
        return no_value(evidence=[ev_form_a, ev_form_b])
    benefits = fact(
        context,
        "prior_year_excluded_dependent_care_benefits",
        type="money",
        label="2024 excluded dependent care benefits",
        description="Dependent care benefits received for 2024 and excluded from your income, from your 2024 form FTB 3506, Part IV, line 26",
    )
    if benefits is None:
        return no_value(evidence=[ev_form_a, ev_form_b])
    return value(benefits, evidence=[ev_form_a, ev_form_b])


@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_27",
    type="money",
    mode="calculated",
    provides="prior_year_statutory_limit_less_benefits",
)
def prior_year_statutory_limit_less_benefits(context):
    ev_form = embedded("6. Subtract line 5 from line 4")
    line_4 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_25",
        type="money",
    )
    if line_4 is None:
        return no_value(evidence=[ev_form])
    line_5 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_26",
        type="money",
        blank="zero",
    )
    return value(line_4 - line_5, evidence=[ev_form])

@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_28",
    type="money",
    mode="user_entry",
)
def prior_year_smaller_of_taxpayer_or_spouse_earned_income(context):
    ev_form = embedded(
        "Compare your and your spouse’s/RDP’s earned income for 2024 and enter the smaller amount"
    )
    line_3 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_24",
        type="money",
    )
    if line_3 is None:
        return no_value(evidence=[ev_form])

    is_540nr = (
        semantic_value(
            context, "ca.form540nr.federal_agi_less_ca_subtractions", type="money"
        )
        is not None
        and semantic_value(
            context, "federal_agi_less_subtractions", type="money"
        )
        is None
    )
    if is_540nr:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "head_of_household": "Head of household",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
                "single": "Single",
            },
        )
        if status is None:
            status = choice(
                context,
                "filing_status",
                label="Filing status",
                options={
                    "head_of_household": "Head of household",
                    "married_filing_jointly": "Married/RDP filing jointly",
                    "married_filing_separately": "Married/RDP filing separately",
                    "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
                    "single": "Single",
                },
            )
    else:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "head_of_household": "Head of household",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
                "single": "Single",
            },
        )

    if status != "married_filing_jointly":
        return no_value(evidence=[ev_form])

    smaller_earned = fact(
        context,
        "prior_year_smaller_of_taxpayer_or_spouse_earned_income",
        type="money",
        label="Smaller of your and your spouse's/RDP's 2024 earned income",
        description="Compare your and your spouse's/RDP's earned income for 2024 and enter the smaller amount",
    )
    if smaller_earned is None:
        return no_value(evidence=[ev_form])
    return value(smaller_earned, evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_29",
    type="money",
    mode="calculated",
    provides="prior_year_smallest_of_expenses_limit_or_earned_income",
)
def prior_year_smallest_of_expenses_limit_or_earned_income(context):
    ev_form = embedded(
        "If filing a joint tax return, compare the amounts on line 3, line 6, and line 7 and enter the smallest amount. If not filing\n"
        "a joint tax return, enter your earned income."
    )
    line_3 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_24",
        type="money",
    )
    line_6 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_27",
        type="money",
    )
    if line_3 is None or line_6 is None:
        return no_value(evidence=[ev_form])

    is_540nr = (
        semantic_value(
            context, "ca.form540nr.federal_agi_less_ca_subtractions", type="money"
        )
        is not None
        and semantic_value(
            context, "federal_agi_less_subtractions", type="money"
        )
        is None
    )
    if is_540nr:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "head_of_household": "Head of household",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
                "single": "Single",
            },
        )
        if status is None:
            status = choice(
                context,
                "filing_status",
                label="Filing status",
                options={
                    "head_of_household": "Head of household",
                    "married_filing_jointly": "Married/RDP filing jointly",
                    "married_filing_separately": "Married/RDP filing separately",
                    "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
                    "single": "Single",
                },
            )
    else:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "head_of_household": "Head of household",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
                "single": "Single",
            },
        )

    if status == "married_filing_jointly":
        line_7 = field(
            context,
            "ca.source_documents.2025_3506.page_2.field_28",
            type="money",
        )
        if line_7 is None:
            return no_value(evidence=[ev_form])
        return value(min(line_3, line_6, line_7), evidence=[ev_form])

    taxpayer_2024_earned = fact(
        context,
        "prior_year_taxpayer_earned_income",
        type="money",
        label="Your 2024 earned income",
        description="Your own earned income for 2024",
    )
    if taxpayer_2024_earned is None:
        return no_value(evidence=[ev_form])
    return value(min(line_3, line_6, taxpayer_2024_earned), evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_30",
    type="money",
    mode="user_entry",
)
def prior_year_form_3506_line_6(context):
    ev_form = embedded(
        "Enter the amount from your 2024 form FTB 3506, Side 1, Part III, line 6"
    )
    line_8 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_29",
        type="money",
    )
    if line_8 is None:
        return no_value(evidence=[ev_form])

    prior_line_6 = fact(
        context,
        "prior_year_form_3506_line_6",
        type="money",
        label="2024 form FTB 3506, Part III, line 6",
        description="Amount from your 2024 form FTB 3506, Side 1, Part III, line 6",
    )
    if prior_line_6 is None:
        return no_value(evidence=[ev_form])
    return value(prior_line_6, evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_31",
    type="money",
    mode="calculated",
    provides="prior_year_eligible_expenses",
)
def prior_year_eligible_expenses(context):
    ev_form = embedded(
        "Subtract line 9 from line 8. If zero or less, stop. You cannot increase your credit by any previous year’s expenses"
    )
    line_8 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_29",
        type="money",
    )
    if line_8 is None:
        return no_value(evidence=[ev_form])

    line_9 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_30",
        type="money",
        blank="zero",
    )
    return value(max(dollars(0), line_8 - line_9), evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_32",
    type="money",
    mode="user_entry",
)
def prior_year_federal_agi(context):
    ev_form = embedded(
        "Enter your 2024 federal adjusted gross income (AGI) (from your 2024 Form 540, line 13; or Form 540NR, line 13)"
    )
    ev_stop = embedded(
        "Subtract line 9 from line 8. If zero or less, stop. You cannot increase your credit by any previous year’s expenses"
    )
    line_10 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_31",
        type="money",
    )
    if line_10 is None or line_10 <= dollars(0):
        return no_value(evidence=[ev_form, ev_stop])

    agi = fact(
        context,
        "prior_year_federal_agi",
        type="money",
        label="2024 federal adjusted gross income (AGI)",
        description="Your 2024 federal adjusted gross income (AGI) from your 2024 Form 540, line 13; or Form 540NR, line 13",
    )
    if agi is None:
        return no_value(evidence=[ev_form])
    return value(agi, evidence=[ev_form])

@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_33",
    type="rate",
    mode="calculated",
    provides="prior_year_federal_agi_decimal_amount",
)
def prior_year_federal_agi_decimal_amount(context):
    source = instruction(
        "ca.source_documents.2025_3506_instructions.section_0013",
        "Enter the decimal amount from the chart in the line 7 instructions of the 2024 form FTB 3506 that corresponds to your\n2024 federal AGI.",
    )
    line_11 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_32",
        type="money",
    )
    if line_11 is None:
        return no_value(evidence=[source])
    rate = lookup(
        context,
        "ca.form3506.line7_decimal_amount",
        keys=[line_11],
        type="rate",
        column="decimal_amount",
    )
    if rate is None and line_11 <= dollars(0):
        rate = lookup(
            context,
            "ca.form3506.line7_decimal_amount",
            keys=[dollars(1)],
            type="rate",
            column="decimal_amount",
        )
    if rate is None:
        return no_value(evidence=[source])
    return value(rate, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_34",
    type="money",
    mode="calculated",
    provides="prior_year_tentative_child_and_dependent_care_credit",
)
def prior_year_tentative_child_and_dependent_care_credit(context):
    line_10 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_31",
        type="money",
    )
    line_12 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_33",
        type="rate",
    )
    citation = embedded("Multiply line 10 by line 12")
    if line_10 is None or line_12 is None:
        return no_value(evidence=[citation])
    result = round_dollars(line_10 * line_12)
    return value(result, evidence=[citation])

@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_35",
    type="rate",
    mode="calculated",
    provides="prior_year_california_agi_decimal_amount",
)
def prior_year_california_agi_decimal_amount(context):
    source = instruction(
        "ca.source_documents.2025_3506_instructions.section_0013",
        "Enter the decimal amount from the chart in the line 9 instructions of the 2024 form FTB 3506 that corresponds to your\n2024 California AGI.",
    )
    line_11 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_32",
        type="money",
    )
    if line_11 is None:
        return no_value(evidence=[source])
    rate = lookup(
        context,
        "ca.form3506.line9_decimal_amount",
        keys=[line_11],
        type="rate",
        column="decimal_amount",
    )
    if rate is None and line_11 <= dollars(0):
        rate = lookup(
            context,
            "ca.form3506.line9_decimal_amount",
            keys=[dollars(1)],
            type="rate",
            column="decimal_amount",
        )
    if rate is None:
        return no_value(evidence=[source])
    return value(rate, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_3506.page_2.field_36",
    type="money",
    mode="calculated",
    provides="prior_year_expenses_credit_worksheet",
)
def prior_year_expenses_credit_worksheet(context):
    line_13 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_34",
        type="money",
    )
    line_14 = field(
        context,
        "ca.source_documents.2025_3506.page_2.field_35",
        type="rate",
    )
    citation = embedded(
        "Multiply line 13 by line 14. Enter the result here and on your 2025 form FTB 3506, Side 1, Part III, line 11"
    )
    if line_13 is None or line_14 is None:
        return no_value(evidence=[citation])
    result = round_dollars(line_13 * line_14)
    return value(result, evidence=[citation])
