@field_rule(target="ma.source_documents.2025_schedule_e.page_1.field_1", type="text", mode="user_entry")
def schedule_e_page_1_taxpayer_name(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Taxpayer name",
        description="Your full name as shown on your Massachusetts tax return.",
    )
    return value(name, evidence=[embedded("Name")])


@field_rule(target="ma.source_documents.2025_schedule_e.page_1.field_2", type="text", mode="user_entry")
def schedule_e_page_1_taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security number",
        description="Your Social Security number.",
    )
    return value(ssn, evidence=[embedded("Social Security number")])


@field_rule(target="ma.source_documents.2025_schedule_e.page_1.field_3", type="money", mode="copied")
def schedule_e_line_1_rents_received(context):
    header_evidence = embedded(
        "From Schedule E-1. Enter in each line below the total amount from each corresponding line from Schedule(s) E-1."
    )
    line_evidence = embedded("1 Rents received")
    has_rental_or_royalty = fact(
        context,
        "taxpayer.has_rental_real_estate_or_royalty_income",
        type="boolean",
        label="Did you have rental real estate or royalty income or loss?",
        description="Indicate whether you are reporting rental real estate or royalty income or loss from Schedule(s) E-1.",
    )
    if not has_rental_or_royalty:
        return no_value(evidence=[header_evidence, line_evidence])
    amount = semantic_value(context, "schedule_e1.line_1_rents_received", type="money")
    if amount is None:
        amount = fact(
            context,
            "rents_received",
            type="money",
            label="Rents received",
            description="Total rents received from Schedule(s) E-1, line 1.",
        )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence])
    return value(amount, evidence=[header_evidence, line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_1.field_4", type="money", mode="copied")
def schedule_e_line_2_royalties_received(context):
    header_evidence = embedded(
        "From Schedule E-1. Enter in each line below the total amount from each corresponding line from Schedule(s) E-1."
    )
    line_evidence = embedded("2 Royalties received")
    has_rental_or_royalty = fact(
        context,
        "taxpayer.has_rental_real_estate_or_royalty_income",
        type="boolean",
        label="Did you have rental real estate or royalty income or loss?",
        description="Indicate whether you are reporting rental real estate or royalty income or loss from Schedule(s) E-1.",
    )
    if not has_rental_or_royalty:
        return no_value(evidence=[header_evidence, line_evidence])
    amount = semantic_value(context, "schedule_e1.line_2_royalties_received", type="money")
    if amount is None:
        amount = fact(
            context,
            "royalties_received",
            type="money",
            label="Royalties received",
            description="Total royalties received from Schedule(s) E-1, line 2.",
        )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence])
    return value(amount, evidence=[header_evidence, line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_1.field_5", type="money", mode="copied")
def schedule_e_line_3_advertising(context):
    header_evidence = embedded(
        "From Schedule E-1. Enter in each line below the total amount from each corresponding line from Schedule(s) E-1."
    )
    line_evidence = embedded("3 Advertising")
    has_rental_or_royalty = fact(
        context,
        "taxpayer.has_rental_real_estate_or_royalty_income",
        type="boolean",
        label="Did you have rental real estate or royalty income or loss?",
        description="Indicate whether you are reporting rental real estate or royalty income or loss from Schedule(s) E-1.",
    )
    if not has_rental_or_royalty:
        return no_value(evidence=[header_evidence, line_evidence])
    amount = semantic_value(context, "schedule_e1.line_3_advertising", type="money")
    if amount is None:
        amount = fact(
            context,
            "advertising_expense",
            type="money",
            label="Advertising",
            description="Total advertising expenses from Schedule(s) E-1, line 3.",
        )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence])
    return value(amount, evidence=[header_evidence, line_evidence])

@field_rule(target="ma.source_documents.2025_schedule_e.page_1.field_6", type="money", mode="copied")
def schedule_e_line_4_auto_and_travel(context):
    header_evidence = embedded(
        "From Schedule E-1. Enter in each line below the total amount from each corresponding line from Schedule(s) E-1."
    )
    line_evidence = embedded("4 Auto and travel")
    has_rental_or_royalty = fact(
        context,
        "taxpayer.has_rental_real_estate_or_royalty_income",
        type="boolean",
        label="Did you have rental real estate or royalty income or loss?",
        description="Indicate whether you are reporting rental real estate or royalty income or loss from Schedule(s) E-1.",
    )
    if not has_rental_or_royalty:
        return no_value(evidence=[header_evidence, line_evidence])
    amount = semantic_value(context, "schedule_e1.line_4_auto_and_travel", type="money")
    if amount is None:
        amount = fact(
            context,
            "auto_and_travel_expense",
            type="money",
            label="Auto and travel",
            description="Total auto and travel expenses from Schedule(s) E-1, line 4.",
        )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence])
    return value(amount, evidence=[header_evidence, line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_1.field_7", type="money", mode="copied")
def schedule_e_line_5_cleaning_and_maintenance(context):
    header_evidence = embedded(
        "From Schedule E-1. Enter in each line below the total amount from each corresponding line from Schedule(s) E-1."
    )
    line_evidence = embedded("5 Cleaning and maintenance")
    has_rental_or_royalty = fact(
        context,
        "taxpayer.has_rental_real_estate_or_royalty_income",
        type="boolean",
        label="Did you have rental real estate or royalty income or loss?",
        description="Indicate whether you are reporting rental real estate or royalty income or loss from Schedule(s) E-1.",
    )
    if not has_rental_or_royalty:
        return no_value(evidence=[header_evidence, line_evidence])
    amount = semantic_value(context, "schedule_e1.line_5_cleaning_and_maintenance", type="money")
    if amount is None:
        amount = fact(
            context,
            "cleaning_and_maintenance_expense",
            type="money",
            label="Cleaning and maintenance",
            description="Total cleaning and maintenance expenses from Schedule(s) E-1, line 5.",
        )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence])
    return value(amount, evidence=[header_evidence, line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_1.field_8", type="money", mode="copied")
def schedule_e_line_6_commissions(context):
    header_evidence = embedded(
        "From Schedule E-1. Enter in each line below the total amount from each corresponding line from Schedule(s) E-1."
    )
    line_evidence = embedded("6 Commissions")
    has_rental_or_royalty = fact(
        context,
        "taxpayer.has_rental_real_estate_or_royalty_income",
        type="boolean",
        label="Did you have rental real estate or royalty income or loss?",
        description="Indicate whether you are reporting rental real estate or royalty income or loss from Schedule(s) E-1.",
    )
    if not has_rental_or_royalty:
        return no_value(evidence=[header_evidence, line_evidence])
    amount = semantic_value(context, "schedule_e1.line_6_commissions", type="money")
    if amount is None:
        amount = fact(
            context,
            "commissions_expense",
            type="money",
            label="Commissions",
            description="Total commissions expenses from Schedule(s) E-1, line 6.",
        )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence])
    return value(amount, evidence=[header_evidence, line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_1.field_9", type="money", mode="copied")
def schedule_e_line_7_insurance(context):
    header_evidence = embedded(
        "From Schedule E-1. Enter in each line below the total amount from each corresponding line from Schedule(s) E-1."
    )
    line_evidence = embedded("7 Insurance")
    has_rental_or_royalty = fact(
        context,
        "taxpayer.has_rental_real_estate_or_royalty_income",
        type="boolean",
        label="Did you have rental real estate or royalty income or loss?",
        description="Indicate whether you are reporting rental real estate or royalty income or loss from Schedule(s) E-1.",
    )
    if not has_rental_or_royalty:
        return no_value(evidence=[header_evidence, line_evidence])
    amount = semantic_value(context, "schedule_e1.line_7_insurance", type="money")
    if amount is None:
        amount = fact(
            context,
            "insurance_expense",
            type="money",
            label="Insurance",
            description="Total insurance expenses from Schedule(s) E-1, line 7.",
        )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence])
    return value(amount, evidence=[header_evidence, line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_1.field_10", type="money", mode="copied")
def schedule_e_line_8_legal_and_other_professional_fees(context):
    header_evidence = embedded(
        "From Schedule E-1. Enter in each line below the total amount from each corresponding line from Schedule(s) E-1."
    )
    line_evidence = embedded("8 Legal and other professional fees")
    has_rental_or_royalty = fact(
        context,
        "taxpayer.has_rental_real_estate_or_royalty_income",
        type="boolean",
        label="Did you have rental real estate or royalty income or loss?",
        description="Indicate whether you are reporting rental real estate or royalty income or loss from Schedule(s) E-1.",
    )
    if not has_rental_or_royalty:
        return no_value(evidence=[header_evidence, line_evidence])
    amount = semantic_value(context, "schedule_e1.line_8_legal_and_professional_fees", type="money")
    if amount is None:
        amount = fact(
            context,
            "legal_and_professional_fees_expense",
            type="money",
            label="Legal and other professional fees",
            description="Total legal and other professional fees from Schedule(s) E-1, line 8.",
        )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence])
    return value(amount, evidence=[header_evidence, line_evidence])

