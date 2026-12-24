@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_1",
    type="date",
    mode="user_entry",
)
def schedule_crs_tax_year_beginning_date(context):
    val = fact(
        context,
        "tax_year_begin_date",
        type="date",
        label="Taxable year beginning date",
        description="For calendar year 2025 or taxable year beginning",
    )
    return value(
        val,
        evidence=[embedded("For calendar year 2025 or taxable year beginning")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_2",
    type="date",
    mode="user_entry",
)
def schedule_crs_tax_year_ending_date(context):
    val = fact(
        context,
        "tax_year_end_date",
        type="date",
        label="Taxable year ending date",
        description="and ending",
    )
    return value(
        val,
        evidence=[embedded("and ending")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_3",
    type="text",
    mode="user_entry",
)
def schedule_crs_taxpayer_name(context):
    val = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name of taxpayer",
        description="Name of taxpayer",
    )
    return value(
        val,
        evidence=[embedded("Name of taxpayer")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_4",
    type="text",
    mode="user_entry",
)
def schedule_crs_taxpayer_identification_number(context):
    val = fact(
        context,
        "taxpayer_id",
        type="text",
        label="Identification number",
        description="Identification number",
    )
    return value(
        val,
        evidence=[embedded("Identification number")],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_5",
    type="text",
    mode="user_entry",
)
def schedule_crs_credit_type_row_1(context):
    val = fact(
        context,
        "credit_type.recapture_1",
        type="text",
        label="Credit type",
        description="Credit type",
    )
    return value(
        val,
        evidence=[embedded("Credit type")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_6",
    type="date",
    mode="user_entry",
)
def schedule_crs_period_end_date_row_1(context):
    val = fact(
        context,
        "period_end_date.recapture_1",
        type="date",
        label="Period end date",
        description="Period end date (mm/dd/yyyy)",
    )
    return value(
        val,
        evidence=[embedded("Period end date")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_7",
    type="text",
    mode="user_entry",
)
def schedule_crs_certificate_number_row_1(context):
    val = fact(
        context,
        "certificate_number.recapture_1",
        type="text",
        label="Certificate number",
        description="Certificate number",
    )
    return value(
        val,
        evidence=[embedded("Certificate number")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_8",
    type="money",
    mode="user_entry",
)
def schedule_crs_original_credit_amount_row_1(context):
    val = fact(
        context,
        "original_credit_amount.recapture_1",
        type="money",
        label="Original amount",
        description="Original amount",
    )
    return value(
        val,
        evidence=[embedded("Original amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_9",
    type="money",
    mode="user_entry",
)
def schedule_crs_revised_credit_amount_row_1(context):
    val = fact(
        context,
        "revised_credit_amount.recapture_1",
        type="money",
        label="Revised amount",
        description="Revised amount",
    )
    return value(
        val,
        evidence=[embedded("Revised amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_10",
    type="money",
    mode="user_entry",
)
def schedule_crs_credit_never_used_amount_row_1(context):
    val = fact(
        context,
        "credit_never_used_amount.recapture_1",
        type="money",
        label="Credit never used",
        description="Credit never used",
    )
    return value(
        val,
        evidence=[embedded("Credit never used")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_11",
    type="money",
    mode="calculated",
    provides="recapture_addition_to_excise_row_1",
)
def schedule_crs_addition_to_excise_row_1(context):
    original = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_8",
        type="money",
    )
    if original is None:
        return no_value(evidence=[embedded("Addition to excise")])
    revised = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_9",
        type="money",
        blank="zero",
    )
    never_used = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_10",
        type="money",
        blank="zero",
    )
    quote1 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "For each credit, show both the original amount of the credit and the revised amount; the difference between these is the reduction in the credit or\ntentative recapture.",
    )
    quote2 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "If any of the credit associated with the certificate number and/or tax year (as applicable) was never used, subtract that amount from the tentative\nrecapture and any portion of the reduction in credit that is not offset is added to the return as recapture tax.",
    )
    tentative = original - revised
    addition = tentative - never_used
    return value(max(dollars(0), addition), evidence=[quote1, quote2])


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_12",
    type="text",
    mode="user_entry",
)
def schedule_crs_credit_type_row_2(context):
    val = fact(
        context,
        "credit_type.recapture_2",
        type="text",
        label="Credit type",
        description="Credit type",
    )
    return value(
        val,
        evidence=[embedded("Credit type")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_13",
    type="date",
    mode="user_entry",
)
def schedule_crs_period_end_date_row_2(context):
    val = fact(
        context,
        "period_end_date.recapture_2",
        type="date",
        label="Period end date",
        description="Period end date (mm/dd/yyyy)",
    )
    return value(
        val,
        evidence=[embedded("Period end date")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_14",
    type="text",
    mode="user_entry",
)
def schedule_crs_certificate_number_row_2(context):
    val = fact(
        context,
        "certificate_number.recapture_2",
        type="text",
        label="Certificate number",
        description="Certificate number",
    )
    return value(
        val,
        evidence=[embedded("Certificate number")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_15",
    type="money",
    mode="user_entry",
)
def schedule_crs_original_credit_amount_row_2(context):
    val = fact(
        context,
        "original_credit_amount.recapture_2",
        type="money",
        label="Original amount",
        description="Original amount",
    )
    return value(
        val,
        evidence=[embedded("Original amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_16",
    type="money",
    mode="user_entry",
)
def schedule_crs_revised_credit_amount_row_2(context):
    val = fact(
        context,
        "revised_credit_amount.recapture_2",
        type="money",
        label="Revised amount",
        description="Revised amount",
    )
    return value(
        val,
        evidence=[embedded("Revised amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_17",
    type="money",
    mode="user_entry",
)
def schedule_crs_credit_never_used_amount_row_2(context):
    val = fact(
        context,
        "credit_never_used_amount.recapture_2",
        type="money",
        label="Credit never used",
        description="Credit never used",
    )
    return value(
        val,
        evidence=[embedded("Credit never used")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_18",
    type="money",
    mode="calculated",
    provides="recapture_addition_to_excise_row_2",
)
def schedule_crs_addition_to_excise_row_2(context):
    original = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_15",
        type="money",
    )
    if original is None:
        return no_value(evidence=[embedded("Addition to excise")])
    revised = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_16",
        type="money",
        blank="zero",
    )
    never_used = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_17",
        type="money",
        blank="zero",
    )
    quote1 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "For each credit, show both the original amount of the credit and the revised amount; the difference between these is the reduction in the credit or\ntentative recapture.",
    )
    quote2 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "If any of the credit associated with the certificate number and/or tax year (as applicable) was never used, subtract that amount from the tentative\nrecapture and any portion of the reduction in credit that is not offset is added to the return as recapture tax.",
    )
    tentative = original - revised
    addition = tentative - never_used
    return value(max(dollars(0), addition), evidence=[quote1, quote2])


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_19",
    type="text",
    mode="user_entry",
)
def schedule_crs_credit_type_row_3(context):
    val = fact(
        context,
        "credit_type.recapture_3",
        type="text",
        label="Credit type",
        description="Credit type",
    )
    return value(
        val,
        evidence=[embedded("Credit type")],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_20",
    type="date",
    mode="user_entry",
)
def schedule_crs_period_end_date_row_3(context):
    val = fact(
        context,
        "period_end_date.recapture_3",
        type="date",
        label="Period end date",
        description="Period end date (mm/dd/yyyy)",
    )
    return value(
        val,
        evidence=[embedded("Period end date")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_21",
    type="text",
    mode="user_entry",
)
def schedule_crs_certificate_number_row_3(context):
    val = fact(
        context,
        "certificate_number.recapture_3",
        type="text",
        label="Certificate number",
        description="Certificate number",
    )
    return value(
        val,
        evidence=[embedded("Certificate number")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_22",
    type="money",
    mode="user_entry",
)
def schedule_crs_original_credit_amount_row_3(context):
    val = fact(
        context,
        "original_credit_amount.recapture_3",
        type="money",
        label="Original amount",
        description="Original amount",
    )
    return value(
        val,
        evidence=[embedded("Original amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_23",
    type="money",
    mode="user_entry",
)
def schedule_crs_revised_credit_amount_row_3(context):
    val = fact(
        context,
        "revised_credit_amount.recapture_3",
        type="money",
        label="Revised amount",
        description="Revised amount",
    )
    return value(
        val,
        evidence=[embedded("Revised amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_24",
    type="money",
    mode="user_entry",
)
def schedule_crs_credit_never_used_amount_row_3(context):
    val = fact(
        context,
        "credit_never_used_amount.recapture_3",
        type="money",
        label="Credit never used",
        description="Credit never used",
    )
    return value(
        val,
        evidence=[embedded("Credit never used")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_25",
    type="money",
    mode="calculated",
    provides="recapture_addition_to_excise_row_3",
)
def schedule_crs_addition_to_excise_row_3(context):
    original = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_22",
        type="money",
    )
    if original is None:
        return no_value(evidence=[embedded("Addition to excise")])
    revised = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_23",
        type="money",
        blank="zero",
    )
    never_used = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_24",
        type="money",
        blank="zero",
    )
    quote1 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "For each credit, show both the original amount of the credit and the revised amount; the difference between these is the reduction in the credit or\ntentative recapture.",
    )
    quote2 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "If any of the credit associated with the certificate number and/or tax year (as applicable) was never used, subtract that amount from the tentative\nrecapture and any portion of the reduction in credit that is not offset is added to the return as recapture tax.",
    )
    tentative = original - revised
    addition = tentative - never_used
    return value(max(dollars(0), addition), evidence=[quote1, quote2])


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_26",
    type="text",
    mode="user_entry",
)
def schedule_crs_credit_type_row_4(context):
    val = fact(
        context,
        "credit_type.recapture_4",
        type="text",
        label="Credit type",
        description="Credit type",
    )
    return value(
        val,
        evidence=[embedded("Credit type")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_27",
    type="date",
    mode="user_entry",
)
def schedule_crs_period_end_date_row_4(context):
    val = fact(
        context,
        "period_end_date.recapture_4",
        type="date",
        label="Period end date",
        description="Period end date (mm/dd/yyyy)",
    )
    return value(
        val,
        evidence=[embedded("Period end date")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_28",
    type="text",
    mode="user_entry",
)
def schedule_crs_certificate_number_row_4(context):
    val = fact(
        context,
        "certificate_number.recapture_4",
        type="text",
        label="Certificate number",
        description="Certificate number",
    )
    return value(
        val,
        evidence=[embedded("Certificate number")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_29",
    type="money",
    mode="user_entry",
)
def schedule_crs_original_credit_amount_row_4(context):
    val = fact(
        context,
        "original_credit_amount.recapture_4",
        type="money",
        label="Original amount",
        description="Original amount",
    )
    return value(
        val,
        evidence=[embedded("Original amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_30",
    type="money",
    mode="user_entry",
)
def schedule_crs_revised_credit_amount_row_4(context):
    val = fact(
        context,
        "revised_credit_amount.recapture_4",
        type="money",
        label="Revised amount",
        description="Revised amount",
    )
    return value(
        val,
        evidence=[embedded("Revised amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_31",
    type="money",
    mode="user_entry",
)
def schedule_crs_credit_never_used_amount_row_4(context):
    val = fact(
        context,
        "credit_never_used_amount.recapture_4",
        type="money",
        label="Credit never used",
        description="Credit never used",
    )
    return value(
        val,
        evidence=[embedded("Credit never used")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_32",
    type="money",
    mode="calculated",
    provides="recapture_addition_to_excise_row_4",
)
def schedule_crs_addition_to_excise_row_4(context):
    original = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_29",
        type="money",
    )
    if original is None:
        return no_value(evidence=[embedded("Addition to excise")])
    revised = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_30",
        type="money",
        blank="zero",
    )
    never_used = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_31",
        type="money",
        blank="zero",
    )
    quote1 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "For each credit, show both the original amount of the credit and the revised amount; the difference between these is the reduction in the credit or\ntentative recapture.",
    )
    quote2 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "If any of the credit associated with the certificate number and/or tax year (as applicable) was never used, subtract that amount from the tentative\nrecapture and any portion of the reduction in credit that is not offset is added to the return as recapture tax.",
    )
    tentative = original - revised
    addition = tentative - never_used
    return value(max(dollars(0), addition), evidence=[quote1, quote2])


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_33",
    type="text",
    mode="user_entry",
)
def schedule_crs_credit_type_row_5(context):
    val = fact(
        context,
        "credit_type.recapture_5",
        type="text",
        label="Credit type",
        description="Credit type",
    )
    return value(
        val,
        evidence=[embedded("Credit type")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_34",
    type="date",
    mode="user_entry",
)
def schedule_crs_period_end_date_row_5(context):
    val = fact(
        context,
        "period_end_date.recapture_5",
        type="date",
        label="Period end date",
        description="Period end date (mm/dd/yyyy)",
    )
    return value(
        val,
        evidence=[embedded("Period end date")],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_35",
    type="text",
    mode="user_entry",
)
def schedule_crs_certificate_number_row_5(context):
    val = fact(
        context,
        "certificate_number.recapture_5",
        type="text",
        label="Certificate number",
        description="Certificate number",
    )
    return value(
        val,
        evidence=[embedded("Certificate number")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_36",
    type="money",
    mode="user_entry",
)
def schedule_crs_original_credit_amount_row_5(context):
    val = fact(
        context,
        "original_credit_amount.recapture_5",
        type="money",
        label="Original amount",
        description="Original amount",
    )
    return value(
        val,
        evidence=[embedded("Original amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_37",
    type="money",
    mode="user_entry",
)
def schedule_crs_revised_credit_amount_row_5(context):
    val = fact(
        context,
        "revised_credit_amount.recapture_5",
        type="money",
        label="Revised amount",
        description="Revised amount",
    )
    return value(
        val,
        evidence=[embedded("Revised amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_38",
    type="money",
    mode="user_entry",
)
def schedule_crs_credit_never_used_amount_row_5(context):
    val = fact(
        context,
        "credit_never_used_amount.recapture_5",
        type="money",
        label="Credit never used",
        description="Credit never used",
    )
    return value(
        val,
        evidence=[embedded("Credit never used")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_39",
    type="money",
    mode="calculated",
    provides="recapture_addition_to_excise_row_5",
)
def schedule_crs_addition_to_excise_row_5(context):
    original = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_36",
        type="money",
    )
    if original is None:
        return no_value(evidence=[embedded("Addition to excise")])
    revised = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_37",
        type="money",
        blank="zero",
    )
    never_used = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_38",
        type="money",
        blank="zero",
    )
    quote1 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "For each credit, show both the original amount of the credit and the revised amount; the difference between these is the reduction in the credit or\ntentative recapture.",
    )
    quote2 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "If any of the credit associated with the certificate number and/or tax year (as applicable) was never used, subtract that amount from the tentative\nrecapture and any portion of the reduction in credit that is not offset is added to the return as recapture tax.",
    )
    tentative = original - revised
    addition = tentative - never_used
    return value(max(dollars(0), addition), evidence=[quote1, quote2])


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_40",
    type="text",
    mode="user_entry",
)
def schedule_crs_credit_type_row_6(context):
    val = fact(
        context,
        "credit_type.recapture_6",
        type="text",
        label="Credit type",
        description="Credit type",
    )
    return value(
        val,
        evidence=[embedded("Credit type")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_41",
    type="date",
    mode="user_entry",
)
def schedule_crs_period_end_date_row_6(context):
    val = fact(
        context,
        "period_end_date.recapture_6",
        type="date",
        label="Period end date",
        description="Period end date (mm/dd/yyyy)",
    )
    return value(
        val,
        evidence=[embedded("Period end date")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_42",
    type="text",
    mode="user_entry",
)
def schedule_crs_certificate_number_row_6(context):
    val = fact(
        context,
        "certificate_number.recapture_6",
        type="text",
        label="Certificate number",
        description="Certificate number",
    )
    return value(
        val,
        evidence=[embedded("Certificate number")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_43",
    type="money",
    mode="user_entry",
)
def schedule_crs_original_credit_amount_row_6(context):
    val = fact(
        context,
        "original_credit_amount.recapture_6",
        type="money",
        label="Original amount",
        description="Original amount",
    )
    return value(
        val,
        evidence=[embedded("Original amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_44",
    type="money",
    mode="user_entry",
)
def schedule_crs_revised_credit_amount_row_6(context):
    val = fact(
        context,
        "revised_credit_amount.recapture_6",
        type="money",
        label="Revised amount",
        description="Revised amount",
    )
    return value(
        val,
        evidence=[embedded("Revised amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_45",
    type="money",
    mode="user_entry",
)
def schedule_crs_credit_never_used_amount_row_6(context):
    val = fact(
        context,
        "credit_never_used_amount.recapture_6",
        type="money",
        label="Credit never used",
        description="Credit never used",
    )
    return value(
        val,
        evidence=[embedded("Credit never used")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_46",
    type="money",
    mode="calculated",
    provides="recapture_addition_to_excise_row_6",
)
def schedule_crs_addition_to_excise_row_6(context):
    original = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_43",
        type="money",
    )
    if original is None:
        return no_value(evidence=[embedded("Addition to excise")])
    revised = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_44",
        type="money",
        blank="zero",
    )
    never_used = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_45",
        type="money",
        blank="zero",
    )
    quote1 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "For each credit, show both the original amount of the credit and the revised amount; the difference between these is the reduction in the credit or\ntentative recapture.",
    )
    quote2 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "If any of the credit associated with the certificate number and/or tax year (as applicable) was never used, subtract that amount from the tentative\nrecapture and any portion of the reduction in credit that is not offset is added to the return as recapture tax.",
    )
    tentative = original - revised
    addition = tentative - never_used
    return value(max(dollars(0), addition), evidence=[quote1, quote2])


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_47",
    type="text",
    mode="user_entry",
)
def schedule_crs_credit_type_row_7(context):
    val = fact(
        context,
        "credit_type.recapture_7",
        type="text",
        label="Credit type",
        description="Credit type",
    )
    return value(
        val,
        evidence=[embedded("Credit type")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_48",
    type="date",
    mode="user_entry",
)
def schedule_crs_period_end_date_row_7(context):
    val = fact(
        context,
        "period_end_date.recapture_7",
        type="date",
        label="Period end date",
        description="Period end date (mm/dd/yyyy)",
    )
    return value(
        val,
        evidence=[embedded("Period end date")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_49",
    type="text",
    mode="user_entry",
)
def schedule_crs_certificate_number_row_7(context):
    val = fact(
        context,
        "certificate_number.recapture_7",
        type="text",
        label="Certificate number",
        description="Certificate number",
    )
    return value(
        val,
        evidence=[embedded("Certificate number")],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_50",
    type="money",
    mode="user_entry",
)
def schedule_crs_original_credit_amount_row_7(context):
    val = fact(
        context,
        "original_credit_amount.recapture_7",
        type="money",
        label="Original amount",
        description="Original amount",
    )
    return value(
        val,
        evidence=[embedded("Original amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_51",
    type="money",
    mode="user_entry",
)
def schedule_crs_revised_credit_amount_row_7(context):
    val = fact(
        context,
        "revised_credit_amount.recapture_7",
        type="money",
        label="Revised amount",
        description="Revised amount",
    )
    return value(
        val,
        evidence=[embedded("Revised amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_52",
    type="money",
    mode="user_entry",
)
def schedule_crs_credit_never_used_amount_row_7(context):
    val = fact(
        context,
        "credit_never_used_amount.recapture_7",
        type="money",
        label="Credit never used",
        description="Credit never used",
    )
    return value(
        val,
        evidence=[embedded("Credit never used")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_53",
    type="money",
    mode="calculated",
    provides="recapture_addition_to_excise_row_7",
)
def schedule_crs_addition_to_excise_row_7(context):
    original = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_50",
        type="money",
    )
    if original is None:
        return no_value(evidence=[embedded("Addition to excise")])
    revised = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_51",
        type="money",
        blank="zero",
    )
    never_used = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_52",
        type="money",
        blank="zero",
    )
    quote1 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "For each credit, show both the original amount of the credit and the revised amount; the difference between these is the reduction in the credit or\ntentative recapture.",
    )
    quote2 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "If any of the credit associated with the certificate number and/or tax year (as applicable) was never used, subtract that amount from the tentative\nrecapture and any portion of the reduction in credit that is not offset is added to the return as recapture tax.",
    )
    tentative = original - revised
    addition = tentative - never_used
    return value(max(dollars(0), addition), evidence=[quote1, quote2])


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_54",
    type="text",
    mode="user_entry",
)
def schedule_crs_credit_type_row_8(context):
    val = fact(
        context,
        "credit_type.recapture_8",
        type="text",
        label="Credit type",
        description="Credit type",
    )
    return value(
        val,
        evidence=[embedded("Credit type")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_55",
    type="date",
    mode="user_entry",
)
def schedule_crs_period_end_date_row_8(context):
    val = fact(
        context,
        "period_end_date.recapture_8",
        type="date",
        label="Period end date",
        description="Period end date (mm/dd/yyyy)",
    )
    return value(
        val,
        evidence=[embedded("Period end date")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_56",
    type="text",
    mode="user_entry",
)
def schedule_crs_certificate_number_row_8(context):
    val = fact(
        context,
        "certificate_number.recapture_8",
        type="text",
        label="Certificate number",
        description="Certificate number",
    )
    return value(
        val,
        evidence=[embedded("Certificate number")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_57",
    type="money",
    mode="user_entry",
)
def schedule_crs_original_credit_amount_row_8(context):
    val = fact(
        context,
        "original_credit_amount.recapture_8",
        type="money",
        label="Original amount",
        description="Original amount",
    )
    return value(
        val,
        evidence=[embedded("Original amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_58",
    type="money",
    mode="user_entry",
)
def schedule_crs_revised_credit_amount_row_8(context):
    val = fact(
        context,
        "revised_credit_amount.recapture_8",
        type="money",
        label="Revised amount",
        description="Revised amount",
    )
    return value(
        val,
        evidence=[embedded("Revised amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_59",
    type="money",
    mode="user_entry",
)
def schedule_crs_credit_never_used_amount_row_8(context):
    val = fact(
        context,
        "credit_never_used_amount.recapture_8",
        type="money",
        label="Credit never used",
        description="Credit never used",
    )
    return value(
        val,
        evidence=[embedded("Credit never used")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_60",
    type="money",
    mode="calculated",
    provides="recapture_addition_to_excise_row_8",
)
def schedule_crs_addition_to_excise_row_8(context):
    original = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_57",
        type="money",
    )
    if original is None:
        return no_value(evidence=[embedded("Addition to excise")])
    revised = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_58",
        type="money",
        blank="zero",
    )
    never_used = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_59",
        type="money",
        blank="zero",
    )
    quote1 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "For each credit, show both the original amount of the credit and the revised amount; the difference between these is the reduction in the credit or\ntentative recapture.",
    )
    quote2 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "If any of the credit associated with the certificate number and/or tax year (as applicable) was never used, subtract that amount from the tentative\nrecapture and any portion of the reduction in credit that is not offset is added to the return as recapture tax.",
    )
    tentative = original - revised
    addition = tentative - never_used
    return value(max(dollars(0), addition), evidence=[quote1, quote2])


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_61",
    type="text",
    mode="user_entry",
)
def schedule_crs_credit_type_row_9(context):
    val = fact(
        context,
        "credit_type.recapture_9",
        type="text",
        label="Credit type",
        description="Credit type",
    )
    return value(
        val,
        evidence=[embedded("Credit type")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_62",
    type="date",
    mode="user_entry",
)
def schedule_crs_period_end_date_row_9(context):
    val = fact(
        context,
        "period_end_date.recapture_9",
        type="date",
        label="Period end date",
        description="Period end date (mm/dd/yyyy)",
    )
    return value(
        val,
        evidence=[embedded("Period end date")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_63",
    type="text",
    mode="user_entry",
)
def schedule_crs_certificate_number_row_9(context):
    val = fact(
        context,
        "certificate_number.recapture_9",
        type="text",
        label="Certificate number",
        description="Certificate number",
    )
    return value(
        val,
        evidence=[embedded("Certificate number")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_64",
    type="money",
    mode="user_entry",
)
def schedule_crs_original_credit_amount_row_9(context):
    val = fact(
        context,
        "original_credit_amount.recapture_9",
        type="money",
        label="Original amount",
        description="Original amount",
    )
    return value(
        val,
        evidence=[embedded("Original amount")],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_65",
    type="money",
    mode="user_entry",
)
def schedule_crs_revised_credit_amount_row_9(context):
    val = fact(
        context,
        "revised_credit_amount.recapture_9",
        type="money",
        label="Revised amount",
        description="Revised amount",
    )
    return value(
        val,
        evidence=[embedded("Revised amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_66",
    type="money",
    mode="user_entry",
)
def schedule_crs_credit_never_used_amount_row_9(context):
    val = fact(
        context,
        "credit_never_used_amount.recapture_9",
        type="money",
        label="Credit never used",
        description="Credit never used",
    )
    return value(
        val,
        evidence=[embedded("Credit never used")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_67",
    type="money",
    mode="calculated",
    provides="recapture_addition_to_excise_row_9",
)
def schedule_crs_addition_to_excise_row_9(context):
    original = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_64",
        type="money",
    )
    if original is None:
        return no_value(evidence=[embedded("Addition to excise")])
    revised = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_65",
        type="money",
        blank="zero",
    )
    never_used = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_66",
        type="money",
        blank="zero",
    )
    quote1 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "For each credit, show both the original amount of the credit and the revised amount; the difference between these is the reduction in the credit or\ntentative recapture.",
    )
    quote2 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "If any of the credit associated with the certificate number and/or tax year (as applicable) was never used, subtract that amount from the tentative\nrecapture and any portion of the reduction in credit that is not offset is added to the return as recapture tax.",
    )
    tentative = original - revised
    addition = tentative - never_used
    return value(max(dollars(0), addition), evidence=[quote1, quote2])


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_68",
    type="text",
    mode="user_entry",
)
def schedule_crs_credit_type_row_10(context):
    val = fact(
        context,
        "credit_type.recapture_10",
        type="text",
        label="Credit type",
        description="Credit type",
    )
    return value(
        val,
        evidence=[embedded("Credit type")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_69",
    type="date",
    mode="user_entry",
)
def schedule_crs_period_end_date_row_10(context):
    val = fact(
        context,
        "period_end_date.recapture_10",
        type="date",
        label="Period end date",
        description="Period end date (mm/dd/yyyy)",
    )
    return value(
        val,
        evidence=[embedded("Period end date")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_70",
    type="text",
    mode="user_entry",
)
def schedule_crs_certificate_number_row_10(context):
    val = fact(
        context,
        "certificate_number.recapture_10",
        type="text",
        label="Certificate number",
        description="Certificate number",
    )
    return value(
        val,
        evidence=[embedded("Certificate number")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_71",
    type="money",
    mode="user_entry",
)
def schedule_crs_original_credit_amount_row_10(context):
    val = fact(
        context,
        "original_credit_amount.recapture_10",
        type="money",
        label="Original amount",
        description="Original amount",
    )
    return value(
        val,
        evidence=[embedded("Original amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_72",
    type="money",
    mode="user_entry",
)
def schedule_crs_revised_credit_amount_row_10(context):
    val = fact(
        context,
        "revised_credit_amount.recapture_10",
        type="money",
        label="Revised amount",
        description="Revised amount",
    )
    return value(
        val,
        evidence=[embedded("Revised amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_73",
    type="money",
    mode="user_entry",
)
def schedule_crs_credit_never_used_amount_row_10(context):
    val = fact(
        context,
        "credit_never_used_amount.recapture_10",
        type="money",
        label="Credit never used",
        description="Credit never used",
    )
    return value(
        val,
        evidence=[embedded("Credit never used")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_74",
    type="money",
    mode="calculated",
    provides="recapture_addition_to_excise_row_10",
)
def schedule_crs_addition_to_excise_row_10(context):
    original = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_71",
        type="money",
    )
    if original is None:
        return no_value(evidence=[embedded("Addition to excise")])
    revised = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_72",
        type="money",
        blank="zero",
    )
    never_used = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_73",
        type="money",
        blank="zero",
    )
    quote1 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "For each credit, show both the original amount of the credit and the revised amount; the difference between these is the reduction in the credit or\ntentative recapture.",
    )
    quote2 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "If any of the credit associated with the certificate number and/or tax year (as applicable) was never used, subtract that amount from the tentative\nrecapture and any portion of the reduction in credit that is not offset is added to the return as recapture tax.",
    )
    tentative = original - revised
    addition = tentative - never_used
    return value(max(dollars(0), addition), evidence=[quote1, quote2])


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_75",
    type="text",
    mode="user_entry",
)
def schedule_crs_credit_type_row_11(context):
    val = fact(
        context,
        "credit_type.recapture_11",
        type="text",
        label="Credit type",
        description="Credit type",
    )
    return value(
        val,
        evidence=[embedded("Credit type")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_76",
    type="date",
    mode="user_entry",
)
def schedule_crs_period_end_date_row_11(context):
    val = fact(
        context,
        "period_end_date.recapture_11",
        type="date",
        label="Period end date",
        description="Period end date (mm/dd/yyyy)",
    )
    return value(
        val,
        evidence=[embedded("Period end date")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_77",
    type="text",
    mode="user_entry",
)
def schedule_crs_certificate_number_row_11(context):
    val = fact(
        context,
        "certificate_number.recapture_11",
        type="text",
        label="Certificate number",
        description="Certificate number",
    )
    return value(
        val,
        evidence=[embedded("Certificate number")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_78",
    type="money",
    mode="user_entry",
)
def schedule_crs_original_credit_amount_row_11(context):
    val = fact(
        context,
        "original_credit_amount.recapture_11",
        type="money",
        label="Original amount",
        description="Original amount",
    )
    return value(
        val,
        evidence=[embedded("Original amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_79",
    type="money",
    mode="user_entry",
)
def schedule_crs_revised_credit_amount_row_11(context):
    val = fact(
        context,
        "revised_credit_amount.recapture_11",
        type="money",
        label="Revised amount",
        description="Revised amount",
    )
    return value(
        val,
        evidence=[embedded("Revised amount")],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_80",
    type="money",
    mode="user_entry",
)
def schedule_crs_credit_never_used_amount_row_11(context):
    val = fact(
        context,
        "credit_never_used_amount.recapture_11",
        type="money",
        label="Credit never used",
        description="Credit never used",
    )
    return value(
        val,
        evidence=[embedded("Credit never used")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_81",
    type="money",
    mode="calculated",
    provides="recapture_addition_to_excise_row_11",
)
def schedule_crs_addition_to_excise_row_11(context):
    original = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_78",
        type="money",
    )
    if original is None:
        return no_value(evidence=[embedded("Addition to excise")])
    revised = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_79",
        type="money",
        blank="zero",
    )
    never_used = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_80",
        type="money",
        blank="zero",
    )
    quote1 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "For each credit, show both the original amount of the credit and the revised amount; the difference between these is the reduction in the credit or\ntentative recapture.",
    )
    quote2 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "If any of the credit associated with the certificate number and/or tax year (as applicable) was never used, subtract that amount from the tentative\nrecapture and any portion of the reduction in credit that is not offset is added to the return as recapture tax.",
    )
    tentative = original - revised
    addition = tentative - never_used
    return value(max(dollars(0), addition), evidence=[quote1, quote2])


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_82",
    type="text",
    mode="user_entry",
)
def schedule_crs_credit_type_row_12(context):
    val = fact(
        context,
        "credit_type.recapture_12",
        type="text",
        label="Credit type",
        description="Credit type",
    )
    return value(
        val,
        evidence=[embedded("Credit type")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_83",
    type="date",
    mode="user_entry",
)
def schedule_crs_period_end_date_row_12(context):
    val = fact(
        context,
        "period_end_date.recapture_12",
        type="date",
        label="Period end date",
        description="Period end date (mm/dd/yyyy)",
    )
    return value(
        val,
        evidence=[embedded("Period end date")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_84",
    type="text",
    mode="user_entry",
)
def schedule_crs_certificate_number_row_12(context):
    val = fact(
        context,
        "certificate_number.recapture_12",
        type="text",
        label="Certificate number",
        description="Certificate number",
    )
    return value(
        val,
        evidence=[embedded("Certificate number")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_85",
    type="money",
    mode="user_entry",
)
def schedule_crs_original_credit_amount_row_12(context):
    val = fact(
        context,
        "original_credit_amount.recapture_12",
        type="money",
        label="Original amount",
        description="Original amount",
    )
    return value(
        val,
        evidence=[embedded("Original amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_86",
    type="money",
    mode="user_entry",
)
def schedule_crs_revised_credit_amount_row_12(context):
    val = fact(
        context,
        "revised_credit_amount.recapture_12",
        type="money",
        label="Revised amount",
        description="Revised amount",
    )
    return value(
        val,
        evidence=[embedded("Revised amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_87",
    type="money",
    mode="user_entry",
)
def schedule_crs_credit_never_used_amount_row_12(context):
    val = fact(
        context,
        "credit_never_used_amount.recapture_12",
        type="money",
        label="Credit never used",
        description="Credit never used",
    )
    return value(
        val,
        evidence=[embedded("Credit never used")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_88",
    type="money",
    mode="calculated",
    provides="recapture_addition_to_excise_row_12",
)
def schedule_crs_addition_to_excise_row_12(context):
    original = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_85",
        type="money",
    )
    if original is None:
        return no_value(evidence=[embedded("Addition to excise")])
    revised = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_86",
        type="money",
        blank="zero",
    )
    never_used = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_87",
        type="money",
        blank="zero",
    )
    quote1 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "For each credit, show both the original amount of the credit and the revised amount; the difference between these is the reduction in the credit or\ntentative recapture.",
    )
    quote2 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "If any of the credit associated with the certificate number and/or tax year (as applicable) was never used, subtract that amount from the tentative\nrecapture and any portion of the reduction in credit that is not offset is added to the return as recapture tax.",
    )
    tentative = original - revised
    addition = tentative - never_used
    return value(max(dollars(0), addition), evidence=[quote1, quote2])


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_89",
    type="text",
    mode="user_entry",
)
def schedule_crs_credit_type_row_13(context):
    val = fact(
        context,
        "credit_type.recapture_13",
        type="text",
        label="Credit type",
        description="Credit type",
    )
    return value(
        val,
        evidence=[embedded("Credit type")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_90",
    type="date",
    mode="user_entry",
)
def schedule_crs_period_end_date_row_13(context):
    val = fact(
        context,
        "period_end_date.recapture_13",
        type="date",
        label="Period end date",
        description="Period end date (mm/dd/yyyy)",
    )
    return value(
        val,
        evidence=[embedded("Period end date")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_91",
    type="text",
    mode="user_entry",
)
def schedule_crs_certificate_number_row_13(context):
    val = fact(
        context,
        "certificate_number.recapture_13",
        type="text",
        label="Certificate number",
        description="Certificate number",
    )
    return value(
        val,
        evidence=[embedded("Certificate number")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_92",
    type="money",
    mode="user_entry",
)
def schedule_crs_original_credit_amount_row_13(context):
    val = fact(
        context,
        "original_credit_amount.recapture_13",
        type="money",
        label="Original amount",
        description="Original amount",
    )
    return value(
        val,
        evidence=[embedded("Original amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_93",
    type="money",
    mode="user_entry",
)
def schedule_crs_revised_credit_amount_row_13(context):
    val = fact(
        context,
        "revised_credit_amount.recapture_13",
        type="money",
        label="Revised amount",
        description="Revised amount",
    )
    return value(
        val,
        evidence=[embedded("Revised amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_94",
    type="money",
    mode="user_entry",
)
def schedule_crs_credit_never_used_amount_row_13(context):
    val = fact(
        context,
        "credit_never_used_amount.recapture_13",
        type="money",
        label="Credit never used",
        description="Credit never used",
    )
    return value(
        val,
        evidence=[embedded("Credit never used")],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_95",
    type="money",
    mode="calculated",
    provides="recapture_addition_to_excise_row_13",
)
def schedule_crs_addition_to_excise_row_13(context):
    original = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_92",
        type="money",
    )
    if original is None:
        return no_value(evidence=[embedded("Addition to excise")])
    revised = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_93",
        type="money",
        blank="zero",
    )
    never_used = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_94",
        type="money",
        blank="zero",
    )
    quote1 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "For each credit, show both the original amount of the credit and the revised amount; the difference between these is the reduction in the credit or\ntentative recapture.",
    )
    quote2 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "If any of the credit associated with the certificate number and/or tax year (as applicable) was never used, subtract that amount from the tentative\nrecapture and any portion of the reduction in credit that is not offset is added to the return as recapture tax.",
    )
    tentative = original - revised
    addition = tentative - never_used
    return value(max(dollars(0), addition), evidence=[quote1, quote2])


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_96",
    type="text",
    mode="user_entry",
)
def schedule_crs_credit_type_row_14(context):
    val = fact(
        context,
        "credit_type.recapture_14",
        type="text",
        label="Credit type",
        description="Credit type",
    )
    return value(
        val,
        evidence=[embedded("Credit type")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_97",
    type="date",
    mode="user_entry",
)
def schedule_crs_period_end_date_row_14(context):
    val = fact(
        context,
        "period_end_date.recapture_14",
        type="date",
        label="Period end date",
        description="Period end date (mm/dd/yyyy)",
    )
    return value(
        val,
        evidence=[embedded("Period end date")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_98",
    type="text",
    mode="user_entry",
)
def schedule_crs_certificate_number_row_14(context):
    val = fact(
        context,
        "certificate_number.recapture_14",
        type="text",
        label="Certificate number",
        description="Certificate number",
    )
    return value(
        val,
        evidence=[embedded("Certificate number")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_99",
    type="money",
    mode="user_entry",
)
def schedule_crs_original_credit_amount_row_14(context):
    val = fact(
        context,
        "original_credit_amount.recapture_14",
        type="money",
        label="Original amount",
        description="Original amount",
    )
    return value(
        val,
        evidence=[embedded("Original amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_100",
    type="money",
    mode="user_entry",
)
def schedule_crs_revised_credit_amount_row_14(context):
    val = fact(
        context,
        "revised_credit_amount.recapture_14",
        type="money",
        label="Revised amount",
        description="Revised amount",
    )
    return value(
        val,
        evidence=[embedded("Revised amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_101",
    type="money",
    mode="user_entry",
)
def schedule_crs_credit_never_used_amount_row_14(context):
    val = fact(
        context,
        "credit_never_used_amount.recapture_14",
        type="money",
        label="Credit never used",
        description="Credit never used",
    )
    return value(
        val,
        evidence=[embedded("Credit never used")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_102",
    type="money",
    mode="calculated",
    provides="recapture_addition_to_excise_row_14",
)
def schedule_crs_addition_to_excise_row_14(context):
    original = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_99",
        type="money",
    )
    if original is None:
        return no_value(evidence=[embedded("Addition to excise")])
    revised = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_100",
        type="money",
        blank="zero",
    )
    never_used = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_101",
        type="money",
        blank="zero",
    )
    quote1 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "For each credit, show both the original amount of the credit and the revised amount; the difference between these is the reduction in the credit or\ntentative recapture.",
    )
    quote2 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "If any of the credit associated with the certificate number and/or tax year (as applicable) was never used, subtract that amount from the tentative\nrecapture and any portion of the reduction in credit that is not offset is added to the return as recapture tax.",
    )
    tentative = original - revised
    addition = tentative - never_used
    return value(max(dollars(0), addition), evidence=[quote1, quote2])


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_103",
    type="text",
    mode="user_entry",
)
def schedule_crs_credit_type_row_15(context):
    val = fact(
        context,
        "credit_type.recapture_15",
        type="text",
        label="Credit type",
        description="Credit type",
    )
    return value(
        val,
        evidence=[embedded("Credit type")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_104",
    type="date",
    mode="user_entry",
)
def schedule_crs_period_end_date_row_15(context):
    val = fact(
        context,
        "period_end_date.recapture_15",
        type="date",
        label="Period end date",
        description="Period end date (mm/dd/yyyy)",
    )
    return value(
        val,
        evidence=[embedded("Period end date")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_105",
    type="text",
    mode="user_entry",
)
def schedule_crs_certificate_number_row_15(context):
    val = fact(
        context,
        "certificate_number.recapture_15",
        type="text",
        label="Certificate number",
        description="Certificate number",
    )
    return value(
        val,
        evidence=[embedded("Certificate number")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_106",
    type="money",
    mode="user_entry",
)
def schedule_crs_original_credit_amount_row_15(context):
    val = fact(
        context,
        "original_credit_amount.recapture_15",
        type="money",
        label="Original amount",
        description="Original amount",
    )
    return value(
        val,
        evidence=[embedded("Original amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_107",
    type="money",
    mode="user_entry",
)
def schedule_crs_revised_credit_amount_row_15(context):
    val = fact(
        context,
        "revised_credit_amount.recapture_15",
        type="money",
        label="Revised amount",
        description="Revised amount",
    )
    return value(
        val,
        evidence=[embedded("Revised amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_108",
    type="money",
    mode="user_entry",
)
def schedule_crs_credit_never_used_amount_row_15(context):
    val = fact(
        context,
        "credit_never_used_amount.recapture_15",
        type="money",
        label="Credit never used",
        description="Credit never used",
    )
    return value(
        val,
        evidence=[embedded("Credit never used")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_109",
    type="money",
    mode="calculated",
    provides="recapture_addition_to_excise_row_15",
)
def schedule_crs_addition_to_excise_row_15(context):
    original = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_106",
        type="money",
    )
    if original is None:
        return no_value(evidence=[embedded("Addition to excise")])
    revised = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_107",
        type="money",
        blank="zero",
    )
    never_used = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_108",
        type="money",
        blank="zero",
    )
    quote1 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "For each credit, show both the original amount of the credit and the revised amount; the difference between these is the reduction in the credit or\ntentative recapture.",
    )
    quote2 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "If any of the credit associated with the certificate number and/or tax year (as applicable) was never used, subtract that amount from the tentative\nrecapture and any portion of the reduction in credit that is not offset is added to the return as recapture tax.",
    )
    tentative = original - revised
    addition = tentative - never_used
    return value(max(dollars(0), addition), evidence=[quote1, quote2])

@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_110",
    type="text",
    mode="user_entry",
)
def schedule_crs_credit_type_row_16(context):
    val = fact(
        context,
        "credit_type.recapture_16",
        type="text",
        label="Credit type",
        description="Credit type",
    )
    return value(
        val,
        evidence=[embedded("Credit type")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_111",
    type="date",
    mode="user_entry",
)
def schedule_crs_period_end_date_row_16(context):
    val = fact(
        context,
        "period_end_date.recapture_16",
        type="date",
        label="Period end date",
        description="Period end date (mm/dd/yyyy)",
    )
    return value(
        val,
        evidence=[embedded("Period end date")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_112",
    type="text",
    mode="user_entry",
)
def schedule_crs_certificate_number_row_16(context):
    val = fact(
        context,
        "certificate_number.recapture_16",
        type="text",
        label="Certificate number",
        description="Certificate number",
    )
    return value(
        val,
        evidence=[embedded("Certificate number")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_113",
    type="money",
    mode="user_entry",
)
def schedule_crs_original_credit_amount_row_16(context):
    val = fact(
        context,
        "original_credit_amount.recapture_16",
        type="money",
        label="Original amount",
        description="Original amount",
    )
    return value(
        val,
        evidence=[embedded("Original amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_114",
    type="money",
    mode="user_entry",
)
def schedule_crs_revised_credit_amount_row_16(context):
    val = fact(
        context,
        "revised_credit_amount.recapture_16",
        type="money",
        label="Revised amount",
        description="Revised amount",
    )
    return value(
        val,
        evidence=[embedded("Revised amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_115",
    type="money",
    mode="user_entry",
)
def schedule_crs_credit_never_used_amount_row_16(context):
    val = fact(
        context,
        "credit_never_used_amount.recapture_16",
        type="money",
        label="Credit never used",
        description="Credit never used",
    )
    return value(
        val,
        evidence=[embedded("Credit never used")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_116",
    type="money",
    mode="calculated",
    provides="recapture_addition_to_excise_row_16",
)
def schedule_crs_addition_to_excise_row_16(context):
    original = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_113",
        type="money",
    )
    if original is None:
        return no_value(evidence=[embedded("Addition to excise")])
    revised = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_114",
        type="money",
        blank="zero",
    )
    never_used = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_115",
        type="money",
        blank="zero",
    )
    quote1 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "For each credit, show both the original amount of the credit and the revised amount; the difference between these is the reduction in the credit or\ntentative recapture.",
    )
    quote2 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "If any of the credit associated with the certificate number and/or tax year (as applicable) was never used, subtract that amount from the tentative\nrecapture and any portion of the reduction in credit that is not offset is added to the return as recapture tax.",
    )
    tentative = original - revised
    addition = tentative - never_used
    return value(max(dollars(0), addition), evidence=[quote1, quote2])


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_117",
    type="text",
    mode="user_entry",
)
def schedule_crs_credit_type_row_17(context):
    val = fact(
        context,
        "credit_type.recapture_17",
        type="text",
        label="Credit type",
        description="Credit type",
    )
    return value(
        val,
        evidence=[embedded("Credit type")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_118",
    type="date",
    mode="user_entry",
)
def schedule_crs_period_end_date_row_17(context):
    val = fact(
        context,
        "period_end_date.recapture_17",
        type="date",
        label="Period end date",
        description="Period end date (mm/dd/yyyy)",
    )
    return value(
        val,
        evidence=[embedded("Period end date")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_119",
    type="text",
    mode="user_entry",
)
def schedule_crs_certificate_number_row_17(context):
    val = fact(
        context,
        "certificate_number.recapture_17",
        type="text",
        label="Certificate number",
        description="Certificate number",
    )
    return value(
        val,
        evidence=[embedded("Certificate number")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_120",
    type="money",
    mode="user_entry",
)
def schedule_crs_original_credit_amount_row_17(context):
    val = fact(
        context,
        "original_credit_amount.recapture_17",
        type="money",
        label="Original amount",
        description="Original amount",
    )
    return value(
        val,
        evidence=[embedded("Original amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_121",
    type="money",
    mode="user_entry",
)
def schedule_crs_revised_credit_amount_row_17(context):
    val = fact(
        context,
        "revised_credit_amount.recapture_17",
        type="money",
        label="Revised amount",
        description="Revised amount",
    )
    return value(
        val,
        evidence=[embedded("Revised amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_122",
    type="money",
    mode="user_entry",
)
def schedule_crs_credit_never_used_amount_row_17(context):
    val = fact(
        context,
        "credit_never_used_amount.recapture_17",
        type="money",
        label="Credit never used",
        description="Credit never used",
    )
    return value(
        val,
        evidence=[embedded("Credit never used")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_123",
    type="money",
    mode="calculated",
    provides="recapture_addition_to_excise_row_17",
)
def schedule_crs_addition_to_excise_row_17(context):
    original = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_120",
        type="money",
    )
    if original is None:
        return no_value(evidence=[embedded("Addition to excise")])
    revised = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_121",
        type="money",
        blank="zero",
    )
    never_used = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_122",
        type="money",
        blank="zero",
    )
    quote1 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "For each credit, show both the original amount of the credit and the revised amount; the difference between these is the reduction in the credit or\ntentative recapture.",
    )
    quote2 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "If any of the credit associated with the certificate number and/or tax year (as applicable) was never used, subtract that amount from the tentative\nrecapture and any portion of the reduction in credit that is not offset is added to the return as recapture tax.",
    )
    tentative = original - revised
    addition = tentative - never_used
    return value(max(dollars(0), addition), evidence=[quote1, quote2])


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_124",
    type="text",
    mode="user_entry",
)
def schedule_crs_credit_type_row_18(context):
    val = fact(
        context,
        "credit_type.recapture_18",
        type="text",
        label="Credit type",
        description="Credit type",
    )
    return value(
        val,
        evidence=[embedded("Credit type")],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_125",
    type="date",
    mode="user_entry",
)
def schedule_crs_period_end_date_row_18(context):
    val = fact(
        context,
        "period_end_date.recapture_18",
        type="date",
        label="Period end date",
        description="Period end date (mm/dd/yyyy)",
    )
    return value(
        val,
        evidence=[embedded("Period end date")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_126",
    type="text",
    mode="user_entry",
)
def schedule_crs_certificate_number_row_18(context):
    val = fact(
        context,
        "certificate_number.recapture_18",
        type="text",
        label="Certificate number",
        description="Certificate number",
    )
    return value(
        val,
        evidence=[embedded("Certificate number")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_127",
    type="money",
    mode="user_entry",
)
def schedule_crs_original_credit_amount_row_18(context):
    val = fact(
        context,
        "original_credit_amount.recapture_18",
        type="money",
        label="Original amount",
        description="Original amount",
    )
    return value(
        val,
        evidence=[embedded("Original amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_128",
    type="money",
    mode="user_entry",
)
def schedule_crs_revised_credit_amount_row_18(context):
    val = fact(
        context,
        "revised_credit_amount.recapture_18",
        type="money",
        label="Revised amount",
        description="Revised amount",
    )
    return value(
        val,
        evidence=[embedded("Revised amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_129",
    type="money",
    mode="user_entry",
)
def schedule_crs_credit_never_used_amount_row_18(context):
    val = fact(
        context,
        "credit_never_used_amount.recapture_18",
        type="money",
        label="Credit never used",
        description="Credit never used",
    )
    return value(
        val,
        evidence=[embedded("Credit never used")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_130",
    type="money",
    mode="calculated",
    provides="recapture_addition_to_excise_row_18",
)
def schedule_crs_addition_to_excise_row_18(context):
    original = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_127",
        type="money",
    )
    if original is None:
        return no_value(evidence=[embedded("Addition to excise")])
    revised = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_128",
        type="money",
        blank="zero",
    )
    never_used = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_129",
        type="money",
        blank="zero",
    )
    quote1 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "For each credit, show both the original amount of the credit and the revised amount; the difference between these is the reduction in the credit or\ntentative recapture.",
    )
    quote2 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "If any of the credit associated with the certificate number and/or tax year (as applicable) was never used, subtract that amount from the tentative\nrecapture and any portion of the reduction in credit that is not offset is added to the return as recapture tax.",
    )
    tentative = original - revised
    addition = tentative - never_used
    return value(max(dollars(0), addition), evidence=[quote1, quote2])


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_131",
    type="text",
    mode="user_entry",
)
def schedule_crs_credit_type_row_19(context):
    val = fact(
        context,
        "credit_type.recapture_19",
        type="text",
        label="Credit type",
        description="Credit type",
    )
    return value(
        val,
        evidence=[embedded("Credit type")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_132",
    type="date",
    mode="user_entry",
)
def schedule_crs_period_end_date_row_19(context):
    val = fact(
        context,
        "period_end_date.recapture_19",
        type="date",
        label="Period end date",
        description="Period end date (mm/dd/yyyy)",
    )
    return value(
        val,
        evidence=[embedded("Period end date")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_133",
    type="text",
    mode="user_entry",
)
def schedule_crs_certificate_number_row_19(context):
    val = fact(
        context,
        "certificate_number.recapture_19",
        type="text",
        label="Certificate number",
        description="Certificate number",
    )
    return value(
        val,
        evidence=[embedded("Certificate number")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_134",
    type="money",
    mode="user_entry",
)
def schedule_crs_original_credit_amount_row_19(context):
    val = fact(
        context,
        "original_credit_amount.recapture_19",
        type="money",
        label="Original amount",
        description="Original amount",
    )
    return value(
        val,
        evidence=[embedded("Original amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_135",
    type="money",
    mode="user_entry",
)
def schedule_crs_revised_credit_amount_row_19(context):
    val = fact(
        context,
        "revised_credit_amount.recapture_19",
        type="money",
        label="Revised amount",
        description="Revised amount",
    )
    return value(
        val,
        evidence=[embedded("Revised amount")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_136",
    type="money",
    mode="user_entry",
)
def schedule_crs_credit_never_used_amount_row_19(context):
    val = fact(
        context,
        "credit_never_used_amount.recapture_19",
        type="money",
        label="Credit never used",
        description="Credit never used",
    )
    return value(
        val,
        evidence=[embedded("Credit never used")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_crs.page_1.field_137",
    type="money",
    mode="calculated",
    provides="recapture_addition_to_excise_row_19",
)
def schedule_crs_addition_to_excise_row_19(context):
    original = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_134",
        type="money",
    )
    if original is None:
        return no_value(evidence=[embedded("Addition to excise")])
    revised = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_135",
        type="money",
        blank="zero",
    )
    never_used = field(
        context,
        "ma.source_documents.2025_schedule_crs.page_1.field_136",
        type="money",
        blank="zero",
    )
    quote1 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "For each credit, show both the original amount of the credit and the revised amount; the difference between these is the reduction in the credit or\ntentative recapture.",
    )
    quote2 = instruction(
        "ma.source_documents.2025_schedule_crs.section_0002",
        "If any of the credit associated with the certificate number and/or tax year (as applicable) was never used, subtract that amount from the tentative\nrecapture and any portion of the reduction in credit that is not offset is added to the return as recapture tax.",
    )
    tentative = original - revised
    addition = tentative - never_used
    return value(max(dollars(0), addition), evidence=[quote1, quote2])
