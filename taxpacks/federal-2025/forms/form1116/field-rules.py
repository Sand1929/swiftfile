@field_rule(
    target="federal.source_documents.f1116.page_1.field_1",
    type="text",
    mode="user_entry"
)
def taxpayer_name_f1116(context):
    name = fact(context, "taxpayer_name", type="text", label="Name")
    return value(name, evidence=[embedded("Name")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_2",
    type="text",
    mode="user_entry"
)
def taxpayer_id_f1116(context):
    ident_number = fact(
        context,
        "taxpayer_id",
        type="text",
        label="Identifying number as shown on page 1 of your tax return"
    )
    return value(ident_number, evidence=[embedded("Identifying number as shown on page 1 of your tax return")])

@field_rule(
    target="federal.source_documents.f1116.page_1.field_3",
    type="choice",
    mode="choice"
)
def income_category_section_951a(context):
    category = choice(
        context,
        "income_category",
        label="Categories of Income",
        options={
            "foreign_branch": "Foreign branch category income",
            "general_category": "General category income",
            "lump_sum_distributions": "Lump-sum distributions",
            "passive_category": "Passive category income",
            "resourced_by_treaty": "Certain income re-sourced by treaty",
            "section_901j": "Section 901(j) income",
            "section_951a": "Section 951A category income",
        }
    )
    text_quote = embedded("Section 951A category income")
    if category == "section_951a":
        return value("section_951a", evidence=[text_quote])
    return no_value(evidence=[text_quote])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_4",
    type="choice",
    mode="choice"
)
def income_category_foreign_branch(context):
    category = choice(
        context,
        "income_category",
        label="Categories of Income",
        options={
            "foreign_branch": "Foreign branch category income",
            "general_category": "General category income",
            "lump_sum_distributions": "Lump-sum distributions",
            "passive_category": "Passive category income",
            "resourced_by_treaty": "Certain income re-sourced by treaty",
            "section_901j": "Section 901(j) income",
            "section_951a": "Section 951A category income",
        }
    )
    text_quote = embedded("Foreign branch category income")
    if category == "foreign_branch":
        return value("foreign_branch", evidence=[text_quote])
    return no_value(evidence=[text_quote])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_5",
    type="choice",
    mode="choice"
)
def income_category_passive_category(context):
    category = choice(
        context,
        "income_category",
        label="Categories of Income",
        options={
            "foreign_branch": "Foreign branch category income",
            "general_category": "General category income",
            "lump_sum_distributions": "Lump-sum distributions",
            "passive_category": "Passive category income",
            "resourced_by_treaty": "Certain income re-sourced by treaty",
            "section_901j": "Section 901(j) income",
            "section_951a": "Section 951A category income",
        }
    )
    text_quote = embedded("Passive category income")
    if category == "passive_category":
        return value("passive_category", evidence=[text_quote])
    return no_value(evidence=[text_quote])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_6",
    type="choice",
    mode="choice"
)
def income_category_general_category(context):
    category = choice(
        context,
        "income_category",
        label="Categories of Income",
        options={
            "foreign_branch": "Foreign branch category income",
            "general_category": "General category income",
            "lump_sum_distributions": "Lump-sum distributions",
            "passive_category": "Passive category income",
            "resourced_by_treaty": "Certain income re-sourced by treaty",
            "section_901j": "Section 901(j) income",
            "section_951a": "Section 951A category income",
        }
    )
    text_quote = embedded("General category income")
    if category == "general_category":
        return value("general_category", evidence=[text_quote])
    return no_value(evidence=[text_quote])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_7",
    type="choice",
    mode="choice"
)
def income_category_section_901j(context):
    category = choice(
        context,
        "income_category",
        label="Categories of Income",
        options={
            "foreign_branch": "Foreign branch category income",
            "general_category": "General category income",
            "lump_sum_distributions": "Lump-sum distributions",
            "passive_category": "Passive category income",
            "resourced_by_treaty": "Certain income re-sourced by treaty",
            "section_901j": "Section 901(j) income",
            "section_951a": "Section 951A category income",
        }
    )
    text_quote = embedded("Section 901(j) income")
    if category == "section_901j":
        return value("section_901j", evidence=[text_quote])
    return no_value(evidence=[text_quote])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_8",
    type="choice",
    mode="choice"
)
def income_category_resourced_by_treaty(context):
    category = choice(
        context,
        "income_category",
        label="Categories of Income",
        options={
            "foreign_branch": "Foreign branch category income",
            "general_category": "General category income",
            "lump_sum_distributions": "Lump-sum distributions",
            "passive_category": "Passive category income",
            "resourced_by_treaty": "Certain income re-sourced by treaty",
            "section_901j": "Section 901(j) income",
            "section_951a": "Section 951A category income",
        }
    )
    text_quote = embedded("Certain income re-sourced by treaty")
    if category == "resourced_by_treaty":
        return value("resourced_by_treaty", evidence=[text_quote])
    return no_value(evidence=[text_quote])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_9",
    type="choice",
    mode="choice"
)
def income_category_lump_sum_distributions(context):
    category = choice(
        context,
        "income_category",
        label="Categories of Income",
        options={
            "foreign_branch": "Foreign branch category income",
            "general_category": "General category income",
            "lump_sum_distributions": "Lump-sum distributions",
            "passive_category": "Passive category income",
            "resourced_by_treaty": "Certain income re-sourced by treaty",
            "section_901j": "Section 901(j) income",
            "section_951a": "Section 951A category income",
        }
    )
    text_quote = embedded("Lump-sum distributions")
    if category == "lump_sum_distributions":
        return value("lump_sum_distributions", evidence=[text_quote])
    return no_value(evidence=[text_quote])

