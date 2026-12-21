@field_rule(target="ca.source_documents.2025_3832.page_1.field_1", type="text", mode="user_entry")
def limited_liability_company_name(context):
    name = fact(context, "llc_name", type="text", label="Limited liability company name")
    return value(name, evidence=[embedded("Limited liability company name")])


@field_rule(target="ca.source_documents.2025_3832.page_1.field_2", type="text", mode="user_entry")
def california_sos_file_number(context):
    sos_file_number = fact(
        context,
        "ca_sos_file_number",
        type="text",
        label="California Secretary of State (SOS) file number",
    )
    return value(
        sos_file_number,
        evidence=[embedded("California Secretary of State (SOS) file number")],
    )


@field_rule(target="ca.source_documents.2025_3832.page_1.field_3", type="text", mode="user_entry")
def federal_employer_identification_number(context):
    fein = fact(context, "fein", type="text", label="FEIN")
    return value(fein, evidence=[embedded("FEIN")])

@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_4",
    type="text",
    mode="user_entry",
)
def nonresident_member_1_name(context):
    member_name = fact(
        context,
        "member_of_record_1_name",
        type="text",
        label="Nonresident member's name",
    )
    return value(member_name, evidence=[embedded("Nonresident member’s name")])


@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_5",
    type="date",
    mode="user_entry",
)
def nonresident_member_1_consent_date(context):
    consent_date = fact(
        context,
        "member_of_record_1_consent_date",
        type="date",
        label="Date",
    )
    return value(consent_date, evidence=[embedded("Date")])


@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_6",
    type="text",
    mode="user_entry",
)
def nonresident_member_1_id_number(context):
    id_number = fact(
        context,
        "member_of_record_1_id_number",
        type="text",
        label="Nonresident member's identifying number",
    )
    return value(
        id_number,
        evidence=[
            embedded(
                "Nonresident members of record at the end of the L L C's taxable year, Line 1. Nonresident member's identifying number. See instructions."
            )
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_7",
    type="text",
    mode="user_entry",
)
def nonresident_member_2_name(context):
    member_name = fact(
        context,
        "member_of_record_2_name",
        type="text",
        label="Nonresident member's name",
    )
    return value(member_name, evidence=[embedded("Nonresident member’s name")])


@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_8",
    type="date",
    mode="user_entry",
)
def nonresident_member_2_consent_date(context):
    consent_date = fact(
        context,
        "member_of_record_2_consent_date",
        type="date",
        label="Date",
    )
    return value(consent_date, evidence=[embedded("Date")])


@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_9",
    type="text",
    mode="user_entry",
)
def nonresident_member_2_id_number(context):
    id_number = fact(
        context,
        "member_of_record_2_id_number",
        type="text",
        label="Nonresident member's identifying number",
    )
    return value(
        id_number,
        evidence=[
            embedded(
                "Nonresident members of record at the end of the L L C's taxable year, Line 2. Nonresident member's identifying number. See instructions."
            )
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_10",
    type="text",
    mode="user_entry",
)
def nonresident_member_3_name(context):
    member_name = fact(
        context,
        "member_of_record_3_name",
        type="text",
        label="Nonresident member's name",
    )
    return value(member_name, evidence=[embedded("Nonresident member’s name")])


@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_11",
    type="date",
    mode="user_entry",
)
def nonresident_member_3_consent_date(context):
    consent_date = fact(
        context,
        "member_of_record_3_consent_date",
        type="date",
        label="Date",
    )
    return value(consent_date, evidence=[embedded("Date")])


@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_12",
    type="text",
    mode="user_entry",
)
def nonresident_member_3_id_number(context):
    id_number = fact(
        context,
        "member_of_record_3_id_number",
        type="text",
        label="Nonresident member's identifying number",
    )
    return value(
        id_number,
        evidence=[
            embedded(
                "Nonresident members of record at the end of the L L C's taxable year, Line 3. Nonresident member's identifying number. See instructions."
            )
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_13",
    type="text",
    mode="user_entry",
)
def nonresident_member_4_name(context):
    member_name = fact(
        context,
        "member_of_record_4_name",
        type="text",
        label="Nonresident member's name",
    )
    return value(member_name, evidence=[embedded("Nonresident member’s name")])


@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_14",
    type="date",
    mode="user_entry",
)
def nonresident_member_4_consent_date(context):
    consent_date = fact(
        context,
        "member_of_record_4_consent_date",
        type="date",
        label="Date",
    )
    return value(consent_date, evidence=[embedded("Date")])


@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_15",
    type="text",
    mode="user_entry",
)
def nonresident_member_4_id_number(context):
    id_number = fact(
        context,
        "member_of_record_4_id_number",
        type="text",
        label="Nonresident member's identifying number",
    )
    return value(
        id_number,
        evidence=[
            embedded(
                "Nonresident members of record at the end of the L L C's taxable year, Line 4. Nonresident member's identifying number. See instructions."
            )
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_16",
    type="text",
    mode="user_entry",
)
def nonresident_member_5_name(context):
    member_name = fact(
        context,
        "member_of_record_5_name",
        type="text",
        label="Nonresident member's name",
    )
    return value(member_name, evidence=[embedded("Nonresident member’s name")])


@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_17",
    type="date",
    mode="user_entry",
)
def nonresident_member_5_consent_date(context):
    consent_date = fact(
        context,
        "member_of_record_5_consent_date",
        type="date",
        label="Date",
    )
    return value(consent_date, evidence=[embedded("Date")])


