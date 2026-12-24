@field_rule(
    target="ny.source_documents.it203c_2025_fill_in.page_1.field_1",
    type="text",
    mode="user_entry",
)
def spouse_with_ny_source_income_name_entry(context):
    result = fact(
        context,
        "spouse_with_ny_source_income_name",
        type="text",
        label="Name of spouse with New York source income",
    )
    return value(result, evidence=[embedded("Name of spouse with New York source income")])


@field_rule(
    target="ny.source_documents.it203c_2025_fill_in.page_1.field_2",
    type="text",
    mode="user_entry",
)
def spouse_with_ny_source_income_ssn_entry(context):
    result = fact(
        context,
        "spouse_with_ny_source_income_ssn",
        type="text",
        label="Social Security number of spouse with New York source income",
    )
    return value(result, evidence=[embedded("Social Security number")])


@field_rule(
    target="ny.source_documents.it203c_2025_fill_in.page_1.field_3",
    type="text",
    mode="user_entry",
)
def spouse_with_no_ny_source_income_name_entry(context):
    result = fact(
        context,
        "spouse_with_no_ny_source_income_name",
        type="text",
        label="Name of spouse with no New York source income",
    )
    return value(result, evidence=[embedded("Name of spouse with no New York source income")])


@field_rule(
    target="ny.source_documents.it203c_2025_fill_in.page_1.field_4",
    type="text",
    mode="user_entry",
)
def spouse_with_no_ny_source_income_ssn_entry(context):
    result = fact(
        context,
        "spouse_with_no_ny_source_income_ssn",
        type="text",
        label="Social Security number of spouse with no New York source income",
    )
    return value(result, evidence=[embedded("Social Security number")])


@field_rule(
    target="ny.source_documents.it203c_2025_fill_in.page_1.field_5",
    type="text",
    mode="user_entry",
)
def it203c_tax_year(context):
    result = fact(
        context,
        "tax_year",
        type="text",
        label="Tax year",
    )
    return value(result, evidence=[embedded("Tax year:")])

@field_rule(
    target="ny.source_documents.it203c_2025_fill_in.page_1.field_6",
    type="date",
    mode="user_entry",
)
def certification_date_entry(context):
    result = fact(
        context,
        "certification_date",
        type="date",
        label="Date",
    )
    return value(result, evidence=[embedded("Date")])