@field_rule(
    target="federal.source_documents.f1116.page_1.field_10",
    type="text",
    mode="user_entry",
)
def resident_country_f1116(context):
    country = fact(
        context,
        "resident_country",
        type="text",
        label="Resident of (name of country)",
    )
    return value(country, evidence=[embedded("Resident of (name of country)")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_11",
    type="text",
    mode="user_entry",
)
def foreign_country_name_column_a(context):
    country = fact(
        context,
        "foreign_country_name.column_a",
        type="text",
        label="Enter the name of the foreign country or U.S. territory",
    )
    return value(
        country,
        evidence=[
            embedded("Enter the name of the foreign country or U.S. territory")
        ],
    )


@field_rule(
    target="federal.source_documents.f1116.page_1.field_12",
    type="text",
    mode="user_entry",
)
def foreign_country_name_column_b(context):
    country = fact(
        context,
        "foreign_country_name.column_b",
        type="text",
        label="Enter the name of the foreign country or U.S. territory",
    )
    return value(
        country,
        evidence=[
            embedded("Enter the name of the foreign country or U.S. territory")
        ],
    )


@field_rule(
    target="federal.source_documents.f1116.page_1.field_13",
    type="text",
    mode="user_entry",
)
def foreign_country_name_column_c(context):
    country = fact(
        context,
        "foreign_country_name.column_c",
        type="text",
        label="Enter the name of the foreign country or U.S. territory",
    )
    return value(
        country,
        evidence=[
            embedded("Enter the name of the foreign country or U.S. territory")
        ],
    )

@field_rule(
    target="federal.source_documents.f1116.page_1.field_14",
    type="text",
    mode="user_entry"
)
def gross_foreign_income_description(context):
    desc = fact(
        context,
        "gross_foreign_income_description",
        type="text",
        label="Gross income from sources within country shown above and of the type checked above (description)"
    )
    return value(desc, evidence=[embedded("Gross income from sources within country shown")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_15",
    type="money",
    mode="user_entry"
)
def gross_foreign_income_column_a(context):
    amt = fact(
        context,
        "gross_foreign_income.column_a",
        type="money",
        label="Gross income from sources within country shown above and of the type checked above"
    )
    return value(amt, evidence=[embedded("Gross income from sources within country shown")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_16",
    type="money",
    mode="user_entry"
)
def gross_foreign_income_column_b(context):
    amt = fact(
        context,
        "gross_foreign_income.column_b",
        type="money",
        label="Gross income from sources within country shown above and of the type checked above"
    )
    return value(amt, evidence=[embedded("Gross income from sources within country shown")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_17",
    type="money",
    mode="user_entry"
)
def gross_foreign_income_column_c(context):
    amt = fact(
        context,
        "gross_foreign_income.column_c",
        type="money",
        label="Gross income from sources within country shown above and of the type checked above"
    )
    return value(amt, evidence=[embedded("Gross income from sources within country shown")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_18",
    type="money",
    mode="calculated",
    provides="gross_foreign_income_total"
)
def gross_foreign_income_total(context):
    col_a = field(context, "federal.source_documents.f1116.page_1.field_15", type="money", blank="zero")
    col_b = field(context, "federal.source_documents.f1116.page_1.field_16", type="money", blank="zero")
    col_c = field(context, "federal.source_documents.f1116.page_1.field_17", type="money", blank="zero")
    return value(col_a + col_b + col_c, evidence=[embedded("(Add cols. A, B, and C.)")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_19",
    type="boolean",
    mode="user_entry"
)
def alternative_basis_employee_compensation_indicator(context):
    indicator = fact(
        context,
        "alternative_basis_employee_compensation_indicator",
        type="boolean",
        label="Check if line 1a is compensation for personal services as an employee, your total compensation from all sources is $250,000 or more, and you used an alternative basis to determine its source."
    )
    return value(indicator, evidence=[embedded("used an alternative basis to determine its source.")])

@field_rule(
    target="federal.source_documents.f1116.page_1.field_20",
    type="money",
    mode="user_entry"
)
def definitely_related_expenses_country_a(context):
    amt = fact(
        context,
        "definitely_related_expenses.foreign_country_a",
        type="money",
        label="Expenses definitely related to the income on line 1a (attach statement)"
    )
    return value(amt, evidence=[embedded("Expenses definitely related to the income on line")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_21",
    type="money",
    mode="user_entry"
)
def definitely_related_expenses_country_b(context):
    amt = fact(
        context,
        "definitely_related_expenses.foreign_country_b",
        type="money",
        label="Expenses definitely related to the income on line 1a (attach statement)"
    )
    return value(amt, evidence=[embedded("Expenses definitely related to the income on line")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_22",
    type="money",
    mode="user_entry"
)
def definitely_related_expenses_country_c(context):
    amt = fact(
        context,
        "definitely_related_expenses.foreign_country_c",
        type="money",
        label="Expenses definitely related to the income on line 1a (attach statement)"
    )
    return value(amt, evidence=[embedded("Expenses definitely related to the income on line")])

@field_rule(
    target="federal.source_documents.f1116.page_1.field_23",
    type="money",
    mode="calculated",
    provides="certain_itemized_deductions_or_standard_deduction_country_a"
)
def certain_itemized_or_standard_deduction_country_a(context):
    include_quote = instruction("federal.source_documents.i1116.section_0058", "Line 3a. Include the following itemized deductions (from Schedule A (Form 1040)) on line 3a.")
    medical_quote = instruction("federal.source_documents.i1116.section_0058", "Medical expenses (line 4).")
    sales_quote = instruction("federal.source_documents.i1116.section_0058", "General sales taxes.")
    real_estate_quote = instruction("federal.source_documents.i1116.section_0058", "Real estate taxes for your home.")
    property_quote = instruction("federal.source_documents.i1116.section_0058", "State and local personal property taxes.")
    standard_quote = instruction("federal.source_documents.i1116.section_0058", "If you don’t itemize deductions, enter your standard")
    category = choice(context, 'income_category', label='Categories of Income', options={'foreign_branch': 'Foreign branch category income', 'general_category': 'General category income', 'lump_sum_distributions': 'Lump-sum distributions', 'passive_category': 'Passive category income', 'resourced_by_treaty': 'Certain income re-sourced by treaty', 'section_901j': 'Section 901(j) income', 'section_951a': 'Section 951A category income'})
    if category == 'lump_sum_distributions':
        return no_value(evidence=[include_quote])
    country = field(context, "federal.source_documents.f1116.page_1.field_11", type="text")
    inc_1a = field(context, "federal.source_documents.f1116.page_1.field_15", type="money")
    inc_3d = field(context, "federal.source_documents.f1116.page_1.field_32", type="money")
    if (country is None or country == "") and inc_1a is None and inc_3d is None:
        return no_value(evidence=[include_quote])
    line_12e = semantic_value(context, "standard_deduction_or_itemized_deductions", type="money")
    schedule_a_total = semantic_value(context, "total_itemized_deductions", type="money", blank="zero")
    if line_12e is None:
        return no_value(evidence=[include_quote, standard_quote])
    if schedule_a_total > 0 and schedule_a_total == line_12e:
        medical = semantic_value(context, "deductible_medical_and_dental_expenses", type="money", blank="zero")
        salt_cap = semantic_value(context, "allowable_salt_deduction", type="money", blank="zero")
        taxes = fact(
            context,
            "form1116_line_3a_schedule_a_sales_real_estate_personal_property_taxes",
            type="money",
            label="General sales, home real estate, and personal property taxes on Schedule A",
            description="Total of general sales taxes, real estate taxes for your home, and state and local personal property taxes included on Schedule A (Form 1040), line 5 (total state and local taxes on Form 1116 lines 2 and 3a cannot exceed Schedule A, line 5e). Do not include state and local income taxes."
        ) or dollars(0)
        return value(medical + min(taxes, salt_cap), evidence=[include_quote, medical_quote, sales_quote, real_estate_quote, property_quote])
    return value(line_12e, evidence=[standard_quote])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_24",
    type="money",
    mode="calculated",
    provides="certain_itemized_deductions_or_standard_deduction_country_b"
)
def certain_itemized_or_standard_deduction_country_b(context):
    include_quote = instruction("federal.source_documents.i1116.section_0058", "Line 3a. Include the following itemized deductions (from Schedule A (Form 1040)) on line 3a.")
    medical_quote = instruction("federal.source_documents.i1116.section_0058", "Medical expenses (line 4).")
    sales_quote = instruction("federal.source_documents.i1116.section_0058", "General sales taxes.")
    real_estate_quote = instruction("federal.source_documents.i1116.section_0058", "Real estate taxes for your home.")
    property_quote = instruction("federal.source_documents.i1116.section_0058", "State and local personal property taxes.")
    standard_quote = instruction("federal.source_documents.i1116.section_0058", "If you don’t itemize deductions, enter your standard")
    category = choice(context, 'income_category', label='Categories of Income', options={'foreign_branch': 'Foreign branch category income', 'general_category': 'General category income', 'lump_sum_distributions': 'Lump-sum distributions', 'passive_category': 'Passive category income', 'resourced_by_treaty': 'Certain income re-sourced by treaty', 'section_901j': 'Section 901(j) income', 'section_951a': 'Section 951A category income'})
    if category == 'lump_sum_distributions':
        return no_value(evidence=[include_quote])
    country = field(context, "federal.source_documents.f1116.page_1.field_12", type="text")
    inc_1a = field(context, "federal.source_documents.f1116.page_1.field_16", type="money")
    inc_3d = field(context, "federal.source_documents.f1116.page_1.field_33", type="money")
    if (country is None or country == "") and inc_1a is None and inc_3d is None:
        return no_value(evidence=[include_quote])
    line_12e = semantic_value(context, "standard_deduction_or_itemized_deductions", type="money")
    schedule_a_total = semantic_value(context, "total_itemized_deductions", type="money", blank="zero")
    if line_12e is None:
        return no_value(evidence=[include_quote, standard_quote])
    if schedule_a_total > 0 and schedule_a_total == line_12e:
        medical = semantic_value(context, "deductible_medical_and_dental_expenses", type="money", blank="zero")
        salt_cap = semantic_value(context, "allowable_salt_deduction", type="money", blank="zero")
        taxes = fact(
            context,
            "form1116_line_3a_schedule_a_sales_real_estate_personal_property_taxes",
            type="money",
            label="General sales, home real estate, and personal property taxes on Schedule A",
            description="Total of general sales taxes, real estate taxes for your home, and state and local personal property taxes included on Schedule A (Form 1040), line 5 (total state and local taxes on Form 1116 lines 2 and 3a cannot exceed Schedule A, line 5e). Do not include state and local income taxes."
        ) or dollars(0)
        return value(medical + min(taxes, salt_cap), evidence=[include_quote, medical_quote, sales_quote, real_estate_quote, property_quote])
    return value(line_12e, evidence=[standard_quote])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_25",
    type="money",
    mode="calculated",
    provides="certain_itemized_deductions_or_standard_deduction_country_c"
)
def certain_itemized_or_standard_deduction_country_c(context):
    include_quote = instruction("federal.source_documents.i1116.section_0058", "Line 3a. Include the following itemized deductions (from Schedule A (Form 1040)) on line 3a.")
    medical_quote = instruction("federal.source_documents.i1116.section_0058", "Medical expenses (line 4).")
    sales_quote = instruction("federal.source_documents.i1116.section_0058", "General sales taxes.")
    real_estate_quote = instruction("federal.source_documents.i1116.section_0058", "Real estate taxes for your home.")
    property_quote = instruction("federal.source_documents.i1116.section_0058", "State and local personal property taxes.")
    standard_quote = instruction("federal.source_documents.i1116.section_0058", "If you don’t itemize deductions, enter your standard")
    category = choice(context, 'income_category', label='Categories of Income', options={'foreign_branch': 'Foreign branch category income', 'general_category': 'General category income', 'lump_sum_distributions': 'Lump-sum distributions', 'passive_category': 'Passive category income', 'resourced_by_treaty': 'Certain income re-sourced by treaty', 'section_901j': 'Section 901(j) income', 'section_951a': 'Section 951A category income'})
    if category == 'lump_sum_distributions':
        return no_value(evidence=[include_quote])
    country = field(context, "federal.source_documents.f1116.page_1.field_13", type="text")
    inc_1a = field(context, "federal.source_documents.f1116.page_1.field_17", type="money")
    inc_3d = field(context, "federal.source_documents.f1116.page_1.field_34", type="money")
    if (country is None or country == "") and inc_1a is None and inc_3d is None:
        return no_value(evidence=[include_quote])
    line_12e = semantic_value(context, "standard_deduction_or_itemized_deductions", type="money")
    schedule_a_total = semantic_value(context, "total_itemized_deductions", type="money", blank="zero")
    if line_12e is None:
        return no_value(evidence=[include_quote, standard_quote])
    if schedule_a_total > 0 and schedule_a_total == line_12e:
        medical = semantic_value(context, "deductible_medical_and_dental_expenses", type="money", blank="zero")
        salt_cap = semantic_value(context, "allowable_salt_deduction", type="money", blank="zero")
        taxes = fact(
            context,
            "form1116_line_3a_schedule_a_sales_real_estate_personal_property_taxes",
            type="money",
            label="General sales, home real estate, and personal property taxes on Schedule A",
            description="Total of general sales taxes, real estate taxes for your home, and state and local personal property taxes included on Schedule A (Form 1040), line 5 (total state and local taxes on Form 1116 lines 2 and 3a cannot exceed Schedule A, line 5e). Do not include state and local income taxes."
        ) or dollars(0)
        return value(medical + min(taxes, salt_cap), evidence=[include_quote, medical_quote, sales_quote, real_estate_quote, property_quote])
    return value(line_12e, evidence=[standard_quote])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_26",
    type="money",
    mode="user_entry"
)
def other_deductions_not_definitely_related_country_a(context):
    amt = fact(
        context,
        "other_deductions_not_definitely_related.country_a",
        type="money",
        label="Other deductions (attach statement)",
        description="Other deductions that don’t definitely relate to any specific type of income, such as Schedule 1 adjustments to income (column A)."
    )
    return value(amt, evidence=[embedded("b Other deductions (attach statement)")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_27",
    type="money",
    mode="user_entry"
)
def other_deductions_not_definitely_related_country_b(context):
    amt = fact(
        context,
        "other_deductions_not_definitely_related.country_b",
        type="money",
        label="Other deductions (attach statement)",
        description="Other deductions that don’t definitely relate to any specific type of income, such as Schedule 1 adjustments to income (column B)."
    )
    return value(amt, evidence=[embedded("b Other deductions (attach statement)")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_28",
    type="money",
    mode="user_entry"
)
def other_deductions_not_definitely_related_country_c(context):
    amt = fact(
        context,
        "other_deductions_not_definitely_related.country_c",
        type="money",
        label="Other deductions (attach statement)",
        description="Other deductions that don’t definitely relate to any specific type of income, such as Schedule 1 adjustments to income (column C)."
    )
    return value(amt, evidence=[embedded("b Other deductions (attach statement)")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_29",
    type="money",
    mode="calculated",
    provides="total_deductions_not_definitely_related_country_a"
)
def total_deductions_not_definitely_related_country_a(context):
    ev = [embedded("c Add lines 3a and 3b")]
    line_3a = field(context, "federal.source_documents.f1116.page_1.field_23", type="money")
    line_3b = field(context, "federal.source_documents.f1116.page_1.field_26", type="money")
    if line_3a is None and line_3b is None:
        return no_value(evidence=ev)
    return value((line_3a if line_3a is not None else dollars(0)) + (line_3b if line_3b is not None else dollars(0)), evidence=ev)


@field_rule(
    target="federal.source_documents.f1116.page_1.field_30",
    type="money",
    mode="calculated",
    provides="total_deductions_not_definitely_related_country_b"
)
def total_deductions_not_definitely_related_country_b(context):
    ev = [embedded("c Add lines 3a and 3b")]
    line_3a = field(context, "federal.source_documents.f1116.page_1.field_24", type="money")
    line_3b = field(context, "federal.source_documents.f1116.page_1.field_27", type="money")
    if line_3a is None and line_3b is None:
        return no_value(evidence=ev)
    return value((line_3a if line_3a is not None else dollars(0)) + (line_3b if line_3b is not None else dollars(0)), evidence=ev)


@field_rule(
    target="federal.source_documents.f1116.page_1.field_31",
    type="money",
    mode="calculated",
    provides="total_deductions_not_definitely_related_country_c"
)
def total_deductions_not_definitely_related_country_c(context):
    ev = [embedded("c Add lines 3a and 3b")]
    line_3a = field(context, "federal.source_documents.f1116.page_1.field_25", type="money")
    line_3b = field(context, "federal.source_documents.f1116.page_1.field_28", type="money")
    if line_3a is None and line_3b is None:
        return no_value(evidence=ev)
    return value((line_3a if line_3a is not None else dollars(0)) + (line_3b if line_3b is not None else dollars(0)), evidence=ev)


@field_rule(
    target="federal.source_documents.f1116.page_1.field_32",
    type="money",
    mode="user_entry"
)
def gross_foreign_source_income_country_a(context):
    amt = fact(
        context,
        "gross_foreign_source_income.country_a",
        type="money",
        label="Gross foreign source income (see instructions)",
        description="Gross foreign source income from the checked category for the column A country, including excluded foreign earned income."
    )
    return value(amt, evidence=[
        embedded("d Gross foreign source income (see instructions)"),
        instruction("federal.source_documents.i1116.section_0059", "Line 3d. Enter your gross foreign source income from the"),
    ])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_33",
    type="money",
    mode="user_entry"
)
def gross_foreign_source_income_country_b(context):
    amt = fact(
        context,
        "gross_foreign_source_income.country_b",
        type="money",
        label="Gross foreign source income (see instructions)",
        description="Gross foreign source income from the checked category for the column B country, including excluded foreign earned income."
    )
    return value(amt, evidence=[
        embedded("d Gross foreign source income (see instructions)"),
        instruction("federal.source_documents.i1116.section_0059", "Line 3d. Enter your gross foreign source income from the"),
    ])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_34",
    type="money",
    mode="user_entry"
)
def gross_foreign_source_income_country_c(context):
    amt = fact(
        context,
        "gross_foreign_source_income.country_c",
        type="money",
        label="Gross foreign source income (see instructions)",
        description="Gross foreign source income from the checked category for the column C country, including excluded foreign earned income."
    )
    return value(amt, evidence=[
        embedded("d Gross foreign source income (see instructions)"),
        instruction("federal.source_documents.i1116.section_0059", "Line 3d. Enter your gross foreign source income from the"),
    ])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_35",
    type="money",
    mode="user_entry"
)
def gross_income_all_sources_country_a(context):
    amt = fact(
        context,
        "gross_income_all_sources.country_a",
        type="money",
        label="Gross income from all sources (see instructions)",
        description="Gross income from all sources and all categories, both U.S. and foreign (column A)."
    )
    return value(amt, evidence=[
        embedded("e Gross income from all sources (see instructions)"),
        instruction("federal.source_documents.i1116.section_0059", "Line 3e. Enter on line 3e in each column your gross income"),
    ])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_36",
    type="money",
    mode="user_entry"
)
def gross_income_all_sources_country_b(context):
    amt = fact(
        context,
        "gross_income_all_sources.country_b",
        type="money",
        label="Gross income from all sources (see instructions)",
        description="Gross income from all sources and all categories, both U.S. and foreign (column B)."
    )
    return value(amt, evidence=[
        embedded("e Gross income from all sources (see instructions)"),
        instruction("federal.source_documents.i1116.section_0059", "Line 3e. Enter on line 3e in each column your gross income"),
    ])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_37",
    type="money",
    mode="user_entry"
)
def gross_income_all_sources_country_c(context):
    amt = fact(
        context,
        "gross_income_all_sources.country_c",
        type="money",
        label="Gross income from all sources (see instructions)",
        description="Gross income from all sources and all categories, both U.S. and foreign (column C)."
    )
    return value(amt, evidence=[
        embedded("e Gross income from all sources (see instructions)"),
        instruction("federal.source_documents.i1116.section_0059", "Line 3e. Enter on line 3e in each column your gross income"),
    ])

@field_rule(
    target="federal.source_documents.f1116.page_1.field_38",
    type="rate",
    mode="calculated",
    provides="foreign_income_ratio_country_a"
)
def foreign_income_ratio_country_a(context):
    line_3d = field(context, "federal.source_documents.f1116.page_1.field_32", type="money", blank="zero")
    line_3e = field(context, "federal.source_documents.f1116.page_1.field_35", type="money")
    source = instruction(
        "federal.source_documents.i1116.section_0060",
        "Divide line 3d by line 3e and round off the result to at least four decimal places (for example, if your result is 0.8756782, round off to 0.8757, not to 0.876 or 0.88). Enter the result, but don’t enter more than “1.”"
    )
    if line_3e is None or line_3e == 0:
        return no_value(evidence=[source])
    ratio = line_3d / line_3e
    if ratio > 1:
        return value(1, evidence=[source])
    return value(ratio, evidence=[source])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_39",
    type="rate",
    mode="calculated",
    provides="foreign_income_ratio_country_b"
)
def foreign_income_ratio_country_b(context):
    line_3d = field(context, "federal.source_documents.f1116.page_1.field_33", type="money", blank="zero")
    line_3e = field(context, "federal.source_documents.f1116.page_1.field_36", type="money")
    source = instruction(
        "federal.source_documents.i1116.section_0060",
        "Divide line 3d by line 3e and round off the result to at least four decimal places (for example, if your result is 0.8756782, round off to 0.8757, not to 0.876 or 0.88). Enter the result, but don’t enter more than “1.”"
    )
    if line_3e is None or line_3e == 0:
        return no_value(evidence=[source])
    ratio = line_3d / line_3e
    if ratio > 1:
        return value(1, evidence=[source])
    return value(ratio, evidence=[source])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_40",
    type="rate",
    mode="calculated",
    provides="foreign_income_ratio_country_c"
)
def foreign_income_ratio_country_c(context):
    line_3d = field(context, "federal.source_documents.f1116.page_1.field_34", type="money", blank="zero")
    line_3e = field(context, "federal.source_documents.f1116.page_1.field_37", type="money")
    source = instruction(
        "federal.source_documents.i1116.section_0060",
        "Divide line 3d by line 3e and round off the result to at least four decimal places (for example, if your result is 0.8756782, round off to 0.8757, not to 0.876 or 0.88). Enter the result, but don’t enter more than “1.”"
    )
    if line_3e is None or line_3e == 0:
        return no_value(evidence=[source])
    ratio = line_3d / line_3e
    if ratio > 1:
        return value(1, evidence=[source])
    return value(ratio, evidence=[source])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_41",
    type="money",
    mode="calculated",
    provides="pro_rata_other_deductions_country_a"
)
def pro_rata_other_deductions_country_a(context):
    line_3c = field(context, "federal.source_documents.f1116.page_1.field_29", type="money", blank="zero")
    line_3f = field(context, "federal.source_documents.f1116.page_1.field_38", type="rate")
    source = embedded("g Multiply line 3c by line 3f")
    if line_3f is None:
        return no_value(evidence=[source])
    return value(round_cents(line_3c * line_3f), evidence=[source])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_42",
    type="money",
    mode="calculated",
    provides="pro_rata_other_deductions_country_b"
)
def pro_rata_other_deductions_country_b(context):
    line_3c = field(context, "federal.source_documents.f1116.page_1.field_30", type="money", blank="zero")
    line_3f = field(context, "federal.source_documents.f1116.page_1.field_39", type="rate")
    source = embedded("g Multiply line 3c by line 3f")
    if line_3f is None:
        return no_value(evidence=[source])
    return value(round_cents(line_3c * line_3f), evidence=[source])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_43",
    type="money",
    mode="calculated",
    provides="pro_rata_other_deductions_country_c"
)
def pro_rata_other_deductions_country_c(context):
    line_3c = field(context, "federal.source_documents.f1116.page_1.field_31", type="money", blank="zero")
    line_3f = field(context, "federal.source_documents.f1116.page_1.field_40", type="rate")
    source = embedded("g Multiply line 3c by line 3f")
    if line_3f is None:
        return no_value(evidence=[source])
    return value(round_cents(line_3c * line_3f), evidence=[source])