@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_18",
    type="text",
    mode="user_entry",
)
def nonresident_member_5_id_number(context):
    id_number = fact(
        context,
        "member_of_record_5_id_number",
        type="text",
        label="Nonresident member's identifying number",
    )
    return value(
        id_number,
        evidence=[
            embedded(
                "Nonresident members of record at the end of the L L C's taxable year, Line 5. Nonresident member's identifying number. See instructions."
            )
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_19",
    type="text",
    mode="user_entry",
)
def nonresident_member_6_name(context):
    member_name = fact(
        context,
        "member_of_record_6_name",
        type="text",
        label="Nonresident member's name",
    )
    return value(member_name, evidence=[embedded("Nonresident member’s name")])


@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_20",
    type="date",
    mode="user_entry",
)
def nonresident_member_6_consent_date(context):
    consent_date = fact(
        context,
        "member_of_record_6_consent_date",
        type="date",
        label="Date",
    )
    return value(consent_date, evidence=[embedded("Date")])


@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_21",
    type="text",
    mode="user_entry",
)
def nonresident_member_6_id_number(context):
    id_number = fact(
        context,
        "member_of_record_6_id_number",
        type="text",
        label="Nonresident member's identifying number",
    )
    return value(
        id_number,
        evidence=[
            embedded(
                "Nonresident members of record at the end of the L L C's taxable year, Line 6. Nonresident member's identifying number. See instructions."
            )
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_22",
    type="text",
    mode="user_entry",
)
def nonresident_member_7_name(context):
    member_name = fact(
        context,
        "member_of_record_7_name",
        type="text",
        label="Nonresident member's name",
    )
    return value(member_name, evidence=[embedded("Nonresident member’s name")])


@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_23",
    type="date",
    mode="user_entry",
)
def nonresident_member_7_consent_date(context):
    consent_date = fact(
        context,
        "member_of_record_7_consent_date",
        type="date",
        label="Date",
    )
    return value(consent_date, evidence=[embedded("Date")])


@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_24",
    type="text",
    mode="user_entry",
)
def nonresident_member_7_id_number(context):
    id_number = fact(
        context,
        "member_of_record_7_id_number",
        type="text",
        label="Nonresident member's identifying number",
    )
    return value(
        id_number,
        evidence=[
            embedded(
                "Nonresident members of record at the end of the L L C's taxable year, Line 7. Nonresident member's identifying number. See instructions."
            )
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_25",
    type="text",
    mode="user_entry",
)
def transferred_nonresident_member_1_name(context):
    member_name = fact(
        context,
        "transferred_member_1_name",
        type="text",
        label="Nonresident member's name",
    )
    return value(member_name, evidence=[embedded("Nonresident member’s name")])


@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_26",
    type="date",
    mode="user_entry",
)
def transferred_nonresident_member_1_consent_date(context):
    consent_date = fact(
        context,
        "transferred_member_1_consent_date",
        type="date",
        label="Date",
    )
    return value(consent_date, evidence=[embedded("Date")])


@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_27",
    type="text",
    mode="user_entry",
)
def transferred_nonresident_member_1_id_number(context):
    id_number = fact(
        context,
        "transferred_member_1_id_number",
        type="text",
        label="Nonresident member's identifying number",
    )
    return value(
        id_number,
        evidence=[
            embedded(
                "Nonresident members who sold or transferred their ownership interests before the end of the L L C's taxable year, Line 1. Nonresident member's identifying number. See instructions."
            )
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_28",
    type="text",
    mode="user_entry",
)
def transferred_nonresident_member_2_name(context):
    member_name = fact(
        context,
        "transferred_member_2_name",
        type="text",
        label="Nonresident member's name",
    )
    return value(member_name, evidence=[embedded("Nonresident member’s name")])


@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_29",
    type="date",
    mode="user_entry",
)
def transferred_nonresident_member_2_consent_date(context):
    consent_date = fact(
        context,
        "transferred_member_2_consent_date",
        type="date",
        label="Date",
    )
    return value(consent_date, evidence=[embedded("Date")])


@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_30",
    type="text",
    mode="user_entry",
)
def transferred_nonresident_member_2_id_number(context):
    id_number = fact(
        context,
        "transferred_member_2_id_number",
        type="text",
        label="Nonresident member's identifying number",
    )
    return value(
        id_number,
        evidence=[
            embedded(
                "Nonresident members who sold or transferred their ownership interests before the end of the L L C's taxable year, Line 2. Nonresident member's identifying number. See instructions."
            )
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_31",
    type="text",
    mode="user_entry",
)
def transferred_nonresident_member_3_name(context):
    member_name = fact(
        context,
        "transferred_member_3_name",
        type="text",
        label="Nonresident member's name",
    )
    return value(member_name, evidence=[embedded("Nonresident member’s name")])


@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_32",
    type="date",
    mode="user_entry",
)
def transferred_nonresident_member_3_consent_date(context):
    consent_date = fact(
        context,
        "transferred_member_3_consent_date",
        type="date",
        label="Date",
    )
    return value(consent_date, evidence=[embedded("Date")])


