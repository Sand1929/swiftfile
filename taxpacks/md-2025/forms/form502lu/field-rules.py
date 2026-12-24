@field_rule(target="md.source_documents.2025_form_502lu.page_1.field_1", type="text", mode="user_entry")
def page_1_field_1_taxpayer_first_name(context):
    first_name = fact(context, "taxpayer_first_name", type="text", label="Your First Name")
    if first_name is None:
        return no_value(evidence=[embedded("Your First Name")])
    return value(first_name, evidence=[embedded("Your First Name")])

@field_rule(target="md.source_documents.2025_form_502lu.page_1.field_2", type="text", mode="user_entry")
def page_1_field_2_taxpayer_middle_initial(context):
    middle_initial = fact(context, "taxpayer_middle_initial", type="text", label="MI")
    if middle_initial is None:
        return no_value(evidence=[embedded("MI")])
    return value(middle_initial, evidence=[embedded("MI")])

@field_rule(target="md.source_documents.2025_form_502lu.page_1.field_3", type="text", mode="user_entry")
def page_1_field_3_taxpayer_last_name(context):
    last_name = fact(context, "taxpayer_last_name", type="text", label="Your Last Name")
    if last_name is None:
        return no_value(evidence=[embedded("Your Last Name")])
    return value(last_name, evidence=[embedded("Your Last Name")])