@field_rule(target="ma.source_documents.2025_schedule_e.page_1.field_11", type="money", mode="copied")
def schedule_e_line_9_management_fees(context):
    header_evidence = embedded(
        "From Schedule E-1. Enter in each line below the total amount from each corresponding line from Schedule(s) E-1."
    )
    line_evidence = embedded("9 Management fees")
    has_rental_or_royalty = fact(
        context,
        "taxpayer.has_rental_real_estate_or_royalty_income",
        type="boolean",
        label="Did you have rental real estate or royalty income or loss?",
        description="Indicate whether you are reporting rental real estate or royalty income or loss from Schedule(s) E-1.",
    )
    if not has_rental_or_royalty:
        return no_value(evidence=[header_evidence, line_evidence])
    amount = semantic_value(context, "schedule_e1.line_9_management_fees", type="money")
    if amount is None:
        amount = fact(
            context,
            "management_fees_expense",
            type="money",
            label="Management fees",
            description="Total management fees from Schedule(s) E-1, line 9.",
        )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence])
    return value(amount, evidence=[header_evidence, line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_1.field_12", type="money", mode="copied")
def schedule_e_line_10_mortgage_interest(context):
    header_evidence = embedded(
        "From Schedule E-1. Enter in each line below the total amount from each corresponding line from Schedule(s) E-1."
    )
    line_evidence = embedded("10 Mortgage interest paid to banks, etc.")
    has_rental_or_royalty = fact(
        context,
        "taxpayer.has_rental_real_estate_or_royalty_income",
        type="boolean",
        label="Did you have rental real estate or royalty income or loss?",
        description="Indicate whether you are reporting rental real estate or royalty income or loss from Schedule(s) E-1.",
    )
    if not has_rental_or_royalty:
        return no_value(evidence=[header_evidence, line_evidence])
    amount = semantic_value(context, "schedule_e1.line_10_mortgage_interest", type="money")
    if amount is None:
        amount = fact(
            context,
            "mortgage_interest_expense",
            type="money",
            label="Mortgage interest paid to banks, etc.",
            description="Total mortgage interest paid to banks, etc. from Schedule(s) E-1, line 10.",
        )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence])
    return value(amount, evidence=[header_evidence, line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_1.field_13", type="money", mode="copied")
def schedule_e_line_11_other_interest(context):
    header_evidence = embedded(
        "From Schedule E-1. Enter in each line below the total amount from each corresponding line from Schedule(s) E-1."
    )
    line_evidence = embedded("11 Other interest")
    instr_evidence = instruction(
        "ma.source_documents.2025_schedule_e.section_0002",
        "Taxpayers should take the Massachusetts limitation into account when\ncalculating the amount of interest entered on Line 11.",
    )
    has_rental_or_royalty = fact(
        context,
        "taxpayer.has_rental_real_estate_or_royalty_income",
        type="boolean",
        label="Did you have rental real estate or royalty income or loss?",
        description="Indicate whether you are reporting rental real estate or royalty income or loss from Schedule(s) E-1.",
    )
    if not has_rental_or_royalty:
        return no_value(evidence=[header_evidence, line_evidence, instr_evidence])
    amount = semantic_value(context, "schedule_e1.line_11_other_interest", type="money")
    if amount is None:
        amount = fact(
            context,
            "other_interest_expense",
            type="money",
            label="Other interest",
            description="Total other interest from Schedule(s) E-1, line 11, taking into account the Massachusetts IRC § 163(j) business interest limitation.",
        )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence, instr_evidence])
    return value(amount, evidence=[header_evidence, line_evidence, instr_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_1.field_14", type="money", mode="copied")
def schedule_e_line_12_repairs(context):
    header_evidence = embedded(
        "From Schedule E-1. Enter in each line below the total amount from each corresponding line from Schedule(s) E-1."
    )
    line_evidence = embedded("12 Repairs")
    has_rental_or_royalty = fact(
        context,
        "taxpayer.has_rental_real_estate_or_royalty_income",
        type="boolean",
        label="Did you have rental real estate or royalty income or loss?",
        description="Indicate whether you are reporting rental real estate or royalty income or loss from Schedule(s) E-1.",
    )
    if not has_rental_or_royalty:
        return no_value(evidence=[header_evidence, line_evidence])
    amount = semantic_value(context, "schedule_e1.line_12_repairs", type="money")
    if amount is None:
        amount = fact(
            context,
            "repairs_expense",
            type="money",
            label="Repairs",
            description="Total repairs expenses from Schedule(s) E-1, line 12.",
        )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence])
    return value(amount, evidence=[header_evidence, line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_1.field_15", type="money", mode="copied")
def schedule_e_line_13_supplies(context):
    header_evidence = embedded(
        "From Schedule E-1. Enter in each line below the total amount from each corresponding line from Schedule(s) E-1."
    )
    line_evidence = embedded("13 Supplies")
    has_rental_or_royalty = fact(
        context,
        "taxpayer.has_rental_real_estate_or_royalty_income",
        type="boolean",
        label="Did you have rental real estate or royalty income or loss?",
        description="Indicate whether you are reporting rental real estate or royalty income or loss from Schedule(s) E-1.",
    )
    if not has_rental_or_royalty:
        return no_value(evidence=[header_evidence, line_evidence])
    amount = semantic_value(context, "schedule_e1.line_13_supplies", type="money")
    if amount is None:
        amount = fact(
            context,
            "supplies_expense",
            type="money",
            label="Supplies",
            description="Total supplies expenses from Schedule(s) E-1, line 13.",
        )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence])
    return value(amount, evidence=[header_evidence, line_evidence])

@field_rule(target="ma.source_documents.2025_schedule_e.page_1.field_16", type="money", mode="copied")
def schedule_e_line_14_taxes(context):
    header_evidence = embedded(
        "From Schedule E-1. Enter in each line below the total amount from each corresponding line from Schedule(s) E-1."
    )
    line_evidence = embedded("14 Taxes.")
    has_rental_or_royalty = fact(
        context,
        "taxpayer.has_rental_real_estate_or_royalty_income",
        type="boolean",
        label="Did you have rental real estate or royalty income or loss?",
        description="Indicate whether you are reporting rental real estate or royalty income or loss from Schedule(s) E-1.",
    )
    if not has_rental_or_royalty:
        return no_value(evidence=[header_evidence, line_evidence])
    amount = semantic_value(context, "schedule_e1.line_14_taxes", type="money")
    if amount is None:
        amount = fact(
            context,
            "taxes_expense",
            type="money",
            label="Taxes",
            description="Total taxes expenses from Schedule(s) E-1, line 14.",
        )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence])
    return value(amount, evidence=[header_evidence, line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_1.field_17", type="money", mode="copied")
def schedule_e_line_15_utilities(context):
    header_evidence = embedded(
        "From Schedule E-1. Enter in each line below the total amount from each corresponding line from Schedule(s) E-1."
    )
    line_evidence = embedded("15 Utilities")
    has_rental_or_royalty = fact(
        context,
        "taxpayer.has_rental_real_estate_or_royalty_income",
        type="boolean",
        label="Did you have rental real estate or royalty income or loss?",
        description="Indicate whether you are reporting rental real estate or royalty income or loss from Schedule(s) E-1.",
    )
    if not has_rental_or_royalty:
        return no_value(evidence=[header_evidence, line_evidence])
    amount = semantic_value(context, "schedule_e1.line_15_utilities", type="money")
    if amount is None:
        amount = fact(
            context,
            "utilities_expense",
            type="money",
            label="Utilities",
            description="Total utilities expenses from Schedule(s) E-1, line 15.",
        )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence])
    return value(amount, evidence=[header_evidence, line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_1.field_18", type="money", mode="copied")
def schedule_e_line_16_other_expenses(context):
    header_evidence = embedded(
        "From Schedule E-1. Enter in each line below the total amount from each corresponding line from Schedule(s) E-1."
    )
    line_evidence = embedded("16 Other expenses.")
    instr_evidence = instruction(
        "ma.source_documents.2025_schedule_e.section_0003",
        "Massachusetts does not conform to IRC § 174A for tax year 2025 or any\nprior tax years. For Massachusetts purposes, all research and experi-\nmental costs must be capitalized and recovered through amortization de-\nductions pursuant to IRC § 174 as amended and in effect prior to Public\nLaw 119-21.",
    )
    has_rental_or_royalty = fact(
        context,
        "taxpayer.has_rental_real_estate_or_royalty_income",
        type="boolean",
        label="Did you have rental real estate or royalty income or loss?",
        description="Indicate whether you are reporting rental real estate or royalty income or loss from Schedule(s) E-1.",
    )
    if not has_rental_or_royalty:
        return no_value(evidence=[header_evidence, line_evidence, instr_evidence])
    amount = semantic_value(context, "schedule_e1.line_16_other_expenses", type="money")
    if amount is None:
        amount = fact(
            context,
            "other_expenses",
            type="money",
            label="Other expenses",
            description="Total other expenses from Schedule(s) E-1, line 16, capitalizing and amortizing research and experimental costs under IRC § 174 prior to Public Law 119-21.",
        )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence, instr_evidence])
    return value(amount, evidence=[header_evidence, line_evidence, instr_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_1.field_19", type="money", mode="copied")
def schedule_e_line_17_expenses_subtotal(context):
    header_evidence = embedded(
        "From Schedule E-1. Enter in each line below the total amount from each corresponding line from Schedule(s) E-1."
    )
    line_evidence = embedded("17 Add lines 3 through 16")
    has_rental_or_royalty = fact(
        context,
        "taxpayer.has_rental_real_estate_or_royalty_income",
        type="boolean",
        label="Did you have rental real estate or royalty income or loss?",
        description="Indicate whether you are reporting rental real estate or royalty income or loss from Schedule(s) E-1.",
    )
    if not has_rental_or_royalty:
        return no_value(evidence=[header_evidence, line_evidence])
    amount = semantic_value(
        context,
        "rental_and_royalty_expenses_lines_3_through_16",
        type="money",
    )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence])
    return value(amount, evidence=[header_evidence, line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_1.field_20", type="money", mode="copied")
def schedule_e_line_18_depreciation_or_depletion(context):
    header_evidence = embedded(
        "From Schedule E-1. Enter in each line below the total amount from each corresponding line from Schedule(s) E-1."
    )
    line_evidence = embedded("18 Depreciation expense or depletion")
    instr_evidence = instruction(
        "ma.source_documents.2025_schedule_e.section_0004",
        "Line 18 should include the amount of the federal IRC § 179 expense de-\nduction within the Massachusetts limit of $1,250,000.",
    )
    has_rental_or_royalty = fact(
        context,
        "taxpayer.has_rental_real_estate_or_royalty_income",
        type="boolean",
        label="Did you have rental real estate or royalty income or loss?",
        description="Indicate whether you are reporting rental real estate or royalty income or loss from Schedule(s) E-1.",
    )
    if not has_rental_or_royalty:
        return no_value(evidence=[header_evidence, line_evidence, instr_evidence])
    amount = semantic_value(context, "schedule_e1.line_18_depreciation_or_depletion", type="money")
    if amount is None:
        amount = fact(
            context,
            "depreciation_or_depletion_expense",
            type="money",
            label="Depreciation expense or depletion",
            description="Total depreciation expense or depletion from Schedule(s) E-1, line 18, including IRC § 179 expense deduction within Massachusetts limits and excluding the federal IRC § 168(n) special depreciation allowance.",
        )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence, instr_evidence])
    return value(amount, evidence=[header_evidence, line_evidence, instr_evidence])

