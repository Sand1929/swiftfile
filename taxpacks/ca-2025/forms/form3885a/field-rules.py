@field_rule(target="ca.source_documents.2025_3885a.page_1.field_1", type="text", mode="copied")
def taxpayer_name(context):
    ev = embedded("Name(s) as shown on tax return")
    name = semantic_value(context, "taxpayer.name", type="text")
    if name is None or name == "":
        name = semantic_value(context, "ca.form540nr.taxpayer.name", type="text")
    if name is None or name == "":
        name = fact(
            context,
            "taxpayer_name",
            type="text",
            label="Name(s) as shown on tax return",
        )
    if name is None or name == "":
        return no_value(evidence=[ev])
    return value(name, evidence=[ev])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_2", type="text", mode="copied")
def taxpayer_tin(context):
    ev = embedded("SSN or ITIN")
    if (
        semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        and semantic_value(context, "taxpayer.name", type="text") is None
    ):
        tin = fact(context, "taxpayer_ssn", type="text", label="Your SSN or ITIN")
    else:
        tin = fact(context, "taxpayer_ssn", type="text", label="Your SSN or ITIN")
    if tin is None or tin == "":
        return no_value(evidence=[ev])
    return value(tin, evidence=[ev])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_3", type="choice", mode="choice")
def activity_type_passive(context):
    selected = choice(
        context,
        "activity_type",
        label="Activity type",
        options={
            "passive": "This form is being completed for a passive activity.",
            "nonpassive": "This form is being completed for a nonpassive activity.",
        },
    )
    cite = embedded("This form is being completed for a passive activity.")
    if selected == "passive":
        return value("passive", evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_4", type="choice", mode="choice")
def activity_type_nonpassive(context):
    selected = choice(
        context,
        "activity_type",
        label="Activity type",
        options={
            "passive": "This form is being completed for a passive activity.",
            "nonpassive": "This form is being completed for a nonpassive activity.",
        },
    )
    cite = embedded("This form is being completed for a nonpassive activity.")
    if selected == "nonpassive":
        return value("nonpassive", evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_5", type="text", mode="user_entry")
def business_or_activity(context):
    name = fact(
        context,
        "business_or_activity",
        type="text",
        label="Business or activity to which form FTB 3885A relates",
    )
    return value(name, evidence=[embedded("Business or activity to which form FTB 3885A relates")])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_6", type="money", mode="calculated",
            provides="tangible_property_expense_deduction")
def tangible_property_expense_deduction(context):
    form_line = embedded("2 Enter the amount from line 12 of the Tangible Property Expense Worksheet in the instructions")
    ws_line1 = instruction("ca.source_documents.2025_3885a_instructions.section_0008",
                           "1. Maximum dollar limitation for California: $25,000")
    ws_line3 = instruction("ca.source_documents.2025_3885a_instructions.section_0008",
                           "3. Threshold cost of IRC Section 179 property before reduction in limitation: $200,000")
    ws_line4 = instruction("ca.source_documents.2025_3885a_instructions.section_0008",
                           "4. Reduction in limitation. Subtract line 3 from line 2. If zero or less, enter -0-")
    ws_line5 = instruction("ca.source_documents.2025_3885a_instructions.section_0008",
                           "5. Dollar limitation for tax year. Subtract line 4 from line 1. If zero or less, enter -0-")
    ws_line8 = instruction("ca.source_documents.2025_3885a_instructions.section_0008",
                           "8. Total elected cost of IRC Section 179 property. Add line 6, column (c) and line 7")
    ws_line9 = instruction("ca.source_documents.2025_3885a_instructions.section_0008",
                           "9. Tentative deduction. Enter the smaller of line 5 or line 8")
    ws_line10 = instruction("ca.source_documents.2025_3885a_instructions.section_0008",
                            "10. Carryover of disallowed deduction from 2024")
    ws_line11 = instruction("ca.source_documents.2025_3885a_instructions.section_0008",
                            "11. Enter the smaller of business income (not less than zero) or line 5")
    ws_line12 = instruction("ca.source_documents.2025_3885a_instructions.section_0008",
                            "12. IRC Section 179 expense deduction for California. Add line 9 and line 10, but do not enter more than line 11.")
    max_note = instruction("ca.source_documents.2025_3885a_instructions.section_0007",
                           "For California purposes, the maximum IRC Section 179 expense deduction allowed is $25,000.")

    elects = election(
        context,
        "section_179_election_2025",
        label="Elect to expense IRC Section 179 property placed in service in 2025?",
        description="Election to expense part of the cost of qualifying depreciable property used in your trade or business placed in service during 2025.",
    )
    line_8 = dollars(0)
    if elects:
        line_8 = fact(
            context,
            "section_179_total_elected_cost",
            type="money",
            label="Total elected cost of Section 179 property",
            description="Tangible Property Expense Worksheet line 8: elected cost of Section 179 property (line 6, column (c)) plus listed property elected cost (line 7).",
        )
        if line_8 is None:
            line_8 = dollars(0)

    line_10 = fact(
        context,
        "section_179_carryover_from_2024",
        type="money",
        label="Section 179 disallowed deduction carried over from 2024",
        description="Tangible Property Expense Worksheet line 10: carryover of disallowed deduction from 2024 (from your 2024 worksheet line 13).",
    )
    if line_10 is None:
        line_10 = dollars(0)

    if line_8 <= dollars(0) and line_10 <= dollars(0):
        return no_value(evidence=[form_line, ws_line8, ws_line10])

    fs_179 = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    line_2 = fact(
        context,
        "section_179_total_cost_placed_in_service",
        type="money",
        label="Total cost of Section 179 property placed in service",
        description="Tangible Property Expense Worksheet line 2: total cost of all IRC Section 179 property placed in service during the year.",
    )
    if line_2 is None:
        line_2 = dollars(0)
    line_3 = dollars(200000)
    line_4 = max(line_2 - line_3, dollars(0))
    combined_limit = max(dollars(25000) - line_4, dollars(0))
    line_5 = (
        round_dollars(combined_limit * 0.5)
        if fs_179 == "married_filing_separately"
        else combined_limit
    )
    line_9 = min(line_5, line_8)

    business_income = fact(
        context,
        "section_179_business_income",
        type="money",
        label="Business income for the Section 179 limitation",
        description="Taxable income from the active conduct of your trades or businesses, used for Tangible Property Expense Worksheet line 11.",
    )
    if business_income is None:
        business_income = dollars(0)
    line_11 = min(max(business_income, dollars(0)), line_5)

    line_12 = min(line_9 + line_10, line_11)
    return value(line_12, evidence=[form_line, max_note, ws_line1, ws_line3, ws_line4, ws_line5,
                                    ws_line8, ws_line9, ws_line10, ws_line11, ws_line12])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_7", type="text", mode="user_entry")
def property_description_property_1(context):
    desc = fact(
        context,
        "property_description.property_1",
        type="text",
        label="(a) Description of property placed in service",
        description="Description of property placed in service for property 1",
    )
    cite = embedded("Description of property")
    if desc is None:
        return no_value(evidence=[cite])
    return value(desc, evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_8", type="date", mode="user_entry")
def date_placed_in_service_property_1(context):
    date_val = fact(
        context,
        "date_placed_in_service.property_1",
        type="date",
        label="(b) Date placed in service mm/dd/yyyy",
        description="Date placed in service for property 1",
    )
    cite = embedded("Date placed in")
    if date_val is None:
        return no_value(evidence=[cite])
    return value(date_val, evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_9", type="money", mode="user_entry")
def california_basis_property_1(context):
    basis = fact(
        context,
        "california_basis.property_1",
        type="money",
        label="(c) California basis for depreciation",
        description="California basis for depreciation for property 1",
    )
    cite = embedded("California basis")
    if basis is None:
        return no_value(evidence=[cite])
    return value(basis, evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_10", type="text", mode="user_entry")
def depreciation_method_property_1(context):
    method = fact(
        context,
        "depreciation_method.property_1",
        type="text",
        label="(d) Method",
        description="Depreciation method for property 1",
    )
    cite = embedded("Method")
    if method is None:
        return no_value(evidence=[cite])
    return value(method, evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_11", type="text", mode="user_entry")
def depreciation_life_or_rate_property_1(context):
    life_or_rate = fact(
        context,
        "depreciation_life_or_rate.property_1",
        type="text",
        label="(e) Life or rate",
        description="Depreciation life or rate for property 1",
    )
    cite = embedded("Life or")
    if life_or_rate is None:
        return no_value(evidence=[cite])
    return value(life_or_rate, evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_12", type="money", mode="calculated", provides="depreciation_deduction_row_1")
def depreciation_deduction_row_1(context):
    desc = field(context, "ca.source_documents.2025_3885a.page_1.field_7", type="text")
    basis = field(context, "ca.source_documents.2025_3885a.page_1.field_9", type="money")
    cite = embedded("(f)")
    instr = instruction(
        "ca.source_documents.2025_3885a_instructions.section_0009",
        "Complete column (a) through column (f) for each tangible asset or group of assets placed in service during the tax\nyear.",
    )
    if desc is None and basis is None:
        return no_value(evidence=[cite, instr])
    deduction = record(
        context,
        "depreciation_deduction.property_1",
        type="money",
        label="(f) California depreciation deduction for property 1",
        description="California depreciation deduction from your records for property 1",
    )
    if deduction is None:
        return no_value(evidence=[cite, instr])
    return value(deduction, evidence=[cite, instr])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_13", type="text", mode="user_entry")
def property_description_property_2(context):
    desc = fact(
        context,
        "property_description.property_2",
        type="text",
        label="(a) Description of property placed in service",
        description="Description of property placed in service for property 2",
    )
    cite = embedded("Description of property")
    if desc is None:
        return no_value(evidence=[cite])
    return value(desc, evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_14", type="date", mode="user_entry")
def date_placed_in_service_property_2(context):
    date_val = fact(
        context,
        "date_placed_in_service.property_2",
        type="date",
        label="(b) Date placed in service mm/dd/yyyy",
        description="Date placed in service for property 2",
    )
    cite = embedded("Date placed in")
    if date_val is None:
        return no_value(evidence=[cite])
    return value(date_val, evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_15", type="money", mode="user_entry")
def california_basis_property_2(context):
    basis = fact(
        context,
        "california_basis.property_2",
        type="money",
        label="(c) California basis for depreciation",
        description="California basis for depreciation for property 2",
    )
    cite = embedded("California basis")
    if basis is None:
        return no_value(evidence=[cite])
    return value(basis, evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_16", type="text", mode="user_entry")
def depreciation_method_property_2(context):
    method = fact(
        context,
        "depreciation_method.property_2",
        type="text",
        label="(d) Method",
        description="Depreciation method for property 2",
    )
    cite = embedded("Method")
    if method is None:
        return no_value(evidence=[cite])
    return value(method, evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_17", type="text", mode="user_entry")
def depreciation_life_or_rate_property_2(context):
    life_or_rate = fact(
        context,
        "depreciation_life_or_rate.property_2",
        type="text",
        label="(e) Life or rate",
        description="Depreciation life or rate for property 2",
    )
    cite = embedded("Life or")
    if life_or_rate is None:
        return no_value(evidence=[cite])
    return value(life_or_rate, evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_18", type="money", mode="calculated", provides="depreciation_deduction_row_2")
def depreciation_deduction_row_2(context):
    desc = field(context, "ca.source_documents.2025_3885a.page_1.field_13", type="text")
    basis = field(context, "ca.source_documents.2025_3885a.page_1.field_15", type="money")
    cite = embedded("(f)")
    instr = instruction(
        "ca.source_documents.2025_3885a_instructions.section_0009",
        "Complete column (a) through column (f) for each tangible asset or group of assets placed in service during the tax\nyear.",
    )
    if desc is None and basis is None:
        return no_value(evidence=[cite, instr])
    deduction = record(
        context,
        "depreciation_deduction.property_2",
        type="money",
        label="(f) California depreciation deduction for property 2",
        description="California depreciation deduction from your records for property 2",
    )
    if deduction is None:
        return no_value(evidence=[cite, instr])
    return value(deduction, evidence=[cite, instr])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_19", type="text", mode="user_entry")
def property_description_property_3(context):
    desc = fact(
        context,
        "property_description.property_3",
        type="text",
        label="(a) Description of property placed in service",
        description="Description of property placed in service for property 3",
    )
    cite = embedded("Description of property")
    if desc is None:
        return no_value(evidence=[cite])
    return value(desc, evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_20", type="date", mode="user_entry")
def date_placed_in_service_property_3(context):
    date_val = fact(
        context,
        "date_placed_in_service.property_3",
        type="date",
        label="(b) Date placed in service mm/dd/yyyy",
        description="Date placed in service for property 3",
    )
    cite = embedded("Date placed in")
    if date_val is None:
        return no_value(evidence=[cite])
    return value(date_val, evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_21", type="money", mode="user_entry")
def california_basis_property_3(context):
    basis = fact(
        context,
        "california_basis.property_3",
        type="money",
        label="(c) California basis for depreciation",
        description="California basis for depreciation for property 3",
    )
    cite = embedded("California basis")
    if basis is None:
        return no_value(evidence=[cite])
    return value(basis, evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_22", type="text", mode="user_entry")
def depreciation_method_property_3(context):
    method = fact(
        context,
        "depreciation_method.property_3",
        type="text",
        label="(d) Method",
        description="Depreciation method for property 3",
    )
    cite = embedded("Method")
    if method is None:
        return no_value(evidence=[cite])
    return value(method, evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_23", type="text", mode="user_entry")
def depreciation_life_or_rate_property_3(context):
    life_or_rate = fact(
        context,
        "depreciation_life_or_rate.property_3",
        type="text",
        label="(e) Life or rate",
        description="Depreciation life or rate for property 3",
    )
    cite = embedded("Life or")
    if life_or_rate is None:
        return no_value(evidence=[cite])
    return value(life_or_rate, evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_24", type="money", mode="calculated", provides="depreciation_deduction_row_3")
def depreciation_deduction_row_3(context):
    desc = field(context, "ca.source_documents.2025_3885a.page_1.field_19", type="text")
    basis = field(context, "ca.source_documents.2025_3885a.page_1.field_21", type="money")
    cite = embedded("(f)")
    instr = instruction(
        "ca.source_documents.2025_3885a_instructions.section_0009",
        "Complete column (a) through column (f) for each tangible asset or group of assets placed in service during the tax\nyear.",
    )
    if desc is None and basis is None:
        return no_value(evidence=[cite, instr])
    deduction = record(
        context,
        "depreciation_deduction.property_3",
        type="money",
        label="(f) California depreciation deduction for property 3",
        description="California depreciation deduction from your records for property 3",
    )
    if deduction is None:
        return no_value(evidence=[cite, instr])
    return value(deduction, evidence=[cite, instr])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_25", type="text", mode="user_entry")
def property_description_property_4(context):
    desc = fact(
        context,
        "property_description.property_4",
        type="text",
        label="(a) Description of property placed in service",
        description="Description of property placed in service for property 4",
    )
    cite = embedded("Description of property")
    if desc is None:
        return no_value(evidence=[cite])
    return value(desc, evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_26", type="date", mode="user_entry")
def date_placed_in_service_property_4(context):
    date_val = fact(
        context,
        "date_placed_in_service.property_4",
        type="date",
        label="(b) Date placed in service mm/dd/yyyy",
        description="Date placed in service for property 4",
    )
    cite = embedded("Date placed in")
    if date_val is None:
        return no_value(evidence=[cite])
    return value(date_val, evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_27", type="money", mode="user_entry")
def california_basis_property_4(context):
    basis = fact(
        context,
        "california_basis.property_4",
        type="money",
        label="(c) California basis for depreciation",
        description="California basis for depreciation for property 4",
    )
    cite = embedded("California basis")
    if basis is None:
        return no_value(evidence=[cite])
    return value(basis, evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_28", type="text", mode="user_entry")
def depreciation_method_property_4(context):
    method = fact(
        context,
        "depreciation_method.property_4",
        type="text",
        label="(d) Method",
        description="Depreciation method for property 4",
    )
    cite = embedded("Method")
    if method is None:
        return no_value(evidence=[cite])
    return value(method, evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_29", type="text", mode="user_entry")
def depreciation_life_or_rate_property_4(context):
    life_or_rate = fact(
        context,
        "depreciation_life_or_rate.property_4",
        type="text",
        label="(e) Life or rate",
        description="Depreciation life or rate for property 4",
    )
    cite = embedded("Life or")
    if life_or_rate is None:
        return no_value(evidence=[cite])
    return value(life_or_rate, evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_30", type="money", mode="calculated", provides="depreciation_deduction_row_4")
def depreciation_deduction_row_4(context):
    desc = field(context, "ca.source_documents.2025_3885a.page_1.field_25", type="text")
    basis = field(context, "ca.source_documents.2025_3885a.page_1.field_27", type="money")
    cite = embedded("(f)")
    instr = instruction(
        "ca.source_documents.2025_3885a_instructions.section_0009",
        "Complete column (a) through column (f) for each tangible asset or group of assets placed in service during the tax\nyear.",
    )
    if desc is None and basis is None:
        return no_value(evidence=[cite, instr])
    deduction = record(
        context,
        "depreciation_deduction.property_4",
        type="money",
        label="(f) California depreciation deduction for property 4",
        description="California depreciation deduction from your records for property 4",
    )
    if deduction is None:
        return no_value(evidence=[cite, instr])
    return value(deduction, evidence=[cite, instr])

@field_rule(
    target="ca.source_documents.2025_3885a.page_1.field_31",
    type="money",
    mode="calculated",
    provides="depreciation_line_3_total",
)
def depreciation_line_3_total(context):
    row_1 = field(context, "ca.source_documents.2025_3885a.page_1.field_12", type="money")
    row_2 = field(context, "ca.source_documents.2025_3885a.page_1.field_18", type="money")
    row_3 = field(context, "ca.source_documents.2025_3885a.page_1.field_24", type="money")
    row_4 = field(context, "ca.source_documents.2025_3885a.page_1.field_30", type="money")
    cite = embedded("4 Add the amounts on line 3, column (f)")
    if row_1 is None and row_2 is None and row_3 is None and row_4 is None:
        return no_value(evidence=[cite])
    r1 = field(context, "ca.source_documents.2025_3885a.page_1.field_12", type="money", blank="zero")
    r2 = field(context, "ca.source_documents.2025_3885a.page_1.field_18", type="money", blank="zero")
    r3 = field(context, "ca.source_documents.2025_3885a.page_1.field_24", type="money", blank="zero")
    r4 = field(context, "ca.source_documents.2025_3885a.page_1.field_30", type="money", blank="zero")
    return value(r1 + r2 + r3 + r4, evidence=[cite])

@field_rule(
    target="ca.source_documents.2025_3885a.page_1.field_32",
    type="money",
    mode="user_entry",
)
def depreciation_prior_year_assets(context):
    amount = fact(
        context,
        "depreciation_prior_year_assets",
        type="money",
        label="California depreciation for assets placed in service prior to 2025.",
        description="California depreciation for assets placed in service prior to 2025",
    )
    cite = embedded("5 California depreciation for assets placed in service prior to 2025.")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(
    target="ca.source_documents.2025_3885a.page_1.field_33",
    type="money",
    mode="calculated",
    provides="total_california_depreciation",
)
def total_california_depreciation(context):
    line_2 = field(context, "ca.source_documents.2025_3885a.page_1.field_6", type="money")
    line_4 = field(context, "ca.source_documents.2025_3885a.page_1.field_31", type="money")
    line_5 = field(context, "ca.source_documents.2025_3885a.page_1.field_32", type="money")
    cite = embedded("6 Total California depreciation from this activity. Add the amounts on line 2, line 4, and line 5")
    if line_2 is None and line_4 is None and line_5 is None:
        return no_value(evidence=[cite])
    l2 = field(context, "ca.source_documents.2025_3885a.page_1.field_6", type="money", blank="zero")
    l4 = field(context, "ca.source_documents.2025_3885a.page_1.field_31", type="money", blank="zero")
    l5 = field(context, "ca.source_documents.2025_3885a.page_1.field_32", type="money", blank="zero")
    return value(l2 + l4 + l5, evidence=[cite])

@field_rule(
    target="ca.source_documents.2025_3885a.page_1.field_34",
    type="money",
    mode="user_entry",
)
def total_federal_depreciation(context):
    amount = fact(
        context,
        "total_federal_depreciation",
        type="money",
        label="Total federal depreciation from this activity. Enter depreciation from federal Form 4562, line 22",
        description="Total federal depreciation from this activity from federal Form 4562, line 22",
    )
    cite = embedded("7 Total federal depreciation from this activity. Enter depreciation from federal Form 4562, line 22")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(
    target="ca.source_documents.2025_3885a.page_1.field_35",
    type="money",
    mode="calculated",
    provides="depreciation_excess_california_over_federal",
)
def depreciation_excess_california_over_federal(context):
    line_6 = field(context, "ca.source_documents.2025_3885a.page_1.field_33", type="money")
    line_7 = field(context, "ca.source_documents.2025_3885a.page_1.field_34", type="money")
    cite = embedded("8 a If line 6 is more than line 7, enter the difference here and see instructions.")
    if line_6 is None and line_7 is None:
        return no_value(evidence=[cite])
    l6 = field(context, "ca.source_documents.2025_3885a.page_1.field_33", type="money", blank="zero")
    l7 = field(context, "ca.source_documents.2025_3885a.page_1.field_34", type="money", blank="zero")
    if l6 > l7:
        return value(l6 - l7, evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(
    target="ca.source_documents.2025_3885a.page_1.field_36",
    type="money",
    mode="calculated",
    provides="depreciation_excess_federal_over_california",
)
def depreciation_excess_federal_over_california(context):
    line_6 = field(context, "ca.source_documents.2025_3885a.page_1.field_33", type="money")
    line_7 = field(context, "ca.source_documents.2025_3885a.page_1.field_34", type="money")
    cite = embedded("b If line 6 is less than line 7, enter the difference here and see instructions.")
    if line_6 is None and line_7 is None:
        return no_value(evidence=[cite])
    l6 = field(context, "ca.source_documents.2025_3885a.page_1.field_33", type="money", blank="zero")
    l7 = field(context, "ca.source_documents.2025_3885a.page_1.field_34", type="money", blank="zero")
    if l6 < l7:
        return value(l7 - l6, evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_37", type="text", mode="user_entry")
def cost_description_amortization_1(context):
    desc = fact(
        context,
        "cost_description.amortization_1",
        type="text",
        label="(a) Description of cost",
        description="Description of cost for amortization 1",
    )
    cite = embedded("Description of cost")
    if desc is None:
        return no_value(evidence=[cite])
    return value(desc, evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_38", type="date", mode="user_entry")
def date_amortization_begins_amortization_1(context):
    date_val = fact(
        context,
        "date_amortization_begins.amortization_1",
        type="date",
        label="(b) Date amortization begins mm/dd/yyyy",
        description="Date amortization begins for amortization 1",
    )
    cite = embedded("Date amortization")
    if date_val is None:
        return no_value(evidence=[cite])
    return value(date_val, evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_39", type="money", mode="user_entry")
def california_basis_amortization_1(context):
    basis = fact(
        context,
        "california_amortization_basis.amortization_1",
        type="money",
        label="(c) California basis for amortization",
        description="California basis for amortization for amortization 1",
    )
    cite = embedded("California basis")
    if basis is None:
        return no_value(evidence=[cite])
    return value(basis, evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_40", type="text", mode="user_entry")
def amortization_code_section_amortization_1(context):
    code_sec = fact(
        context,
        "amortization_code_section.amortization_1",
        type="text",
        label="(d) Code section",
        description="Code section for amortization 1",
    )
    cite = embedded("Code")
    if code_sec is None:
        return no_value(evidence=[cite])
    return value(code_sec, evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_41", type="text", mode="user_entry")
def amortization_period_or_percentage_amortization_1(context):
    period_or_pct = fact(
        context,
        "amortization_period_or_percentage.amortization_1",
        type="text",
        label="(e) Period or percentage",
        description="Period or percentage for amortization 1",
    )
    cite = embedded("Period or")
    if period_or_pct is None:
        return no_value(evidence=[cite])
    return value(period_or_pct, evidence=[cite])

@field_rule(
    target="ca.source_documents.2025_3885a.page_1.field_42",
    type="money",
    mode="calculated",
    provides="amortization_deduction_row_1",
)
def amortization_deduction_row_1(context):
    desc = field(context, "ca.source_documents.2025_3885a.page_1.field_37", type="text")
    basis = field(context, "ca.source_documents.2025_3885a.page_1.field_39", type="money")
    cite = embedded("(f)")
    instr = instruction(
        "ca.source_documents.2025_3885a_instructions.section_0010",
        "Complete column (a) through column (f) for intangible assets placed in service during the tax year.",
    )
    if desc is None and basis is None:
        return no_value(evidence=[cite, instr])
    deduction = record(
        context,
        "amortization_amount.asset_1",
        type="money",
        label="(f) California amortization deduction for asset 1",
        description="California amortization deduction from your records for asset 1",
    )
    if deduction is None:
        return no_value(evidence=[cite, instr])
    return value(deduction, evidence=[cite, instr])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_43", type="text", mode="user_entry")
def cost_description_amortization_2(context):
    desc = fact(
        context,
        "cost_description.amortization_2",
        type="text",
        label="(a) Description of cost",
        description="Description of cost for amortization 2",
    )
    cite = embedded("(a)\nDescription of cost")
    if desc is None:
        return no_value(evidence=[cite])
    return value(desc, evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_44", type="date", mode="user_entry")
def date_amortization_begins_amortization_2(context):
    date_val = fact(
        context,
        "date_amortization_begins.amortization_2",
        type="date",
        label="(b) Date amortization begins mm/dd/yyyy",
        description="Date amortization begins for amortization 2",
    )
    cite = embedded("(b)\nDate amortization")
    if date_val is None:
        return no_value(evidence=[cite])
    return value(date_val, evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_45", type="money", mode="user_entry")
def california_basis_amortization_2(context):
    basis = fact(
        context,
        "california_amortization_basis.amortization_2",
        type="money",
        label="(c) California basis for amortization",
        description="California basis for amortization for amortization 2",
    )
    cite = embedded("(c)\nCalifornia basis\nfor amortization")
    if basis is None:
        return no_value(evidence=[cite])
    return value(basis, evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_46", type="text", mode="user_entry")
def amortization_code_section_amortization_2(context):
    code_sec = fact(
        context,
        "amortization_code_section.amortization_2",
        type="text",
        label="(d) Code section",
        description="Code section for amortization 2",
    )
    cite = embedded("(d)\nCode\nsection")
    if code_sec is None:
        return no_value(evidence=[cite])
    return value(code_sec, evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_47", type="text", mode="user_entry")
def amortization_period_or_percentage_amortization_2(context):
    period_or_pct = fact(
        context,
        "amortization_period_or_percentage.amortization_2",
        type="text",
        label="(e) Period or percentage",
        description="Period or percentage for amortization 2",
    )
    cite = embedded("(e)\nPeriod or\npercentage")
    if period_or_pct is None:
        return no_value(evidence=[cite])
    return value(period_or_pct, evidence=[cite])

@field_rule(
    target="ca.source_documents.2025_3885a.page_1.field_48",
    type="money",
    mode="calculated",
    provides="amortization_deduction_row_2",
)
def amortization_deduction_row_2(context):
    desc = field(context, "ca.source_documents.2025_3885a.page_1.field_43", type="text")
    basis = field(context, "ca.source_documents.2025_3885a.page_1.field_45", type="money")
    cite = embedded("(f)\nCalifornia\namortization deduction")
    instr = instruction(
        "ca.source_documents.2025_3885a_instructions.section_0010",
        "Complete column (a) through column (f) for intangible assets placed in service during the tax year.",
    )
    if desc is None and basis is None:
        return no_value(evidence=[cite, instr])
    deduction = record(
        context,
        "amortization_amount.asset_2",
        type="money",
        label="(f) California amortization deduction for asset 2",
        description="California amortization deduction from your records for asset 2",
    )
    if deduction is None:
        return no_value(evidence=[cite, instr])
    return value(deduction, evidence=[cite, instr])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_49", type="text", mode="user_entry")
def cost_description_amortization_3(context):
    desc = fact(
        context,
        "cost_description.amortization_3",
        type="text",
        label="(a) Description of cost",
        description="Description of cost for amortization 3",
    )
    cite = embedded("(a)\nDescription of cost")
    if desc is None:
        return no_value(evidence=[cite])
    return value(desc, evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_50", type="date", mode="user_entry")
def date_amortization_begins_amortization_3(context):
    date_val = fact(
        context,
        "date_amortization_begins.amortization_3",
        type="date",
        label="(b) Date amortization begins mm/dd/yyyy",
        description="Date amortization begins for amortization 3",
    )
    cite = embedded("(b)\nDate amortization")
    if date_val is None:
        return no_value(evidence=[cite])
    return value(date_val, evidence=[cite])

@field_rule(target="ca.source_documents.2025_3885a.page_1.field_51", type="money", mode="user_entry")
def california_basis_amortization_3(context):
    basis = fact(
        context,
        "california_amortization_basis.amortization_3",
        type="money",
        label="(c) California basis for amortization",
        description="California basis for amortization for amortization 3",
    )
    cite = embedded("(c)\nCalifornia basis\nfor amortization")
    if basis is None:
        return no_value(evidence=[cite])
    return value(basis, evidence=[cite])

@field_rule(
    target="ca.source_documents.2025_3885a.page_1.field_52",
    type="text",
    mode="user_entry",
)
def amortization_code_section_amortization_3(context):
    code_sec = fact(
        context,
        "amortization_code_section.amortization_3",
        type="text",
        label="(d) Code section",
        description="Code section for amortization 3",
    )
    cite = embedded("(d)\nCode\nsection")
    if code_sec is None:
        return no_value(evidence=[cite])
    return value(code_sec, evidence=[cite])

@field_rule(
    target="ca.source_documents.2025_3885a.page_1.field_53",
    type="text",
    mode="user_entry",
)
def amortization_period_or_percentage_amortization_3(context):
    period_or_pct = fact(
        context,
        "amortization_period_or_percentage.amortization_3",
        type="text",
        label="(e) Period or percentage",
        description="Period or percentage for amortization 3",
    )
    cite = embedded("(e)\nPeriod or\npercentage")
    if period_or_pct is None:
        return no_value(evidence=[cite])
    return value(period_or_pct, evidence=[cite])

@field_rule(
    target="ca.source_documents.2025_3885a.page_1.field_54",
    type="money",
    mode="calculated",
    provides="amortization_deduction_row_3",
)
def amortization_deduction_row_3(context):
    desc = field(context, "ca.source_documents.2025_3885a.page_1.field_49", type="text")
    basis = field(context, "ca.source_documents.2025_3885a.page_1.field_51", type="money")
    cite = embedded("(f)\nCalifornia\namortization deduction")
    instr = instruction(
        "ca.source_documents.2025_3885a_instructions.section_0010",
        "Complete column (a) through column (f) for intangible assets placed in service during the tax year.",
    )
    if desc is None and basis is None:
        return no_value(evidence=[cite, instr])
    deduction = record(
        context,
        "amortization_amount.asset_3",
        type="money",
        label="(f) California amortization deduction for asset 3",
        description="California amortization deduction from your records for asset 3",
    )
    if deduction is None:
        return no_value(evidence=[cite, instr])
    return value(deduction, evidence=[cite, instr])

@field_rule(
    target="ca.source_documents.2025_3885a.page_1.field_55",
    type="text",
    mode="user_entry",
)
def cost_description_amortization_4(context):
    desc = fact(
        context,
        "cost_description.amortization_4",
        type="text",
        label="(a) Description of cost",
        description="Description of cost for amortization 4",
    )
    cite = embedded("(a)\nDescription of cost")
    if desc is None:
        return no_value(evidence=[cite])
    return value(desc, evidence=[cite])

@field_rule(
    target="ca.source_documents.2025_3885a.page_1.field_56",
    type="date",
    mode="user_entry",
)
def date_amortization_begins_amortization_4(context):
    date_val = fact(
        context,
        "date_amortization_begins.amortization_4",
        type="date",
        label="(b) Date amortization begins mm/dd/yyyy",
        description="Date amortization begins for amortization 4",
    )
    cite = embedded("(b)\nDate amortization")
    if date_val is None:
        return no_value(evidence=[cite])
    return value(date_val, evidence=[cite])

@field_rule(
    target="ca.source_documents.2025_3885a.page_1.field_57",
    type="money",
    mode="user_entry",
)
def california_basis_amortization_4(context):
    basis = fact(
        context,
        "california_amortization_basis.amortization_4",
        type="money",
        label="(c) California basis for amortization",
        description="California basis for amortization for amortization 4",
    )
    cite = embedded("(c)\nCalifornia basis\nfor amortization")
    if basis is None:
        return no_value(evidence=[cite])
    return value(basis, evidence=[cite])

@field_rule(
    target="ca.source_documents.2025_3885a.page_1.field_58",
    type="text",
    mode="user_entry",
)
def amortization_code_section_amortization_4(context):
    code_sec = fact(
        context,
        "amortization_code_section.amortization_4",
        type="text",
        label="(d) Code section",
        description="Code section for amortization 4",
    )
    cite = embedded("(d)\nCode\nsection")
    if code_sec is None:
        return no_value(evidence=[cite])
    return value(code_sec, evidence=[cite])

@field_rule(
    target="ca.source_documents.2025_3885a.page_1.field_59",
    type="text",
    mode="user_entry",
)
def amortization_period_or_percentage_amortization_4(context):
    period_or_pct = fact(
        context,
        "amortization_period_or_percentage.amortization_4",
        type="text",
        label="(e) Period or percentage",
        description="Period or percentage for amortization 4",
    )
    cite = embedded("(e)\nPeriod or\npercentage")
    if period_or_pct is None:
        return no_value(evidence=[cite])
    return value(period_or_pct, evidence=[cite])

@field_rule(
    target="ca.source_documents.2025_3885a.page_1.field_60",
    type="money",
    mode="calculated",
    provides="amortization_deduction_row_4",
)
def amortization_deduction_row_4(context):
    desc = field(context, "ca.source_documents.2025_3885a.page_1.field_55", type="text")
    basis = field(context, "ca.source_documents.2025_3885a.page_1.field_57", type="money")
    cite = embedded("(f)\nCalifornia\namortization deduction")
    instr = instruction(
        "ca.source_documents.2025_3885a_instructions.section_0010",
        "Complete column (a) through column (f) for intangible assets placed in service during the tax year.",
    )
    if desc is None and basis is None:
        return no_value(evidence=[cite, instr])
    deduction = record(
        context,
        "amortization_amount.asset_4",
        type="money",
        label="(f) California amortization deduction for asset 4",
        description="California amortization deduction from your records for asset 4",
    )
    if deduction is None:
        return no_value(evidence=[cite, instr])
    return value(deduction, evidence=[cite, instr])

@field_rule(
    target="ca.source_documents.2025_3885a.page_1.field_61",
    type="money",
    mode="calculated",
    provides="amortization_line_9_total",
)
def amortization_line_9_total(context):
    row_1 = field(context, "ca.source_documents.2025_3885a.page_1.field_42", type="money")
    row_2 = field(context, "ca.source_documents.2025_3885a.page_1.field_48", type="money")
    row_3 = field(context, "ca.source_documents.2025_3885a.page_1.field_54", type="money")
    row_4 = field(context, "ca.source_documents.2025_3885a.page_1.field_60", type="money")
    cite = embedded("Total California amortization from this activity. Add the amounts on line 9, column (f)")
    if row_1 is None and row_2 is None and row_3 is None and row_4 is None:
        return no_value(evidence=[cite])
    r1 = field(context, "ca.source_documents.2025_3885a.page_1.field_42", type="money", blank="zero")
    r2 = field(context, "ca.source_documents.2025_3885a.page_1.field_48", type="money", blank="zero")
    r3 = field(context, "ca.source_documents.2025_3885a.page_1.field_54", type="money", blank="zero")
    r4 = field(context, "ca.source_documents.2025_3885a.page_1.field_60", type="money", blank="zero")
    return value(r1 + r2 + r3 + r4, evidence=[cite])

@field_rule(
    target="ca.source_documents.2025_3885a.page_1.field_62",
    type="money",
    mode="user_entry",
)
def amortization_prior_year_costs(context):
    amount = fact(
        context,
        "amortization_prior_year_costs",
        type="money",
        label="California amortization of costs that began before 2025.",
        description="California amortization of costs that began before 2025",
    )
    cite = embedded("California amortization of costs that began before 2025.")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(
    target="ca.source_documents.2025_3885a.page_1.field_63",
    type="money",
    mode="calculated",
    provides="total_california_amortization",
)
def total_california_amortization(context):
    line_10 = field(context, "ca.source_documents.2025_3885a.page_1.field_61", type="money")
    line_11 = field(context, "ca.source_documents.2025_3885a.page_1.field_62", type="money")
    cite = embedded("Total California amortization from this activity. Add the amounts on line 10 and line 11")
    if line_10 is None and line_11 is None:
        return no_value(evidence=[cite])
    l10 = field(context, "ca.source_documents.2025_3885a.page_1.field_61", type="money", blank="zero")
    l11 = field(context, "ca.source_documents.2025_3885a.page_1.field_62", type="money", blank="zero")
    return value(l10 + l11, evidence=[cite])

@field_rule(
    target="ca.source_documents.2025_3885a.page_1.field_64",
    type="money",
    mode="user_entry",
)
def total_federal_amortization(context):
    amount = fact(
        context,
        "total_federal_amortization",
        type="money",
        label="Total federal amortization from this activity. Enter amortization from federal Form 4562, line 44.",
        description="Total federal amortization from this activity from federal Form 4562, line 44",
    )
    cite = embedded("Total federal amortization from this activity. Enter amortization from federal Form 4562, line 44")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(
    target="ca.source_documents.2025_3885a.page_1.field_65",
    type="money",
    mode="calculated",
    provides="amortization_excess_california_over_federal",
)
def amortization_excess_california_over_federal(context):
    line_12 = field(context, "ca.source_documents.2025_3885a.page_1.field_63", type="money")
    line_13 = field(context, "ca.source_documents.2025_3885a.page_1.field_64", type="money")
    cite = embedded("14 a If line 12 is more than line 13, enter the difference here and see instructions.")
    if line_12 is None and line_13 is None:
        return no_value(evidence=[cite])
    l12 = field(context, "ca.source_documents.2025_3885a.page_1.field_63", type="money", blank="zero")
    l13 = field(context, "ca.source_documents.2025_3885a.page_1.field_64", type="money", blank="zero")
    if l12 > l13:
        return value(l12 - l13, evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(
    target="ca.source_documents.2025_3885a.page_1.field_66",
    type="money",
    mode="calculated",
    provides="amortization_excess_federal_over_california",
)
def amortization_excess_federal_over_california(context):
    line_12 = field(context, "ca.source_documents.2025_3885a.page_1.field_63", type="money")
    line_13 = field(context, "ca.source_documents.2025_3885a.page_1.field_64", type="money")
    cite = embedded("b If line 12 is less than line 13, enter the difference here and see instructions.")
    if line_12 is None and line_13 is None:
        return no_value(evidence=[cite])
    l12 = field(context, "ca.source_documents.2025_3885a.page_1.field_63", type="money", blank="zero")
    l13 = field(context, "ca.source_documents.2025_3885a.page_1.field_64", type="money", blank="zero")
    if l12 < l13:
        return value(l13 - l12, evidence=[cite])
    return no_value(evidence=[cite])