@field_rule(target="md.source_documents.2025_form_502lu.page_1.field_4", type="text", mode="user_entry")
def page_1_field_4_taxpayer_ssn(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your Social Security Number")
    if ssn is None:
        return no_value(evidence=[embedded("Your Social Security Number")])
    return value(ssn, evidence=[embedded("Your Social Security Number")])

@field_rule(target="md.source_documents.2025_form_502lu.page_1.field_5", type="text", mode="user_entry")
def page_1_field_5_spouse_first_name(context):
    spouse_first = fact(context, "spouse_first_name", type="text", label="Spouse's First Name")
    if spouse_first is None:
        return no_value(evidence=[embedded("Spouse's First Name")])
    return value(spouse_first, evidence=[embedded("Spouse's First Name")])

@field_rule(target="md.source_documents.2025_form_502lu.page_1.field_6", type="text", mode="user_entry")
def page_1_field_6_spouse_middle_initial(context):
    spouse_mi = fact(context, "spouse_middle_initial", type="text", label="Spouse's Middle Initial")
    if spouse_mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(spouse_mi, evidence=[embedded("MI")])

@field_rule(target="md.source_documents.2025_form_502lu.page_1.field_7", type="text", mode="user_entry")
def page_1_field_7_spouse_last_name(context):
    spouse_last = fact(context, "spouse_last_name", type="text", label="Spouse's Last Name")
    if spouse_last is None:
        return no_value(evidence=[embedded("Spouse's Last Name")])
    return value(spouse_last, evidence=[embedded("Spouse's Last Name")])

@field_rule(target="md.source_documents.2025_form_502lu.page_1.field_8", type="text", mode="user_entry")
def page_1_field_8_spouse_ssn(context):
    spouse_ssn = fact(context, "spouse_ssn", type="text", label="Spouse's Social Security Number")
    if spouse_ssn is None:
        return no_value(evidence=[embedded("Spouse's Social Security Number")])
    return value(spouse_ssn, evidence=[embedded("Spouse's Social Security Number")])

@field_rule(target="md.source_documents.2025_form_502lu.page_1.field_9", type="money", mode="informational")
def page_1_field_9_additions_line_1_reserved(context):
    return no_value(evidence=[embedded("1. Reserved for future use.")])

@field_rule(target="md.source_documents.2025_form_502lu.page_1.field_10", type="money", mode="informational")
def page_1_field_10_additions_line_2_reserved(context):
    return no_value(evidence=[embedded("2. Reserved for future use.")])

@field_rule(target="md.source_documents.2025_form_502lu.page_1.field_11", type="money", mode="informational")
def page_1_field_11_additions_line_3_reserved(context):
    return no_value(evidence=[embedded("3. Reserved for future use.")])


@field_rule(
    target="md.source_documents.2025_form_502lu.page_1.field_12",
    type="money",
    mode="calculated",
    provides="total_legislative_update_additions",
)
def page_1_field_12_total_legislative_update_additions(context):
    line_1 = field(context, "md.source_documents.2025_form_502lu.page_1.field_9", type="money", blank="zero")
    line_2 = field(context, "md.source_documents.2025_form_502lu.page_1.field_10", type="money", blank="zero")
    line_3 = field(context, "md.source_documents.2025_form_502lu.page_1.field_11", type="money", blank="zero")
    total = line_1 + line_2 + line_3
    return value(
        total,
        evidence=[
            embedded("4. Add the amounts from lines 1, 2, and 3 and enter here."),
            instruction(
                "md.source_documents.2025_form_502lu.section_0003",
                "4. Add the amounts from lines 1, 2, and 3 and enter here.",
            ),
        ],
    )


@field_rule(target="md.source_documents.2025_form_502lu.page_1.field_13", type="money", mode="informational")
def page_1_field_13_subtractions_line_5_reserved(context):
    return no_value(evidence=[embedded("5. Reserved for future use.")])


@field_rule(target="md.source_documents.2025_form_502lu.page_1.field_14", type="money", mode="informational")
def page_1_field_14_subtractions_line_6_reserved(context):
    return no_value(evidence=[embedded("6. Reserved for future use.")])


@field_rule(target="md.source_documents.2025_form_502lu.page_1.field_15", type="money", mode="informational")
def page_1_field_15_subtractions_line_7_reserved(context):
    return no_value(evidence=[embedded("7. Reserved for future use")])

@field_rule(
    target="md.source_documents.2025_form_502lu.page_1.field_16",
    type="money",
    mode="calculated",
    provides="total_legislative_update_subtractions",
)
def page_1_field_16_total_legislative_update_subtractions(context):
    line_5 = field(context, "md.source_documents.2025_form_502lu.page_1.field_13", type="money", blank="zero")
    line_6 = field(context, "md.source_documents.2025_form_502lu.page_1.field_14", type="money", blank="zero")
    line_7 = field(context, "md.source_documents.2025_form_502lu.page_1.field_15", type="money", blank="zero")
    total = line_5 + line_6 + line_7
    return value(
        total,
        evidence=[
            embedded("8. Total legislative update subtractions. Add the amounts from lines 5, 6, and 7 and enter here."),
            instruction(
                "md.source_documents.2025_form_502lu.section_0004",
                "8. Total legislative update subtractions. Add the amounts from lines 5, 6, and 7 and enter here.",
            ),
        ],
    )


@field_rule(target="md.source_documents.2025_form_502lu.page_1.field_17", type="money", mode="informational")
def page_1_field_17_credits_line_9_reserved(context):
    return no_value(evidence=[embedded("9. Reserved for future use.")])


@field_rule(target="md.source_documents.2025_form_502lu.page_1.field_18", type="money", mode="informational")
def page_1_field_18_credits_line_10_reserved(context):
    return no_value(evidence=[embedded("10. Reserved for future use.")])


@field_rule(target="md.source_documents.2025_form_502lu.page_1.field_19", type="money", mode="informational")
def page_1_field_19_credits_line_11_reserved(context):
    return no_value(evidence=[embedded("11. Reserved for future use.")])


@field_rule(
    target="md.source_documents.2025_form_502lu.page_1.field_20",
    type="money",
    mode="calculated",
    provides="total_legislative_update_credits",
)
def page_1_field_20_total_legislative_update_credits(context):
    line_9 = field(context, "md.source_documents.2025_form_502lu.page_1.field_17", type="money", blank="zero")
    line_10 = field(context, "md.source_documents.2025_form_502lu.page_1.field_18", type="money", blank="zero")
    line_11 = field(context, "md.source_documents.2025_form_502lu.page_1.field_19", type="money", blank="zero")
    total = line_9 + line_10 + line_11
    return value(
        total,
        evidence=[
            embedded("12. Total legislative update credits. Add the amounts from lines 9, 10, and 11 and enter here."),
            instruction(
                "md.source_documents.2025_form_502lu.section_0005",
                "12. Total legislative update credits. Add the amounts from lines 9, 10, and 11 and enter here.",
            ),
        ],
    )