@field_rule(target="ma.source_documents.2025_schedule_e.page_1.field_21", type="money", mode="copied")
def schedule_e_line_19_total_expenses(context):
    header_evidence = embedded(
        "From Schedule E-1. Enter in each line below the total amount from each corresponding line from Schedule(s) E-1."
    )
    line_evidence = embedded("19 Total expenses. Add lines 17 and 18")
    has_rental_or_royalty = fact(
        context,
        "taxpayer.has_rental_real_estate_or_royalty_income",
        type="boolean",
        label="Did you have rental real estate or royalty income or loss?",
        description="Indicate whether you are reporting rental real estate or royalty income or loss from Schedule(s) E-1.",
    )
    if not has_rental_or_royalty:
        return no_value(evidence=[header_evidence, line_evidence])
    amount = semantic_value(
        context,
        "total_rental_and_royalty_expenses",
        type="money",
    )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence])
    return value(amount, evidence=[header_evidence, line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_1.field_22", type="boolean", mode="copied")
def schedule_e_line_20_income_or_loss_is_loss(context):
    header_evidence = embedded(
        "From Schedule E-1. Enter in each line below the total amount from each corresponding line from Schedule(s) E-1."
    )
    line_evidence = embedded(
        "20 Income or (loss) from rental real estate or royalty properties. Subtract line 19 from line 1 (rents) and/or line 2 (royalties)"
    )
    oval_evidence = embedded("Fill in oval if showing a loss")
    has_rental_or_royalty = fact(
        context,
        "taxpayer.has_rental_real_estate_or_royalty_income",
        type="boolean",
        label="Did you have rental real estate or royalty income or loss?",
        description="Indicate whether you are reporting rental real estate or royalty income or loss from Schedule(s) E-1.",
    )
    if not has_rental_or_royalty:
        return value(boolean(False), evidence=[header_evidence, line_evidence, oval_evidence])
    is_loss = semantic_value(
        context,
        "rental_real_estate_or_royalty_income_or_loss_is_loss",
        type="boolean",
    )
    if is_loss is True:
        return value(boolean(True), evidence=[header_evidence, line_evidence, oval_evidence])
    return value(boolean(False), evidence=[header_evidence, line_evidence, oval_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_1.field_23", type="money", mode="copied")
def schedule_e_line_20_income_or_loss(context):
    header_evidence = embedded(
        "From Schedule E-1. Enter in each line below the total amount from each corresponding line from Schedule(s) E-1."
    )
    line_evidence = embedded(
        "20 Income or (loss) from rental real estate or royalty properties. Subtract line 19 from line 1 (rents) and/or line 2 (royalties)"
    )
    has_rental_or_royalty = fact(
        context,
        "taxpayer.has_rental_real_estate_or_royalty_income",
        type="boolean",
        label="Did you have rental real estate or royalty income or loss?",
        description="Indicate whether you are reporting rental real estate or royalty income or loss from Schedule(s) E-1.",
    )
    if not has_rental_or_royalty:
        return no_value(evidence=[header_evidence, line_evidence])
    amount = semantic_value(
        context,
        "rental_real_estate_or_royalty_income_or_loss",
        type="money",
    )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence])
    return value(amount, evidence=[header_evidence, line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_1.field_24", type="boolean", mode="copied")
def schedule_e_line_21_deductible_loss_is_loss(context):
    header_evidence = embedded(
        "From Schedule E-1. Enter in each line below the total amount from each corresponding line from Schedule(s) E-1."
    )
    line_evidence = embedded("21 Deductible rental real estate (loss)")
    oval_evidence = embedded("Fill in oval if showing a loss")
    instr_evidence = instruction(
        "ma.source_documents.2025_schedule_e.section_0007",
        "Line 21. This line must be completed if all or part of your loss in line 20\nis deductible.",
    )
    has_rental_or_royalty = fact(
        context,
        "taxpayer.has_rental_real_estate_or_royalty_income",
        type="boolean",
        label="Did you have rental real estate or royalty income or loss?",
        description="Indicate whether you are reporting rental real estate or royalty income or loss from Schedule(s) E-1.",
    )
    if not has_rental_or_royalty:
        return value(
            boolean(False),
            evidence=[header_evidence, line_evidence, oval_evidence, instr_evidence],
        )
    is_loss = semantic_value(
        context,
        "rental_real_estate_deductible_loss_is_loss",
        type="boolean",
    )
    if is_loss is True:
        return value(
            boolean(True),
            evidence=[header_evidence, line_evidence, oval_evidence, instr_evidence],
        )
    return value(
        boolean(False),
        evidence=[header_evidence, line_evidence, oval_evidence, instr_evidence],
    )


@field_rule(target="ma.source_documents.2025_schedule_e.page_1.field_25", type="money", mode="copied")
def schedule_e_line_21_deductible_loss(context):
    header_evidence = embedded(
        "From Schedule E-1. Enter in each line below the total amount from each corresponding line from Schedule(s) E-1."
    )
    line_evidence = embedded("21 Deductible rental real estate (loss)")
    instr_evidence = instruction(
        "ma.source_documents.2025_schedule_e.section_0007",
        "Line 21. This line must be completed if all or part of your loss in line 20\nis deductible.",
    )
    has_rental_or_royalty = fact(
        context,
        "taxpayer.has_rental_real_estate_or_royalty_income",
        type="boolean",
        label="Did you have rental real estate or royalty income or loss?",
        description="Indicate whether you are reporting rental real estate or royalty income or loss from Schedule(s) E-1.",
    )
    if not has_rental_or_royalty:
        return no_value(evidence=[header_evidence, line_evidence, instr_evidence])
    has_deductible_loss = semantic_value(
        context,
        "rental_real_estate_deductible_loss_is_loss",
        type="boolean",
    )
    if has_deductible_loss is not True:
        return no_value(evidence=[header_evidence, line_evidence, instr_evidence])
    amount = fact(
        context,
        "deductible_rental_real_estate_loss",
        type="money",
        label="Deductible rental real estate (loss)",
        description="Total deductible rental real estate loss from Schedule(s) E-1, line 21 (see U.S. Schedule E, line 22).",
    )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence, instr_evidence])
    return value(amount, evidence=[header_evidence, line_evidence, instr_evidence])

@field_rule(
    target="ma.source_documents.2025_schedule_e.page_1.field_26",
    type="money",
    mode="calculated",
    provides="rental_and_royalty_income",
)
def schedule_e_page_1_line_22_rental_and_royalty_income(context):
    income = semantic_value(
        context,
        "rental_real_estate_and_royalty_income",
        type="money",
        blank="zero",
    )
    return value(
        income,
        evidence=[
            embedded("22 Income. Enter positive amounts shown on line 20. Do not include any (losses) 22"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_e.page_1.field_27",
    type="boolean",
    mode="calculated",
    provides="rental_and_royalty_losses_is_loss",
)
def schedule_e_page_1_line_23_losses_is_loss(context):
    line_23 = field(
        context,
        "ma.source_documents.2025_schedule_e.page_1.field_28",
        type="money",
        blank="zero",
    )
    is_loss = line_23 > dollars(0)
    return value(
        is_loss,
        evidence=[
            embedded("if a loss in line 23, fill in oval"),
            embedded("23 (Losses). Add royalty (losses) from line 20 and rental real estate (losses) from line 21 23"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_e.page_1.field_28",
    type="money",
    mode="calculated",
    provides="rental_and_royalty_losses",
)
def schedule_e_page_1_line_23_rental_and_royalty_losses(context):
    losses = semantic_value(
        context,
        "rental_real_estate_and_royalty_losses",
        type="money",
        blank="zero",
    )
    return value(
        abs(losses),
        evidence=[
            embedded("23 (Losses). Add royalty (losses) from line 20 and rental real estate (losses) from line 21 23"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_e.page_1.field_29",
    type="boolean",
    mode="calculated",
    provides="total_rental_real_estate_and_royalty_income_or_loss_is_loss",
)
def schedule_e_page_1_line_24_total_is_loss(context):
    line_22 = field(
        context,
        "ma.source_documents.2025_schedule_e.page_1.field_26",
        type="money",
        blank="zero",
    )
    line_23 = field(
        context,
        "ma.source_documents.2025_schedule_e.page_1.field_28",
        type="money",
        blank="zero",
    )
    is_loss = (line_22 - line_23) < dollars(0)
    return value(
        is_loss,
        evidence=[
            embedded("if a loss in line 24, fill in oval"),
            embedded("24 Total rental real estate and royalty income or (loss). (Enter loss as negative amount.) 24"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_e.page_1.field_30",
    type="money",
    mode="calculated",
    provides="total_rental_real_estate_and_royalty_income_or_loss",
)
def schedule_e_page_1_line_24_total_income_or_loss(context):
    line_22 = field(
        context,
        "ma.source_documents.2025_schedule_e.page_1.field_26",
        type="money",
        blank="zero",
    )
    line_23 = field(
        context,
        "ma.source_documents.2025_schedule_e.page_1.field_28",
        type="money",
        blank="zero",
    )
    total = line_22 - line_23
    return value(
        total,
        evidence=[
            embedded("24 Total rental real estate and royalty income or (loss). (Enter loss as negative amount.) 24"),
        ],
    )

@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_1", type="text", mode="user_entry")
def schedule_e_page_2_taxpayer_name(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Taxpayer name",
        description="Your full name as shown on your Massachusetts tax return.",
    )
    return value(name, evidence=[embedded("Name")])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_2", type="text", mode="user_entry")
def schedule_e_page_2_taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security number",
        description="Your Social Security number.",
    )
    return value(ssn, evidence=[embedded("Social Security number")])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_3", type="money", mode="copied")
def schedule_e_line_25_passive_loss_allowed(context):
    line_evidence = embedded("25 Passive loss allowed. (Enter as positive amount.)")
    has_partnership_or_s_corp = fact(
        context,
        "taxpayer.has_partnership_or_s_corporation_income",
        type="boolean",
        label="Did you have partnership or S corporation income or loss?",
        description="Indicate whether you are reporting partnership or S corporation income or loss from Schedule(s) E-2.",
    )
    if not has_partnership_or_s_corp:
        return no_value(evidence=[line_evidence])
    amount = fact(
        context,
        "passive_loss_allowed",
        type="money",
        label="Passive loss allowed",
        description="Total passive loss allowed from Schedule(s) E-2, line 1 (enter as positive amount).",
    )
    if amount is None:
        return no_value(evidence=[line_evidence])
    return value(amount, evidence=[line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_4", type="money", mode="copied")
def schedule_e_line_26_passive_income(context):
    line_evidence = embedded("26 Passive income")
    has_partnership_or_s_corp = fact(
        context,
        "taxpayer.has_partnership_or_s_corporation_income",
        type="boolean",
        label="Did you have partnership or S corporation income or loss?",
        description="Indicate whether you are reporting partnership or S corporation income or loss from Schedule(s) E-2.",
    )
    if not has_partnership_or_s_corp:
        return no_value(evidence=[line_evidence])
    amount = fact(
        context,
        "passive_income",
        type="money",
        label="Passive income",
        description="Total passive income from Schedule(s) E-2, line 2.",
    )
    if amount is None:
        return no_value(evidence=[line_evidence])
    return value(amount, evidence=[line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_5", type="money", mode="copied")
def schedule_e_line_27_nonpassive_loss(context):
    line_evidence = embedded("27 Non-passive loss. (Enter as positive amount.)")
    has_partnership_or_s_corp = fact(
        context,
        "taxpayer.has_partnership_or_s_corporation_income",
        type="boolean",
        label="Did you have partnership or S corporation income or loss?",
        description="Indicate whether you are reporting partnership or S corporation income or loss from Schedule(s) E-2.",
    )
    if not has_partnership_or_s_corp:
        return no_value(evidence=[line_evidence])
    amount = fact(
        context,
        "nonpassive_loss",
        type="money",
        label="Non-passive loss",
        description="Total non-passive loss from Schedule(s) E-2, line 3 (enter as positive amount).",
    )
    if amount is None:
        return no_value(evidence=[line_evidence])
    return value(amount, evidence=[line_evidence])

@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_6", type="money", mode="copied")
def schedule_e_line_28_section_179_expense_deduction(context):
    line_evidence = embedded("28 IRC § 179 expense deduction. (Enter as positive amount.)")
    has_partnership_or_s_corp = fact(
        context,
        "taxpayer.has_partnership_or_s_corporation_income",
        type="boolean",
        label="Did you have partnership or S corporation income or loss?",
        description="Indicate whether you are reporting partnership or S corporation income or loss from Schedule(s) E-2.",
    )
    if not has_partnership_or_s_corp:
        return no_value(evidence=[line_evidence])
    amount = fact(
        context,
        "section_179_expense_deduction",
        type="money",
        label="IRC § 179 expense deduction",
        description="Total IRC § 179 expense deduction from Schedule(s) E-2, line 4 (enter as positive amount).",
    )
    if amount is None:
        return no_value(evidence=[line_evidence])
    return value(amount, evidence=[line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_7", type="money", mode="copied")
def schedule_e_line_29_nonpassive_income(context):
    line_evidence = embedded("29 Non-passive income")
    has_partnership_or_s_corp = fact(
        context,
        "taxpayer.has_partnership_or_s_corporation_income",
        type="boolean",
        label="Did you have partnership or S corporation income or loss?",
        description="Indicate whether you are reporting partnership or S corporation income or loss from Schedule(s) E-2.",
    )
    if not has_partnership_or_s_corp:
        return no_value(evidence=[line_evidence])
    amount = fact(
        context,
        "nonpassive_income",
        type="money",
        label="Non-passive income",
        description="Total non-passive income from Schedule(s) E-2, line 5.",
    )
    if amount is None:
        return no_value(evidence=[line_evidence])
    return value(amount, evidence=[line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_8", type="money", mode="copied")
def schedule_e_line_30_combined_passive_and_nonpassive_income(context):
    line_evidence = embedded("30 Combine lines 26 and 29")
    has_partnership_or_s_corp = fact(
        context,
        "taxpayer.has_partnership_or_s_corporation_income",
        type="boolean",
        label="Did you have partnership or S corporation income or loss?",
        description="Indicate whether you are reporting partnership or S corporation income or loss from Schedule(s) E-2.",
    )
    if not has_partnership_or_s_corp:
        return no_value(evidence=[line_evidence])
    amount = semantic_value(
        context,
        "combined_passive_and_nonpassive_income",
        type="money",
    )
    if amount is None:
        return no_value(evidence=[line_evidence])
    return value(amount, evidence=[line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_9", type="boolean", mode="copied")
def schedule_e_line_31_combined_losses_and_deductions_is_loss(context):
    line_evidence = embedded("31 Combine lines 25, 27 and 28")
    oval_evidence = embedded("Fill in oval if showing a loss")
    has_partnership_or_s_corp = fact(
        context,
        "taxpayer.has_partnership_or_s_corporation_income",
        type="boolean",
        label="Did you have partnership or S corporation income or loss?",
        description="Indicate whether you are reporting partnership or S corporation income or loss from Schedule(s) E-2.",
    )
    if not has_partnership_or_s_corp:
        return value(boolean(False), evidence=[line_evidence, oval_evidence])
    is_loss = semantic_value(
        context,
        "combined_losses_and_deductions_is_loss",
        type="boolean",
    )
    if is_loss is True:
        return value(boolean(True), evidence=[line_evidence, oval_evidence])
    return value(boolean(False), evidence=[line_evidence, oval_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_10", type="money", mode="copied")
def schedule_e_line_31_combined_losses_and_deductions(context):
    line_evidence = embedded("31 Combine lines 25, 27 and 28")
    has_partnership_or_s_corp = fact(
        context,
        "taxpayer.has_partnership_or_s_corporation_income",
        type="boolean",
        label="Did you have partnership or S corporation income or loss?",
        description="Indicate whether you are reporting partnership or S corporation income or loss from Schedule(s) E-2.",
    )
    if not has_partnership_or_s_corp:
        return no_value(evidence=[line_evidence])
    amount = semantic_value(
        context,
        "combined_losses_and_deductions",
        type="money",
    )
    if amount is None:
        return no_value(evidence=[line_evidence])
    return value(amount, evidence=[line_evidence])

@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_11", type="boolean", mode="copied")
def schedule_e_line_32_partnership_and_s_corp_income_or_loss_is_loss(context):
    line_evidence = embedded("32 Partnership and S corporation income or loss. Combine lines 30 and 31")
    oval_evidence = embedded("Fill in oval if showing a loss")
    has_partnership_or_s_corp = fact(
        context,
        "taxpayer.has_partnership_or_s_corporation_income",
        type="boolean",
        label="Did you have partnership or S corporation income or loss?",
        description="Indicate whether you are reporting partnership or S corporation income or loss from Schedule(s) E-2.",
    )
    if not has_partnership_or_s_corp:
        return value(boolean(False), evidence=[line_evidence, oval_evidence])
    is_loss = semantic_value(
        context,
        "partnership_or_s_corp_income_or_loss_is_loss",
        type="boolean",
    )
    if is_loss is True:
        return value(boolean(True), evidence=[line_evidence, oval_evidence])
    return value(boolean(False), evidence=[line_evidence, oval_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_12", type="money", mode="copied")
def schedule_e_line_32_partnership_and_s_corp_income_or_loss(context):
    line_evidence = embedded("32 Partnership and S corporation income or loss. Combine lines 30 and 31")
    has_partnership_or_s_corp = fact(
        context,
        "taxpayer.has_partnership_or_s_corporation_income",
        type="boolean",
        label="Did you have partnership or S corporation income or loss?",
        description="Indicate whether you are reporting partnership or S corporation income or loss from Schedule(s) E-2.",
    )
    if not has_partnership_or_s_corp:
        return no_value(evidence=[line_evidence])
    amount = semantic_value(
        context,
        "partnership_or_s_corp_income_or_loss",
        type="money",
    )
    if amount is None:
        return no_value(evidence=[line_evidence])
    return value(amount, evidence=[line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_13", type="money", mode="copied")
def schedule_e_line_33_interest_other_than_ma_banks_and_dividends(context):
    line_evidence = embedded("33 Interest (other than from Massachusetts banks) and dividends if included in line 32")
    has_partnership_or_s_corp = fact(
        context,
        "taxpayer.has_partnership_or_s_corporation_income",
        type="boolean",
        label="Did you have partnership or S corporation income or loss?",
        description="Indicate whether you are reporting partnership or S corporation income or loss from Schedule(s) E-2.",
    )
    if not has_partnership_or_s_corp:
        return no_value(evidence=[line_evidence])
    amount = fact(
        context,
        "interest_other_than_ma_banks_and_dividends_included_in_line_8",
        type="money",
        label="Interest (other than from Massachusetts banks) and dividends",
        description="Total interest (other than from Massachusetts banks) and dividends from Schedule(s) E-2, line 9, if included in line 32.",
    )
    if amount is None:
        return no_value(evidence=[line_evidence])
    return value(amount, evidence=[line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_14", type="money", mode="copied")
def schedule_e_line_34_interest_from_ma_banks(context):
    line_evidence = embedded("34 Interest from Massachusetts banks if included in line 32")
    has_partnership_or_s_corp = fact(
        context,
        "taxpayer.has_partnership_or_s_corporation_income",
        type="boolean",
        label="Did you have partnership or S corporation income or loss?",
        description="Indicate whether you are reporting partnership or S corporation income or loss from Schedule(s) E-2.",
    )
    if not has_partnership_or_s_corp:
        return no_value(evidence=[line_evidence])
    amount = fact(
        context,
        "interest_from_ma_banks_included_in_line_8",
        type="money",
        label="Interest from Massachusetts banks",
        description="Total interest from Massachusetts banks from Schedule(s) E-2, line 10, if included in line 32.",
    )
    if amount is None:
        return no_value(evidence=[line_evidence])
    return value(amount, evidence=[line_evidence])

@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_15", type="boolean", mode="copied")
def schedule_e_line_35_total_partnership_and_s_corp_income_or_loss_is_loss(context):
    line_evidence = embedded(
        "35 Total income or (loss) from partnerships and S corporations. Subtract total of lines 33 and 34 from line 32."
    )
    oval_evidence = embedded("Fill in oval if showing a loss")
    has_partnership_or_s_corp = fact(
        context,
        "taxpayer.has_partnership_or_s_corporation_income",
        type="boolean",
        label="Did you have partnership or S corporation income or loss?",
        description="Indicate whether you are reporting partnership or S corporation income or loss from Schedule(s) E-2.",
    )
    if not has_partnership_or_s_corp:
        return value(boolean(False), evidence=[line_evidence, oval_evidence])
    is_loss = semantic_value(
        context,
        "schedule_e_2_total_partnership_and_s_corp_income_or_loss_is_loss",
        type="boolean",
    )
    if is_loss is True:
        return value(boolean(True), evidence=[line_evidence, oval_evidence])
    return value(boolean(False), evidence=[line_evidence, oval_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_16", type="money", mode="copied")
def schedule_e_line_35_total_partnership_and_s_corp_income_or_loss(context):
    line_evidence = embedded(
        "35 Total income or (loss) from partnerships and S corporations. Subtract total of lines 33 and 34 from line 32."
    )
    loss_note_evidence = embedded("(Enter loss as negative amount.) 35")
    has_partnership_or_s_corp = fact(
        context,
        "taxpayer.has_partnership_or_s_corporation_income",
        type="boolean",
        label="Did you have partnership or S corporation income or loss?",
        description="Indicate whether you are reporting partnership or S corporation income or loss from Schedule(s) E-2.",
    )
    if not has_partnership_or_s_corp:
        return no_value(evidence=[line_evidence, loss_note_evidence])
    amount = semantic_value(
        context,
        "schedule_e_2_total_partnership_and_s_corp_income_or_loss",
        type="money",
    )
    if amount is None:
        return no_value(evidence=[line_evidence, loss_note_evidence])
    return value(amount, evidence=[line_evidence, loss_note_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_17", type="boolean", mode="copied")
def schedule_e_line_36_prior_year_unallowed_loss_or_unreimbursed_expenses(context):
    line_evidence_part_1 = embedded(
        "36 Fill in if you are reporting any loss not allowed in a prior year due to the at-risk, or basis limitations; a prior year unallowed loss from a"
    )
    line_evidence_part_2 = embedded(
        "passive activity (if that loss was not reported on U.S. Form 8582) or unreimbursed partnership expenses"
    )
    has_partnership_or_s_corp = fact(
        context,
        "taxpayer.has_partnership_or_s_corporation_income",
        type="boolean",
        label="Did you have partnership or S corporation income or loss?",
        description="Indicate whether you are reporting partnership or S corporation income or loss from Schedule(s) E-2.",
    )
    if not has_partnership_or_s_corp:
        return no_value(evidence=[line_evidence_part_1, line_evidence_part_2])
    has_prior_year_loss = fact(
        context,
        "has_prior_year_unallowed_loss_or_unreimbursed_expenses",
        type="boolean",
        label="Reporting prior-year unallowed loss or unreimbursed partnership expenses",
        description="Indicate whether you are reporting any loss not allowed in a prior year due to at-risk or basis limitations, a prior year unallowed loss from a passive activity not reported on U.S. Form 8582, or unreimbursed partnership expenses (from Schedule E-2, line 12).",
    )
    if has_prior_year_loss is None:
        return no_value(evidence=[line_evidence_part_1, line_evidence_part_2])
    return value(has_prior_year_loss, evidence=[line_evidence_part_1, line_evidence_part_2])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_18", type="money", mode="copied")
def schedule_e_line_37_estate_trust_passive_deduction_or_loss_allowed(context):
    header_evidence = embedded(
        "Income or (Loss) from Estates and Trusts. From Schedule E-3, Income or (Loss) from Estates and Trusts. Enter in each line\nbelow the total amount from each corresponding line from Schedule(s) E-3, Income or (Loss) from Estates and Trusts."
    )
    line_evidence = embedded("37 Passive deduction or (loss) allowed. (Enter as positive amount.)")
    estate_trust_net = semantic_value(
        context,
        "net_grantor_trust_and_non_ma_estate_trust_income_or_loss",
        type="money",
    )
    if estate_trust_net is None:
        return no_value(evidence=[header_evidence, line_evidence])
    amount = fact(
        context,
        "estate_trust_passive_deduction_or_loss_allowed",
        type="money",
        label="Passive deduction or (loss) allowed",
        description="Total passive deduction or (loss) allowed from Schedule(s) E-3, line 1 (enter as positive amount).",
    )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence])
    return value(amount, evidence=[header_evidence, line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_19", type="money", mode="copied")
def schedule_e_line_38_estate_trust_passive_income(context):
    header_evidence = embedded(
        "Income or (Loss) from Estates and Trusts. From Schedule E-3, Income or (Loss) from Estates and Trusts. Enter in each line\nbelow the total amount from each corresponding line from Schedule(s) E-3, Income or (Loss) from Estates and Trusts."
    )
    line_evidence = embedded("38 Passive income")
    estate_trust_net = semantic_value(
        context,
        "net_grantor_trust_and_non_ma_estate_trust_income_or_loss",
        type="money",
    )
    if estate_trust_net is None:
        return no_value(evidence=[header_evidence, line_evidence])
    amount = fact(
        context,
        "estate_trust_passive_income",
        type="money",
        label="Passive income",
        description="Total passive income from Schedule(s) E-3, line 2.",
    )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence])
    return value(amount, evidence=[header_evidence, line_evidence])

@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_20", type="money", mode="copied")
def schedule_e_line_39_estate_trust_nonpassive_deduction_or_loss(context):
    header_evidence = embedded(
        "Income or (Loss) from Estates and Trusts. From Schedule E-3, Income or (Loss) from Estates and Trusts. Enter in each line\nbelow the total amount from each corresponding line from Schedule(s) E-3, Income or (Loss) from Estates and Trusts."
    )
    line_evidence = embedded("39 Non-passive deduction or (loss). (Enter as positive amount.)")
    estate_trust_net = semantic_value(
        context,
        "net_grantor_trust_and_non_ma_estate_trust_income_or_loss",
        type="money",
    )
    if estate_trust_net is None:
        return no_value(evidence=[header_evidence, line_evidence])
    amount = fact(
        context,
        "estate_trust_deduction_or_loss",
        type="money",
        label="Non-passive deduction or (loss)",
        description="Total non-passive deduction or (loss) from Schedule(s) E-3, line 3 (enter as positive amount).",
    )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence])
    return value(amount, evidence=[header_evidence, line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_21", type="money", mode="copied")
def schedule_e_line_40_estate_trust_nonpassive_other_income(context):
    header_evidence = embedded(
        "Income or (Loss) from Estates and Trusts. From Schedule E-3, Income or (Loss) from Estates and Trusts. Enter in each line\nbelow the total amount from each corresponding line from Schedule(s) E-3, Income or (Loss) from Estates and Trusts."
    )
    line_evidence = embedded("40 Non-passive other income")
    estate_trust_net = semantic_value(
        context,
        "net_grantor_trust_and_non_ma_estate_trust_income_or_loss",
        type="money",
    )
    if estate_trust_net is None:
        return no_value(evidence=[header_evidence, line_evidence])
    amount = fact(
        context,
        "estate_trust_other_income",
        type="money",
        label="Non-passive other income",
        description="Total non-passive other income from Schedule(s) E-3, line 4.",
    )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence])
    return value(amount, evidence=[header_evidence, line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_22", type="money", mode="copied")
def schedule_e_line_41_estate_trust_combined_income(context):
    header_evidence = embedded(
        "Income or (Loss) from Estates and Trusts. From Schedule E-3, Income or (Loss) from Estates and Trusts. Enter in each line\nbelow the total amount from each corresponding line from Schedule(s) E-3, Income or (Loss) from Estates and Trusts."
    )
    line_evidence = embedded("41 Add lines 38 and 40")
    amount = semantic_value(
        context,
        "estate_trust_combined_income",
        type="money",
    )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence])
    return value(amount, evidence=[header_evidence, line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_23", type="boolean", mode="copied")
def schedule_e_line_42_estate_trust_combined_deductions_is_loss(context):
    header_evidence = embedded(
        "Income or (Loss) from Estates and Trusts. From Schedule E-3, Income or (Loss) from Estates and Trusts. Enter in each line\nbelow the total amount from each corresponding line from Schedule(s) E-3, Income or (Loss) from Estates and Trusts."
    )
    line_evidence = embedded("42 Add lines 37 and 39")
    oval_evidence = embedded("Fill in oval if showing a loss")
    is_loss = semantic_value(
        context,
        "estate_trust_combined_deductions_is_loss",
        type="boolean",
    )
    if is_loss is True:
        return value(boolean(True), evidence=[header_evidence, line_evidence, oval_evidence])
    return value(boolean(False), evidence=[header_evidence, line_evidence, oval_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_24", type="money", mode="copied")
def schedule_e_line_42_estate_trust_combined_deductions(context):
    header_evidence = embedded(
        "Income or (Loss) from Estates and Trusts. From Schedule E-3, Income or (Loss) from Estates and Trusts. Enter in each line\nbelow the total amount from each corresponding line from Schedule(s) E-3, Income or (Loss) from Estates and Trusts."
    )
    line_evidence = embedded("42 Add lines 37 and 39")
    amount = semantic_value(
        context,
        "estate_trust_combined_deductions",
        type="money",
    )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence])
    return value(abs(amount), evidence=[header_evidence, line_evidence])

@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_25", type="boolean", mode="copied")
def schedule_e_line_43_estate_trust_combined_income_or_loss_is_loss(context):
    header_evidence = embedded(
        "Income or (Loss) from Estates and Trusts. From Schedule E-3, Income or (Loss) from Estates and Trusts. Enter in each line\nbelow the total amount from each corresponding line from Schedule(s) E-3, Income or (Loss) from Estates and Trusts."
    )
    line_evidence = embedded(
        "43 Estate and trust income or (loss). Combine lines 41 and 42. (Enter loss as negative amount.)"
    )
    oval_evidence = embedded("Fill in oval if showing a loss")
    is_loss = semantic_value(
        context,
        "estate_trust_combined_income_or_loss_is_loss",
        type="boolean",
    )
    if is_loss is True:
        return value(boolean(True), evidence=[header_evidence, line_evidence, oval_evidence])
    return value(boolean(False), evidence=[header_evidence, line_evidence, oval_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_26", type="money", mode="copied")
def schedule_e_line_43_estate_trust_combined_income_or_loss(context):
    header_evidence = embedded(
        "Income or (Loss) from Estates and Trusts. From Schedule E-3, Income or (Loss) from Estates and Trusts. Enter in each line\nbelow the total amount from each corresponding line from Schedule(s) E-3, Income or (Loss) from Estates and Trusts."
    )
    line_evidence = embedded(
        "43 Estate and trust income or (loss). Combine lines 41 and 42. (Enter loss as negative amount.)"
    )
    amount = semantic_value(
        context,
        "estate_trust_combined_income_or_loss",
        type="money",
    )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence])
    return value(amount, evidence=[header_evidence, line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_27", type="money", mode="copied")
def schedule_e_line_44_estate_trust_income_taxed_from_form_2(context):
    header_evidence = embedded(
        "Income or (Loss) from Estates and Trusts. From Schedule E-3, Income or (Loss) from Estates and Trusts. Enter in each line\nbelow the total amount from each corresponding line from Schedule(s) E-3, Income or (Loss) from Estates and Trusts."
    )
    line_evidence = embedded(
        "44 Estate or non-grantor-type trust income taxed on Massachusetts Form 2, if included in line 43"
    )
    estate_trust_net = semantic_value(
        context,
        "net_grantor_trust_and_non_ma_estate_trust_income_or_loss",
        type="money",
    )
    if estate_trust_net is None:
        return no_value(evidence=[header_evidence, line_evidence])
    amount = fact(
        context,
        "estate_trust_income_taxed_from_form_2",
        type="money",
        label="Estate or non-grantor-type trust income taxed on Massachusetts Form 2",
        description="Total estate or non-grantor-type trust income taxed on Massachusetts Form 2 from Schedule(s) E-3, line 8, if included in line 43.",
    )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence])
    return value(amount, evidence=[header_evidence, line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_28", type="boolean", mode="copied")
def schedule_e_line_45_grantor_trust_and_non_ma_estate_trust_income_or_loss_is_loss(context):
    header_evidence = embedded(
        "Income or (Loss) from Estates and Trusts. From Schedule E-3, Income or (Loss) from Estates and Trusts. Enter in each line\nbelow the total amount from each corresponding line from Schedule(s) E-3, Income or (Loss) from Estates and Trusts."
    )
    line_evidence = embedded(
        "45 Grantor-type trust and non-Massachusetts estate and trust income. Subtract line 44 from line 43"
    )
    oval_evidence = embedded("Fill in oval if showing a loss")
    is_loss = semantic_value(
        context,
        "grantor_trust_and_non_ma_estate_trust_income_or_loss_is_loss",
        type="boolean",
    )
    if is_loss is True:
        return value(boolean(True), evidence=[header_evidence, line_evidence, oval_evidence])
    return value(boolean(False), evidence=[header_evidence, line_evidence, oval_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_29", type="money", mode="copied")
def schedule_e_line_45_grantor_trust_and_non_ma_estate_trust_income_or_loss(context):
    header_evidence = embedded(
        "Income or (Loss) from Estates and Trusts. From Schedule E-3, Income or (Loss) from Estates and Trusts. Enter in each line\nbelow the total amount from each corresponding line from Schedule(s) E-3, Income or (Loss) from Estates and Trusts."
    )
    line_evidence = embedded(
        "45 Grantor-type trust and non-Massachusetts estate and trust income. Subtract line 44 from line 43"
    )
    amount = semantic_value(
        context,
        "grantor_trust_and_non_ma_estate_trust_income_or_loss",
        type="money",
    )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence])
    return value(amount, evidence=[header_evidence, line_evidence])

@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_30", type="money", mode="copied")
def schedule_e_line_46_estate_trust_interest_and_dividends(context):
    header_evidence = embedded(
        "Income or (Loss) from Estates and Trusts. From Schedule E-3, Income or (Loss) from Estates and Trusts. Enter in each line\nbelow the total amount from each corresponding line from Schedule(s) E-3, Income or (Loss) from Estates and Trusts."
    )
    line_evidence = embedded(
        "46 Interest (other than from Massachusetts banks) and dividends if included in line 45"
    )
    estate_trust_net = semantic_value(
        context,
        "net_grantor_trust_and_non_ma_estate_trust_income_or_loss",
        type="money",
    )
    if estate_trust_net is None:
        return no_value(evidence=[header_evidence, line_evidence])
    amount = fact(
        context,
        "estate_trust_interest_and_dividends_in_line_9",
        type="money",
        label="Interest (other than from Massachusetts banks) and dividends",
        description="Total interest (other than from Massachusetts banks) and dividends from Schedule(s) E-3, line 10, if included in line 45.",
    )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence])
    return value(amount, evidence=[header_evidence, line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_31", type="money", mode="copied")
def schedule_e_line_47_estate_trust_adjustments_to_5_percent_income(context):
    header_evidence = embedded(
        "Income or (Loss) from Estates and Trusts. From Schedule E-3, Income or (Loss) from Estates and Trusts. Enter in each line\nbelow the total amount from each corresponding line from Schedule(s) E-3, Income or (Loss) from Estates and Trusts."
    )
    line_evidence = embedded("47 Adjustments to 5.0% income")
    estate_trust_net = semantic_value(
        context,
        "net_grantor_trust_and_non_ma_estate_trust_income_or_loss",
        type="money",
    )
    if estate_trust_net is None:
        return no_value(evidence=[header_evidence, line_evidence])
    amount = fact(
        context,
        "estate_trust_adjustments_to_5_percent_income",
        type="money",
        label="Adjustments to 5.0% income",
        description="Total adjustments to 5.0% income from Schedule(s) E-3, line 11.",
    )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence])
    return value(amount, evidence=[header_evidence, line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_32", type="money", mode="copied")
def schedule_e_line_48_estate_trust_adjustments_subtotal(context):
    header_evidence = embedded(
        "Income or (Loss) from Estates and Trusts. From Schedule E-3, Income or (Loss) from Estates and Trusts. Enter in each line\nbelow the total amount from each corresponding line from Schedule(s) E-3, Income or (Loss) from Estates and Trusts."
    )
    line_evidence = embedded("48 Subtotal. Combine lines 46 and 47")
    amount = semantic_value(
        context,
        "estate_trust_adjustments_subtotal",
        type="money",
    )
    if amount is None:
        return no_value(evidence=[header_evidence, line_evidence])
    return value(amount, evidence=[header_evidence, line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_33", type="boolean", mode="copied")
def schedule_e_line_49_net_grantor_trust_and_non_ma_estate_trust_income_or_loss_is_loss(context):
    header_evidence = embedded(
        "Income or (Loss) from Estates and Trusts. From Schedule E-3, Income or (Loss) from Estates and Trusts. Enter in each line\nbelow the total amount from each corresponding line from Schedule(s) E-3, Income or (Loss) from Estates and Trusts."
    )
    line_evidence = embedded(
        "49 Income or (loss) from grantor-type trusts and non-Massachusetts estates and trusts. Subtract line 48 from 45."
    )
    oval_evidence = embedded("Fill in oval if showing a loss")
    is_loss = semantic_value(
        context,
        "net_grantor_trust_and_non_ma_estate_trust_income_or_loss_is_loss",
        type="boolean",
    )
    if is_loss is True:
        return value(boolean(True), evidence=[header_evidence, line_evidence, oval_evidence])
    return value(boolean(False), evidence=[header_evidence, line_evidence, oval_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_34", type="money", mode="copied")
def schedule_e_line_49_net_grantor_trust_and_non_ma_estate_trust_income_or_loss(context):
    header_evidence = embedded(
        "Income or (Loss) from Estates and Trusts. From Schedule E-3, Income or (Loss) from Estates and Trusts. Enter in each line\nbelow the total amount from each corresponding line from Schedule(s) E-3, Income or (Loss) from Estates and Trusts."
    )
    line_evidence = embedded(
        "49 Income or (loss) from grantor-type trusts and non-Massachusetts estates and trusts. Subtract line 48 from 45."
    )
    loss_note_evidence = embedded("(Enter loss as negative amount.) 49")
    amount = semantic_value(
        context,
        "net_grantor_trust_and_non_ma_estate_trust_income_or_loss",
        type="money",
        blank="zero",
    )
    return value(amount, evidence=[header_evidence, line_evidence, loss_note_evidence])

@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_35", type="money", mode="copied")
def schedule_e_line_50_remic_excess_inclusion(context):
    line_evidence = embedded("50 Excess inclusion 50")
    remic_combined = semantic_value(
        context,
        "remic_combined_income_or_loss",
        type="money",
    )
    if remic_combined is None:
        return no_value(evidence=[line_evidence])
    excess = fact(
        context,
        "remic_excess_inclusion",
        type="money",
        label="Excess inclusion",
        description="Total REMIC excess inclusion from Schedule(s) E-3, line 14 (from U.S. Schedule Q, line 2c; not less than 0).",
    )
    if excess is None:
        return no_value(evidence=[line_evidence])
    return value(max(excess, dollars(0)), evidence=[line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_36", type="boolean", mode="copied")
def schedule_e_line_51_remic_taxable_income_or_loss_is_loss(context):
    line_evidence = embedded("51 Taxable income or net (loss). (Enter loss as negative amount.)")
    oval_evidence = embedded("Fill in oval if showing a loss")
    is_loss = semantic_value(
        context,
        "schedule_e3_entity_remic_taxable_income_or_loss_is_loss",
        type="boolean",
    )
    if is_loss is True:
        return value(boolean(True), evidence=[line_evidence, oval_evidence])
    return value(boolean(False), evidence=[line_evidence, oval_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_37", type="money", mode="copied")
def schedule_e_line_51_remic_taxable_income_or_loss(context):
    line_evidence = embedded("51 Taxable income or net (loss). (Enter loss as negative amount.) 51")
    remic_combined = semantic_value(
        context,
        "remic_combined_income_or_loss",
        type="money",
    )
    if remic_combined is None:
        return no_value(evidence=[line_evidence])
    amount = fact(
        context,
        "remic_taxable_income_or_loss",
        type="money",
        label="Taxable income or net (loss)",
        description="Total REMIC taxable income or net (loss) from Schedule(s) E-3, line 15 (from U.S. Schedule Q, line 1b; enter loss as negative amount).",
    )
    if amount is None:
        return no_value(evidence=[line_evidence])
    return value(amount, evidence=[line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_38", type="money", mode="copied")
def schedule_e_line_52_remic_income(context):
    line_evidence = embedded("52 Income 52")
    remic_combined = semantic_value(
        context,
        "remic_combined_income_or_loss",
        type="money",
    )
    if remic_combined is None:
        return no_value(evidence=[line_evidence])
    amount = fact(
        context,
        "remic_income",
        type="money",
        label="Income",
        description="Total REMIC income from Schedule(s) E-3, line 16 (from U.S. Schedule Q, line 3b).",
    )
    if amount is None:
        return no_value(evidence=[line_evidence])
    return value(amount, evidence=[line_evidence])

@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_39", type="boolean", mode="copied")
def schedule_e_line_53_remic_combined_income_or_loss_is_loss(context):
    line_evidence = embedded("53 Combine lines 51 and 52. (Enter loss as negative amount.)")
    oval_evidence = embedded("Fill in oval if showing a loss")
    is_loss = semantic_value(
        context,
        "remic_combined_income_or_loss_is_loss",
        type="boolean",
    )
    if is_loss is True:
        return value(boolean(True), evidence=[line_evidence, oval_evidence])
    return value(boolean(False), evidence=[line_evidence, oval_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_2.field_40", type="money", mode="copied")
def schedule_e_line_53_remic_combined_income_or_loss(context):
    line_evidence = embedded("53 Combine lines 51 and 52. (Enter loss as negative amount.) 53")
    amount = semantic_value(
        context,
        "remic_combined_income_or_loss",
        type="money",
        blank="zero",
    )
    return value(amount, evidence=[line_evidence])


@field_rule(target="ma.source_documents.2025_schedule_e.page_3.field_1", type="text", mode="user_entry")
def schedule_e_page_3_taxpayer_name(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Taxpayer name",
        description="Your full name as shown on your Massachusetts tax return.",
    )
    return value(name, evidence=[embedded("Name")])


@field_rule(target="ma.source_documents.2025_schedule_e.page_3.field_2", type="text", mode="user_entry")
def schedule_e_page_3_taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security number",
        description="Your Social Security number.",
    )
    return value(ssn, evidence=[embedded("Social Security number")])

@field_rule(
    target="ma.source_documents.2025_schedule_e.page_3.field_3",
    type="boolean",
    mode="calculated",
    provides="net_farm_rental_income_or_loss_is_loss",
)
def schedule_e_line_54_net_farm_rental_income_or_loss_is_loss(context):
    line_54 = field(
        context,
        "ma.source_documents.2025_schedule_e.page_3.field_4",
        type="money",
        blank="zero",
    )
    is_loss = line_54 < dollars(0)
    return value(
        is_loss,
        evidence=[
            embedded("if a loss in line 54, fill in oval"),
            embedded("54 Net farm rental income or (loss). (Enter loss as negative amount.)"),
            embedded("Fill in oval if showing a loss"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_e.page_3.field_4",
    type="money",
    mode="copied",
)
def schedule_e_line_54_net_farm_rental_income_or_loss(context):
    header_part_1 = embedded(
        "Farm Income. From Schedule E-3, Farm Income. Enter in each line below the total amount from each"
    )
    header_part_2 = embedded("corresponding line from Schedule(s) E-3, Farm Income.")
    line_evidence = embedded("54 Net farm rental income or (loss). (Enter loss as negative amount.)")
    has_estate_trust_remic_or_farm = fact(
        context,
        "taxpayer.has_estate_trust_remic_or_farm_income",
        type="boolean",
        label="Did you have estate, trust, REMIC, or farm rental income or loss?",
        description="Indicate whether you are reporting estate, trust, REMIC, or farm rental income or loss from Schedule(s) E-3.",
    )
    if not has_estate_trust_remic_or_farm:
        return no_value(evidence=[header_part_1, header_part_2, line_evidence])
    estate_trust_val = semantic_value(
        context,
        "net_grantor_trust_and_non_ma_estate_trust_income_or_loss",
        type="money",
    )
    remic_val = semantic_value(
        context,
        "remic_combined_income_or_loss",
        type="money",
    )
    if estate_trust_val is not None or remic_val is not None:
        return no_value(evidence=[header_part_1, header_part_2, line_evidence])
    amount = fact(
        context,
        "net_farm_rental_income_or_loss",
        type="money",
        label="Net farm rental income or (loss)",
        description="Total net farm rental income or (loss) from Schedule(s) E-3, line 18 (from U.S. Form 4835; enter loss as negative amount).",
    )
    if amount is None:
        return no_value(evidence=[header_part_1, header_part_2, line_evidence])
    return value(amount, evidence=[header_part_1, header_part_2, line_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_e.page_3.field_5",
    type="boolean",
    mode="calculated",
    provides="summary_income_or_loss_is_loss",
)
def schedule_e_line_55_summary_income_or_loss_is_loss(context):
    line_55 = field(
        context,
        "ma.source_documents.2025_schedule_e.page_3.field_6",
        type="money",
        blank="zero",
    )
    is_loss = line_55 < dollars(0)
    return value(
        is_loss,
        evidence=[
            embedded("if a loss in line 55, fill in oval"),
            embedded("55 Income or (loss). Combine lines 24, 35, 49, 53 and 54. (Enter loss as negative amount.)"),
            embedded("Fill in oval if showing a loss"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_e.page_3.field_6",
    type="money",
    mode="calculated",
    provides="summary_income_or_loss",
)
def schedule_e_line_55_summary_income_or_loss(context):
    line_24 = field(
        context,
        "ma.source_documents.2025_schedule_e.page_1.field_30",
        type="money",
        blank="zero",
    )
    line_35 = field(
        context,
        "ma.source_documents.2025_schedule_e.page_2.field_16",
        type="money",
        blank="zero",
    )
    line_49 = field(
        context,
        "ma.source_documents.2025_schedule_e.page_2.field_34",
        type="money",
        blank="zero",
    )
    line_53 = field(
        context,
        "ma.source_documents.2025_schedule_e.page_2.field_40",
        type="money",
        blank="zero",
    )
    line_54 = field(
        context,
        "ma.source_documents.2025_schedule_e.page_3.field_4",
        type="money",
        blank="zero",
    )
    total = line_24 + line_35 + line_49 + line_53 + line_54
    return value(
        total,
        evidence=[
            embedded("55 Income or (loss). Combine lines 24, 35, 49, 53 and 54. (Enter loss as negative amount.)"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_e.page_3.field_7",
    type="boolean",
    mode="calculated",
    provides="massachusetts_differences_is_loss",
)
def schedule_e_line_56_massachusetts_differences_is_loss(context):
    line_56 = field(
        context,
        "ma.source_documents.2025_schedule_e.page_3.field_8",
        type="money",
        blank="zero",
    )
    is_loss = line_56 < dollars(0)
    return value(
        is_loss,
        evidence=[
            embedded("if a loss in line 56, fill in oval"),
            embedded("56 Massachusetts differences. Enclose statement"),
            embedded("Fill in oval if showing a loss"),
            instruction(
                "ma.source_documents.2025_schedule_e.section_0005",
                "Be sure to\nenter (loss) as a negative amount.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_e.page_3.field_8",
    type="money",
    mode="user_entry",
)
def schedule_e_line_56_massachusetts_differences(context):
    line_evidence = embedded("56 Massachusetts differences. Enclose statement")
    instr_evidence = instruction(
        "ma.source_documents.2025_schedule_e.section_0005",
        "Enter and explain any differences between total rental, royalty and\nREMIC income on the U.S. return and the same type of income on your\nMassachusetts return.",
    )
    statement_evidence = instruction(
        "ma.source_documents.2025_schedule_e.section_0005",
        "Enclose a statement explaining the differences. Be sure to\nenter (loss) as a negative amount.",
    )
    amount = fact(
        context,
        "massachusetts_differences",
        type="money",
        label="Massachusetts differences",
        description="Differences between total rental, royalty, and REMIC income on your U.S. return and on your Massachusetts return (enter a loss as a negative amount).",
    )
    if amount is None:
        return no_value(evidence=[line_evidence, instr_evidence, statement_evidence])
    if amount != dollars(0):
        supporting(
            context,
            "massachusetts_differences_explanation_statement",
            type="text",
            label="Statement explaining Massachusetts differences",
            evidence=[line_evidence, statement_evidence],
        )
        require(
            context,
            "massachusetts_differences_explanation_statement",
            evidence=[line_evidence, statement_evidence],
        )
    return value(amount, evidence=[line_evidence, instr_evidence, statement_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_e.page_3.field_9",
    type="boolean",
    mode="calculated",
    provides="abandoned_building_renovation_deduction_is_loss",
)
def schedule_e_line_57_abandoned_building_renovation_deduction_is_loss(context):
    line_57 = field(
        context,
        "ma.source_documents.2025_schedule_e.page_3.field_10",
        type="money",
        blank="zero",
    )
    is_loss = line_57 < dollars(0)
    return value(
        is_loss,
        evidence=[
            embedded("if a loss in line 57, fill in oval"),
            embedded("57 Abandoned building renovation deduction"),
            embedded("Fill in oval if showing a loss"),
            instruction(
                "ma.source_documents.2025_schedule_e.section_0006",
                "As a result of differences in U.S. and Massachusetts rules in 1987, the En-\nter In line 57 as a negative amount 10% of the costs of renovating a qual-\nifying abandoned building in an Economic Opportunity Area.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_e.page_3.field_10",
    type="money",
    mode="calculated",
    provides="abandoned_building_renovation_deduction",
)
def schedule_e_line_57_abandoned_building_renovation_deduction(context):
    line_evidence = embedded("57 Abandoned building renovation deduction")
    instr_evidence = instruction(
        "ma.source_documents.2025_schedule_e.section_0006",
        "As a result of differences in U.S. and Massachusetts rules in 1987, the En-\nter In line 57 as a negative amount 10% of the costs of renovating a qual-\nifying abandoned building in an Economic Opportunity Area.",
    )
    costs = fact(
        context,
        "qualifying_abandoned_building_renovation_costs",
        type="money",
        label="Qualifying costs of renovating an abandoned building in an Economic Opportunity Area",
        description="Total qualifying costs of renovating an abandoned building in an Economic Opportunity Area eligible for the 10% deduction on Schedule E, line 57.",
    )
    if costs is None or costs <= dollars(0):
        return no_value(evidence=[line_evidence, instr_evidence])
    deduction = -round_cents(costs * 0.10)
    return value(deduction, evidence=[line_evidence, instr_evidence])

@field_rule(
    target="ma.source_documents.2025_schedule_e.page_3.field_11",
    type="boolean",
    mode="calculated",
    provides="total_schedule_e_income_or_loss_is_loss",
)
def schedule_e_page_3_total_schedule_e_income_or_loss_is_loss(context):
    line_55 = field(
        context,
        "ma.source_documents.2025_schedule_e.page_3.field_6",
        type="money",
        blank="zero",
    )
    line_56 = field(
        context,
        "ma.source_documents.2025_schedule_e.page_3.field_8",
        type="money",
        blank="zero",
    )
    line_57 = field(
        context,
        "ma.source_documents.2025_schedule_e.page_3.field_10",
        type="money",
        blank="zero",
    )
    total = line_55 + line_56 + line_57
    is_loss = total < dollars(0)
    return value(
        is_loss,
        evidence=[
            embedded("if a loss in line 58, fill in oval"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_e.page_3.field_12",
    type="money",
    mode="calculated",
    provides="total_schedule_e_income_or_loss",
)
def schedule_e_page_3_total_schedule_e_income_or_loss(context):
    line_55 = field(
        context,
        "ma.source_documents.2025_schedule_e.page_3.field_6",
        type="money",
        blank="zero",
    )
    line_56 = field(
        context,
        "ma.source_documents.2025_schedule_e.page_3.field_8",
        type="money",
        blank="zero",
    )
    line_57 = field(
        context,
        "ma.source_documents.2025_schedule_e.page_3.field_10",
        type="money",
        blank="zero",
    )
    total = line_55 + line_56 + line_57
    return value(
        total,
        evidence=[
            embedded("58 Total income or (loss). Combine lines 55, 56 and 57. (Enter loss as negative amount.) Enter here and in Form 1,"),
        ],
    )
