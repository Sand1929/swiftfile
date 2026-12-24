@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_1",
    type="text",
    mode="copied",
)
def taxpayer_name_copied(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name as shown on income tax return or sales and use tax return",
    )
    return value(name, evidence=[embedded("Your name as shown on return")])


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_2",
    type="text",
    mode="copied",
)
def taxpayer_ssn_copied(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security number",
    )
    return value(ssn, evidence=[embedded("Your Social Security number")])


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_3",
    type="money",
    mode="user_entry",
)
def net_earnings_subject_to_mctmt_zone_1(context):
    net_earnings = fact(
        context,
        "net_earnings_subject_to_mctmt_zone_1",
        type="money",
        label="1 Net earnings subject to MCTMT in Zone 1 (see instructions)",
    )
    return value(
        net_earnings,
        evidence=[
            embedded("1 Net earnings subject to MCTMT in Zone 1 (see instructions)")
        ],
    )

@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_4",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_1_line_2a(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_1.line_2a",
        type="text",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 A – Certificate number 2a (digits 1-2)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("2a"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_5",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_2_line_2a(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_2.line_2a",
        type="text",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 A – Certificate number 2a (digits 3-5)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("2a"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_6",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_3_line_2a(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_3.line_2a",
        type="text",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 A – Certificate number 2a (digits 6-9)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("2a"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_7",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_4_line_2a(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_4.line_2a",
        type="text",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 A – Certificate number 2a (digits 10-11)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("2a"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_8",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_5_line_2a(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_5.line_2a",
        type="text",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 A – Certificate number 2a (digits 12-13)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("2a"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_9",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_6_line_2a(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_6.line_2a",
        type="text",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 A – Certificate number 2a (digit 14)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("2a"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_10",
    type="money",
    mode="user_entry",
)
def startup_ny_net_earnings_zone_1_line_2a(context):
    earnings = fact(
        context,
        "startup_ny_net_earnings_zone_1.line_2a",
        type="money",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 B – Net earnings 2a",
    )
    return value(
        earnings,
        evidence=[
            embedded("B – Net earnings"),
            embedded("2a"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_11",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_1_line_2b(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_1.line_2b",
        type="text",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 A – Certificate number 2b (digits 1-2)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("2b"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_12",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_2_line_2b(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_2.line_2b",
        type="text",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 A – Certificate number 2b (digits 3-5)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("2b"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_13",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_3_line_2b(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_3.line_2b",
        type="text",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 A – Certificate number 2b (digits 6-9)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("2b"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_14",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_4_line_2b(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_4.line_2b",
        type="text",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 A – Certificate number 2b (digits 10-11)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("2b"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_15",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_5_line_2b(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_5.line_2b",
        type="text",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 A – Certificate number 2b (digits 12-13)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("2b"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_16",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_6_line_2b(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_6.line_2b",
        type="text",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 A – Certificate number 2b (digit 14)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("2b"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_17",
    type="money",
    mode="user_entry",
)
def startup_ny_net_earnings_zone_1_line_2b(context):
    earnings = fact(
        context,
        "startup_ny_net_earnings_zone_1.line_2b",
        type="money",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 B – Net earnings 2b",
    )
    return value(
        earnings,
        evidence=[
            embedded("B – Net earnings"),
            embedded("2b"),
        ],
    )

@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_18",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_1_line_2c(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_1.line_2c",
        type="text",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 A – Certificate number 2c (digits 1-2)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("2c"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_19",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_2_line_2c(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_2.line_2c",
        type="text",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 A – Certificate number 2c (digits 3-5)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("2c"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_20",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_3_line_2c(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_3.line_2c",
        type="text",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 A – Certificate number 2c (digits 6-9)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("2c"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_21",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_4_line_2c(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_4.line_2c",
        type="text",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 A – Certificate number 2c (digits 10-11)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("2c"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_22",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_5_line_2c(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_5.line_2c",
        type="text",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 A – Certificate number 2c (digits 12-13)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("2c"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_23",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_6_line_2c(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_6.line_2c",
        type="text",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 A – Certificate number 2c (digit 14)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("2c"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_24",
    type="money",
    mode="user_entry",
)
def startup_ny_net_earnings_zone_1_line_2c(context):
    earnings = fact(
        context,
        "startup_ny_net_earnings_zone_1.line_2c",
        type="money",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 B – Net earnings 2c",
    )
    return value(
        earnings,
        evidence=[
            embedded("B – Net earnings"),
            embedded("2c"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_25",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_1_line_2d(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_1.line_2d",
        type="text",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 A – Certificate number 2d (digits 1-2)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("2d"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_26",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_2_line_2d(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_2.line_2d",
        type="text",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 A – Certificate number 2d (digits 3-5)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("2d"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_27",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_3_line_2d(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_3.line_2d",
        type="text",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 A – Certificate number 2d (digits 6-9)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("2d"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_28",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_4_line_2d(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_4.line_2d",
        type="text",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 A – Certificate number 2d (digits 10-11)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("2d"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_29",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_5_line_2d(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_5.line_2d",
        type="text",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 A – Certificate number 2d (digits 12-13)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("2d"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_30",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_6_line_2d(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_6.line_2d",
        type="text",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 A – Certificate number 2d (digit 14)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("2d"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_31",
    type="money",
    mode="user_entry",
)
def startup_ny_net_earnings_zone_1_line_2d(context):
    earnings = fact(
        context,
        "startup_ny_net_earnings_zone_1.line_2d",
        type="money",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 B – Net earnings 2d",
    )
    return value(
        earnings,
        evidence=[
            embedded("B – Net earnings"),
            embedded("2d"),
        ],
    )

@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_32",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_1_line_2e(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_1.line_2e",
        type="text",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 A – Certificate number 2e (digits 1-2)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("2e"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_33",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_2_line_2e(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_2.line_2e",
        type="text",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 A – Certificate number 2e (digits 3-5)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("2e"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_34",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_3_line_2e(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_3.line_2e",
        type="text",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 A – Certificate number 2e (digits 6-9)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("2e"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_35",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_4_line_2e(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_4.line_2e",
        type="text",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 A – Certificate number 2e (digits 10-11)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("2e"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_36",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_5_line_2e(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_5.line_2e",
        type="text",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 A – Certificate number 2e (digits 12-13)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("2e"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_37",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_6_line_2e(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_6.line_2e",
        type="text",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 A – Certificate number 2e (digit 14)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("2e"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_38",
    type="money",
    mode="user_entry",
)
def startup_ny_net_earnings_zone_1_line_2e(context):
    earnings = fact(
        context,
        "startup_ny_net_earnings_zone_1.line_2e",
        type="money",
        label="2 START-UP NY net earnings subject to MCTMT in Zone 1 included in line 1 B – Net earnings 2e",
    )
    return value(
        earnings,
        evidence=[
            embedded("B – Net earnings"),
            embedded("2e"),
        ],
    )

@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_39",
    type="money",
    mode="user_entry",
)
def startup_ny_net_earnings_zone_1_additional_forms_total(context):
    total = fact(
        context,
        "startup_ny_net_earnings_zone_1_additional_forms_total",
        type="money",
        label="3 Total of column B from additional Forms IT-6-SNY",
    )
    return value(
        total,
        evidence=[
            embedded(
                "3 Total of column B from additional Forms IT-6-SNY......................................................................."
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_40",
    type="money",
    mode="calculated",
    provides="startup_ny_net_earnings_zone_1_total",
)
def startup_ny_net_earnings_zone_1_total(context):
    f_1 = field(
        context,
        "ny.source_documents.it6sny_2025_fill_in.page_1.field_3",
        type="money",
    )
    f_2a = field(
        context,
        "ny.source_documents.it6sny_2025_fill_in.page_1.field_10",
        type="money",
    )
    f_2b = field(
        context,
        "ny.source_documents.it6sny_2025_fill_in.page_1.field_17",
        type="money",
    )
    f_2c = field(
        context,
        "ny.source_documents.it6sny_2025_fill_in.page_1.field_24",
        type="money",
    )
    f_2d = field(
        context,
        "ny.source_documents.it6sny_2025_fill_in.page_1.field_31",
        type="money",
    )
    f_2e = field(
        context,
        "ny.source_documents.it6sny_2025_fill_in.page_1.field_38",
        type="money",
    )
    f_3 = field(
        context,
        "ny.source_documents.it6sny_2025_fill_in.page_1.field_39",
        type="money",
    )
    ev = embedded(
        "4 Total of column B, lines 2a through 2e and any amount from line 3 ............................................"
    )
    if (
        f_1 is None
        and f_2a is None
        and f_2b is None
        and f_2c is None
        and f_2d is None
        and f_2e is None
        and f_3 is None
    ):
        return no_value(evidence=[ev])

    val_2a = field(
        context,
        "ny.source_documents.it6sny_2025_fill_in.page_1.field_10",
        type="money",
        blank="zero",
    )
    val_2b = field(
        context,
        "ny.source_documents.it6sny_2025_fill_in.page_1.field_17",
        type="money",
        blank="zero",
    )
    val_2c = field(
        context,
        "ny.source_documents.it6sny_2025_fill_in.page_1.field_24",
        type="money",
        blank="zero",
    )
    val_2d = field(
        context,
        "ny.source_documents.it6sny_2025_fill_in.page_1.field_31",
        type="money",
        blank="zero",
    )
    val_2e = field(
        context,
        "ny.source_documents.it6sny_2025_fill_in.page_1.field_38",
        type="money",
        blank="zero",
    )
    val_3 = field(
        context,
        "ny.source_documents.it6sny_2025_fill_in.page_1.field_39",
        type="money",
        blank="zero",
    )
    total = val_2a + val_2b + val_2c + val_2d + val_2e + val_3
    return value(total, evidence=[ev])


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_41",
    type="money",
    mode="calculated",
    provides="net_earnings_subject_to_mctmt_zone_1_after_startup_ny",
)
def net_earnings_subject_to_mctmt_zone_1_after_startup_ny(context):
    line_1 = field(
        context,
        "ny.source_documents.it6sny_2025_fill_in.page_1.field_3",
        type="money",
    )
    ev = embedded(
        "5 Subtract line 4 from line 1 ............................................................................................................"
    )
    if line_1 is None:
        return no_value(evidence=[ev])

    line_4 = field(
        context,
        "ny.source_documents.it6sny_2025_fill_in.page_1.field_40",
        type="money",
        blank="zero",
    )
    return value(max(dollars(0), line_1 - line_4), evidence=[ev])


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_42",
    type="money",
    mode="user_entry",
)
def net_earnings_subject_to_mctmt_zone_2(context):
    earnings = fact(
        context,
        "net_earnings_subject_to_mctmt_zone_2",
        type="money",
        label="6 Net earnings subject to MCTMT in Zone 2 (see instructions)",
    )
    return value(
        earnings,
        evidence=[
            embedded(
                "6 Net earnings subject to MCTMT in Zone 2 (see instructions) ........................................................."
            )
        ],
    )

@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_43",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_1_line_7a(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_1.line_7a",
        type="text",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 A – Certificate number 7a (digits 1-2)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("7a"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_44",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_2_line_7a(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_2.line_7a",
        type="text",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 A – Certificate number 7a (digits 3-5)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("7a"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_45",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_3_line_7a(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_3.line_7a",
        type="text",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 A – Certificate number 7a (digits 6-9)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("7a"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_46",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_4_line_7a(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_4.line_7a",
        type="text",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 A – Certificate number 7a (digits 10-11)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("7a"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_47",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_5_line_7a(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_5.line_7a",
        type="text",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 A – Certificate number 7a (digits 12-13)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("7a"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_48",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_6_line_7a(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_6.line_7a",
        type="text",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 A – Certificate number 7a (digit 14)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("7a"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_49",
    type="money",
    mode="user_entry",
)
def startup_ny_net_earnings_zone_2_line_7a(context):
    earnings = fact(
        context,
        "startup_ny_net_earnings_zone_2.line_7a",
        type="money",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 B – Net earnings 7a",
    )
    return value(
        earnings,
        evidence=[
            embedded("B – Net earnings"),
            embedded("7a"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_50",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_1_line_7b(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_1.line_7b",
        type="text",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 A – Certificate number 7b (digits 1-2)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("7b"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_51",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_2_line_7b(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_2.line_7b",
        type="text",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 A – Certificate number 7b (digits 3-5)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("7b"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_52",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_3_line_7b(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_3.line_7b",
        type="text",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 A – Certificate number 7b (digits 6-9)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("7b"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_53",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_4_line_7b(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_4.line_7b",
        type="text",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 A – Certificate number 7b (digits 10-11)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("7b"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_54",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_5_line_7b(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_5.line_7b",
        type="text",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 A – Certificate number 7b (digits 12-13)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("7b"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_55",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_6_line_7b(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_6.line_7b",
        type="text",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 A – Certificate number 7b (digit 14)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("7b"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_56",
    type="money",
    mode="user_entry",
)
def startup_ny_net_earnings_zone_2_line_7b(context):
    earnings = fact(
        context,
        "startup_ny_net_earnings_zone_2.line_7b",
        type="money",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 B – Net earnings 7b",
    )
    return value(
        earnings,
        evidence=[
            embedded("B – Net earnings"),
            embedded("7b"),
        ],
    )

@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_57",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_1_line_7c(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_1.line_7c",
        type="text",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 A – Certificate number 7c (digits 1-2)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("7c"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_58",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_2_line_7c(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_2.line_7c",
        type="text",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 A – Certificate number 7c (digits 3-5)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("7c"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_59",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_3_line_7c(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_3.line_7c",
        type="text",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 A – Certificate number 7c (digits 6-9)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("7c"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_60",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_4_line_7c(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_4.line_7c",
        type="text",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 A – Certificate number 7c (digits 10-11)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("7c"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_61",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_5_line_7c(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_5.line_7c",
        type="text",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 A – Certificate number 7c (digits 12-13)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("7c"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_62",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_6_line_7c(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_6.line_7c",
        type="text",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 A – Certificate number 7c (digit 14)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("7c"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_63",
    type="money",
    mode="user_entry",
)
def startup_ny_net_earnings_zone_2_line_7c(context):
    earnings = fact(
        context,
        "startup_ny_net_earnings_zone_2.line_7c",
        type="money",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 B – Net earnings 7c",
    )
    return value(
        earnings,
        evidence=[
            embedded("B – Net earnings"),
            embedded("7c"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_64",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_1_line_7d(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_1.line_7d",
        type="text",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 A – Certificate number 7d (digits 1-2)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("7d"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_65",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_2_line_7d(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_2.line_7d",
        type="text",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 A – Certificate number 7d (digits 3-5)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("7d"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_66",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_3_line_7d(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_3.line_7d",
        type="text",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 A – Certificate number 7d (digits 6-9)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("7d"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_67",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_4_line_7d(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_4.line_7d",
        type="text",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 A – Certificate number 7d (digits 10-11)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("7d"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_68",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_5_line_7d(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_5.line_7d",
        type="text",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 A – Certificate number 7d (digits 12-13)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("7d"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_69",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_6_line_7d(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_6.line_7d",
        type="text",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 A – Certificate number 7d (digit 14)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("7d"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_70",
    type="money",
    mode="user_entry",
)
def startup_ny_net_earnings_zone_2_line_7d(context):
    earnings = fact(
        context,
        "startup_ny_net_earnings_zone_2.line_7d",
        type="money",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 B – Net earnings 7d",
    )
    return value(
        earnings,
        evidence=[
            embedded("B – Net earnings"),
            embedded("7d"),
        ],
    )

@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_71",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_1_line_7e(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_1.line_7e",
        type="text",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 A – Certificate number 7e (digits 1-2)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("7e"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_72",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_2_line_7e(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_2.line_7e",
        type="text",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 A – Certificate number 7e (digits 3-5)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("7e"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_73",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_3_line_7e(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_3.line_7e",
        type="text",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 A – Certificate number 7e (digits 6-9)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("7e"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_74",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_4_line_7e(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_4.line_7e",
        type="text",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 A – Certificate number 7e (digits 10-11)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("7e"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_75",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_5_line_7e(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_5.line_7e",
        type="text",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 A – Certificate number 7e (digits 12-13)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("7e"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_76",
    type="text",
    mode="user_entry",
)
def startup_ny_certificate_number_part_6_line_7e(context):
    cert = fact(
        context,
        "startup_ny_certificate_number_part_6.line_7e",
        type="text",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 A – Certificate number 7e (digit 14)",
    )
    return value(
        cert,
        evidence=[
            embedded("A – Certificate number"),
            embedded("7e"),
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_77",
    type="money",
    mode="user_entry",
)
def startup_ny_net_earnings_zone_2_line_7e(context):
    earnings = fact(
        context,
        "startup_ny_net_earnings_zone_2.line_7e",
        type="money",
        label="7 START-UP NY net earnings subject to MCTMT in Zone 2 included in line 6 B – Net earnings 7e",
    )
    return value(
        earnings,
        evidence=[
            embedded("B – Net earnings"),
            embedded("7e"),
        ],
    )

@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_78",
    type="money",
    mode="user_entry",
)
def startup_ny_net_earnings_zone_2_additional_forms_total(context):
    total = fact(
        context,
        "startup_ny_net_earnings_zone_2_additional_forms_total",
        type="money",
        label="8 Total of column B from additional Forms IT-6-SNY",
    )
    return value(
        total,
        evidence=[
            embedded(
                "8 Total of column B from additional Forms IT-6-SNY......................................................................."
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_79",
    type="money",
    mode="calculated",
    provides="startup_ny_net_earnings_zone_2_total",
)
def startup_ny_net_earnings_zone_2_total(context):
    f_6 = field(
        context,
        "ny.source_documents.it6sny_2025_fill_in.page_1.field_42",
        type="money",
    )
    f_7a = field(
        context,
        "ny.source_documents.it6sny_2025_fill_in.page_1.field_49",
        type="money",
    )
    f_7b = field(
        context,
        "ny.source_documents.it6sny_2025_fill_in.page_1.field_56",
        type="money",
    )
    f_7c = field(
        context,
        "ny.source_documents.it6sny_2025_fill_in.page_1.field_63",
        type="money",
    )
    f_7d = field(
        context,
        "ny.source_documents.it6sny_2025_fill_in.page_1.field_70",
        type="money",
    )
    f_7e = field(
        context,
        "ny.source_documents.it6sny_2025_fill_in.page_1.field_77",
        type="money",
    )
    f_8 = field(
        context,
        "ny.source_documents.it6sny_2025_fill_in.page_1.field_78",
        type="money",
    )
    ev = embedded(
        "9 Total of column B, lines 7a through 7e and any amount from line 8 ............................................"
    )
    if (
        f_6 is None
        and f_7a is None
        and f_7b is None
        and f_7c is None
        and f_7d is None
        and f_7e is None
        and f_8 is None
    ):
        return no_value(evidence=[ev])

    val_7a = field(
        context,
        "ny.source_documents.it6sny_2025_fill_in.page_1.field_49",
        type="money",
        blank="zero",
    )
    val_7b = field(
        context,
        "ny.source_documents.it6sny_2025_fill_in.page_1.field_56",
        type="money",
        blank="zero",
    )
    val_7c = field(
        context,
        "ny.source_documents.it6sny_2025_fill_in.page_1.field_63",
        type="money",
        blank="zero",
    )
    val_7d = field(
        context,
        "ny.source_documents.it6sny_2025_fill_in.page_1.field_70",
        type="money",
        blank="zero",
    )
    val_7e = field(
        context,
        "ny.source_documents.it6sny_2025_fill_in.page_1.field_77",
        type="money",
        blank="zero",
    )
    val_8 = field(
        context,
        "ny.source_documents.it6sny_2025_fill_in.page_1.field_78",
        type="money",
        blank="zero",
    )
    total = val_7a + val_7b + val_7c + val_7d + val_7e + val_8
    return value(total, evidence=[ev])


@field_rule(
    target="ny.source_documents.it6sny_2025_fill_in.page_1.field_80",
    type="money",
    mode="calculated",
    provides="net_earnings_subject_to_mctmt_zone_2_after_startup_ny",
)
def net_earnings_subject_to_mctmt_zone_2_after_startup_ny(context):
    line_6 = field(
        context,
        "ny.source_documents.it6sny_2025_fill_in.page_1.field_42",
        type="money",
    )
    ev = embedded(
        "10 Subtract line 9 from line 6 ............................................................................................................ 10"
    )
    if line_6 is None:
        return no_value(evidence=[ev])

    line_9 = field(
        context,
        "ny.source_documents.it6sny_2025_fill_in.page_1.field_79",
        type="money",
        blank="zero",
    )
    return value(max(dollars(0), line_6 - line_9), evidence=[ev])