@field_rule(
    target="federal.source_documents.f1116.page_1.field_44",
    type="money",
    mode="calculated",
    provides="pro_rata_home_mortgage_interest_country_a"
)
def pro_rata_home_mortgage_interest_country_a(context):
    use_ws = instruction("federal.source_documents.i1116.section_0061", "Use the Worksheet for Home Mortgage Interest to figure the amount")
    ws1 = instruction("federal.source_documents.i1116.section_0065", "Enter gross foreign source income* of the type shown on Form 1116.")
    ws2 = instruction("federal.source_documents.i1116.section_0065", "Enter gross income from all sources. Don’t enter income excluded on Form 2555")
    ws3 = instruction("federal.source_documents.i1116.section_0065", "Divide line 1 by line 2 and enter the result as a decimal (rounded to at least four")
    ws4 = instruction("federal.source_documents.i1116.section_0065", "Enter deductible home mortgage interest (from line 8e of Schedule A (Form 1040))")
    ws5 = instruction("federal.source_documents.i1116.section_0065", "Multiply line 4 by line 3. Enter the result here and on the appropriate Form 1116,")
    no_itemize = instruction("federal.source_documents.i1116.section_0058", "If you don’t itemize deductions, enter your standard")
    category = choice(context, 'income_category', label='Categories of Income', options={'foreign_branch': 'Foreign branch category income', 'general_category': 'General category income', 'lump_sum_distributions': 'Lump-sum distributions', 'passive_category': 'Passive category income', 'resourced_by_treaty': 'Certain income re-sourced by treaty', 'section_901j': 'Section 901(j) income', 'section_951a': 'Section 951A category income'})
    if category == 'lump_sum_distributions':
        return no_value(evidence=[use_ws])
    line_3d = field(context, "federal.source_documents.f1116.page_1.field_32", type="money")
    line_3e = field(context, "federal.source_documents.f1116.page_1.field_35", type="money")
    if line_3d is None or line_3d <= dollars(0) or line_3e is None or line_3e <= dollars(0):
        return no_value(evidence=[use_ws])
    line_12e = semantic_value(context, "standard_deduction_or_itemized_deductions", type="money")
    schedule_a_total = semantic_value(context, "total_itemized_deductions", type="money", blank="zero")
    if line_12e is None or schedule_a_total <= 0 or schedule_a_total != line_12e:
        return value(dollars(0), evidence=[use_ws, no_itemize])
    interest = semantic_value(context, "total_home_mortgage_interest_and_points", type="money", blank="zero")
    if interest <= dollars(0):
        return value(dollars(0), evidence=[use_ws, ws4])
    sum_3d = (
        line_3d
        + field(context, "federal.source_documents.f1116.page_1.field_33", type="money", blank="zero")
        + field(context, "federal.source_documents.f1116.page_1.field_34", type="money", blank="zero")
    )
    if sum_3d <= dollars(5000):
        alloc_us = election(
            context,
            "form1116_gross_foreign_income_5000_or_less_allocate_interest_to_us",
            label="Is your total gross foreign source income from all categories and countries (including Form 2555 excluded income) $5,000 or less and do you choose to allocate all interest expense to U.S. source income?",
        )
        if alloc_us:
            return value(dollars(0), evidence=[use_ws])
    excluded_col = fact(
        context,
        "form1116_line_4a_form_2555_excluded_income.column_a",
        type="money",
        label="Form 2555 excluded income included in column A income",
        description="Foreign earned income excluded on Form 2555 that is included in Form 1116 line 3d for column A (enter 0 if none)."
    ) or dollars(0)
    excluded_all = fact(
        context,
        "form1116_line_4a_total_form_2555_excluded_income_all_sources",
        type="money",
        label="Total Form 2555 excluded income from all sources and categories included in line 3e",
    ) or dollars(0)
    ws_line_1 = max(dollars(0), line_3d - excluded_col)
    ws_line_2 = line_3e - excluded_all
    if ws_line_2 <= dollars(0):
        return no_value(evidence=[use_ws, ws2, ws3])
    ratio = min(1.0, ws_line_1 / ws_line_2)
    return value(round_cents(interest * ratio), evidence=[use_ws, ws1, ws2, ws3, ws4, ws5])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_45",
    type="money",
    mode="calculated",
    provides="pro_rata_home_mortgage_interest_country_b"
)
def pro_rata_home_mortgage_interest_country_b(context):
    use_ws = instruction("federal.source_documents.i1116.section_0061", "Use the Worksheet for Home Mortgage Interest to figure the amount")
    ws1 = instruction("federal.source_documents.i1116.section_0065", "Enter gross foreign source income* of the type shown on Form 1116.")
    ws2 = instruction("federal.source_documents.i1116.section_0065", "Enter gross income from all sources. Don’t enter income excluded on Form 2555")
    ws3 = instruction("federal.source_documents.i1116.section_0065", "Divide line 1 by line 2 and enter the result as a decimal (rounded to at least four")
    ws4 = instruction("federal.source_documents.i1116.section_0065", "Enter deductible home mortgage interest (from line 8e of Schedule A (Form 1040))")
    ws5 = instruction("federal.source_documents.i1116.section_0065", "Multiply line 4 by line 3. Enter the result here and on the appropriate Form 1116,")
    no_itemize = instruction("federal.source_documents.i1116.section_0058", "If you don’t itemize deductions, enter your standard")
    category = choice(context, 'income_category', label='Categories of Income', options={'foreign_branch': 'Foreign branch category income', 'general_category': 'General category income', 'lump_sum_distributions': 'Lump-sum distributions', 'passive_category': 'Passive category income', 'resourced_by_treaty': 'Certain income re-sourced by treaty', 'section_901j': 'Section 901(j) income', 'section_951a': 'Section 951A category income'})
    if category == 'lump_sum_distributions':
        return no_value(evidence=[use_ws])
    line_3d = field(context, "federal.source_documents.f1116.page_1.field_33", type="money")
    line_3e = field(context, "federal.source_documents.f1116.page_1.field_36", type="money")
    if line_3d is None or line_3d <= dollars(0) or line_3e is None or line_3e <= dollars(0):
        return no_value(evidence=[use_ws])
    line_12e = semantic_value(context, "standard_deduction_or_itemized_deductions", type="money")
    schedule_a_total = semantic_value(context, "total_itemized_deductions", type="money", blank="zero")
    if line_12e is None or schedule_a_total <= 0 or schedule_a_total != line_12e:
        return value(dollars(0), evidence=[use_ws, no_itemize])
    interest = semantic_value(context, "total_home_mortgage_interest_and_points", type="money", blank="zero")
    if interest <= dollars(0):
        return value(dollars(0), evidence=[use_ws, ws4])
    sum_3d = (
        field(context, "federal.source_documents.f1116.page_1.field_32", type="money", blank="zero")
        + line_3d
        + field(context, "federal.source_documents.f1116.page_1.field_34", type="money", blank="zero")
    )
    if sum_3d <= dollars(5000):
        alloc_us = election(
            context,
            "form1116_gross_foreign_income_5000_or_less_allocate_interest_to_us",
            label="Is your total gross foreign source income from all categories and countries (including Form 2555 excluded income) $5,000 or less and do you choose to allocate all interest expense to U.S. source income?",
        )
        if alloc_us:
            return value(dollars(0), evidence=[use_ws])
    excluded_col = fact(
        context,
        "form1116_line_4a_form_2555_excluded_income.column_b",
        type="money",
        label="Form 2555 excluded income included in column B income",
        description="Foreign earned income excluded on Form 2555 that is included in Form 1116 line 3d for column B (enter 0 if none)."
    ) or dollars(0)
    excluded_all = fact(
        context,
        "form1116_line_4a_total_form_2555_excluded_income_all_sources",
        type="money",
        label="Total Form 2555 excluded income from all sources and categories included in line 3e",
    ) or dollars(0)
    ws_line_1 = max(dollars(0), line_3d - excluded_col)
    ws_line_2 = line_3e - excluded_all
    if ws_line_2 <= dollars(0):
        return no_value(evidence=[use_ws, ws2, ws3])
    ratio = min(1.0, ws_line_1 / ws_line_2)
    return value(round_cents(interest * ratio), evidence=[use_ws, ws1, ws2, ws3, ws4, ws5])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_46",
    type="money",
    mode="calculated",
    provides="pro_rata_home_mortgage_interest_country_c"
)
def pro_rata_home_mortgage_interest_country_c(context):
    use_ws = instruction("federal.source_documents.i1116.section_0061", "Use the Worksheet for Home Mortgage Interest to figure the amount")
    ws1 = instruction("federal.source_documents.i1116.section_0065", "Enter gross foreign source income* of the type shown on Form 1116.")
    ws2 = instruction("federal.source_documents.i1116.section_0065", "Enter gross income from all sources. Don’t enter income excluded on Form 2555")
    ws3 = instruction("federal.source_documents.i1116.section_0065", "Divide line 1 by line 2 and enter the result as a decimal (rounded to at least four")
    ws4 = instruction("federal.source_documents.i1116.section_0065", "Enter deductible home mortgage interest (from line 8e of Schedule A (Form 1040))")
    ws5 = instruction("federal.source_documents.i1116.section_0065", "Multiply line 4 by line 3. Enter the result here and on the appropriate Form 1116,")
    no_itemize = instruction("federal.source_documents.i1116.section_0058", "If you don’t itemize deductions, enter your standard")
    category = choice(context, 'income_category', label='Categories of Income', options={'foreign_branch': 'Foreign branch category income', 'general_category': 'General category income', 'lump_sum_distributions': 'Lump-sum distributions', 'passive_category': 'Passive category income', 'resourced_by_treaty': 'Certain income re-sourced by treaty', 'section_901j': 'Section 901(j) income', 'section_951a': 'Section 951A category income'})
    if category == 'lump_sum_distributions':
        return no_value(evidence=[use_ws])
    line_3d = field(context, "federal.source_documents.f1116.page_1.field_34", type="money")
    line_3e = field(context, "federal.source_documents.f1116.page_1.field_37", type="money")
    if line_3d is None or line_3d <= dollars(0) or line_3e is None or line_3e <= dollars(0):
        return no_value(evidence=[use_ws])
    line_12e = semantic_value(context, "standard_deduction_or_itemized_deductions", type="money")
    schedule_a_total = semantic_value(context, "total_itemized_deductions", type="money", blank="zero")
    if line_12e is None or schedule_a_total <= 0 or schedule_a_total != line_12e:
        return value(dollars(0), evidence=[use_ws, no_itemize])
    interest = semantic_value(context, "total_home_mortgage_interest_and_points", type="money", blank="zero")
    if interest <= dollars(0):
        return value(dollars(0), evidence=[use_ws, ws4])
    sum_3d = (
        field(context, "federal.source_documents.f1116.page_1.field_32", type="money", blank="zero")
        + field(context, "federal.source_documents.f1116.page_1.field_33", type="money", blank="zero")
        + line_3d
    )
    if sum_3d <= dollars(5000):
        alloc_us = election(
            context,
            "form1116_gross_foreign_income_5000_or_less_allocate_interest_to_us",
            label="Is your total gross foreign source income from all categories and countries (including Form 2555 excluded income) $5,000 or less and do you choose to allocate all interest expense to U.S. source income?",
        )
        if alloc_us:
            return value(dollars(0), evidence=[use_ws])
    excluded_col = fact(
        context,
        "form1116_line_4a_form_2555_excluded_income.column_c",
        type="money",
        label="Form 2555 excluded income included in column C income",
        description="Foreign earned income excluded on Form 2555 that is included in Form 1116 line 3d for column C (enter 0 if none)."
    ) or dollars(0)
    excluded_all = fact(
        context,
        "form1116_line_4a_total_form_2555_excluded_income_all_sources",
        type="money",
        label="Total Form 2555 excluded income from all sources and categories included in line 3e",
    ) or dollars(0)
    ws_line_1 = max(dollars(0), line_3d - excluded_col)
    ws_line_2 = line_3e - excluded_all
    if ws_line_2 <= dollars(0):
        return no_value(evidence=[use_ws, ws2, ws3])
    ratio = min(1.0, ws_line_1 / ws_line_2)
    return value(round_cents(interest * ratio), evidence=[use_ws, ws1, ws2, ws3, ws4, ws5])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_47",
    type="money",
    mode="user_entry"
)
def pro_rata_other_interest_expense_country_a(context):
    amt = fact(
        context,
        "pro_rata_other_interest_expense.country_a",
        type="money",
        label="Other interest expense",
        description="Investment, trade or business, passive activity, student loan, and qualified passenger vehicle loan interest apportioned to foreign source income (column A), using the asset method described in Pub. 514."
    )
    return value(amt, evidence=[
        embedded("b Other interest expense"),
        instruction("federal.source_documents.i1116.section_0062", "Other interest expense includes investment interest, interest"),
    ])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_48",
    type="money",
    mode="user_entry"
)
def pro_rata_other_interest_expense_country_b(context):
    amt = fact(
        context,
        "pro_rata_other_interest_expense.country_b",
        type="money",
        label="Other interest expense",
        description="Investment, trade or business, passive activity, student loan, and qualified passenger vehicle loan interest apportioned to foreign source income (column B), using the asset method described in Pub. 514."
    )
    return value(amt, evidence=[
        embedded("b Other interest expense"),
        instruction("federal.source_documents.i1116.section_0062", "Other interest expense includes investment interest, interest"),
    ])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_49",
    type="money",
    mode="user_entry"
)
def pro_rata_other_interest_expense_country_c(context):
    amt = fact(
        context,
        "pro_rata_other_interest_expense.country_c",
        type="money",
        label="Other interest expense",
        description="Investment, trade or business, passive activity, student loan, and qualified passenger vehicle loan interest apportioned to foreign source income (column C), using the asset method described in Pub. 514."
    )
    return value(amt, evidence=[
        embedded("b Other interest expense"),
        instruction("federal.source_documents.i1116.section_0062", "Other interest expense includes investment interest, interest"),
    ])