@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_33",
    type="text",
    mode="user_entry",
)
def transferred_nonresident_member_3_id_number(context):
    id_number = fact(
        context,
        "transferred_member_3_id_number",
        type="text",
        label="Nonresident member's identifying number",
    )
    return value(
        id_number,
        evidence=[
            embedded(
                "Nonresident members who sold or transferred their ownership interests before the end of the L L C's taxable year, Line 3. Nonresident member's identifying number. See instructions."
            )
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_34",
    type="text",
    mode="user_entry",
)
def transferred_nonresident_member_4_name(context):
    member_name = fact(
        context,
        "transferred_member_4_name",
        type="text",
        label="Nonresident member's name",
    )
    return value(member_name, evidence=[embedded("Nonresident member’s name")])


@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_35",
    type="date",
    mode="user_entry",
)
def transferred_nonresident_member_4_consent_date(context):
    consent_date = fact(
        context,
        "transferred_member_4_consent_date",
        type="date",
        label="Date",
    )
    return value(consent_date, evidence=[embedded("Date")])


@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_36",
    type="text",
    mode="user_entry",
)
def transferred_nonresident_member_4_id_number(context):
    id_number = fact(
        context,
        "transferred_member_4_id_number",
        type="text",
        label="Nonresident member's identifying number",
    )
    return value(
        id_number,
        evidence=[
            embedded(
                "Nonresident members who sold or transferred their ownership interests before the end of the L L C's taxable year, Line 4. Nonresident member's identifying number. See instructions."
            )
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_37",
    type="text",
    mode="user_entry",
)
def transferred_nonresident_member_5_name(context):
    member_name = fact(
        context,
        "transferred_member_5_name",
        type="text",
        label="Nonresident member's name",
    )
    return value(member_name, evidence=[embedded("Nonresident member’s name")])


@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_38",
    type="date",
    mode="user_entry",
)
def transferred_nonresident_member_5_consent_date(context):
    consent_date = fact(
        context,
        "transferred_member_5_consent_date",
        type="date",
        label="Date",
    )
    return value(consent_date, evidence=[embedded("Date")])


@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_39",
    type="text",
    mode="user_entry",
)
def transferred_nonresident_member_5_id_number(context):
    id_number = fact(
        context,
        "transferred_member_5_id_number",
        type="text",
        label="Nonresident member's identifying number",
    )
    return value(
        id_number,
        evidence=[
            embedded(
                "Nonresident members who sold or transferred their ownership interests before the end of the L L C's taxable year, Line 5. Nonresident member's identifying number. See instructions."
            )
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_40",
    type="text",
    mode="user_entry",
)
def transferred_nonresident_member_6_name(context):
    member_name = fact(
        context,
        "transferred_member_6_name",
        type="text",
        label="Nonresident member's name",
    )
    return value(member_name, evidence=[embedded("Nonresident member’s name")])


@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_41",
    type="date",
    mode="user_entry",
)
def transferred_nonresident_member_6_consent_date(context):
    consent_date = fact(
        context,
        "transferred_member_6_consent_date",
        type="date",
        label="Date",
    )
    return value(consent_date, evidence=[embedded("Date")])


@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_42",
    type="text",
    mode="user_entry",
)
def transferred_nonresident_member_6_id_number(context):
    id_number = fact(
        context,
        "transferred_member_6_id_number",
        type="text",
        label="Nonresident member's identifying number",
    )
    return value(
        id_number,
        evidence=[
            embedded(
                "Nonresident members who sold or transferred their ownership interests before the end of the L L C's taxable year, Line 6. Nonresident member's identifying number. See instructions."
            )
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_43",
    type="text",
    mode="user_entry",
)
def transferred_nonresident_member_7_name(context):
    member_name = fact(
        context,
        "transferred_member_7_name",
        type="text",
        label="Nonresident member's name",
    )
    return value(member_name, evidence=[embedded("Nonresident member’s name")])


@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_44",
    type="date",
    mode="user_entry",
)
def transferred_nonresident_member_7_consent_date(context):
    consent_date = fact(
        context,
        "transferred_member_7_consent_date",
        type="date",
        label="Date",
    )
    return value(consent_date, evidence=[embedded("Date")])


@field_rule(
    target="ca.source_documents.2025_3832.page_1.field_45",
    type="text",
    mode="user_entry",
)
def transferred_nonresident_member_7_id_number(context):
    id_number = fact(
        context,
        "transferred_member_7_id_number",
        type="text",
        label="Nonresident member's identifying number",
    )
    return value(
        id_number,
        evidence=[
            embedded(
                "Nonresident members who sold or transferred their ownership interests before the end of the L L C's taxable year, Line 7. Nonresident member's identifying number. See instructions."
            )
        ],
    )