@field_rule(
    target="federal.source_documents.f1116.page_1.field_50",
    type="money",
    mode="user_entry"
)
def losses_from_foreign_sources_country_a(context):
    amt = fact(
        context,
        "losses_from_foreign_sources.country_a",
        type="money",
        label="Losses from foreign sources"
    )
    return value(amt, evidence=[embedded("Losses from foreign sources")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_51",
    type="money",
    mode="user_entry"
)
def losses_from_foreign_sources_country_b(context):
    amt = fact(
        context,
        "losses_from_foreign_sources.country_b",
        type="money",
        label="Losses from foreign sources"
    )
    return value(amt, evidence=[embedded("Losses from foreign sources")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_52",
    type="money",
    mode="user_entry"
)
def losses_from_foreign_sources_country_c(context):
    amt = fact(
        context,
        "losses_from_foreign_sources.country_c",
        type="money",
        label="Losses from foreign sources"
    )
    return value(amt, evidence=[embedded("Losses from foreign sources")])

@field_rule(
    target="federal.source_documents.f1116.page_1.field_53",
    type="money",
    mode="calculated",
    provides="total_foreign_deductions_and_losses_country_a",
)
def total_foreign_deductions_and_losses_country_a(context):
    line_2 = field(
        context,
        "federal.source_documents.f1116.page_1.field_20",
        type="money",
        blank="zero",
    )
    line_3g = field(
        context,
        "federal.source_documents.f1116.page_1.field_41",
        type="money",
        blank="zero",
    )
    line_4a = field(
        context,
        "federal.source_documents.f1116.page_1.field_44",
        type="money",
        blank="zero",
    )
    line_4b = field(
        context,
        "federal.source_documents.f1116.page_1.field_47",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "federal.source_documents.f1116.page_1.field_50",
        type="money",
        blank="zero",
    )
    return value(
        line_2 + line_3g + line_4a + line_4b + line_5,
        evidence=[embedded("Add lines 2, 3g, 4a, 4b, and 5")],
    )


@field_rule(
    target="federal.source_documents.f1116.page_1.field_54",
    type="money",
    mode="calculated",
    provides="total_foreign_deductions_and_losses_country_b",
)
def total_foreign_deductions_and_losses_country_b(context):
    line_2 = field(
        context,
        "federal.source_documents.f1116.page_1.field_21",
        type="money",
        blank="zero",
    )
    line_3g = field(
        context,
        "federal.source_documents.f1116.page_1.field_42",
        type="money",
        blank="zero",
    )
    line_4a = field(
        context,
        "federal.source_documents.f1116.page_1.field_45",
        type="money",
        blank="zero",
    )
    line_4b = field(
        context,
        "federal.source_documents.f1116.page_1.field_48",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "federal.source_documents.f1116.page_1.field_51",
        type="money",
        blank="zero",
    )
    return value(
        line_2 + line_3g + line_4a + line_4b + line_5,
        evidence=[embedded("Add lines 2, 3g, 4a, 4b, and 5")],
    )


@field_rule(
    target="federal.source_documents.f1116.page_1.field_55",
    type="money",
    mode="calculated",
    provides="total_foreign_deductions_and_losses_country_c",
)
def total_foreign_deductions_and_losses_country_c(context):
    line_2 = field(
        context,
        "federal.source_documents.f1116.page_1.field_22",
        type="money",
        blank="zero",
    )
    line_3g = field(
        context,
        "federal.source_documents.f1116.page_1.field_43",
        type="money",
        blank="zero",
    )
    line_4a = field(
        context,
        "federal.source_documents.f1116.page_1.field_46",
        type="money",
        blank="zero",
    )
    line_4b = field(
        context,
        "federal.source_documents.f1116.page_1.field_49",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "federal.source_documents.f1116.page_1.field_52",
        type="money",
        blank="zero",
    )
    return value(
        line_2 + line_3g + line_4a + line_4b + line_5,
        evidence=[embedded("Add lines 2, 3g, 4a, 4b, and 5")],
    )


@field_rule(
    target="federal.source_documents.f1116.page_1.field_56",
    type="money",
    mode="calculated",
    provides="total_foreign_deductions_and_losses_total",
)
def total_foreign_deductions_and_losses_total(context):
    col_a = field(
        context,
        "federal.source_documents.f1116.page_1.field_53",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "federal.source_documents.f1116.page_1.field_54",
        type="money",
        blank="zero",
    )
    col_c = field(
        context,
        "federal.source_documents.f1116.page_1.field_55",
        type="money",
        blank="zero",
    )
    return value(
        col_a + col_b + col_c,
        evidence=[embedded("Add lines 2, 3g, 4a, 4b, and 5")],
    )


@field_rule(
    target="federal.source_documents.f1116.page_1.field_57",
    type="money",
    mode="calculated",
    provides="net_foreign_source_taxable_income",
)
def net_foreign_source_taxable_income(context):
    line_1a = field(
        context,
        "federal.source_documents.f1116.page_1.field_18",
        type="money",
        blank="zero",
    )
    line_6 = field(
        context,
        "federal.source_documents.f1116.page_1.field_56",
        type="money",
        blank="zero",
    )
    return value(
        line_1a - line_6,
        evidence=[
            embedded(
                "Subtract line 6 from line 1a. Enter the result here and on line 15, page 2"
            )
        ],
    )

@field_rule(
    target="federal.source_documents.f1116.page_1.field_58",
    type="boolean",
    mode="choice"
)
def foreign_taxes_accounting_method_paid(context):
    method = choice(
        context,
        "foreign_taxes_accounting_method",
        label="Foreign taxes accounting method",
        options={
            "accrued": "Accrued",
            "paid": "Paid",
        }
    )
    text_quote = embedded("Paid")
    if method == "paid":
        return value(True, evidence=[text_quote])
    return no_value(evidence=[text_quote])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_59",
    type="boolean",
    mode="choice"
)
def foreign_taxes_accounting_method_accrued(context):
    method = choice(
        context,
        "foreign_taxes_accounting_method",
        label="Foreign taxes accounting method",
        options={
            "accrued": "Accrued",
            "paid": "Paid",
        }
    )
    text_quote = embedded("Accrued")
    if method == "accrued":
        return value(True, evidence=[text_quote])
    return no_value(evidence=[text_quote])

@field_rule(
    target="federal.source_documents.f1116.page_1.field_60",
    type="text",
    mode="user_entry"
)
def foreign_taxes_paid_or_accrued_date_country_a(context):
    date_val = fact(
        context,
        "foreign_taxes_paid_or_accrued_date.country_a",
        type="text",
        label="(l) Date paid or accrued"
    )
    return value(date_val, evidence=[embedded("(l) Date paid or accrued")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_61",
    type="money",
    mode="user_entry"
)
def foreign_tax_withheld_dividends_foreign_currency_country_a(context):
    amt = fact(
        context,
        "foreign_tax_withheld_dividends_foreign_currency.country_a",
        type="money",
        label="(m) Dividends"
    )
    return value(amt, evidence=[embedded("(m) Dividends")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_62",
    type="money",
    mode="user_entry"
)
def foreign_tax_withheld_rents_royalties_foreign_currency_country_a(context):
    amt = fact(
        context,
        "foreign_tax_withheld_rents_royalties_foreign_currency.country_a",
        type="money",
        label="(n) Rents and royalties"
    )
    return value(amt, evidence=[embedded("(n) Rents and royalties")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_63",
    type="money",
    mode="user_entry"
)
def foreign_tax_withheld_interest_foreign_currency_country_a(context):
    amt = fact(
        context,
        "foreign_tax_withheld_interest_foreign_currency.country_a",
        type="money",
        label="(o) Interest"
    )
    return value(amt, evidence=[embedded("(o) Interest")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_64",
    type="money",
    mode="user_entry"
)
def other_foreign_taxes_paid_or_accrued_foreign_currency_country_a(context):
    amt = fact(
        context,
        "other_foreign_taxes_paid_or_accrued_foreign_currency.country_a",
        type="money",
        label="(p) Other foreign taxes paid or accrued"
    )
    return value(amt, evidence=[embedded("(p) Other foreign taxes paid or accrued")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_65",
    type="money",
    mode="user_entry"
)
def foreign_tax_withheld_dividends_us_dollars_country_a(context):
    amt = fact(
        context,
        "foreign_tax_withheld_dividends_us_dollars.country_a",
        type="money",
        label="(q) Dividends"
    )
    return value(amt, evidence=[embedded("(q) Dividends")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_66",
    type="money",
    mode="user_entry"
)
def foreign_tax_withheld_rents_royalties_us_dollars_country_a(context):
    amt = fact(
        context,
        "foreign_tax_withheld_rents_royalties_us_dollars.country_a",
        type="money",
        label="(r) Rents and royalties"
    )
    return value(amt, evidence=[embedded("(r) Rents and royalties")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_67",
    type="money",
    mode="user_entry"
)
def foreign_tax_withheld_interest_us_dollars_country_a(context):
    amt = fact(
        context,
        "foreign_tax_withheld_interest_us_dollars.country_a",
        type="money",
        label="(s) Interest"
    )
    return value(amt, evidence=[embedded("(s) Interest")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_68",
    type="money",
    mode="user_entry"
)
def other_foreign_taxes_paid_or_accrued_us_dollars_country_a(context):
    amt = fact(
        context,
        "other_foreign_taxes_paid_or_accrued_us_dollars.country_a",
        type="money",
        label="(t) Other foreign taxes paid or accrued"
    )
    return value(amt, evidence=[embedded("(t) Other foreign taxes paid or accrued")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_69",
    type="money",
    mode="calculated",
    provides="total_foreign_taxes_paid_or_accrued_country_a"
)
def total_foreign_taxes_paid_or_accrued_country_a(context):
    col_q = field(context, "federal.source_documents.f1116.page_1.field_65", type="money", blank="zero")
    col_r = field(context, "federal.source_documents.f1116.page_1.field_66", type="money", blank="zero")
    col_s = field(context, "federal.source_documents.f1116.page_1.field_67", type="money", blank="zero")
    col_t = field(context, "federal.source_documents.f1116.page_1.field_68", type="money", blank="zero")
    return value(col_q + col_r + col_s + col_t, evidence=[embedded("(u) Total foreign taxes paid or accrued (add cols. (q) through (t))")])

@field_rule(
    target="federal.source_documents.f1116.page_1.field_70",
    type="text",
    mode="user_entry"
)
def foreign_taxes_paid_or_accrued_date_country_b(context):
    date_val = fact(
        context,
        "foreign_taxes_paid_or_accrued_date.country_b",
        type="text",
        label="(l) Date paid or accrued"
    )
    return value(date_val, evidence=[embedded("(l) Date paid")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_71",
    type="money",
    mode="user_entry"
)
def foreign_tax_withheld_dividends_foreign_currency_country_b(context):
    amt = fact(
        context,
        "foreign_tax_withheld_dividends_foreign_currency.country_b",
        type="money",
        label="(m) Dividends"
    )
    return value(amt, evidence=[embedded("(m) Dividends")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_72",
    type="money",
    mode="user_entry"
)
def foreign_tax_withheld_rents_royalties_foreign_currency_country_b(context):
    amt = fact(
        context,
        "foreign_tax_withheld_rents_royalties_foreign_currency.country_b",
        type="money",
        label="(n) Rents and royalties"
    )
    return value(amt, evidence=[embedded("(n) Rents")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_73",
    type="money",
    mode="user_entry"
)
def foreign_tax_withheld_interest_foreign_currency_country_b(context):
    amt = fact(
        context,
        "foreign_tax_withheld_interest_foreign_currency.country_b",
        type="money",
        label="(o) Interest"
    )
    return value(amt, evidence=[embedded("(o) Interest")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_74",
    type="money",
    mode="user_entry"
)
def other_foreign_taxes_paid_or_accrued_foreign_currency_country_b(context):
    amt = fact(
        context,
        "other_foreign_taxes_paid_or_accrued_foreign_currency.country_b",
        type="money",
        label="(p) Other foreign taxes paid or accrued"
    )
    return value(amt, evidence=[embedded("(p) Other")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_75",
    type="money",
    mode="user_entry"
)
def foreign_tax_withheld_dividends_us_dollars_country_b(context):
    amt = fact(
        context,
        "foreign_tax_withheld_dividends_us_dollars.country_b",
        type="money",
        label="(q) Dividends"
    )
    return value(amt, evidence=[embedded("(q) Dividends")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_76",
    type="money",
    mode="user_entry"
)
def foreign_tax_withheld_rents_royalties_us_dollars_country_b(context):
    amt = fact(
        context,
        "foreign_tax_withheld_rents_royalties_us_dollars.country_b",
        type="money",
        label="(r) Rents and royalties"
    )
    return value(amt, evidence=[embedded("(r) Rents")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_77",
    type="money",
    mode="user_entry"
)
def foreign_tax_withheld_interest_us_dollars_country_b(context):
    amt = fact(
        context,
        "foreign_tax_withheld_interest_us_dollars.country_b",
        type="money",
        label="(s) Interest"
    )
    return value(amt, evidence=[embedded("(s) Interest")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_78",
    type="money",
    mode="user_entry"
)
def other_foreign_taxes_paid_or_accrued_us_dollars_country_b(context):
    amt = fact(
        context,
        "other_foreign_taxes_paid_or_accrued_us_dollars.country_b",
        type="money",
        label="(t) Other foreign taxes paid or accrued"
    )
    return value(amt, evidence=[embedded("(t) Other")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_79",
    type="money",
    mode="calculated",
    provides="total_foreign_taxes_paid_or_accrued_country_b"
)
def total_foreign_taxes_paid_or_accrued_country_b(context):
    col_q = field(context, "federal.source_documents.f1116.page_1.field_75", type="money", blank="zero")
    col_r = field(context, "federal.source_documents.f1116.page_1.field_76", type="money", blank="zero")
    col_s = field(context, "federal.source_documents.f1116.page_1.field_77", type="money", blank="zero")
    col_t = field(context, "federal.source_documents.f1116.page_1.field_78", type="money", blank="zero")
    return value(col_q + col_r + col_s + col_t, evidence=[embedded("(u) Total foreign")])

@field_rule(
    target="federal.source_documents.f1116.page_1.field_80",
    type="text",
    mode="user_entry"
)
def foreign_taxes_paid_or_accrued_date_occurrence_3(context):
    date_val = fact(
        context,
        "foreign_taxes_paid_or_accrued_date.occurrence_3",
        type="text",
        label="(l) Date paid or accrued"
    )
    return value(date_val, evidence=[embedded("(l) Date paid or accrued")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_81",
    type="money",
    mode="user_entry"
)
def foreign_tax_withheld_dividends_foreign_currency_occurrence_3(context):
    amt = fact(
        context,
        "foreign_tax_withheld_dividends_foreign_currency.occurrence_3",
        type="money",
        label="(m) Dividends"
    )
    return value(amt, evidence=[embedded("(m) Dividends")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_82",
    type="money",
    mode="user_entry"
)
def foreign_tax_withheld_rents_royalties_foreign_currency_occurrence_3(context):
    amt = fact(
        context,
        "foreign_tax_withheld_rents_royalties_foreign_currency.occurrence_3",
        type="money",
        label="(n) Rents and royalties"
    )
    return value(amt, evidence=[embedded("(n) Rents and royalties")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_83",
    type="money",
    mode="user_entry"
)
def foreign_tax_withheld_interest_foreign_currency_occurrence_3(context):
    amt = fact(
        context,
        "foreign_tax_withheld_interest_foreign_currency.occurrence_3",
        type="money",
        label="(o) Interest"
    )
    return value(amt, evidence=[embedded("(o) Interest")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_84",
    type="money",
    mode="user_entry"
)
def other_foreign_taxes_paid_or_accrued_foreign_currency_occurrence_3(context):
    amt = fact(
        context,
        "other_foreign_taxes_paid_or_accrued_foreign_currency.occurrence_3",
        type="money",
        label="(p) Other foreign taxes paid or accrued"
    )
    return value(amt, evidence=[embedded("(p) Other foreign taxes paid or accrued")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_85",
    type="money",
    mode="user_entry"
)
def foreign_tax_withheld_dividends_us_dollars_occurrence_3(context):
    amt = fact(
        context,
        "foreign_tax_withheld_dividends_us_dollars.occurrence_3",
        type="money",
        label="(q) Dividends"
    )
    return value(amt, evidence=[embedded("(q) Dividends")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_86",
    type="money",
    mode="user_entry"
)
def foreign_tax_withheld_rents_royalties_us_dollars_occurrence_3(context):
    amt = fact(
        context,
        "foreign_tax_withheld_rents_royalties_us_dollars.occurrence_3",
        type="money",
        label="(r) Rents and royalties"
    )
    return value(amt, evidence=[embedded("(r) Rents and royalties")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_87",
    type="money",
    mode="user_entry"
)
def foreign_tax_withheld_interest_us_dollars_occurrence_3(context):
    amt = fact(
        context,
        "foreign_tax_withheld_interest_us_dollars.occurrence_3",
        type="money",
        label="(s) Interest"
    )
    return value(amt, evidence=[embedded("(s) Interest")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_88",
    type="money",
    mode="user_entry"
)
def other_foreign_taxes_paid_or_accrued_us_dollars_occurrence_3(context):
    amt = fact(
        context,
        "other_foreign_taxes_paid_or_accrued_us_dollars.occurrence_3",
        type="money",
        label="(t) Other foreign taxes paid or accrued"
    )
    return value(amt, evidence=[embedded("(t) Other foreign taxes paid or accrued")])


@field_rule(
    target="federal.source_documents.f1116.page_1.field_89",
    type="money",
    mode="calculated",
    provides="total_foreign_taxes_paid_or_accrued_country_c"
)
def total_foreign_taxes_paid_or_accrued_country_c(context):
    col_q = field(context, "federal.source_documents.f1116.page_1.field_85", type="money", blank="zero")
    col_r = field(context, "federal.source_documents.f1116.page_1.field_86", type="money", blank="zero")
    col_s = field(context, "federal.source_documents.f1116.page_1.field_87", type="money", blank="zero")
    col_t = field(context, "federal.source_documents.f1116.page_1.field_88", type="money", blank="zero")
    return value(col_q + col_r + col_s + col_t, evidence=[embedded("(u) Total foreign taxes paid or accrued (add cols. (q) through (t))")])

@field_rule(
    target="federal.source_documents.f1116.page_1.field_90",
    type="money",
    mode="calculated",
    provides="total_foreign_taxes_paid_or_accrued"
)
def total_foreign_taxes_paid_or_accrued_line_8(context):
    row_a = field(context, "federal.source_documents.f1116.page_1.field_69", type="money", blank="zero")
    row_b = field(context, "federal.source_documents.f1116.page_1.field_79", type="money", blank="zero")
    row_c = field(context, "federal.source_documents.f1116.page_1.field_89", type="money", blank="zero")
    return value(
        row_a + row_b + row_c,
        evidence=[embedded("8 Add lines A through C, column (u). Enter the total here and on line 9, page 2")]
    )


@field_rule(
    target="federal.source_documents.f1116.page_2.field_1",
    type="money",
    mode="copied"
)
def total_foreign_taxes_line_9(context):
    line_8 = field(context, "federal.source_documents.f1116.page_1.field_90", type="money")
    source = embedded("Enter the amount from line 8. These are your total foreign taxes paid or")
    if line_8 is None:
        return no_value(evidence=[source])
    return value(line_8, evidence=[source])


@field_rule(
    target="federal.source_documents.f1116.page_2.field_2",
    type="boolean",
    mode="user_entry"
)
def foreign_tax_carryover_no_schedule_b_checkbox(context):
    category = choice(
        context,
        "income_category",
        label="Categories of Income",
        options={
            "foreign_branch": "Foreign branch category income",
            "general_category": "General category income",
            "lump_sum_distributions": "Lump-sum distributions",
            "passive_category": "Passive category income",
            "resourced_by_treaty": "Certain income re-sourced by treaty",
            "section_901j": "Section 901(j) income",
            "section_951a": "Section 951A category income",
        }
    )
    blank_rule = embedded("leave line 10 blank.)")
    if category == "section_951a":
        return no_value(evidence=[blank_rule])
    indicator = fact(
        context,
        "foreign_tax_carryover_no_schedule_b_required_indicator",
        type="boolean",
        label="Entering a carryover/carryback on line 10 without needing Schedule B?",
        description="Check if you enter an amount on line 10 and you don't need to attach Schedule B (Form 1116)."
    )
    return value(indicator, evidence=[
        embedded("amount on line 10 and you don’t need to attach Schedule B, check here"),
        instruction("federal.source_documents.i1116.section_0068", "Tip: If you enter an amount on line 10 and you don’t need to\nattach Schedule B, check the box on line 10."),
    ])


@field_rule(
    target="federal.source_documents.f1116.page_2.field_3",
    type="money",
    mode="user_entry"
)
def foreign_tax_carryover_and_carryback_line_10(context):
    category = choice(
        context,
        "income_category",
        label="Categories of Income",
        options={
            "foreign_branch": "Foreign branch category income",
            "general_category": "General category income",
            "lump_sum_distributions": "Lump-sum distributions",
            "passive_category": "Passive category income",
            "resourced_by_treaty": "Certain income re-sourced by treaty",
            "section_901j": "Section 901(j) income",
            "section_951a": "Section 951A category income",
        }
    )
    blank_rule = embedded("leave line 10 blank.)")
    if category == "section_951a":
        return no_value(evidence=[blank_rule])
    amt = fact(
        context,
        "foreign_tax_carryover_and_carryback",
        type="money",
        label="Foreign tax carryover plus carrybacks to this year",
        description="Sum of any carryover of foreign taxes (from Schedule B (Form 1116), line 3, column (xiv)) plus any carrybacks to the current tax year."
    )
    return value(amt, evidence=[
        embedded("Enter the sum of any carryover of foreign taxes (from Schedule B, line 3,"),
        instruction("federal.source_documents.i1116.section_0068", "Enter the unused foreign taxes in the separate category from\nanother tax year that are eligible to be carried forward to or\nback to 2025."),
    ])


@field_rule(
    target="federal.source_documents.f1116.page_2.field_4",
    type="money",
    mode="calculated",
    provides="total_foreign_taxes_paid_accrued_and_carryover"
)
def total_foreign_taxes_paid_accrued_and_carryover(context):
    line_9 = field(context, "federal.source_documents.f1116.page_2.field_1", type="money", blank="zero")
    line_10 = field(context, "federal.source_documents.f1116.page_2.field_3", type="money", blank="zero")
    return value(line_9 + line_10, evidence=[embedded("11 Add lines 9 and 10 11")])

@field_rule(
    target="federal.source_documents.f1116.page_2.field_5",
    type="money",
    mode="user_entry",
)
def reduction_in_foreign_taxes(context):
    amt = fact(
        context,
        "reduction_in_foreign_taxes",
        type="money",
        label="Reduction in foreign taxes (see instructions)",
    )
    return value(
        amt,
        evidence=[embedded("Reduction in foreign taxes (see instructions)")],
    )


@field_rule(
    target="federal.source_documents.f1116.page_2.field_6",
    type="money",
    mode="user_entry",
)
def taxes_reclassified_under_high_tax_kickout(context):
    amt = fact(
        context,
        "taxes_reclassified_under_high_tax_kickout",
        type="money",
        label="Taxes reclassified under high tax kickout (see instructions)",
    )
    return value(
        amt,
        evidence=[
            embedded(
                "Taxes reclassified under high tax kickout (see instructions)"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f1116.page_2.field_7",
    type="money",
    mode="calculated",
    provides="foreign_taxes_available_for_credit",
)
def foreign_taxes_available_for_credit(context):
    line_11 = field(
        context,
        "federal.source_documents.f1116.page_2.field_4",
        type="money",
        blank="zero",
    )
    line_12 = field(
        context,
        "federal.source_documents.f1116.page_2.field_5",
        type="money",
        blank="zero",
    )
    line_13 = field(
        context,
        "federal.source_documents.f1116.page_2.field_6",
        type="money",
        blank="zero",
    )
    return value(
        max(dollars(0), line_11 - abs(line_12) + line_13),
        evidence=[
            embedded(
                "Combine lines 11, 12, and 13. This is the total amount of foreign taxes available for credit ."
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f1116.page_2.field_8",
    type="money",
    mode="copied",
)
def net_foreign_source_taxable_income_page_2(context):
    ev = [embedded("Enter the amount from line 7. This is your taxable income or (loss) from")]
    category = choice(context, 'income_category', label='Categories of Income', options={'foreign_branch': 'Foreign branch category income', 'general_category': 'General category income', 'lump_sum_distributions': 'Lump-sum distributions', 'passive_category': 'Passive category income', 'resourced_by_treaty': 'Certain income re-sourced by treaty', 'section_901j': 'Section 901(j) income', 'section_951a': 'Section 951A category income'})
    if category == 'lump_sum_distributions':
        return no_value(evidence=ev)
    src = field(
        context,
        "federal.source_documents.f1116.page_1.field_57",
        type="money",
    )
    return value(src, evidence=ev)


@field_rule(
    target="federal.source_documents.f1116.page_2.field_9",
    type="money",
    mode="user_entry",
)
def adjustments_to_foreign_source_taxable_income(context):
    amt = fact(
        context,
        "adjustments_to_foreign_source_taxable_income",
        type="money",
        label="Adjustments to line 15 (see instructions)",
    )
    return value(
        amt,
        evidence=[embedded("Adjustments to line 15 (see instructions)")],
    )

@field_rule(
    target="federal.source_documents.f1116.page_2.field_10",
    type="money",
    mode="calculated",
    provides="net_foreign_source_taxable_income_after_adjustments",
)
def net_foreign_source_taxable_income_after_adjustments(context):
    ev = [embedded("Combine the amounts on lines 15 and 16. This is your net foreign source")]
    category = choice(context, 'income_category', label='Categories of Income', options={'foreign_branch': 'Foreign branch category income', 'general_category': 'General category income', 'lump_sum_distributions': 'Lump-sum distributions', 'passive_category': 'Passive category income', 'resourced_by_treaty': 'Certain income re-sourced by treaty', 'section_901j': 'Section 901(j) income', 'section_951a': 'Section 951A category income'})
    if category == 'lump_sum_distributions':
        lump_foreign = fact(
            context,
            "form_4972_lines_6_and_12_foreign_sources",
            type="money",
            label="Sum of Form 4972, lines 6 and 12, from foreign sources (Worksheet for Lump-Sum Distributions, line 2)",
        )
        if lump_foreign is None:
            return no_value(evidence=ev)
        return value(lump_foreign, evidence=ev)
    line_15 = field(
        context,
        "federal.source_documents.f1116.page_2.field_8",
        type="money",
        blank="zero",
    )
    line_16 = field(
        context,
        "federal.source_documents.f1116.page_2.field_9",
        type="money",
        blank="zero",
    )
    return value(line_15 + line_16, evidence=ev)

@field_rule(target='federal.source_documents.f1116.page_2.field_11', type='money', mode='calculated', provides='taxable_income_before_exemption')
def taxable_income_before_exemption_line_18(context):
    base_src = instruction('federal.source_documents.i1116.section_0073', 'Individuals: Enter the sum of (i) Form 1040, 1040-SR, or 1040-NR, line 11b, minus Form')
    floor_src = instruction('federal.source_documents.i1116.section_0074', 'enter -0- on line 18 and on line 19.')
    form_src = embedded('Individuals: Enter the sum of (i) Form 1040, 1040-SR, or 1040-NR, line 11b,')
    category = choice(context, 'income_category', label='Categories of Income', options={'foreign_branch': 'Foreign branch category income', 'general_category': 'General category income', 'lump_sum_distributions': 'Lump-sum distributions', 'passive_category': 'Passive category income', 'resourced_by_treaty': 'Certain income re-sourced by treaty', 'section_901j': 'Section 901(j) income', 'section_951a': 'Section 951A category income'})
    if category == 'lump_sum_distributions':
        lump_all = fact(
            context,
            'form_4972_lines_6_and_12_all_sources',
            type='money',
            label='Sum of Form 4972, lines 6 and 12, from all sources (both U.S. and foreign) (Worksheet for Lump-Sum Distributions, line 3)',
        )
        if lump_all is None:
            return no_value(evidence=[form_src, base_src])
        return value(round_cents(lump_all), evidence=[form_src, base_src])
    line_17 = field(context, 'federal.source_documents.f1116.page_2.field_10', type='money', blank='zero')
    if line_17 <= dollars(0):
        return no_value(evidence=[form_src, base_src])
    agi = semantic_value(context, 'adjusted_gross_income', type='money')
    if agi is None:
        return no_value(evidence=[form_src, base_src])
    deductions = semantic_value(context, 'total_deductions', type='money', blank='zero')
    senior = semantic_value(context, 'federal.schedule1a.line_37', type='money', blank='zero')
    line_1 = agi - deductions + senior
    required_src = instruction('federal.source_documents.i1116.section_0075', 'you must\nuse the Worksheet for Line 18 to figure the amount to enter\non line 18 if:')
    worksheet_required = fact(context, 'f1116_line18_worksheet_required', type='boolean', label='Does the Form 1116 Worksheet for Line 18 apply to you?', description='Answer yes if you completed the Qualified Dividends and Capital Gain Tax Worksheet (Form 1040 instructions) and its line 5 is greater than zero and its line 23 is less than its line 24, or if you completed the Schedule D Tax Worksheet (Schedule D instructions) and its line 18 is greater than zero and its line 45 is less than its line 46.')
    use_worksheet = False
    if worksheet_required:
        exception_src = instruction('federal.source_documents.i1116.section_0075', 'You make this election by not completing\nthe Worksheet for Line 18.')
        elected = election(context, 'f1116_line18_adjustment_exception_elected', label="Elect the adjustment exception (don't adjust qualified dividends and capital gains)?", description='You qualify if line 5 of the Qualified Dividends and Capital Gain Tax Worksheet (or line 18 of the Schedule D Tax Worksheet) is no more than $394,600 if married filing jointly or qualifying surviving spouse ($197,300 otherwise), and your foreign source net capital gain plus foreign source qualified dividends is less than $20,000. You must elect it if you did not adjust foreign gains and dividends on lines 1a and 5; you cannot elect it if you did.')
        if not elected:
            use_worksheet = True
        else:
            if line_1 <= 0:
                return value(dollars(0), evidence=[form_src, base_src, floor_src, exception_src])
            return value(round_cents(line_1), evidence=[form_src, base_src, exception_src])
    if not use_worksheet:
        if line_1 <= 0:
            return value(dollars(0), evidence=[form_src, base_src, floor_src])
        return value(round_cents(line_1), evidence=[form_src, base_src])
    g28 = fact(context, 'f1116_worldwide_28_percent_gains', type='money', label='Worldwide 28% gains', description='Amount from line 42 of the Schedule D Tax Worksheet (Schedule D (Form 1040) instructions); enter 0 if you used the Qualified Dividends and Capital Gain Tax Worksheet.')
    g25 = fact(context, 'f1116_worldwide_25_percent_gains', type='money', label='Worldwide 25% gains', description='Amount from line 39 of the Schedule D Tax Worksheet (Schedule D (Form 1040) instructions); enter 0 if you used the Qualified Dividends and Capital Gain Tax Worksheet.')
    g20 = fact(context, 'f1116_worldwide_20_percent_gains_and_dividends', type='money', label='Worldwide 20% gains and qualified dividends', description='Line 20 of the Qualified Dividends and Capital Gain Tax Worksheet (Form 1040 instructions), or line 33 of the Schedule D Tax Worksheet.')
    g15 = fact(context, 'f1116_worldwide_15_percent_gains_and_dividends', type='money', label='Worldwide 15% gains and qualified dividends', description='Line 17 of the Qualified Dividends and Capital Gain Tax Worksheet (Form 1040 instructions), or line 30 of the Schedule D Tax Worksheet.')
    g0 = fact(context, 'f1116_worldwide_0_percent_gains_and_dividends', type='money', label='Worldwide 0% gains and qualified dividends', description='Line 9 of the Qualified Dividends and Capital Gain Tax Worksheet (Form 1040 instructions), or line 22 of the Schedule D Tax Worksheet.')
    if g28 is None:
        g28 = dollars(0)
    if g25 is None:
        g25 = dollars(0)
    if g20 is None:
        g20 = dollars(0)
    if g15 is None:
        g15 = dollars(0)
    if g0 is None:
        g0 = dollars(0)
    line_3 = g28 * 0.2432
    line_5 = g25 * 0.3243
    line_7 = g20 * 0.4595
    line_9 = g15 * 0.5946
    line_11 = line_3 + line_5 + line_7 + line_9 + g0
    line_12 = line_1 - line_11
    ws_evidence = [form_src, base_src, required_src, instruction('federal.source_documents.i1116.section_0073', 'Multiply line 2 by 0.2432'), instruction('federal.source_documents.i1116.section_0073', 'Multiply line 4 by 0.3243'), instruction('federal.source_documents.i1116.section_0073', 'Multiply line 6 by 0.4595'), instruction('federal.source_documents.i1116.section_0073', 'Multiply line 8 by 0.5946'), instruction('federal.source_documents.i1116.section_0073', 'Add lines 3, 5, 7, 9, and 10'), instruction('federal.source_documents.i1116.section_0073', 'Subtract line 11 from line 1.')]
    if line_12 <= 0:
        return value(dollars(0), evidence=[form_src, base_src, required_src, instruction('federal.source_documents.i1116.section_0073', 'Multiply line 2 by 0.2432'), instruction('federal.source_documents.i1116.section_0073', 'Multiply line 4 by 0.3243'), instruction('federal.source_documents.i1116.section_0073', 'Multiply line 6 by 0.4595'), instruction('federal.source_documents.i1116.section_0073', 'Multiply line 8 by 0.5946'), instruction('federal.source_documents.i1116.section_0073', 'Add lines 3, 5, 7, 9, and 10'), instruction('federal.source_documents.i1116.section_0073', 'Subtract line 11 from line 1.'), floor_src])
    return value(round_cents(line_12), evidence=[form_src, base_src, required_src, instruction('federal.source_documents.i1116.section_0073', 'Multiply line 2 by 0.2432'), instruction('federal.source_documents.i1116.section_0073', 'Multiply line 4 by 0.3243'), instruction('federal.source_documents.i1116.section_0073', 'Multiply line 6 by 0.4595'), instruction('federal.source_documents.i1116.section_0073', 'Multiply line 8 by 0.5946'), instruction('federal.source_documents.i1116.section_0073', 'Add lines 3, 5, 7, 9, and 10'), instruction('federal.source_documents.i1116.section_0073', 'Subtract line 11 from line 1.')])

@field_rule(
    target="federal.source_documents.f1116.page_2.field_12",
    type="rate",
    mode="calculated",
    provides="foreign_tax_credit_limitation_ratio"
)
def foreign_tax_credit_limitation_ratio(context):
    line_17 = field(context, "federal.source_documents.f1116.page_2.field_10", type="money", blank="zero")
    line_18 = field(context, "federal.source_documents.f1116.page_2.field_11", type="money", blank="zero")
    source = instruction(
        "federal.source_documents.i1116.section_0078",
        "Divide line 17 by line 18. If line 18 is zero, enter “0.” If line 18 is greater than zero and line 17 is more than line 18, enter “1.”"
    )
    if line_18 <= 0:
        return value(0, evidence=[source])
    if line_17 <= 0:
        return value(0, evidence=[source])
    if line_17 > line_18:
        return value(1, evidence=[source])
    return value(line_17 / line_18, evidence=[source])

@field_rule(
    target="federal.source_documents.f1116.page_2.field_13",
    type="money",
    mode="calculated",
    provides="total_us_tax_before_credits",
)
def total_us_tax_before_credits_line_20(context):
    form_text = embedded(
        "Individuals: Enter the total of Form 1040, 1040-SR, or 1040-NR, line 16, and Schedule 2 (Form 1040),"
    )
    category = choice(
        context,
        "income_category",
        label="Categories of Income",
        options={
            "foreign_branch": "Foreign branch category income",
            "general_category": "General category income",
            "lump_sum_distributions": "Lump-sum distributions",
            "passive_category": "Passive category income",
            "resourced_by_treaty": "Certain income re-sourced by treaty",
            "section_901j": "Section 901(j) income",
            "section_951a": "Section 951A category income",
        },
    )
    if category == "section_901j":
        return no_value(evidence=[
            form_text,
            instruction(
                "federal.source_documents.i1116.section_0079",
                "Don’t complete line 20 for separate category e (section\n901(j) income), discussed earlier.",
            ),
        ])
    if category == "lump_sum_distributions":
        lump_sum_tax = fact(
            context,
            "form_4972_tax",
            type="money",
            label="Tax from Form 4972",
            description="Tax on lump-sum distributions from Form 4972, line 30 (external form).",
        )
        return value(lump_sum_tax, evidence=[
            form_text,
            instruction(
                "federal.source_documents.i1116.section_0079",
                "If you are completing line 20 for separate category g\n(lump-sum distributions), enter the amount from line 5 of the\nWorksheet for Lump-Sum Distributions.",
            ),
            instruction(
                "federal.source_documents.i1116.section_0024",
                "5. Enter the amount from Form 4972, line 30. Also include this amount on Form 1116, line 20",
            ),
        ])

    individuals_rule = instruction(
        "federal.source_documents.i1116.section_0079",
        "Individuals. Enter the total of Form 1040, 1040-SR, or\n1040-NR, line 16, and Schedule 2 (Form 1040), Part I,\nline 1z, less any tax included on line 16 from Form 4972.",
    )
    adjustment_rule = instruction(
        "federal.source_documents.i1116.section_0079",
        "For example, for Form 1040, a positive\nForm 8978 adjustment is already included in the tax reported\non Form 1040, line 16, while a negative tax adjustment is not.",
    )
    floor_rule = instruction(
        "federal.source_documents.i1116.section_0079",
        "If, after your adjustment, the amount of your tax is zero or\nless, enter -0- on Form 1116, line 20.",
    )

    line_16 = semantic_value(context, "tax_amount", type="money")
    if line_16 is None:
        return no_value(evidence=[form_text, individuals_rule])
    line_1z = semantic_value(context, "total_additions_to_tax", type="money", blank="zero")

    includes_4972 = fact(
        context,
        "tax_includes_form_4972_indicator",
        type="boolean",
        label="Tax (see instructions). Check if any from Form(s): 2 4972",
    )
    form_4972 = dollars(0)
    if includes_4972:
        form_4972 = fact(
            context,
            "form_4972_tax",
            type="money",
            label="Tax from Form 4972",
            description="Tax on lump-sum distributions from Form 4972, line 30 (external form).",
        )
        if form_4972 is None:
            return no_value(evidence=[form_text, individuals_rule])

    form_8978 = fact(
        context,
        "form_8978_line_14_amount",
        type="money",
        label="Form 8978, line 14 amount",
        description="Partner's additional reporting year tax from Form 8978, line 14 (external form); enter a negative number if negative, or 0 if you don't file Form 8978.",
    )
    negative_adjustment = dollars(0)
    if form_8978 is not None and form_8978 < 0:
        negative_adjustment = abs(form_8978)

    result = line_16 + line_1z - form_4972 - negative_adjustment
    if result <= 0:
        return value(dollars(0), evidence=[form_text, individuals_rule, adjustment_rule, floor_rule])
    return value(result, evidence=[form_text, individuals_rule, adjustment_rule])

@field_rule(
    target="federal.source_documents.f1116.page_2.field_14",
    type="money",
    mode="calculated",
    provides="maximum_foreign_tax_credit_limitation",
)
def maximum_foreign_tax_credit_limitation(context):
    line_19 = field(
        context,
        "federal.source_documents.f1116.page_2.field_12",
        type="rate",
    )
    line_20 = field(
        context,
        "federal.source_documents.f1116.page_2.field_13",
        type="money",
        blank="zero",
    )
    source = embedded(
        "Multiply line 20 by line 19 (maximum amount of credit) ."
    )
    if line_19 is None:
        return no_value(evidence=[source])
    return value(round_cents(line_20 * line_19), evidence=[source])

@field_rule(
    target="federal.source_documents.f1116.page_2.field_15",
    type="money",
    mode="user_entry"
)
def increase_in_limitation_section_960c(context):
    amt = fact(
        context,
        "increase_in_limitation_section_960c",
        type="money",
        label="Increase in limitation (section 960(c)) (see instructions)"
    )
    return value(amt, evidence=[embedded("Increase in limitation (section 960(c)) (see instructions) .")])


@field_rule(
    target="federal.source_documents.f1116.page_2.field_16",
    type="money",
    mode="calculated",
    provides="total_foreign_tax_credit_limitation"
)
def total_foreign_tax_credit_limitation(context):
    line_21 = field(context, "federal.source_documents.f1116.page_2.field_14", type="money", blank="zero")
    line_22 = field(context, "federal.source_documents.f1116.page_2.field_15", type="money", blank="zero")
    return value(line_21 + line_22, evidence=[embedded("Add lines 21 and 22 .")])

@field_rule(
    target="federal.source_documents.f1116.page_2.field_17",
    type="money",
    mode="calculated",
    provides="foreign_tax_credit_for_category"
)
def foreign_tax_credit_for_category(context):
    ev = [embedded("Enter the smaller of line 14 or line 23. Enter here and on the appropriate line of Part IV. See instructions")]
    category = choice(context, 'income_category', label='Categories of Income', options={'foreign_branch': 'Foreign branch category income', 'general_category': 'General category income', 'lump_sum_distributions': 'Lump-sum distributions', 'passive_category': 'Passive category income', 'resourced_by_treaty': 'Certain income re-sourced by treaty', 'section_901j': 'Section 901(j) income', 'section_951a': 'Section 951A category income'})
    if category == 'lump_sum_distributions':
        line_8 = field(context, "federal.source_documents.f1116.page_1.field_90", type="money", blank="zero")
        line_21 = field(context, "federal.source_documents.f1116.page_2.field_14", type="money", blank="zero")
        return value(max(dollars(0), min(line_8, line_21)), evidence=ev)
    line_14 = field(context, "federal.source_documents.f1116.page_2.field_7", type="money", blank="zero")
    line_23 = field(context, "federal.source_documents.f1116.page_2.field_16", type="money", blank="zero")
    return value(max(dollars(0), min(line_14, line_23)), evidence=ev)

@field_rule(target='federal.source_documents.f1116.page_2.field_18', type='money', mode='copied')
def credit_for_taxes_on_section_951a_category_income(context):
    category = choice(context, 'income_category', label='Categories of Income', options={'foreign_branch': 'Foreign branch category income', 'general_category': 'General category income', 'lump_sum_distributions': 'Lump-sum distributions', 'passive_category': 'Passive category income', 'resourced_by_treaty': 'Certain income re-sourced by treaty', 'section_901j': 'Section 901(j) income', 'section_951a': 'Section 951A category income'})
    evidence = [embedded('Credit for taxes on section 951A category income')]
    if category == 'section_951a':
        line_24 = field(context, 'federal.source_documents.f1116.page_2.field_17', type='money')
        if line_24 is None:
            return no_value(evidence=[embedded('Credit for taxes on section 951A category income')])
        return value(line_24, evidence=[embedded('Credit for taxes on section 951A category income')])
    return no_value(evidence=[embedded('Credit for taxes on section 951A category income')])

@field_rule(target='federal.source_documents.f1116.page_2.field_19', type='money', mode='copied')
def credit_for_taxes_on_foreign_branch_category_income(context):
    category = choice(context, 'income_category', label='Categories of Income', options={'foreign_branch': 'Foreign branch category income', 'general_category': 'General category income', 'lump_sum_distributions': 'Lump-sum distributions', 'passive_category': 'Passive category income', 'resourced_by_treaty': 'Certain income re-sourced by treaty', 'section_901j': 'Section 901(j) income', 'section_951a': 'Section 951A category income'})
    evidence = [embedded('Credit for taxes on foreign branch category income .')]
    if category == 'foreign_branch':
        line_24 = field(context, 'federal.source_documents.f1116.page_2.field_17', type='money')
        if line_24 is None:
            return no_value(evidence=[embedded('Credit for taxes on foreign branch category income .')])
        return value(line_24, evidence=[embedded('Credit for taxes on foreign branch category income .')])
    return no_value(evidence=[embedded('Credit for taxes on foreign branch category income .')])

@field_rule(target='federal.source_documents.f1116.page_2.field_20', type='money', mode='copied')
def credit_for_taxes_on_passive_category_income(context):
    category = choice(context, 'income_category', label='Categories of Income', options={'foreign_branch': 'Foreign branch category income', 'general_category': 'General category income', 'lump_sum_distributions': 'Lump-sum distributions', 'passive_category': 'Passive category income', 'resourced_by_treaty': 'Certain income re-sourced by treaty', 'section_901j': 'Section 901(j) income', 'section_951a': 'Section 951A category income'})
    evidence = [embedded('Credit for taxes on passive category income .')]
    if category == 'passive_category':
        line_24 = field(context, 'federal.source_documents.f1116.page_2.field_17', type='money')
        if line_24 is None:
            return no_value(evidence=[embedded('Credit for taxes on passive category income .')])
        return value(line_24, evidence=[embedded('Credit for taxes on passive category income .')])
    return no_value(evidence=[embedded('Credit for taxes on passive category income .')])

@field_rule(target='federal.source_documents.f1116.page_2.field_21', type='money', mode='copied')
def credit_for_taxes_on_general_category_income(context):
    category = choice(context, 'income_category', label='Categories of Income', options={'foreign_branch': 'Foreign branch category income', 'general_category': 'General category income', 'lump_sum_distributions': 'Lump-sum distributions', 'passive_category': 'Passive category income', 'resourced_by_treaty': 'Certain income re-sourced by treaty', 'section_901j': 'Section 901(j) income', 'section_951a': 'Section 951A category income'})
    evidence = [embedded('Credit for taxes on general category income')]
    if category == 'general_category':
        line_24 = field(context, 'federal.source_documents.f1116.page_2.field_17', type='money')
        if line_24 is None:
            return no_value(evidence=[embedded('Credit for taxes on general category income')])
        return value(line_24, evidence=[embedded('Credit for taxes on general category income')])
    return no_value(evidence=[embedded('Credit for taxes on general category income')])

@field_rule(target='federal.source_documents.f1116.page_2.field_22', type='money', mode='copied')
def credit_for_taxes_on_section_901j_income(context):
    category = choice(context, 'income_category', label='Categories of Income', options={'foreign_branch': 'Foreign branch category income', 'general_category': 'General category income', 'lump_sum_distributions': 'Lump-sum distributions', 'passive_category': 'Passive category income', 'resourced_by_treaty': 'Certain income re-sourced by treaty', 'section_901j': 'Section 901(j) income', 'section_951a': 'Section 951A category income'})
    evidence = [embedded('Credit for taxes on section 901(j) income')]
    if category == 'section_901j':
        line_24 = field(context, 'federal.source_documents.f1116.page_2.field_17', type='money')
        if line_24 is None:
            return no_value(evidence=[embedded('Credit for taxes on section 901(j) income')])
        return value(line_24, evidence=[embedded('Credit for taxes on section 901(j) income')])
    return no_value(evidence=[embedded('Credit for taxes on section 901(j) income')])

@field_rule(target='federal.source_documents.f1116.page_2.field_23', type='money', mode='copied')
def credit_for_taxes_on_certain_income_resourced_by_treaty(context):
    category = choice(context, 'income_category', label='Categories of Income', options={'foreign_branch': 'Foreign branch category income', 'general_category': 'General category income', 'lump_sum_distributions': 'Lump-sum distributions', 'passive_category': 'Passive category income', 'resourced_by_treaty': 'Certain income re-sourced by treaty', 'section_901j': 'Section 901(j) income', 'section_951a': 'Section 951A category income'})
    evidence = [embedded('Credit for taxes on certain income re-sourced by treaty')]
    if category == 'resourced_by_treaty':
        line_24 = field(context, 'federal.source_documents.f1116.page_2.field_17', type='money')
        if line_24 is None:
            return no_value(evidence=[embedded('Credit for taxes on certain income re-sourced by treaty')])
        return value(line_24, evidence=[embedded('Credit for taxes on certain income re-sourced by treaty')])
    return no_value(evidence=[embedded('Credit for taxes on certain income re-sourced by treaty')])

@field_rule(target='federal.source_documents.f1116.page_2.field_24', type='money', mode='copied')
def credit_for_taxes_on_lump_sum_distributions(context):
    category = choice(context, 'income_category', label='Categories of Income', options={'foreign_branch': 'Foreign branch category income', 'general_category': 'General category income', 'lump_sum_distributions': 'Lump-sum distributions', 'passive_category': 'Passive category income', 'resourced_by_treaty': 'Certain income re-sourced by treaty', 'section_901j': 'Section 901(j) income', 'section_951a': 'Section 951A category income'})
    evidence = [embedded('Credit for taxes on lump-sum distributions')]
    if category == 'lump_sum_distributions':
        line_24 = field(context, 'federal.source_documents.f1116.page_2.field_17', type='money')
        if line_24 is None:
            return no_value(evidence=[embedded('Credit for taxes on lump-sum distributions')])
        return value(line_24, evidence=[embedded('Credit for taxes on lump-sum distributions')])
    return no_value(evidence=[embedded('Credit for taxes on lump-sum distributions')])

@field_rule(target='federal.source_documents.f1116.page_2.field_25', type='money', mode='calculated', provides='total_foreign_tax_credits')
def total_foreign_tax_credits_summary(context):
    line_25 = field(context, 'federal.source_documents.f1116.page_2.field_18', type='money', blank='zero')
    line_26 = field(context, 'federal.source_documents.f1116.page_2.field_19', type='money', blank='zero')
    line_27 = field(context, 'federal.source_documents.f1116.page_2.field_20', type='money', blank='zero')
    line_28 = field(context, 'federal.source_documents.f1116.page_2.field_21', type='money', blank='zero')
    line_29 = field(context, 'federal.source_documents.f1116.page_2.field_22', type='money', blank='zero')
    line_30 = field(context, 'federal.source_documents.f1116.page_2.field_23', type='money', blank='zero')
    line_31 = field(context, 'federal.source_documents.f1116.page_2.field_24', type='money', blank='zero')
    total = line_25 + line_26 + line_27 + line_28 + line_29 + line_30 + line_31
    return value(total, evidence=[embedded('Add lines 25 through 31')])

@field_rule(target='federal.source_documents.f1116.page_2.field_26', type='money', mode='calculated', provides='smaller_of_total_us_tax_or_total_credits')
def smaller_of_total_us_tax_or_total_credits(context):
    line_20 = field(context, 'federal.source_documents.f1116.page_2.field_13', type='money', blank='zero')
    line_32 = field(context, 'federal.source_documents.f1116.page_2.field_25', type='money', blank='zero')
    return value(min(line_20, line_32), evidence=[embedded('Enter the smaller of line 20 or line 32')])

@field_rule(target='federal.source_documents.f1116.page_2.field_27', type='money', mode='user_entry')
def reduction_of_credit_for_boycott_operations(context):
    amt = fact(context, 'reduction_of_credit_for_boycott_operations', type='money', label='Reduction of credit for international boycott operations. See instructions for line 12')
    return value(amt, evidence=[embedded('Reduction of credit for international boycott operations. See instructions for line 12')])

@field_rule(
    target="federal.source_documents.f1116.page_2.field_28",
    type="money",
    mode="calculated",
    provides="foreign_tax_credit",
)
def foreign_tax_credit_line_35(context):
    ev = [
        embedded(
            "Subtract line 34 from line 33. This is your foreign tax credit. Enter here and on Schedule 3 (Form 1040),"
        )
    ]
    line_33_raw = field(
        context,
        "federal.source_documents.f1116.page_2.field_26",
        type="money",
    )
    if line_33_raw is None or line_33_raw <= dollars(0):
        return no_value(evidence=ev)
    line_34 = field(
        context,
        "federal.source_documents.f1116.page_2.field_27",
        type="money",
        blank="zero",
    )
    return value(max(dollars(0), line_33_raw - line_34), evidence=ev)
