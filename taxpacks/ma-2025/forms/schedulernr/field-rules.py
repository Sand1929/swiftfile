@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_1",
    type="text",
    mode="copied",
)
def schedule_rnr_taxpayer_name(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on Massachusetts Form 1-NR/PY",
    )
    return value(
        name,
        evidence=[embedded("Name(s) as shown on Massachusetts Form 1-NR/PY")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_2",
    type="text",
    mode="copied",
)
def schedule_rnr_taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security number(s)",
    )
    return value(
        ssn,
        evidence=[embedded("Social Security number(s)")],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_3",
    type="money",
    mode="user_entry",
)
def wages_salaries_tips_total_modified(context):
    val = fact(
        context,
        "wages_salaries_tips_total_modified",
        type="money",
        label="Wages, salaries, tips and other employee compensation: Total income as modified (col. a)",
    )
    return value(
        val,
        evidence=[
            embedded("Form 1-NR/PY"),
            embedded("5 Wages, salaries, tips and other employee compensation."),
            embedded("Total income"),
            embedded("as modified"),
            embedded("col. a"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_4",
    type="money",
    mode="user_entry",
)
def wages_salaries_tips_resident_period(context):
    val = fact(
        context,
        "wages_salaries_tips_resident_period",
        type="money",
        label="Wages, salaries, tips and other employee compensation: Massachusetts resident period (col. b)",
    )
    return value(
        val,
        evidence=[
            embedded("Form 1-NR/PY"),
            embedded("5 Wages, salaries, tips and other employee compensation."),
            embedded("Massachusetts"),
            embedded("resident period"),
            embedded("col. b"),
            embedded("Income from col. a"),
            embedded("for this period"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_5",
    type="money",
    mode="user_entry",
)
def wages_salaries_tips_nonresident_period(context):
    val = fact(
        context,
        "wages_salaries_tips_nonresident_period",
        type="money",
        label="Wages, salaries, tips and other employee compensation: Massachusetts nonresident period (col. c)",
    )
    return value(
        val,
        evidence=[
            embedded("Form 1-NR/PY"),
            embedded("5 Wages, salaries, tips and other employee compensation."),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. c"),
            embedded("Income from col. a"),
            embedded("for this period"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_6",
    type="money",
    mode="user_entry",
)
def wages_salaries_tips_nonresident_mass_source(context):
    val = fact(
        context,
        "wages_salaries_tips_nonresident_mass_source",
        type="money",
        label="Wages, salaries, tips and other employee compensation: Massachusetts nonresident period from Mass. sources (col. d)",
    )
    return value(
        val,
        evidence=[
            embedded("Form 1-NR/PY"),
            embedded("5 Wages, salaries, tips and other employee compensation."),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. d"),
            embedded("Income from col. c"),
            embedded("from Mass. sources"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_7",
    type="money",
    mode="calculated",
    provides="wages_salaries_tips_total_mass_taxable",
)
def wages_salaries_tips_total_mass_taxable(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_4",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_6",
        type="money",
        blank="zero",
    )
    total = col_b + col_d
    return value(
        total,
        evidence=[
            embedded("Form 1-NR/PY"),
            embedded("5 Wages, salaries, tips and other employee compensation."),
            embedded("Total Massachusetts"),
            embedded("taxable income"),
            embedded("col. e"),
            embedded("add col’s. b and d"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                "Add column B and column D. This is your total\nin come received while a Massachusetts resident\nand received from Massachusetts sources while a\nnonresident.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_8",
    type="money",
    mode="user_entry",
)
def pensions_annuities_total_modified(context):
    val = fact(
        context,
        "pensions_annuities_total_modified",
        type="money",
        label="Taxable pensions and annuities: Total income as modified (col. a)",
    )
    return value(
        val,
        evidence=[
            embedded("6 Taxable pensions and annuities."),
            embedded("Total income"),
            embedded("as modified"),
            embedded("col. a"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_9",
    type="money",
    mode="user_entry",
)
def pensions_annuities_resident_period(context):
    val = fact(
        context,
        "pensions_annuities_resident_period",
        type="money",
        label="Taxable pensions and annuities: Massachusetts resident period (col. b)",
    )
    return value(
        val,
        evidence=[
            embedded("6 Taxable pensions and annuities."),
            embedded("Massachusetts"),
            embedded("resident period"),
            embedded("col. b"),
            embedded("Income from col. a"),
            embedded("for this period"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_10",
    type="money",
    mode="user_entry",
)
def pensions_annuities_nonresident_period(context):
    val = fact(
        context,
        "pensions_annuities_nonresident_period",
        type="money",
        label="Taxable pensions and annuities: Massachusetts nonresident period (col. c)",
    )
    return value(
        val,
        evidence=[
            embedded("6 Taxable pensions and annuities."),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. c"),
            embedded("Income from col. a"),
            embedded("for this period"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_11",
    type="money",
    mode="user_entry",
)
def pensions_annuities_nonresident_mass_source(context):
    val = fact(
        context,
        "pensions_annuities_nonresident_mass_source",
        type="money",
        label="Taxable pensions and annuities: Massachusetts nonresident period from Mass. sources (col. d)",
    )
    return value(
        val,
        evidence=[
            embedded("6 Taxable pensions and annuities."),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. d"),
            embedded("Income from col. c"),
            embedded("from Mass. sources"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_12",
    type="money",
    mode="calculated",
    provides="pensions_annuities_total_mass_taxable",
)
def pensions_annuities_total_mass_taxable(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_9",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_11",
        type="money",
        blank="zero",
    )
    total = col_b + col_d
    return value(
        total,
        evidence=[
            embedded("6 Taxable pensions and annuities."),
            embedded("Total Massachusetts"),
            embedded("taxable income"),
            embedded("col. e"),
            embedded("add col’s. b and d"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                "Add column B and column D. This is your total\nin come received while a Massachusetts resident\nand received from Massachusetts sources while a\nnonresident.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_13",
    type="money",
    mode="user_entry",
)
def bank_interest_total_modified(context):
    val = fact(
        context,
        "bank_interest_total_modified",
        type="money",
        label="Massachusetts bank interest: Total income as modified (col. a)",
    )
    return value(
        val,
        evidence=[
            embedded("7 Massachusetts bank interest."),
            embedded("Total income"),
            embedded("as modified"),
            embedded("col. a"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_14",
    type="money",
    mode="user_entry",
)
def bank_interest_resident_period(context):
    val = fact(
        context,
        "bank_interest_resident_period",
        type="money",
        label="Massachusetts bank interest: Massachusetts resident period (col. b)",
    )
    return value(
        val,
        evidence=[
            embedded("7 Massachusetts bank interest."),
            embedded("Massachusetts"),
            embedded("resident period"),
            embedded("col. b"),
            embedded("Income from col. a"),
            embedded("for this period"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_15",
    type="money",
    mode="user_entry",
)
def bank_interest_nonresident_period(context):
    val = fact(
        context,
        "bank_interest_nonresident_period",
        type="money",
        label="Massachusetts bank interest: Massachusetts nonresident period (col. c)",
    )
    return value(
        val,
        evidence=[
            embedded("7 Massachusetts bank interest."),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. c"),
            embedded("Income from col. a"),
            embedded("for this period"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_16",
    type="money",
    mode="user_entry",
)
def bank_interest_nonresident_mass_source(context):
    val = fact(
        context,
        "bank_interest_nonresident_mass_source",
        type="money",
        label="Massachusetts bank interest: Massachusetts nonresident period from Mass. sources (col. d)",
    )
    return value(
        val,
        evidence=[
            embedded("7 Massachusetts bank interest."),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. d"),
            embedded("Income from col. c"),
            embedded("from Mass. sources"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_17",
    type="money",
    mode="calculated",
    provides="bank_interest_total_mass_taxable",
)
def bank_interest_total_mass_taxable(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_14",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_16",
        type="money",
        blank="zero",
    )
    total = col_b + col_d
    return value(
        total,
        evidence=[
            embedded("7 Massachusetts bank interest."),
            embedded("Total Massachusetts"),
            embedded("taxable income"),
            embedded("col. e"),
            embedded("add col’s. b and d"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                "Add column B and column D. This is your total\nin come received while a Massachusetts resident\nand received from Massachusetts sources while a\nnonresident.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_18",
    type="money",
    mode="user_entry",
)
def business_profession_income_loss_total_modified(context):
    val = fact(
        context,
        "business_profession_income_loss_total_modified",
        type="money",
        label="Business/profession income or loss: Total income as modified (col. a)",
        description="Total full-year federal business/profession income or loss as modified as if received by a full-year Massachusetts resident (enter a negative amount for a loss).",
    )
    return value(
        val,
        evidence=[
            embedded("8a Business/profession income/loss (see Schedule C)"),
            embedded("Total income"),
            embedded("as modified"),
            embedded("col. a"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                "as modified as if it were received by\na full-year Massachusetts resident.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_19",
    type="money",
    mode="user_entry",
)
def business_profession_income_loss_resident_period(context):
    val = fact(
        context,
        "business_profession_income_loss_resident_period",
        type="money",
        label="Business/profession income or loss: Massachusetts resident period (col. b)",
        description="Amount of business/profession income or loss from col. a received while a Massachusetts resident (enter a negative amount for a loss).",
    )
    return value(
        val,
        evidence=[
            embedded("8a Business/profession income/loss (see Schedule C)"),
            embedded("Massachusetts"),
            embedded("resident period"),
            embedded("col. b"),
            embedded("Income from col. a"),
            embedded("for this period"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_20",
    type="money",
    mode="user_entry",
)
def business_profession_income_loss_nonresident_period(context):
    val = fact(
        context,
        "business_profession_income_loss_nonresident_period",
        type="money",
        label="Business/profession income or loss: Massachusetts nonresident period (col. c)",
        description="Amount of business/profession income or loss from col. a received from both Massachusetts and non-Massachusetts sources while a nonresident (enter a negative amount for a loss).",
    )
    return value(
        val,
        evidence=[
            embedded("8a Business/profession income/loss (see Schedule C)"),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. c"),
            embedded("Income from col. a"),
            embedded("for this period"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                "Enter the amount of income from column A from\nboth Massachusetts and non-Massachusetts\nsources that you received while a nonresident.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_21",
    type="money",
    mode="user_entry",
)
def business_profession_income_loss_nonresident_mass_source(context):
    val = fact(
        context,
        "business_profession_income_loss_nonresident_mass_source",
        type="money",
        label="Business/profession income or loss: Massachusetts nonresident period from Mass. sources (col. d)",
        description="Amount of business/profession income or loss from col. c from Massachusetts sources received while a nonresident (enter a negative amount for a loss).",
    )
    return value(
        val,
        evidence=[
            embedded("8a Business/profession income/loss (see Schedule C)"),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. d"),
            embedded("Income from col. c"),
            embedded("from Mass. sources"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                "Enter the amount of income from column C from\nMassachusetts sources that you received while a\nnonresident.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_22",
    type="money",
    mode="calculated",
    provides="business_profession_income_loss_total_mass_taxable",
)
def business_profession_income_loss_total_mass_taxable(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_19",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_21",
        type="money",
        blank="zero",
    )
    total = col_b + col_d
    return value(
        total,
        evidence=[
            embedded("8a Business/profession income/loss (see Schedule C)"),
            embedded("Total Massachusetts"),
            embedded("taxable income"),
            embedded("col. e"),
            embedded("add col’s. b and d"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                "Add column B and column D. This is your total\nin come received while a Massachusetts resident\nand received from Massachusetts sources while a\nnonresident.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_23",
    type="money",
    mode="user_entry",
)
def farming_income_loss_total_modified(context):
    val = fact(
        context,
        "farming_income_loss_total_modified",
        type="money",
        label="Farming income or loss: Total income as modified (col. a)",
        description="Total full-year federal farming income or loss (from U.S. Schedule F) as modified as if received by a full-year Massachusetts resident (enter a negative amount for a loss).",
    )
    return value(
        val,
        evidence=[
            embedded("8b Farming income/loss (from U.S. Schedule F)"),
            embedded("Total income"),
            embedded("as modified"),
            embedded("col. a"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                "as modified as if it were received by\na full-year Massachusetts resident.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_24",
    type="money",
    mode="user_entry",
)
def farming_income_loss_resident_period(context):
    val = fact(
        context,
        "farming_income_loss_resident_period",
        type="money",
        label="Farming income or loss: Massachusetts resident period (col. b)",
        description="Amount of farming income or loss from col. a received while a Massachusetts resident (enter a negative amount for a loss).",
    )
    return value(
        val,
        evidence=[
            embedded("8b Farming income/loss (from U.S. Schedule F)"),
            embedded("Massachusetts"),
            embedded("resident period"),
            embedded("col. b"),
            embedded("Income from col. a"),
            embedded("for this period"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_25",
    type="money",
    mode="user_entry",
)
def farming_income_loss_nonresident_period(context):
    val = fact(
        context,
        "farming_income_loss_nonresident_period",
        type="money",
        label="Farming income or loss: Massachusetts nonresident period (col. c)",
        description="Amount of farming income or loss from col. a received from both Massachusetts and non-Massachusetts sources while a nonresident (enter a negative amount for a loss).",
    )
    return value(
        val,
        evidence=[
            embedded("8b Farming income/loss (from U.S. Schedule F)"),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. c"),
            embedded("Income from col. a"),
            embedded("for this period"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                "Enter the amount of income from column A from\nboth Massachusetts and non-Massachusetts\nsources that you received while a nonresident.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_26",
    type="money",
    mode="user_entry",
)
def farming_income_loss_nonresident_mass_source(context):
    val = fact(
        context,
        "farming_income_loss_nonresident_mass_source",
        type="money",
        label="Farming income or loss: Massachusetts nonresident period from Mass. sources (col. d)",
        description="Amount of farming income or loss from col. c from Massachusetts sources received while a nonresident (enter a negative amount for a loss).",
    )
    return value(
        val,
        evidence=[
            embedded("8b Farming income/loss (from U.S. Schedule F)"),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. d"),
            embedded("Income from col. c"),
            embedded("from Mass. sources"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                "Enter the amount of income from column C from\nMassachusetts sources that you received while a\nnonresident.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_27",
    type="money",
    mode="calculated",
    provides="farming_income_loss_total_mass_taxable",
)
def farming_income_loss_total_mass_taxable(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_24",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_26",
        type="money",
        blank="zero",
    )
    total = col_b + col_d
    return value(
        total,
        evidence=[
            embedded("8b Farming income/loss (from U.S. Schedule F)"),
            embedded("Total Massachusetts"),
            embedded("taxable income"),
            embedded("col. e"),
            embedded("add col’s. b and d"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                "Add column B and column D. This is your total\nin come received while a Massachusetts resident\nand received from Massachusetts sources while a\nnonresident.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_28",
    type="money",
    mode="user_entry",
)
def rental_royalty_income_loss_total_modified(context):
    val = fact(
        context,
        "rental_royalty_income_loss_total_modified",
        type="money",
        label="Rental, royalty, REMIC, partnership, S corporation, trust income/loss: Total income as modified (col. a)",
    )
    return value(
        val,
        evidence=[
            embedded("9 Rental, royalty, REMIC, partnership, S corporation, trust income/loss (see Schedule E)."),
            embedded("Total income"),
            embedded("as modified"),
            embedded("col. a"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_29",
    type="money",
    mode="user_entry",
)
def rental_royalty_income_loss_resident_period(context):
    val = fact(
        context,
        "rental_royalty_income_loss_resident_period",
        type="money",
        label="Rental, royalty, REMIC, partnership, S corporation, trust income/loss: Massachusetts resident period (col. b)",
    )
    return value(
        val,
        evidence=[
            embedded("9 Rental, royalty, REMIC, partnership, S corporation, trust income/loss (see Schedule E)."),
            embedded("Massachusetts"),
            embedded("resident period"),
            embedded("col. b"),
            embedded("Income from col. a"),
            embedded("for this period"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_30",
    type="money",
    mode="user_entry",
)
def rental_royalty_income_loss_nonresident_period(context):
    val = fact(
        context,
        "rental_royalty_income_loss_nonresident_period",
        type="money",
        label="Rental, royalty, REMIC, partnership, S corporation, trust income/loss: Massachusetts nonresident period (col. c)",
    )
    return value(
        val,
        evidence=[
            embedded("9 Rental, royalty, REMIC, partnership, S corporation, trust income/loss (see Schedule E)."),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. c"),
            embedded("Income from col. a"),
            embedded("for this period"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_31",
    type="money",
    mode="user_entry",
)
def rental_royalty_income_loss_nonresident_mass_source(context):
    val = fact(
        context,
        "rental_royalty_income_loss_nonresident_mass_source",
        type="money",
        label="Rental, royalty, REMIC, partnership, S corporation, trust income/loss: Massachusetts nonresident period from Mass. sources (col. d)",
    )
    return value(
        val,
        evidence=[
            embedded("9 Rental, royalty, REMIC, partnership, S corporation, trust income/loss (see Schedule E)."),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. d"),
            embedded("Income from col. c"),
            embedded("from Mass. sources"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_32",
    type="money",
    mode="calculated",
    provides="rental_royalty_income_loss_total_mass_taxable",
)
def rental_royalty_income_loss_total_mass_taxable(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_29",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_31",
        type="money",
        blank="zero",
    )
    total = col_b + col_d
    return value(
        total,
        evidence=[
            embedded("9 Rental, royalty, REMIC, partnership, S corporation, trust income/loss (see Schedule E)."),
            embedded("Total Massachusetts"),
            embedded("taxable income"),
            embedded("col. e"),
            embedded("add col’s. b and d"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                "Add column B and column D. This is your total\nin come received while a Massachusetts resident\nand received from Massachusetts sources while a\nnonresident.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_33",
    type="money",
    mode="user_entry",
)
def unemployment_compensation_total_modified(context):
    val = fact(
        context,
        "unemployment_compensation_total_modified",
        type="money",
        label="Unemployment compensation: Total income as modified (col. a)",
    )
    return value(
        val,
        evidence=[
            embedded("10a Unemployment compensation."),
            embedded("Total income"),
            embedded("as modified"),
            embedded("col. a"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_34",
    type="money",
    mode="user_entry",
)
def unemployment_compensation_resident_period(context):
    val = fact(
        context,
        "unemployment_compensation_resident_period",
        type="money",
        label="Unemployment compensation: Massachusetts resident period (col. b)",
    )
    return value(
        val,
        evidence=[
            embedded("10a Unemployment compensation."),
            embedded("Massachusetts"),
            embedded("resident period"),
            embedded("col. b"),
            embedded("Income from col. a"),
            embedded("for this period"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_35",
    type="money",
    mode="user_entry",
)
def unemployment_compensation_nonresident_period(context):
    val = fact(
        context,
        "unemployment_compensation_nonresident_period",
        type="money",
        label="Unemployment compensation: Massachusetts nonresident period (col. c)",
    )
    return value(
        val,
        evidence=[
            embedded("10a Unemployment compensation."),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. c"),
            embedded("Income from col. a"),
            embedded("for this period"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_36",
    type="money",
    mode="user_entry",
)
def unemployment_compensation_nonresident_mass_source(context):
    val = fact(
        context,
        "unemployment_compensation_nonresident_mass_source",
        type="money",
        label="Unemployment compensation: Massachusetts nonresident period from Mass. sources (col. d)",
    )
    return value(
        val,
        evidence=[
            embedded("10a Unemployment compensation."),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. d"),
            embedded("Income from col. c"),
            embedded("from Mass. sources"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_37",
    type="money",
    mode="calculated",
    provides="unemployment_compensation_total_mass_taxable",
)
def unemployment_compensation_total_mass_taxable(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_34",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_36",
        type="money",
        blank="zero",
    )
    total = col_b + col_d
    return value(
        total,
        evidence=[
            embedded("10a Unemployment compensation."),
            embedded("Total Massachusetts"),
            embedded("taxable income"),
            embedded("col. e"),
            embedded("add col’s. b and d"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                "Add column B and column D. This is your total\nin come received while a Massachusetts resident\nand received from Massachusetts sources while a\nnonresident.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_38",
    type="money",
    mode="user_entry",
)
def lottery_winnings_total_modified(context):
    val = fact(
        context,
        "lottery_winnings_total_modified",
        type="money",
        label="Massachusetts state lottery winnings: Total income as modified (col. a)",
    )
    return value(
        val,
        evidence=[
            embedded("10b Massachusetts state lottery winnings."),
            embedded("Total income"),
            embedded("as modified"),
            embedded("col. a"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_39",
    type="money",
    mode="user_entry",
)
def lottery_winnings_resident_period(context):
    val = fact(
        context,
        "lottery_winnings_resident_period",
        type="money",
        label="Massachusetts state lottery winnings: Massachusetts resident period (col. b)",
    )
    return value(
        val,
        evidence=[
            embedded("10b Massachusetts state lottery winnings."),
            embedded("Massachusetts"),
            embedded("resident period"),
            embedded("col. b"),
            embedded("Income from col. a"),
            embedded("for this period"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_40",
    type="money",
    mode="user_entry",
)
def lottery_winnings_nonresident_period(context):
    val = fact(
        context,
        "lottery_winnings_nonresident_period",
        type="money",
        label="Massachusetts state lottery winnings: Massachusetts nonresident period (col. c)",
    )
    return value(
        val,
        evidence=[
            embedded("10b Massachusetts state lottery winnings."),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. c"),
            embedded("Income from col. a"),
            embedded("for this period"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_41",
    type="money",
    mode="user_entry",
)
def lottery_winnings_nonresident_mass_source(context):
    val = fact(
        context,
        "lottery_winnings_nonresident_mass_source",
        type="money",
        label="Massachusetts state lottery winnings: Massachusetts nonresident period from Mass. sources (col. d)",
    )
    return value(
        val,
        evidence=[
            embedded("10b Massachusetts state lottery winnings."),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. d"),
            embedded("Income from col. c"),
            embedded("from Mass. sources"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_42",
    type="money",
    mode="calculated",
    provides="lottery_winnings_total_mass_taxable",
)
def lottery_winnings_total_mass_taxable(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_39",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_41",
        type="money",
        blank="zero",
    )
    total = col_b + col_d
    return value(
        total,
        evidence=[
            embedded("10b Massachusetts state lottery winnings."),
            embedded("Total Massachusetts"),
            embedded("taxable income"),
            embedded("col. e"),
            embedded("add col’s. b and d"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                "Add column B and column D. This is your total\nin come received while a Massachusetts resident\nand received from Massachusetts sources while a\nnonresident.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_43",
    type="money",
    mode="user_entry",
)
def other_income_total_modified(context):
    val = fact(
        context,
        "other_income_total_modified",
        type="money",
        label="Other income: Total income as modified (col. a)",
    )
    return value(
        val,
        evidence=[
            embedded("11 Other income (taxable alimony, taxable IRA/Keogh and Roth IRA conversion distributions, other gambling winnings,"),
            embedded("fees, prizes, etc.; see Schedule X)."),
            embedded("Total income"),
            embedded("as modified"),
            embedded("col. a"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_44",
    type="money",
    mode="user_entry",
)
def other_income_resident_period(context):
    val = fact(
        context,
        "other_income_resident_period",
        type="money",
        label="Other income: Massachusetts resident period (col. b)",
    )
    return value(
        val,
        evidence=[
            embedded("11 Other income (taxable alimony, taxable IRA/Keogh and Roth IRA conversion distributions, other gambling winnings,"),
            embedded("fees, prizes, etc.; see Schedule X)."),
            embedded("Massachusetts"),
            embedded("resident period"),
            embedded("col. b"),
            embedded("Income from col. a"),
            embedded("for this period"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_45",
    type="money",
    mode="user_entry",
)
def other_income_nonresident_period(context):
    val = fact(
        context,
        "other_income_nonresident_period",
        type="money",
        label="Other income: Massachusetts nonresident period (col. c)",
    )
    return value(
        val,
        evidence=[
            embedded("11 Other income (taxable alimony, taxable IRA/Keogh and Roth IRA conversion distributions, other gambling winnings,"),
            embedded("fees, prizes, etc.; see Schedule X)."),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. c"),
            embedded("Income from col. a"),
            embedded("for this period"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_46",
    type="money",
    mode="user_entry",
)
def other_income_nonresident_mass_source(context):
    val = fact(
        context,
        "other_income_nonresident_mass_source",
        type="money",
        label="Other income: Massachusetts nonresident period from Mass. sources (col. d)",
    )
    return value(
        val,
        evidence=[
            embedded("11 Other income (taxable alimony, taxable IRA/Keogh and Roth IRA conversion distributions, other gambling winnings,"),
            embedded("fees, prizes, etc.; see Schedule X)."),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. d"),
            embedded("Income from col. c"),
            embedded("from Mass. sources"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_47",
    type="money",
    mode="calculated",
    provides="other_income_total_mass_taxable",
)
def other_income_total_mass_taxable(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_44",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_46",
        type="money",
        blank="zero",
    )
    total = col_b + col_d
    return value(
        total,
        evidence=[
            embedded("11 Other income (taxable alimony, taxable IRA/Keogh and Roth IRA conversion distributions, other gambling winnings,"),
            embedded("fees, prizes, etc.; see Schedule X)."),
            embedded("Total Massachusetts"),
            embedded("taxable income"),
            embedded("col. e"),
            embedded("add col’s. b and d"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                "Add column B and column D. This is your total\nin come received while a Massachusetts resident\nand received from Massachusetts sources while a\nnonresident.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_48",
    type="money",
    mode="user_entry",
)
def interest_dividends_total_modified(context):
    val = fact(
        context,
        "interest_dividends_total_modified",
        type="money",
        label="Interest and dividends: Total income as modified (col. a)",
    )
    return value(
        val,
        evidence=[
            embedded("24 Interest and dividends (see Schedule B)."),
            embedded("Total income"),
            embedded("as modified"),
            embedded("col. a"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_49",
    type="money",
    mode="user_entry",
)
def interest_dividends_resident_period(context):
    val = fact(
        context,
        "interest_dividends_resident_period",
        type="money",
        label="Interest and dividends: Massachusetts resident period (col. b)",
    )
    return value(
        val,
        evidence=[
            embedded("24 Interest and dividends (see Schedule B)."),
            embedded("Massachusetts"),
            embedded("resident period"),
            embedded("col. b"),
            embedded("Income from col. a"),
            embedded("for this period"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_50",
    type="money",
    mode="user_entry",
)
def interest_dividends_nonresident_period(context):
    val = fact(
        context,
        "interest_dividends_nonresident_period",
        type="money",
        label="Interest and dividends: Massachusetts nonresident period (col. c)",
    )
    return value(
        val,
        evidence=[
            embedded("24 Interest and dividends (see Schedule B)."),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. c"),
            embedded("Income from col. a"),
            embedded("for this period"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_51",
    type="money",
    mode="user_entry",
)
def interest_dividends_nonresident_mass_source(context):
    val = fact(
        context,
        "interest_dividends_nonresident_mass_source",
        type="money",
        label="Interest and dividends: Massachusetts nonresident period from Mass. sources (col. d)",
    )
    return value(
        val,
        evidence=[
            embedded("24 Interest and dividends (see Schedule B)."),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. d"),
            embedded("Income from col. c"),
            embedded("from Mass. sources"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_52",
    type="money",
    mode="calculated",
    provides="interest_dividends_total_mass_taxable",
)
def interest_dividends_total_mass_taxable(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_49",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_51",
        type="money",
        blank="zero",
    )
    total = col_b + col_d
    return value(
        total,
        evidence=[
            embedded("24 Interest and dividends (see Schedule B)."),
            embedded("Total Massachusetts"),
            embedded("taxable income"),
            embedded("col. e"),
            embedded("add col’s. b and d"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                "Add column B and column D. This is your total\nin come received while a Massachusetts resident\nand received from Massachusetts sources while a\nnonresident.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_53",
    type="money",
    mode="user_entry",
)
def certain_capital_gains_total_modified(context):
    val = fact(
        context,
        "certain_capital_gains_total_modified",
        type="money",
        label="Certain capital gains: Total income as modified (col. a)",
    )
    return value(
        val,
        evidence=[
            embedded("27 Certain capital gains (see Schedule B)."),
            embedded("Total income"),
            embedded("as modified"),
            embedded("col. a"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_54",
    type="money",
    mode="user_entry",
)
def certain_capital_gains_resident_period(context):
    val = fact(
        context,
        "certain_capital_gains_resident_period",
        type="money",
        label="Certain capital gains: Massachusetts resident period (col. b)",
    )
    return value(
        val,
        evidence=[
            embedded("27 Certain capital gains (see Schedule B)."),
            embedded("Massachusetts"),
            embedded("resident period"),
            embedded("col. b"),
            embedded("Income from col. a"),
            embedded("for this period"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_55",
    type="money",
    mode="user_entry",
)
def certain_capital_gains_nonresident_period(context):
    val = fact(
        context,
        "certain_capital_gains_nonresident_period",
        type="money",
        label="Certain capital gains: Massachusetts nonresident period (col. c)",
    )
    return value(
        val,
        evidence=[
            embedded("27 Certain capital gains (see Schedule B)."),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. c"),
            embedded("Income from col. a"),
            embedded("for this period"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_56",
    type="money",
    mode="user_entry",
)
def certain_capital_gains_nonresident_mass_source(context):
    val = fact(
        context,
        "certain_capital_gains_nonresident_mass_source",
        type="money",
        label="Certain capital gains: Massachusetts nonresident period from Mass. sources (col. d)",
    )
    return value(
        val,
        evidence=[
            embedded("27 Certain capital gains (see Schedule B)."),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. d"),
            embedded("Income from col. c"),
            embedded("from Mass. sources"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_57",
    type="money",
    mode="calculated",
    provides="certain_capital_gains_total_mass_taxable",
)
def certain_capital_gains_total_mass_taxable(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_54",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_56",
        type="money",
        blank="zero",
    )
    total = col_b + col_d
    return value(
        total,
        evidence=[
            embedded("27 Certain capital gains (see Schedule B)."),
            embedded("Total Massachusetts"),
            embedded("taxable income"),
            embedded("col. e"),
            embedded("add col’s. b and d"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                "Add column B and column D. This is your total\nin come received while a Massachusetts resident\nand received from Massachusetts sources while a\nnonresident.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_58",
    type="money",
    mode="calculated",
    provides="long_term_capital_gains_losses_total_modified",
)
def long_term_capital_gains_losses_total_modified(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    line_9 = semantic_value(
        context,
        "long_term_capital_gains_losses_combined_amount",
        type="money",
    )
    line_9_is_loss = semantic_value(
        context,
        "long_term_capital_gains_losses_combined_is_loss",
        type="boolean",
    )
    line_10c = semantic_value(
        context,
        "total_ma_adjustments_amount",
        type="money",
    )
    line_10c_is_loss = semantic_value(
        context,
        "total_ma_adjustments_is_loss",
        type="boolean",
    )
    line_label = embedded(
        "Schedule D. Long-term capital gains/losses, excluding collectibles; see Schedule D."
    )
    col_header_1 = embedded("Total income")
    col_header_2 = embedded("as modified")
    col_label = embedded("col. a")
    instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
        "Enter in column A the amount from Schedule D,\nline 9 combined with Schedule D, line 10c.",
    )
    if line_9 is None and line_10c is None:
        return no_value(
            evidence=[line_label, col_header_1, col_header_2, col_label, instr]
        )
    amt_9 = dollars(0) if line_9 is None else line_9
    signed_line_9 = -amt_9 if line_9_is_loss is True else amt_9
    amt_10c = dollars(0) if line_10c is None else line_10c
    signed_line_10c = -amt_10c if line_10c_is_loss is True else amt_10c
    return value(
        signed_line_9 + signed_line_10c,
        evidence=[line_label, col_header_1, col_header_2, col_label, instr],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_59",
    type="money",
    mode="user_entry",
)
def long_term_capital_gains_losses_resident_period(context):
    val = fact(
        context,
        "long_term_capital_gains_losses_resident_period",
        type="money",
        label="Long-term capital gains/losses (excluding collectibles): Massachusetts resident period (col. b)",
    )
    return value(
        val,
        evidence=[
            embedded(
                "Schedule D. Long-term capital gains/losses, excluding collectibles; see Schedule D."
            ),
            embedded("Massachusetts"),
            embedded("resident period"),
            embedded("col. b"),
            embedded("Income from col. a"),
            embedded("for this period"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                "Enter\nin column B the amount of income from column A\nthat you received while a Massachusetts res ident.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_60",
    type="money",
    mode="calculated",
    provides="long_term_capital_gains_losses_nonresident_period",
)
def long_term_capital_gains_losses_nonresident_period(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_58",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_59",
        type="money",
        blank="zero",
    )
    return value(
        col_a - col_b,
        evidence=[
            embedded(
                "Schedule D. Long-term capital gains/losses, excluding collectibles; see Schedule D."
            ),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. c"),
            embedded("Income from col. a"),
            embedded("for this period"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                "Subtract Column B from Column A and enter the\nresult in column C.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_61",
    type="money",
    mode="user_entry",
)
def long_term_capital_gains_losses_nonresident_mass_source(context):
    val = fact(
        context,
        "long_term_capital_gains_losses_nonresident_mass_source",
        type="money",
        label="Long-term capital gains/losses (excluding collectibles): Massachusetts nonresident period from Mass. sources (col. d)",
    )
    return value(
        val,
        evidence=[
            embedded(
                "Schedule D. Long-term capital gains/losses, excluding collectibles; see Schedule D."
            ),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. d"),
            embedded("Income from col. c"),
            embedded("from Mass. sources"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                "Enter the amount of income\nfrom column C from Massachusetts sources that\nyou received while nonresident.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_62",
    type="money",
    mode="calculated",
    provides="long_term_capital_gains_losses_total_mass_taxable",
)
def long_term_capital_gains_losses_total_mass_taxable(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_59",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_61",
        type="money",
        blank="zero",
    )
    return value(
        col_b + col_d,
        evidence=[
            embedded(
                "Schedule D. Long-term capital gains/losses, excluding collectibles; see Schedule D."
            ),
            embedded("Total Massachusetts"),
            embedded("taxable income"),
            embedded("col. e"),
            embedded("add col’s. b and d"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                "Combined col\u00ad\numns B and D and enter the result in column E.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_63",
    type="money",
    mode="calculated",
    provides="total_income_as_modified",
)
def total_income_as_modified(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    f_3 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_3",
        type="money",
        blank="zero",
    )
    f_8 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_8",
        type="money",
        blank="zero",
    )
    f_13 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_13",
        type="money",
        blank="zero",
    )
    f_18 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_18",
        type="money",
        blank="zero",
    )
    f_23 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_23",
        type="money",
        blank="zero",
    )
    f_28 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_28",
        type="money",
        blank="zero",
    )
    f_33 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_33",
        type="money",
        blank="zero",
    )
    f_38 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_38",
        type="money",
        blank="zero",
    )
    f_43 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_43",
        type="money",
        blank="zero",
    )
    f_48 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_48",
        type="money",
        blank="zero",
    )
    f_53 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_53",
        type="money",
        blank="zero",
    )
    f_58 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_58",
        type="money",
        blank="zero",
    )
    total = (
        f_3
        + f_8
        + f_13
        + f_18
        + f_23
        + f_28
        + f_33
        + f_38
        + f_43
        + f_48
        + f_53
        + f_58
    )
    return value(
        total,
        evidence=[
            embedded("Total."),
            embedded("Total income"),
            embedded("as modified"),
            embedded("col. a"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_64",
    type="money",
    mode="calculated",
    provides="total_income_resident_period",
)
def total_income_resident_period(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    f_4 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_4",
        type="money",
        blank="zero",
    )
    f_9 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_9",
        type="money",
        blank="zero",
    )
    f_14 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_14",
        type="money",
        blank="zero",
    )
    f_19 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_19",
        type="money",
        blank="zero",
    )
    f_24 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_24",
        type="money",
        blank="zero",
    )
    f_29 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_29",
        type="money",
        blank="zero",
    )
    f_34 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_34",
        type="money",
        blank="zero",
    )
    f_39 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_39",
        type="money",
        blank="zero",
    )
    f_44 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_44",
        type="money",
        blank="zero",
    )
    f_49 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_49",
        type="money",
        blank="zero",
    )
    f_54 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_54",
        type="money",
        blank="zero",
    )
    f_59 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_59",
        type="money",
        blank="zero",
    )
    total = (
        f_4
        + f_9
        + f_14
        + f_19
        + f_24
        + f_29
        + f_34
        + f_39
        + f_44
        + f_49
        + f_54
        + f_59
    )
    return value(
        total,
        evidence=[
            embedded("Total."),
            embedded("Massachusetts"),
            embedded("resident period"),
            embedded("col. b"),
            embedded("Income from col. a"),
            embedded("for this period"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_65",
    type="money",
    mode="calculated",
    provides="total_income_nonresident_period",
)
def total_income_nonresident_period(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    f_5 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_5",
        type="money",
        blank="zero",
    )
    f_10 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_10",
        type="money",
        blank="zero",
    )
    f_15 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_15",
        type="money",
        blank="zero",
    )
    f_20 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_20",
        type="money",
        blank="zero",
    )
    f_25 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_25",
        type="money",
        blank="zero",
    )
    f_30 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_30",
        type="money",
        blank="zero",
    )
    f_35 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_35",
        type="money",
        blank="zero",
    )
    f_40 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_40",
        type="money",
        blank="zero",
    )
    f_45 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_45",
        type="money",
        blank="zero",
    )
    f_50 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_50",
        type="money",
        blank="zero",
    )
    f_55 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_55",
        type="money",
        blank="zero",
    )
    f_60 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_60",
        type="money",
        blank="zero",
    )
    total = (
        f_5
        + f_10
        + f_15
        + f_20
        + f_25
        + f_30
        + f_35
        + f_40
        + f_45
        + f_50
        + f_55
        + f_60
    )
    return value(
        total,
        evidence=[
            embedded("Total."),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. c"),
            embedded("Income from col. a"),
            embedded("for this period"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_66",
    type="money",
    mode="calculated",
    provides="total_income_nonresident_mass_source",
)
def total_income_nonresident_mass_source(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    f_6 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_6",
        type="money",
        blank="zero",
    )
    f_11 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_11",
        type="money",
        blank="zero",
    )
    f_16 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_16",
        type="money",
        blank="zero",
    )
    f_21 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_21",
        type="money",
        blank="zero",
    )
    f_26 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_26",
        type="money",
        blank="zero",
    )
    f_31 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_31",
        type="money",
        blank="zero",
    )
    f_36 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_36",
        type="money",
        blank="zero",
    )
    f_41 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_41",
        type="money",
        blank="zero",
    )
    f_46 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_46",
        type="money",
        blank="zero",
    )
    f_51 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_51",
        type="money",
        blank="zero",
    )
    f_56 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_56",
        type="money",
        blank="zero",
    )
    f_61 = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_61",
        type="money",
        blank="zero",
    )
    total = (
        f_6
        + f_11
        + f_16
        + f_21
        + f_26
        + f_31
        + f_36
        + f_41
        + f_46
        + f_51
        + f_56
        + f_61
    )
    return value(
        total,
        evidence=[
            embedded("Total."),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. d"),
            embedded("Income from col. c"),
            embedded("from Mass. sources"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_1.field_67",
    type="money",
    mode="calculated",
    provides="total_income_total_mass_taxable",
)
def total_income_total_mass_taxable(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_64",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_1.field_66",
        type="money",
        blank="zero",
    )
    total = col_b + col_d
    return value(
        total,
        evidence=[
            embedded("Total."),
            embedded("Total Massachusetts"),
            embedded("taxable income"),
            embedded("col. e"),
            embedded("add col’s. b and d"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_1",
    type="text",
    mode="copied",
)
def schedule_rnr_taxpayer_name_page_2(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on Massachusetts Form 1-NR/PY",
    )
    return value(
        name,
        evidence=[embedded("Name(s) as shown on Massachusetts Form 1-NR/PY")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_2",
    type="text",
    mode="copied",
)
def schedule_rnr_taxpayer_ssn_page_2(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security number(s)",
    )
    return value(
        ssn,
        evidence=[embedded("Social Security number(s)")],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_3",
    type="money",
    mode="user_entry",
)
def soc_sec_medicare_retirement_taxpayer_resident_period(context):
    val = fact(
        context,
        "soc_sec_medicare_retirement_taxpayer_resident_period",
        type="money",
        label="Amount you paid to Social Security, Medicare, RR, U.S. or Massachusetts retirement: Massachusetts resident period (col. a)",
        description="Amount you paid to Social Security, Medicare, Railroad, U.S., or Massachusetts retirement related to income reported in Part 1, column B.",
    )
    return value(
        val,
        evidence=[
            embedded("Form 1-NR/PY"),
            embedded(
                "15a Amount you paid to Social Security, Medicare, RR, US or Massachusetts retirement. Col. C cannot exceed $2,000."
            ),
            embedded("resident period"),
            embedded("col. a"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "The amounts reported in column A must be re\u00ad\nlated to income reported in Part 1, column B. The\namounts reported in column B must be related to\nincome reported in Part 1, column D. The column\nC total cannot exceed $2,000.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_4",
    type="money",
    mode="user_entry",
)
def soc_sec_medicare_retirement_taxpayer_nonresident_period(context):
    val = fact(
        context,
        "soc_sec_medicare_retirement_taxpayer_nonresident_period",
        type="money",
        label="Amount you paid to Social Security, Medicare, RR, U.S. or Massachusetts retirement: Massachusetts nonresident period (col. b)",
        description="Amount you paid to Social Security, Medicare, Railroad, U.S., or Massachusetts retirement related to income reported in Part 1, column D.",
    )
    return value(
        val,
        evidence=[
            embedded("Form 1-NR/PY"),
            embedded(
                "15a Amount you paid to Social Security, Medicare, RR, US or Massachusetts retirement. Col. C cannot exceed $2,000."
            ),
            embedded("nonresident period"),
            embedded("col. b"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "The amounts reported in column A must be re\u00ad\nlated to income reported in Part 1, column B. The\namounts reported in column B must be related to\nincome reported in Part 1, column D. The column\nC total cannot exceed $2,000.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_5",
    type="money",
    mode="calculated",
    provides="soc_sec_medicare_retirement_taxpayer_total",
)
def soc_sec_medicare_retirement_taxpayer_total(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_2.field_3",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_2.field_4",
        type="money",
        blank="zero",
    )
    total = min(col_a + col_b, dollars(2000))
    return value(
        total,
        evidence=[
            embedded("Form 1-NR/PY"),
            embedded(
                "15a Amount you paid to Social Security, Medicare, RR, US or Massachusetts retirement. Col. C cannot exceed $2,000."
            ),
            embedded("Total"),
            embedded("col. c"),
            embedded("add col\u2019s. a and b"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "The column\nC total cannot exceed $2,000.",
            ),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "Add column A and column B and enter the total\nin each applicable line of Form 1-NR/PY or\nSched ule Y.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_6",
    type="money",
    mode="user_entry",
)
def soc_sec_medicare_retirement_spouse_resident_period(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    form_ev = embedded("Form 1-NR/PY")
    line_ev = embedded(
        "15b Amount spouse paid to Social Security, Medicare, RR, US or Massachusetts retirement. Col. C cannot exceed $2,000."
    )
    period_ev = embedded("resident period")
    col_ev = embedded("col. a")
    instr_ev = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
        "The amounts reported in column A must be re\u00ad\nlated to income reported in Part 1, column B. The\namounts reported in column B must be related to\nincome reported in Part 1, column D. The column\nC total cannot exceed $2,000.",
    )
    if status != "married_filing_jointly":
        return no_value(evidence=[form_ev, line_ev, period_ev, col_ev, instr_ev])
    val = fact(
        context,
        "soc_sec_medicare_retirement_spouse_resident_period",
        type="money",
        label="Amount spouse paid to Social Security, Medicare, RR, U.S. or Massachusetts retirement: Massachusetts resident period (col. a)",
        description="Amount your spouse paid to Social Security, Medicare, Railroad, U.S., or Massachusetts retirement related to income reported in Part 1, column B.",
    )
    return value(val, evidence=[form_ev, line_ev, period_ev, col_ev, instr_ev])


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_7",
    type="money",
    mode="user_entry",
)
def soc_sec_medicare_retirement_spouse_nonresident_period(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    form_ev = embedded("Form 1-NR/PY")
    line_ev = embedded(
        "15b Amount spouse paid to Social Security, Medicare, RR, US or Massachusetts retirement. Col. C cannot exceed $2,000."
    )
    period_ev = embedded("nonresident period")
    col_ev = embedded("col. b")
    instr_ev = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
        "The amounts reported in column A must be re\u00ad\nlated to income reported in Part 1, column B. The\namounts reported in column B must be related to\nincome reported in Part 1, column D. The column\nC total cannot exceed $2,000.",
    )
    if status != "married_filing_jointly":
        return no_value(evidence=[form_ev, line_ev, period_ev, col_ev, instr_ev])
    val = fact(
        context,
        "soc_sec_medicare_retirement_spouse_nonresident_period",
        type="money",
        label="Amount spouse paid to Social Security, Medicare, RR, U.S. or Massachusetts retirement: Massachusetts nonresident period (col. b)",
        description="Amount your spouse paid to Social Security, Medicare, Railroad, U.S., or Massachusetts retirement related to income reported in Part 1, column D.",
    )
    return value(val, evidence=[form_ev, line_ev, period_ev, col_ev, instr_ev])


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_8",
    type="money",
    mode="calculated",
    provides="soc_sec_medicare_retirement_spouse_total",
)
def soc_sec_medicare_retirement_spouse_total(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    form_ev = embedded("Form 1-NR/PY")
    line_ev = embedded(
        "15b Amount spouse paid to Social Security, Medicare, RR, US or Massachusetts retirement. Col. C cannot exceed $2,000."
    )
    total_ev = embedded("Total")
    col_ev = embedded("col. c")
    add_ev = embedded("add col\u2019s. a and b")
    limit_ev = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
        "The column\nC total cannot exceed $2,000.",
    )
    calc_ev = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
        "Add column A and column B and enter the total\nin each applicable line of Form 1-NR/PY or\nSched ule Y.",
    )
    if status != "married_filing_jointly":
        return no_value(
            evidence=[form_ev, line_ev, total_ev, col_ev, add_ev, limit_ev, calc_ev]
        )
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_2.field_6",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_2.field_7",
        type="money",
        blank="zero",
    )
    total = min(col_a + col_b, dollars(2000))
    return value(
        total,
        evidence=[form_ev, line_ev, total_ev, col_ev, add_ev, limit_ev, calc_ev],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_9",
    type="money",
    mode="user_entry",
)
def penalty_early_savings_withdrawal_resident_period(context):
    val = fact(
        context,
        "penalty_early_savings_withdrawal_resident_period",
        type="money",
        label="Schedule Y 2 Penalty on early savings withdrawal: Massachusetts resident period (col. a)",
    )
    return value(
        val,
        evidence=[
            embedded("Schedule Y"),
            embedded("2 Penalty on early savings withdrawal."),
            embedded("resident period"),
            embedded("col. a"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "The amounts reported in column A must be re\u00ad\nlated to income reported in Part 1, column B or\non a previous Massachusetts return. The amounts\nreported in column B must be related to income\nreported in Part 1, column D or on a previous Mas\u00ad\nsachusetts return.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_10",
    type="money",
    mode="user_entry",
)
def penalty_early_savings_withdrawal_nonresident_period(context):
    val = fact(
        context,
        "penalty_early_savings_withdrawal_nonresident_period",
        type="money",
        label="Schedule Y 2 Penalty on early savings withdrawal: Massachusetts nonresident period (col. b)",
    )
    return value(
        val,
        evidence=[
            embedded("Schedule Y"),
            embedded("2 Penalty on early savings withdrawal."),
            embedded("nonresident period"),
            embedded("col. b"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "The amounts reported in column A must be re\u00ad\nlated to income reported in Part 1, column B or\non a previous Massachusetts return. The amounts\nreported in column B must be related to income\nreported in Part 1, column D or on a previous Mas\u00ad\nsachusetts return.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_11",
    type="money",
    mode="calculated",
    provides="penalty_early_savings_withdrawal_total",
)
def penalty_early_savings_withdrawal_total(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_2.field_9",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_2.field_10",
        type="money",
        blank="zero",
    )
    total = col_a + col_b
    return value(
        total,
        evidence=[
            embedded("Schedule Y"),
            embedded("2 Penalty on early savings withdrawal."),
            embedded("Total"),
            embedded("col. c"),
            embedded("add col’s. a and b"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "Add column A and column B and enter the total\nin each applicable line of Form 1-NR/PY or\nSched ule Y.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_12",
    type="money",
    mode="user_entry",
)
def incapacitated_firefighter_police_income_resident_period(context):
    val = fact(
        context,
        "incapacitated_firefighter_police_income_resident_period",
        type="money",
        label="Schedule Y 4a Income received by a firefighter or police officer incapacitated in the line of duty excludible under MGL ch 41, § 111F: Massachusetts resident period (col. a)",
    )
    return value(
        val,
        evidence=[
            embedded("Schedule Y"),
            embedded(
                "4a Income received by a firefighter or police officer"
                " incapacitated in the line of duty excludible under MGL ch 41,"
                " § 111F."
            ),
            embedded("resident period"),
            embedded("col. a"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "The amounts reported in column A must be related\nto income"
                " reported in Part 1, line 5, column B. The\namounts reported"
                " in column B must be related to\nincome reported in Part 1,"
                " line 5, column D.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_13",
    type="money",
    mode="user_entry",
)
def incapacitated_firefighter_police_income_nonresident_period(context):
    val = fact(
        context,
        "incapacitated_firefighter_police_income_nonresident_period",
        type="money",
        label="Schedule Y 4a Income received by a firefighter or police officer incapacitated in the line of duty excludible under MGL ch 41, § 111F: Massachusetts nonresident period (col. b)",
    )
    return value(
        val,
        evidence=[
            embedded("Schedule Y"),
            embedded(
                "4a Income received by a firefighter or police officer"
                " incapacitated in the line of duty excludible under MGL ch 41,"
                " § 111F."
            ),
            embedded("nonresident period"),
            embedded("col. b"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "The amounts reported in column A must be related\nto income"
                " reported in Part 1, line 5, column B. The\namounts reported"
                " in column B must be related to\nincome reported in Part 1,"
                " line 5, column D.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_14",
    type="money",
    mode="calculated",
    provides="incapacitated_firefighter_police_income_total",
)
def incapacitated_firefighter_police_income_total(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_2.field_12",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_2.field_13",
        type="money",
        blank="zero",
    )
    total = col_a + col_b
    return value(
        total,
        evidence=[
            embedded("Schedule Y"),
            embedded(
                "4a Income received by a firefighter or police officer"
                " incapacitated in the line of duty excludible under MGL ch 41,"
                " § 111F."
            ),
            embedded("Total"),
            embedded("col. c"),
            embedded("add col’s. a and b"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "Add column A and column B and enter the total\nin each"
                " applicable line of Form 1-NR/PY or\nSched ule Y.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_15",
    type="money",
    mode="user_entry",
)
def exempt_under_tax_treaty_resident_period(context):
    val = fact(
        context,
        "exempt_under_tax_treaty_resident_period",
        type="money",
        label="Schedule Y 4b Amounts exempt under U.S. tax treaty: Massachusetts resident period (col. a)",
    )
    return value(
        val,
        evidence=[
            embedded("Schedule Y"),
            embedded("4b Amounts exempt under U.S. tax treaty."),
            embedded("resident period"),
            embedded("col. a"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "The amounts reported in column A must be related\nto income"
                " reported in Part 1, line 5, column B. The\namounts reported"
                " in column B must be related to\nincome reported in Part 1,"
                " line 5, column D.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_16",
    type="money",
    mode="user_entry",
)
def exempt_under_tax_treaty_nonresident_period(context):
    val = fact(
        context,
        "exempt_under_tax_treaty_nonresident_period",
        type="money",
        label="Schedule Y 4b Amounts exempt under U.S. tax treaty: Massachusetts nonresident period (col. b)",
    )
    return value(
        val,
        evidence=[
            embedded("Schedule Y"),
            embedded("4b Amounts exempt under U.S. tax treaty."),
            embedded("nonresident period"),
            embedded("col. b"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "The amounts reported in column A must be related\nto income"
                " reported in Part 1, line 5, column B. The\namounts reported"
                " in column B must be related to\nincome reported in Part 1,"
                " line 5, column D.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_17",
    type="money",
    mode="calculated",
    provides="exempt_under_tax_treaty_total",
)
def exempt_under_tax_treaty_total(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_2.field_15",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_2.field_16",
        type="money",
        blank="zero",
    )
    total = col_a + col_b
    return value(
        total,
        evidence=[
            embedded("Schedule Y"),
            embedded("4b Amounts exempt under U.S. tax treaty."),
            embedded("Total"),
            embedded("col. c"),
            embedded("add col’s. a and b"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "Add column A and column B and enter the total\nin each"
                " applicable line of Form 1-NR/PY or\nSched ule Y.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_18",
    type="money",
    mode="user_entry",
)
def moving_expenses_armed_forces_resident_period(context):
    val = fact(
        context,
        "moving_expenses_armed_forces_resident_period",
        type="money",
        label="Schedule Y 5 Moving expenses for members of the Armed Forces: Massachusetts resident period (col. a)",
    )
    return value(
        val,
        evidence=[
            embedded("5 Moving expenses for members of the Armed Forces."),
            embedded("resident period"),
            embedded("col. a"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "The amounts reported in column A must be related\nto income"
                " reported in Part 1, line 5, column B. The\namounts reported"
                " in column B must be related to\nincome reported in Part 1,"
                " line 5, column D.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_19",
    type="money",
    mode="user_entry",
)
def moving_expenses_armed_forces_nonresident_period(context):
    val = fact(
        context,
        "moving_expenses_armed_forces_nonresident_period",
        type="money",
        label="Schedule Y 5 Moving expenses for members of the Armed Forces: Massachusetts nonresident period (col. b)",
    )
    return value(
        val,
        evidence=[
            embedded("5 Moving expenses for members of the Armed Forces."),
            embedded("nonresident period"),
            embedded("col. b"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "The amounts reported in column A must be related\nto income"
                " reported in Part 1, line 5, column B. The\namounts reported"
                " in column B must be related to\nincome reported in Part 1,"
                " line 5, column D.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_20",
    type="money",
    mode="calculated",
    provides="moving_expenses_armed_forces_total",
)
def moving_expenses_armed_forces_total(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_2.field_18",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_2.field_19",
        type="money",
        blank="zero",
    )
    total = col_a + col_b
    return value(
        total,
        evidence=[
            embedded("5 Moving expenses for members of the Armed Forces."),
            embedded("Total"),
            embedded("col. c"),
            embedded("add col’s. a and b"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "Add column A and column B and enter the total\nin each"
                " applicable line of Form 1-NR/PY or\nSched ule Y.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_21",
    type="money",
    mode="user_entry",
)
def self_employed_health_insurance_resident_period(context):
    val = fact(
        context,
        "self_employed_health_insurance_resident_period",
        type="money",
        label="Schedule Y 7 Self-employed health insurance deduction: Massachusetts resident period (col. a)",
    )
    return value(
        val,
        evidence=[
            embedded("7 Self-employed health insurance deduction."),
            embedded("resident period"),
            embedded("col. a"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "The amounts reported in column A must be related\nto income"
                " reported in Part 1, line 8, column B. The\namounts reported"
                " in column B must be related to\nincome reported in Part 1,"
                " line 8, column D.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_22",
    type="money",
    mode="user_entry",
)
def self_employed_health_insurance_nonresident_period(context):
    val = fact(
        context,
        "self_employed_health_insurance_nonresident_period",
        type="money",
        label="Schedule Y 7 Self-employed health insurance deduction: Massachusetts nonresident period (col. b)",
    )
    return value(
        val,
        evidence=[
            embedded("7 Self-employed health insurance deduction."),
            embedded("nonresident period"),
            embedded("col. b"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "The amounts reported in column A must be related\nto income"
                " reported in Part 1, line 8, column B. The\namounts reported"
                " in column B must be related to\nincome reported in Part 1,"
                " line 8, column D.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_23",
    type="money",
    mode="calculated",
    provides="self_employed_health_insurance_total",
)
def self_employed_health_insurance_total(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_2.field_21",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_2.field_22",
        type="money",
        blank="zero",
    )
    total = col_a + col_b
    return value(
        total,
        evidence=[
            embedded("7 Self-employed health insurance deduction."),
            embedded("Total"),
            embedded("col. c"),
            embedded("add col’s. a and b"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "Add column A and column B and enter the total\nin each"
                " applicable line of Form 1-NR/PY or\nSched ule Y.",
            ),
        ],
    )

@field_rule(target='ma.source_documents.2025_schedule_rnr.page_2.field_24', type='money', mode='user_entry')
def jury_duty_and_other_deductions_resident_period(context):
    val = fact(context, 'jury_duty_and_other_deductions_resident_period', type='money', label='Schedule Y 9a Jury duty pay given to your employer “Jury pay”, reforestation amortization “RFST”, repayment of supplemental unemployment benefits under the Trade Act of 1974 “Sub-pay TRS”, deductible expenses related to income from the rental of personal property engaged in for-profit “PPR”, and attorney’s fees and court costs involving certain unlawful discrimination claims “UDC” (part-year residents only): Massachusetts resident period (col. a)')
    return value(val, evidence=[embedded('9a Jury duty pay given to your employer “Jury pay”, reforestation amortization “RFST”, repayment of supplemental unemployment benefits under'), embedded('resident period'), embedded('col. a'), instruction('ma.source_documents.2025_form_1_nrpy_instructions.section_0003', 'The amounts reported in column A must be re\xad\nlated to income reported in Part 1, column B. The\namounts reported in column B must be related to\nincome reported in Part 1, column D.')])

@field_rule(target='ma.source_documents.2025_schedule_rnr.page_2.field_25', type='money', mode='user_entry')
def jury_duty_and_other_deductions_nonresident_period(context):
    val = fact(context, 'jury_duty_and_other_deductions_nonresident_period', type='money', label='Schedule Y 9a Jury duty pay given to your employer “Jury pay”, reforestation amortization “RFST”, repayment of supplemental unemployment benefits under the Trade Act of 1974 “Sub-pay TRS”, deductible expenses related to income from the rental of personal property engaged in for-profit “PPR”, and attorney’s fees and court costs involving certain unlawful discrimination claims “UDC” (part-year residents only): Massachusetts nonresident period (col. b)')
    return value(val, evidence=[embedded('9a Jury duty pay given to your employer “Jury pay”, reforestation amortization “RFST”, repayment of supplemental unemployment benefits under'), embedded('nonresident period'), embedded('col. b'), instruction('ma.source_documents.2025_form_1_nrpy_instructions.section_0003', 'The amounts reported in column A must be re\xad\nlated to income reported in Part 1, column B. The\namounts reported in column B must be related to\nincome reported in Part 1, column D.')])

@field_rule(target='ma.source_documents.2025_schedule_rnr.page_2.field_26', type='money', mode='calculated', provides='jury_duty_and_other_deductions_total')
def jury_duty_and_other_deductions_total(context):
    _rnr_residency = choice(context, 'residency_status', label='Residency status', options={'nonresident': 'Nonresident', 'part_year_resident': 'Part-year resident', 'both_nonresident_and_part_year_resident': 'Both nonresident and part-year resident', 'nonresident_composite_return': 'Nonresident composite return'})
    if _rnr_residency != 'both_nonresident_and_part_year_resident':
        return no_value(evidence=[instruction('ma.source_documents.2025_form_1_nrpy_instructions.section_0001', 'Enter the amount of income from column A that\nyou received while a Massachusetts resident.')])
    col_a = field(context, 'ma.source_documents.2025_schedule_rnr.page_2.field_24', type='money', blank='zero')
    col_b = field(context, 'ma.source_documents.2025_schedule_rnr.page_2.field_25', type='money', blank='zero')
    total = col_a + col_b
    return value(total, evidence=[embedded('9a Jury duty pay given to your employer “Jury pay”, reforestation amortization “RFST”, repayment of supplemental unemployment benefits under'), embedded('Total'), embedded('col. c'), embedded('add col’s. a and b'), instruction('ma.source_documents.2025_form_1_nrpy_instructions.section_0003', 'Add column A and column B and enter the total\nin each applicable line of Form 1-NR/PY or\nSched ule Y.')])

@field_rule(target='ma.source_documents.2025_schedule_rnr.page_2.field_27', type='money', mode='user_entry')
def qualified_performing_arts_expenses_resident_period(context):
    ev = [embedded('Schedule Y'), embedded('9b Qualified performing arts-related expenses, employee business expenses of fee-basis state or local government officials, and business expenses of\nNational Guard and Reserve members.'), embedded('Massachusetts'), embedded('resident period'), embedded('col. a'), instruction('ma.source_documents.2025_form_1_nrpy_instructions.section_0003', 'The amounts reported in column A must be re\xad\nlated to income reported in Part 1, column B.')]
    status = choice(context, 'filing_status', label='Filing status', options={'single': 'Single', 'married_filing_jointly': 'Married filing jointly', 'married_filing_separately': 'Married filing separately', 'head_of_household': 'Head of household'})
    if status != 'married_filing_jointly':
        filed_joint_fed = fact(context, 'filed_joint_federal_return', type='boolean', label='Did you file a joint federal income tax return?')
        if filed_joint_fed is True:
            return no_value(evidence=[embedded('Schedule Y'), embedded('9b Qualified performing arts-related expenses, employee business expenses of fee-basis state or local government officials, and business expenses of\nNational Guard and Reserve members.'), embedded('Massachusetts'), embedded('resident period'), embedded('col. a'), instruction('ma.source_documents.2025_form_1_nrpy_instructions.section_0003', 'The amounts reported in column A must be re\xad\nlated to income reported in Part 1, column B.')])
    val = fact(context, 'qualified_performing_arts_expenses_resident_period', type='money', label='Schedule Y 9b Qualified performing arts-related expenses, employee business expenses of fee-basis state or local government officials, and business expenses of National Guard and Reserve members: Massachusetts resident period (col. a)')
    if val is None:
        return no_value(evidence=[embedded('Schedule Y'), embedded('9b Qualified performing arts-related expenses, employee business expenses of fee-basis state or local government officials, and business expenses of\nNational Guard and Reserve members.'), embedded('Massachusetts'), embedded('resident period'), embedded('col. a'), instruction('ma.source_documents.2025_form_1_nrpy_instructions.section_0003', 'The amounts reported in column A must be re\xad\nlated to income reported in Part 1, column B.')])
    return value(val, evidence=[embedded('Schedule Y'), embedded('9b Qualified performing arts-related expenses, employee business expenses of fee-basis state or local government officials, and business expenses of\nNational Guard and Reserve members.'), embedded('Massachusetts'), embedded('resident period'), embedded('col. a'), instruction('ma.source_documents.2025_form_1_nrpy_instructions.section_0003', 'The amounts reported in column A must be re\xad\nlated to income reported in Part 1, column B.')])

@field_rule(target='ma.source_documents.2025_schedule_rnr.page_2.field_28', type='money', mode='user_entry')
def qualified_performing_arts_expenses_nonresident_period(context):
    ev = [embedded('Schedule Y'), embedded('9b Qualified performing arts-related expenses, employee business expenses of fee-basis state or local government officials, and business expenses of\nNational Guard and Reserve members.'), embedded('nonresident period'), embedded('col. b'), instruction('ma.source_documents.2025_form_1_nrpy_instructions.section_0003', 'The amounts reported in column B must be related to\nincome reported in Part 1, column D.')]
    status = choice(context, 'filing_status', label='Filing status', options={'single': 'Single', 'married_filing_jointly': 'Married filing jointly', 'married_filing_separately': 'Married filing separately', 'head_of_household': 'Head of household'})
    if status != 'married_filing_jointly':
        filed_joint_fed = fact(context, 'filed_joint_federal_return', type='boolean', label='Did you file a joint federal income tax return?')
        if filed_joint_fed is True:
            return no_value(evidence=[embedded('Schedule Y'), embedded('9b Qualified performing arts-related expenses, employee business expenses of fee-basis state or local government officials, and business expenses of\nNational Guard and Reserve members.'), embedded('nonresident period'), embedded('col. b'), instruction('ma.source_documents.2025_form_1_nrpy_instructions.section_0003', 'The amounts reported in column B must be related to\nincome reported in Part 1, column D.')])
    val = fact(context, 'qualified_performing_arts_expenses_nonresident_period', type='money', label='Schedule Y 9b Qualified performing arts-related expenses, employee business expenses of fee-basis state or local government officials, and business expenses of National Guard and Reserve members: Massachusetts nonresident period (col. b)')
    if val is None:
        return no_value(evidence=[embedded('Schedule Y'), embedded('9b Qualified performing arts-related expenses, employee business expenses of fee-basis state or local government officials, and business expenses of\nNational Guard and Reserve members.'), embedded('nonresident period'), embedded('col. b'), instruction('ma.source_documents.2025_form_1_nrpy_instructions.section_0003', 'The amounts reported in column B must be related to\nincome reported in Part 1, column D.')])
    return value(val, evidence=[embedded('Schedule Y'), embedded('9b Qualified performing arts-related expenses, employee business expenses of fee-basis state or local government officials, and business expenses of\nNational Guard and Reserve members.'), embedded('nonresident period'), embedded('col. b'), instruction('ma.source_documents.2025_form_1_nrpy_instructions.section_0003', 'The amounts reported in column B must be related to\nincome reported in Part 1, column D.')])

@field_rule(target='ma.source_documents.2025_schedule_rnr.page_2.field_29', type='money', mode='calculated', provides='qualified_performing_arts_expenses_total')
def qualified_performing_arts_expenses_total(context):
    _rnr_residency = choice(context, 'residency_status', label='Residency status', options={'nonresident': 'Nonresident', 'part_year_resident': 'Part-year resident', 'both_nonresident_and_part_year_resident': 'Both nonresident and part-year resident', 'nonresident_composite_return': 'Nonresident composite return'})
    if _rnr_residency != 'both_nonresident_and_part_year_resident':
        return no_value(evidence=[instruction('ma.source_documents.2025_form_1_nrpy_instructions.section_0001', 'Enter the amount of income from column A that\nyou received while a Massachusetts resident.')])
    col_a = field(context, 'ma.source_documents.2025_schedule_rnr.page_2.field_27', type='money', blank='zero')
    col_b = field(context, 'ma.source_documents.2025_schedule_rnr.page_2.field_28', type='money', blank='zero')
    total = col_a + col_b
    return value(total, evidence=[embedded('Schedule Y'), embedded('9b Qualified performing arts-related expenses, employee business expenses of fee-basis state or local government officials, and business expenses of\nNational Guard and Reserve members.'), embedded('Total'), embedded('col. c'), embedded('add col’s. a and b'), instruction('ma.source_documents.2025_form_1_nrpy_instructions.section_0003', 'Add column A and column B and enter the total\nin each applicable line of Form 1-NR/PY or\nSched ule Y.')])

@field_rule(target='ma.source_documents.2025_schedule_rnr.page_2.field_30', type='money', mode='user_entry')
def charitable_contributions_deduction_resident_period(context):
    val = fact(context, 'charitable_contributions_deduction_resident_period', type='money', label='Schedule Y 9c Charitable contributions deduction: Massachusetts resident period (col. a)')
    return value(val, evidence=[embedded('Schedule Y'), embedded('9c Charitable contributions deduction.'), embedded('Massachusetts'), embedded('resident period'), embedded('col. a'), instruction('ma.source_documents.2025_form_1_nrpy_instructions.section_0003', 'The amounts reported in column A must be re\xad\nlated to income reported in Part 1, column B.')])

@field_rule(target='ma.source_documents.2025_schedule_rnr.page_2.field_31', type='money', mode='user_entry')
def charitable_contributions_deduction_nonresident_period(context):
    val = fact(context, 'charitable_contributions_deduction_nonresident_period', type='money', label='Schedule Y 9c Charitable contributions deduction: Massachusetts nonresident period (col. b)')
    return value(val, evidence=[embedded('Schedule Y'), embedded('9c Charitable contributions deduction.'), embedded('nonresident period'), embedded('col. b'), instruction('ma.source_documents.2025_form_1_nrpy_instructions.section_0003', 'The amounts reported in column B must be related to\nincome reported in Part 1, column D.')])

@field_rule(target='ma.source_documents.2025_schedule_rnr.page_2.field_32', type='money', mode='calculated', provides='charitable_contributions_deduction_total')
def charitable_contributions_deduction_total(context):
    _rnr_residency = choice(context, 'residency_status', label='Residency status', options={'nonresident': 'Nonresident', 'part_year_resident': 'Part-year resident', 'both_nonresident_and_part_year_resident': 'Both nonresident and part-year resident', 'nonresident_composite_return': 'Nonresident composite return'})
    if _rnr_residency != 'both_nonresident_and_part_year_resident':
        return no_value(evidence=[instruction('ma.source_documents.2025_form_1_nrpy_instructions.section_0001', 'Enter the amount of income from column A that\nyou received while a Massachusetts resident.')])
    col_a = field(context, 'ma.source_documents.2025_schedule_rnr.page_2.field_30', type='money', blank='zero')
    col_b = field(context, 'ma.source_documents.2025_schedule_rnr.page_2.field_31', type='money', blank='zero')
    total = col_a + col_b
    return value(total, evidence=[embedded('Schedule Y'), embedded('9c Charitable contributions deduction.'), embedded('Total'), embedded('col. c'), embedded('add col’s. a and b'), instruction('ma.source_documents.2025_form_1_nrpy_instructions.section_0003', 'Add column A and column B and enter the total\nin each applicable line of Form 1-NR/PY or\nSched ule Y.')])

@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_33",
    type="money",
    mode="user_entry",
)
def qualified_contributory_pension_income_resident_period(context):
    val = fact(
        context,
        "qualified_contributory_pension_income_resident_period",
        type="money",
        label=(
            "Schedule Y 13 Deductible amount of qualified contributory pension"
            " income from another state or political subdivision: Massachusetts"
            " resident period (col. a)"
        ),
    )
    return value(
        val,
        evidence=[
            embedded("Schedule Y"),
            embedded(
                "13 Deductible amount of qualified contributory pension income"
                " from another state or political subdivision."
            ),
            embedded("Massachusetts"),
            embedded("resident period"),
            embedded("col. a"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "The amounts reported in column A must be related\nto income"
                " reported in Part 1, line 6, column B. The\namounts reported"
                " in column B must be related to\nincome reported in Part 1,"
                " line 6, column D.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_34",
    type="money",
    mode="user_entry",
)
def qualified_contributory_pension_income_nonresident_period(context):
    val = fact(
        context,
        "qualified_contributory_pension_income_nonresident_period",
        type="money",
        label=(
            "Schedule Y 13 Deductible amount of qualified contributory pension"
            " income from another state or political subdivision: Massachusetts"
            " nonresident period (col. b)"
        ),
    )
    return value(
        val,
        evidence=[
            embedded("Schedule Y"),
            embedded(
                "13 Deductible amount of qualified contributory pension income"
                " from another state or political subdivision."
            ),
            embedded("nonresident period"),
            embedded("col. b"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "The amounts reported in column A must be related\nto income"
                " reported in Part 1, line 6, column B. The\namounts reported"
                " in column B must be related to\nincome reported in Part 1,"
                " line 6, column D.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_35",
    type="money",
    mode="calculated",
    provides="qualified_contributory_pension_income_total",
)
def qualified_contributory_pension_income_total(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_2.field_33",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_2.field_34",
        type="money",
        blank="zero",
    )
    total = col_a + col_b
    return value(
        total,
        evidence=[
            embedded("Schedule Y"),
            embedded(
                "13 Deductible amount of qualified contributory pension income"
                " from another state or political subdivision."
            ),
            embedded("Total"),
            embedded("col. c"),
            embedded("add col’s. a and b"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "Add column A and column B and enter the total\nin each"
                " applicable line of Form 1-NR/PY or\nSched ule Y.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_36",
    type="money",
    mode="user_entry",
)
def claim_of_right_deduction_resident_period(context):
    val = fact(
        context,
        "claim_of_right_deduction_resident_period",
        type="money",
        label=(
            "Schedule Y 14 Claim of right deduction: Massachusetts resident"
            " period (col. a)"
        ),
    )
    return value(
        val,
        evidence=[
            embedded("Schedule Y"),
            embedded("14 Claim of right deduction."),
            embedded("Massachusetts"),
            embedded("resident period"),
            embedded("col. a"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "The amounts reported in columns A and B must\nbe related to"
                " income previously reported on Form\n1 or Form 1-NR/PY.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_37",
    type="money",
    mode="user_entry",
)
def claim_of_right_deduction_nonresident_period(context):
    val = fact(
        context,
        "claim_of_right_deduction_nonresident_period",
        type="money",
        label=(
            "Schedule Y 14 Claim of right deduction: Massachusetts nonresident"
            " period (col. b)"
        ),
    )
    return value(
        val,
        evidence=[
            embedded("Schedule Y"),
            embedded("14 Claim of right deduction."),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. b"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "The amounts reported in columns A and B must\nbe related to"
                " income previously reported on Form\n1 or Form 1-NR/PY.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_38",
    type="money",
    mode="calculated",
    provides="claim_of_right_deduction_total",
)
def claim_of_right_deduction_total(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_2.field_36",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_2.field_37",
        type="money",
        blank="zero",
    )
    total = col_a + col_b
    return value(
        total,
        evidence=[
            embedded("Schedule Y"),
            embedded("14 Claim of right deduction."),
            embedded("Total"),
            embedded("col. c"),
            embedded("add col’s. a and b"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "Add column A and column B and enter the total\nin each"
                " applicable line of Form 1-NR/PY or\nSched ule Y.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_39",
    type="money",
    mode="user_entry",
)
def certain_gambling_losses_deduction_resident_period(context):
    val = fact(
        context,
        "certain_gambling_losses_deduction_resident_period",
        type="money",
        label=(
            "Schedule Y 17 Certain gambling losses deduction: Massachusetts"
            " resident period (col. a)"
        ),
    )
    return value(
        val,
        evidence=[
            embedded("Schedule Y"),
            embedded("17 Certain gambling losses deduction."),
            embedded("Massachusetts"),
            embedded("resident period"),
            embedded("col. a"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "The amounts reported in column A must be related\nto income"
                " reported in Part 1, line 11, column B.\nThe amounts reported"
                " in column B must be related\nto income reported in Part 1,"
                " line 11, column D.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_40",
    type="money",
    mode="user_entry",
)
def certain_gambling_losses_deduction_nonresident_period(context):
    val = fact(
        context,
        "certain_gambling_losses_deduction_nonresident_period",
        type="money",
        label=(
            "Schedule Y 17 Certain gambling losses deduction: Massachusetts"
            " nonresident period (col. b)"
        ),
    )
    return value(
        val,
        evidence=[
            embedded("Schedule Y"),
            embedded("17 Certain gambling losses deduction."),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. b"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "The amounts reported in column A must be related\nto income"
                " reported in Part 1, line 11, column B.\nThe amounts reported"
                " in column B must be related\nto income reported in Part 1,"
                " line 11, column D.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_2.field_41",
    type="money",
    mode="calculated",
    provides="certain_gambling_losses_deduction_total",
)
def certain_gambling_losses_deduction_total(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_2.field_39",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_2.field_40",
        type="money",
        blank="zero",
    )
    total = col_a + col_b
    return value(
        total,
        evidence=[
            embedded("Schedule Y"),
            embedded("17 Certain gambling losses deduction."),
            embedded("Total"),
            embedded("col. c"),
            embedded("add col’s. a and b"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "Add column A and column B and enter the total\nin each"
                " applicable line of Form 1-NR/PY or\nSched ule Y.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_1",
    type="text",
    mode="copied",
)
def schedule_rnr_taxpayer_name_page_3(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on Massachusetts Form 1-NR/PY",
    )
    return value(
        name,
        evidence=[embedded("Name(s) as shown on Massachusetts Form 1-NR/PY")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_2",
    type="text",
    mode="copied",
)
def schedule_rnr_taxpayer_ssn_page_3(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security number(s)",
    )
    return value(
        ssn,
        evidence=[embedded("Social Security number(s)")],
    )

@field_rule(target='ma.source_documents.2025_schedule_rnr.page_3.field_3', type='money', mode='copied')
def exemptions_total_before_adjustments(context):
    val = semantic_value(context, 'total_exemptions_amount', type='money')
    ev = [embedded('Form 1-NR/PY'), embedded('22 Exemptions. Enter in col. a the amount from Form 1-NR/PY, line 4g.'), embedded('Total before'), embedded('adjustments'), embedded('col. a'), embedded('Total'), instruction('ma.source_documents.2025_form_1_nrpy_instructions.section_0004', 'In column A enter the amount from Form 1-NR/\nPY, line 4g.')]
    if val is None:
        return no_value(evidence=[embedded('Form 1-NR/PY'), embedded('22 Exemptions. Enter in col. a the amount from Form 1-NR/PY, line 4g.'), embedded('Total before'), embedded('adjustments'), embedded('col. a'), embedded('Total'), instruction('ma.source_documents.2025_form_1_nrpy_instructions.section_0004', 'In column A enter the amount from Form 1-NR/\nPY, line 4g.')])
    return value(val, evidence=[embedded('Form 1-NR/PY'), embedded('22 Exemptions. Enter in col. a the amount from Form 1-NR/PY, line 4g.'), embedded('Total before'), embedded('adjustments'), embedded('col. a'), embedded('Total'), instruction('ma.source_documents.2025_form_1_nrpy_instructions.section_0004', 'In column A enter the amount from Form 1-NR/\nPY, line 4g.')])

@field_rule(target='ma.source_documents.2025_schedule_rnr.page_3.field_4', type='money', mode='calculated', provides='exemptions_resident_period')
def exemptions_resident_period(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_a = field(context, 'ma.source_documents.2025_schedule_rnr.page_3.field_3', type='money', blank='zero')
    ratio = semantic_value(context, 'part_year_residency_ratio', type='rate')
    result = dollars(0) if ratio is None else round_dollars(col_a * ratio)
    return value(result, evidence=[embedded('Form 1-NR/PY'), embedded('22 Exemptions. Enter in col. a the amount from Form 1-NR/PY, line 4g.'), embedded('resident period'), instruction('ma.source_documents.2025_form_1_nrpy_instructions.section_0004', 'Multiply the column A amount by Form\n1-NR/PY, line 3 and enter the result in column B.')])

@field_rule(target='ma.source_documents.2025_schedule_rnr.page_3.field_5', type='money', mode='calculated', provides='exemptions_nonresident_period')
def exemptions_nonresident_period(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_a = field(context, 'ma.source_documents.2025_schedule_rnr.page_3.field_3', type='money', blank='zero')
    col_b = field(context, 'ma.source_documents.2025_schedule_rnr.page_3.field_4', type='money', blank='zero')
    return value(col_a - col_b, evidence=[embedded('Form 1-NR/PY'), embedded('22 Exemptions. Enter in col. a the amount from Form 1-NR/PY, line 4g.'), embedded('Massachusetts'), embedded('nonresident period'), embedded('col. c'), embedded('subtract col. b'), embedded('from col. a'), instruction('ma.source_documents.2025_form_1_nrpy_instructions.section_0004', 'Subtract the amount in column B from column\nA and enter the result in column C.')])

@field_rule(target='ma.source_documents.2025_schedule_rnr.page_3.field_6', type='money', mode='calculated', provides='exemptions_nonresident_period_prorated')
def exemptions_nonresident_period_prorated(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_c = field(context, 'ma.source_documents.2025_schedule_rnr.page_3.field_5', type='money', blank='zero')
    ratio = semantic_value(context, 'nonresident_deduction_and_exemption_ratio', type='rate')
    result = dollars(0) if ratio is None else round_dollars(col_c * ratio)
    return value(result, evidence=[embedded('Form 1-NR/PY'), embedded('22 Exemptions. Enter in col. a the amount from Form 1-NR/PY, line 4g.'), embedded('Massachusetts'), embedded('nonresident period'), embedded('col. d'), embedded('multiply col. c by'), embedded('Form 1-NR/PY, line 14g'), instruction('ma.source_documents.2025_form_1_nrpy_instructions.section_0004', 'Multiply the\ncolumn C amount by Form 1-NR/PY, line 14g and\nenter the result in column D.')])

@field_rule(target='ma.source_documents.2025_schedule_rnr.page_3.field_7', type='money', mode='calculated', provides='exemptions_total_adjusted')
def exemptions_total_adjusted(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_b = field(context, 'ma.source_documents.2025_schedule_rnr.page_3.field_4', type='money', blank='zero')
    col_d = field(context, 'ma.source_documents.2025_schedule_rnr.page_3.field_6', type='money', blank='zero')
    return value(col_b + col_d, evidence=[embedded('Form 1-NR/PY'), embedded('22 Exemptions. Enter in col. a the amount from Form 1-NR/PY, line 4g.'), embedded('Total before'), embedded('adjustments'), embedded('col. e'), embedded('add col’s. b and d'), instruction('ma.source_documents.2025_form_1_nrpy_instructions.section_0004', 'Add column B and\ncolumn D and enter the result in column E and in\nForm 1-NR/PY, line 22.')])

@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_8",
    type="money",
    mode="user_entry",
)
def deductible_alimony_paid_total_before_adjustments(context):
    val = fact(
        context,
        "deductible_alimony_paid_total_before_adjustments",
        type="money",
        label="Schedule Y 3 Deductible alimony paid: Total before adjustments (col. a)",
    )
    return value(
        val,
        evidence=[
            embedded("Schedule Y"),
            embedded("3 Deductible alimony paid."),
            embedded("Total before"),
            embedded("adjustments"),
            embedded("col. a"),
            embedded("Total"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "In column A enter the total deductible alimony paid\nto your"
                " former spouse as reported on U.S. Form\n1040, Schedule 1,"
                " line 19a.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_9",
    type="money",
    mode="user_entry",
)
def deductible_alimony_paid_resident_period(context):
    val = fact(
        context,
        "deductible_alimony_paid_resident_period",
        type="money",
        label="Schedule Y 3 Deductible alimony paid: Massachusetts resident period (col. b)",
    )
    return value(
        val,
        evidence=[
            embedded("Schedule Y"),
            embedded("3 Deductible alimony paid."),
            embedded("Massachusetts"),
            embedded("resident period"),
            embedded("col. b"),
            embedded("see instructions"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "In column B enter\nthe amount from column A paid while you"
                " were\na Massachusetts resident.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_10",
    type="money",
    mode="calculated",
    provides="deductible_alimony_paid_nonresident_period",
)
def deductible_alimony_paid_nonresident_period(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_8",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_9",
        type="money",
        blank="zero",
    )
    result = col_a - col_b
    return value(
        result,
        evidence=[
            embedded("Schedule Y"),
            embedded("3 Deductible alimony paid."),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. c"),
            embedded("subtract col. b"),
            embedded("from col. a"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Subtract the column B\namount from the column A amount and"
                " enter the\nresult in column C.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_11",
    type="money",
    mode="calculated",
    provides="deductible_alimony_paid_nonresident_period_prorated",
)
def deductible_alimony_paid_nonresident_period_prorated(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_c = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_10",
        type="money",
        blank="zero",
    )
    ratio = semantic_value(
        context,
        "nonresident_deduction_and_exemption_ratio",
        type="rate",
    )
    if ratio is None:
        result = dollars(0)
    else:
        result = round_dollars(col_c * ratio)
    return value(
        result,
        evidence=[
            embedded("Schedule Y"),
            embedded("3 Deductible alimony paid."),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. d"),
            embedded("multiply col. c by"),
            embedded("Form 1-NR/PY, line 14g"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Multiply the column C amount\nby Form 1-NR/PY, line 14g and"
                " enter the result in\ncolumn D.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_12",
    type="money",
    mode="calculated",
    provides="deductible_alimony_paid_total_adjusted",
)
def deductible_alimony_paid_total_adjusted(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_9",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_11",
        type="money",
        blank="zero",
    )
    total = col_b + col_d
    return value(
        total,
        evidence=[
            embedded("Schedule Y"),
            embedded("3 Deductible alimony paid."),
            embedded("Total before"),
            embedded("adjustments"),
            embedded("col. e"),
            embedded("add col’s. b and d"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Add column B and column D and enter\nthe total in column E and"
                " in Form 1-NR/PY, Sched\u00ad\nule Y, line 3.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_13",
    type="money",
    mode="user_entry",
)
def medical_savings_account_total_before_adjustments(context):
    val = fact(
        context,
        "medical_savings_account_total_before_adjustments",
        type="money",
        label="Schedule Y 6 Medical savings account: Total before adjustments (col. a)",
    )
    return value(
        val,
        evidence=[
            embedded("Schedule Y"),
            embedded("6 Medical savings account."),
            embedded("Total before"),
            embedded("adjustments"),
            embedded("col. a"),
            embedded("Total"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "In column A enter the total medical savings ac\u00ad\ncount"
                " deduction included in U.S. Form 1040,\nSchedule 1, line 23.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_14",
    type="money",
    mode="calculated",
    provides="medical_savings_account_resident_period",
)
def medical_savings_account_resident_period(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_13",
        type="money",
        blank="zero",
    )
    ratio = semantic_value(
        context,
        "part_year_residency_ratio",
        type="rate",
    )
    result = dollars(0) if ratio is None else round_dollars(col_a * ratio)
    return value(
        result,
        evidence=[
            embedded("Schedule Y"),
            embedded("6 Medical savings account."),
            embedded("resident period"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Multiply the column A amount\nby Form 1-NR/PY, line 3 and"
                " enter the result in col\u00ad\numn B.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_15",
    type="money",
    mode="calculated",
    provides="medical_savings_account_nonresident_period",
)
def medical_savings_account_nonresident_period(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_13",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_14",
        type="money",
        blank="zero",
    )
    return value(
        col_a - col_b,
        evidence=[
            embedded("Schedule Y"),
            embedded("6 Medical savings account."),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. c"),
            embedded("subtract col. b"),
            embedded("from col. a"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Subtract the column B amount from the\ncol umn A amount and"
                " enter the result in column\nC.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_16",
    type="money",
    mode="calculated",
    provides="medical_savings_account_nonresident_period_prorated",
)
def medical_savings_account_nonresident_period_prorated(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_c = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_15",
        type="money",
        blank="zero",
    )
    ratio = semantic_value(
        context,
        "nonresident_deduction_and_exemption_ratio",
        type="rate",
    )
    result = dollars(0) if ratio is None else round_dollars(col_c * ratio)
    return value(
        result,
        evidence=[
            embedded("Schedule Y"),
            embedded("6 Medical savings account."),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. d"),
            embedded("multiply col. c by"),
            embedded("Form 1-NR/PY, line 14g"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Multiply the column C amount by Form 1-NR/\nPY, line 14g and"
                " enter the result in column D.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_17",
    type="money",
    mode="calculated",
    provides="medical_savings_account_total_adjusted",
)
def medical_savings_account_total_adjusted(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_14",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_16",
        type="money",
        blank="zero",
    )
    return value(
        col_b + col_d,
        evidence=[
            embedded("Schedule Y"),
            embedded("6 Medical savings account."),
            embedded("Total before"),
            embedded("adjustments"),
            embedded("col. e"),
            embedded("add col\u2019s. b and d"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Add\ncol umn B and D and enter the total in column E\nand in"
                " Form 1-NR/PY, Sched ule Y, line 6.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_18",
    type="money",
    mode="user_entry",
)
def health_savings_accounts_total_before_adjustments(context):
    val = fact(
        context,
        "health_savings_accounts_total_before_adjustments",
        type="money",
        label="Schedule Y 8 Health savings accounts deduction: Total before adjustments (col. a)",
    )
    return value(
        val,
        evidence=[
            embedded("Schedule Y"),
            embedded("8 Health savings accounts deduction."),
            embedded("col. a"),
            embedded("Total"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "In column A enter the total health savings account\ndeduction from U.S. Form 1040, Schedule 1, line\n13.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_19",
    type="money",
    mode="calculated",
    provides="health_savings_accounts_resident_period",
)
def health_savings_accounts_resident_period(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_18",
        type="money",
        blank="zero",
    )
    ratio = semantic_value(
        context,
        "part_year_residency_ratio",
        type="rate",
    )
    result = dollars(0) if ratio is None else round_dollars(col_a * ratio)
    return value(
        result,
        evidence=[
            embedded("Schedule Y"),
            embedded("8 Health savings accounts deduction."),
            embedded("resident period"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Multiply the column A amount by Form 1-NR/\nPY, line 3 and enter the result in column B.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_20",
    type="money",
    mode="calculated",
    provides="health_savings_accounts_nonresident_period",
)
def health_savings_accounts_nonresident_period(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_18",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_19",
        type="money",
        blank="zero",
    )
    return value(
        col_a - col_b,
        evidence=[
            embedded("Schedule Y"),
            embedded("8 Health savings accounts deduction."),
            embedded("col. c"),
            embedded("subtract col. b"),
            embedded("from col. a"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Sub\u00ad\ntract the column B amount from the column A\namount and enter the result in column C.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_21",
    type="money",
    mode="calculated",
    provides="health_savings_accounts_nonresident_period_prorated",
)
def health_savings_accounts_nonresident_period_prorated(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_c = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_20",
        type="money",
        blank="zero",
    )
    ratio = semantic_value(
        context,
        "nonresident_deduction_and_exemption_ratio",
        type="rate",
    )
    result = dollars(0) if ratio is None else round_dollars(col_c * ratio)
    return value(
        result,
        evidence=[
            embedded("Schedule Y"),
            embedded("8 Health savings accounts deduction."),
            embedded("col. d"),
            embedded("multiply col. c by"),
            embedded("Form 1-NR/PY, line 14g"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Multiply\nthe column C amount by Form 1-NR/PY, line 14g\nand enter the result in column D.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_22",
    type="money",
    mode="calculated",
    provides="health_savings_accounts_total_adjusted",
)
def health_savings_accounts_total_adjusted(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_19",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_21",
        type="money",
        blank="zero",
    )
    return value(
        col_b + col_d,
        evidence=[
            embedded("Schedule Y"),
            embedded("8 Health savings accounts deduction."),
            embedded("col. e"),
            embedded("add col\u2019s. b and d"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Add column B\nand D and enter the total in column E and in Form\n1-NR/PY, Sched ule Y, line 8.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_23",
    type="money",
    mode="user_entry",
)
def unlawful_discrimination_claims_total_before_adjustments(context):
    val = fact(
        context,
        "unlawful_discrimination_claims_total_before_adjustments",
        type="money",
        label="Schedule Y 9a Attorney\u2019s fees and court costs involving certain unlawful discrimination claims: Total before adjustments (col. a)",
    )
    return value(
        val,
        evidence=[
            embedded("Schedule Y"),
            embedded(
                "9a\u2002 Attorney\u2019s fees and court costs involving certain unlawful discrimination claims."
            ),
            embedded("col. a"),
            embedded("Total"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "In column A enter any amount included in U.S.\nForm 1040, Schedule 1, line 24 for attorney\u2019s fees\nand court costs involving certain unlawful discrim\u00ad\nination claims (part-year residents and nonresi\u00ad\ndents, see note).",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_24",
    type="money",
    mode="calculated",
    provides="unlawful_discrimination_claims_resident_period",
)
def unlawful_discrimination_claims_resident_period(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_23",
        type="money",
        blank="zero",
    )
    ratio = semantic_value(
        context,
        "part_year_residency_ratio",
        type="rate",
    )
    result = dollars(0) if ratio is None else round_dollars(col_a * ratio)
    return value(
        result,
        evidence=[
            embedded("Schedule Y"),
            embedded(
                "9a\u2002 Attorney\u2019s fees and court costs involving certain unlawful discrimination claims."
            ),
            embedded("resident period"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Multiply the column A amount\nby Form 1-NR/PY, line 3.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_25",
    type="money",
    mode="calculated",
    provides="unlawful_discrimination_claims_nonresident_period",
)
def unlawful_discrimination_claims_nonresident_period(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_23",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_24",
        type="money",
        blank="zero",
    )
    return value(
        col_a - col_b,
        evidence=[
            embedded("Schedule Y"),
            embedded(
                "9a\u2002 Attorney\u2019s fees and court costs involving certain unlawful discrimination claims."
            ),
            embedded("col. c"),
            embedded("subtract col. b"),
            embedded("from col. a"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Subtract the column B\namount from the column A amount and enter the\nresult in column C.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_26",
    type="money",
    mode="calculated",
    provides="unlawful_discrimination_claims_nonresident_period_prorated",
)
def unlawful_discrimination_claims_nonresident_period_prorated(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_c = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_25",
        type="money",
        blank="zero",
    )
    ratio = semantic_value(
        context,
        "nonresident_deduction_and_exemption_ratio",
        type="rate",
    )
    result = dollars(0) if ratio is None else round_dollars(col_c * ratio)
    return value(
        result,
        evidence=[
            embedded("Schedule Y"),
            embedded(
                "9a\u2002 Attorney\u2019s fees and court costs involving certain unlawful discrimination claims."
            ),
            embedded("col. d"),
            embedded("multiply col. c by"),
            embedded("Form 1-NR/PY, line 14g"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Multiply the column C amount\nby Form 1-NR/PY, line 14g and enter the result in\ncolumn D.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_27",
    type="money",
    mode="calculated",
    provides="unlawful_discrimination_claims_total_adjusted",
)
def unlawful_discrimination_claims_total_adjusted(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_24",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_26",
        type="money",
        blank="zero",
    )
    return value(
        col_b + col_d,
        evidence=[
            embedded("Schedule Y"),
            embedded(
                "9a\u2002 Attorney\u2019s fees and court costs involving certain unlawful discrimination claims."
            ),
            embedded("col. e"),
            embedded("add col\u2019s. b and d"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Add column B and column D and enter\nthe total in column E and in Form 1-NR/PY, Sched-\nule Y, line 9.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_28",
    type="money",
    mode="calculated",
    provides="student_loan_interest_total_before_adjustments",
)
def student_loan_interest_total_before_adjustments(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    amount = fact(
        context,
        "student_loan_interest_from_us_form_1040_schedule_1",
        type="money",
        label="Student loan interest deduction (from U.S. Form 1040, Schedule 1, line 21)",
        description="Total student loan interest deduction from U.S. Form 1040, Schedule 1, line 21 (only if not claiming the same expenses in Massachusetts Schedule Y, line 12).",
    )
    ev_sched = embedded("Schedule Y")
    ev_line = embedded("10 Deductions for student loan interest.")
    ev_col = embedded("col. a")
    ev_total = embedded("Total")
    ev_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
        "In column A enter the total student loan interest\ndeduction from U.S. Form 1040, Schedule 1, line\n21.",
    )
    if amount is None:
        return no_value(
            evidence=[ev_sched, ev_line, ev_col, ev_total, ev_instr]
        )
    return value(
        min(max(dollars(0), amount), dollars(2500)),
        evidence=[ev_sched, ev_line, ev_col, ev_total, ev_instr],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_29",
    type="money",
    mode="calculated",
    provides="student_loan_interest_resident_period",
)
def student_loan_interest_resident_period(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_28",
        type="money",
        blank="zero",
    )
    ratio = semantic_value(
        context,
        "part_year_residency_ratio",
        type="rate",
    )
    result = dollars(0) if ratio is None else round_dollars(col_a * ratio)
    return value(
        result,
        evidence=[
            embedded("Schedule Y"),
            embedded("10 Deductions for student loan interest."),
            embedded("resident period"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Multiply the column A amount by Form 1-NR/\nPY, line 3.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_30",
    type="money",
    mode="calculated",
    provides="student_loan_interest_nonresident_period",
)
def student_loan_interest_nonresident_period(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_28",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_29",
        type="money",
        blank="zero",
    )
    return value(
        col_a - col_b,
        evidence=[
            embedded("Schedule Y"),
            embedded("10 Deductions for student loan interest."),
            embedded("col. c"),
            embedded("subtract col. b"),
            embedded("from col. a"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Subtract the column B amount from the\ncolumn A amount and enter the result in column\nC.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_31",
    type="money",
    mode="calculated",
    provides="student_loan_interest_nonresident_period_prorated",
)
def student_loan_interest_nonresident_period_prorated(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_c = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_30",
        type="money",
        blank="zero",
    )
    ratio = semantic_value(
        context,
        "nonresident_deduction_and_exemption_ratio",
        type="rate",
    )
    result = dollars(0) if ratio is None else round_dollars(col_c * ratio)
    return value(
        result,
        evidence=[
            embedded("Schedule Y"),
            embedded("10 Deductions for student loan interest."),
            embedded("col. d"),
            embedded("multiply col. c by"),
            embedded("Form 1-NR/PY, line 14g"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Multiply the column C amount by Form 1-NR/\nPY, line 14g and enter the result in column D.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_32",
    type="money",
    mode="calculated",
    provides="student_loan_interest_total_adjusted",
)
def student_loan_interest_total_adjusted(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_29",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_31",
        type="money",
        blank="zero",
    )
    return value(
        col_b + col_d,
        evidence=[
            embedded("Schedule Y"),
            embedded("10 Deductions for student loan interest."),
            embedded("col. e"),
            embedded("add col\u2019s. b and d"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Add\ncolumn B and D and enter the total in column E\nand in Form 1-NR/PY, Schedule Y, line 10.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_33",
    type="money",
    mode="user_entry",
)
def undergraduate_student_loan_interest_total_before_adjustments(context):
    val = fact(
        context,
        "undergraduate_student_loan_interest_total_before_adjustments",
        type="money",
        label="Schedule Y 12 Undergraduate student loan interest deduction: Total before adjustments (col. a)",
    )
    return value(
        val,
        evidence=[
            embedded("Schedule Y"),
            embedded(
                "12 Undergraduate student loan interest deduction. Enter in col. a the amount of such interest paid."
            ),
            embedded("col. a"),
            embedded("Total"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "In column A enter the amount of interest paid on\nan undergraduate student loan(s) (see Schedule Y,\nline 12 instructions).",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_34",
    type="money",
    mode="calculated",
    provides="undergraduate_student_loan_interest_resident_period",
)
def undergraduate_student_loan_interest_resident_period(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_33",
        type="money",
        blank="zero",
    )
    ratio = semantic_value(
        context,
        "part_year_residency_ratio",
        type="rate",
    )
    result = dollars(0) if ratio is None else round_dollars(col_a * ratio)
    return value(
        result,
        evidence=[
            embedded("Schedule Y"),
            embedded(
                "12 Undergraduate student loan interest deduction. Enter in col. a the amount of such interest paid."
            ),
            embedded("resident period"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Multiply the amount in col-\numn A by Form 1-NR/PY, line 3 and enter the re\u00ad\nsult in column B.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_35",
    type="money",
    mode="calculated",
    provides="undergraduate_student_loan_interest_nonresident_period",
)
def undergraduate_student_loan_interest_nonresident_period(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_33",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_34",
        type="money",
        blank="zero",
    )
    return value(
        col_a - col_b,
        evidence=[
            embedded("Schedule Y"),
            embedded(
                "12 Undergraduate student loan interest deduction. Enter in col. a the amount of such interest paid."
            ),
            embedded("col. c"),
            embedded("subtract col. b"),
            embedded("from col. a"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Subtract the amount in column\nB from column A and enter the result in column\nC.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_36",
    type="money",
    mode="calculated",
    provides="undergraduate_student_loan_interest_nonresident_period_prorated",
)
def undergraduate_student_loan_interest_nonresident_period_prorated(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_c = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_35",
        type="money",
        blank="zero",
    )
    ratio = semantic_value(
        context,
        "nonresident_deduction_and_exemption_ratio",
        type="rate",
    )
    result = dollars(0) if ratio is None else round_dollars(col_c * ratio)
    return value(
        result,
        evidence=[
            embedded("Schedule Y"),
            embedded(
                "12 Undergraduate student loan interest deduction. Enter in col. a the amount of such interest paid."
            ),
            embedded("col. d"),
            embedded("multiply col. c by"),
            embedded("Form 1-NR/PY, line 14g"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Multiply the column C amount by Form 1-NR/\nPY, line 14g and enter the result in column D.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_37",
    type="money",
    mode="calculated",
    provides="undergraduate_student_loan_interest_total_adjusted",
)
def undergraduate_student_loan_interest_total_adjusted(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_34",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_36",
        type="money",
        blank="zero",
    )
    return value(
        col_b + col_d,
        evidence=[
            embedded("Schedule Y"),
            embedded(
                "12 Undergraduate student loan interest deduction. Enter in col. a the amount of such interest paid."
            ),
            embedded("col. e"),
            embedded("add col\u2019s. b and d"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Add\n\ncol umn B and column D and enter the result in\ncolumn E and in Schedule Y, line 12.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_38",
    type="money",
    mode="calculated",
    provides="commuter_deduction_total_before_adjustments",
)
def commuter_deduction_total_before_adjustments(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    tp_tolls = fact(
        context,
        "taxpayer_commuter_ezpass_tolls",
        type="money",
        label="Taxpayer's 2025 E-ZPass tolls",
        description="Amount you paid in 2025 for tolls through an E-ZPass MA account for commuting to and from work (Schedule Y, Line 15 Worksheet).",
    )
    tp_commuting = fact(
        context,
        "taxpayer_commuter_qualifying_costs",
        type="money",
        label="Taxpayer's 2025 qualifying commuting costs",
        description="Amount you paid in 2025 for qualifying public transit, commuter rail, commuter boat, regional transit authority passes, or qualifying bike commuting expenses (Schedule Y, Line 15 Worksheet).",
    )
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    sp_tolls = None
    sp_commuting = None
    if status == "married_filing_jointly":
        sp_tolls = fact(
            context,
            "spouse_commuter_ezpass_tolls",
            type="money",
            label="Spouse's 2025 E-ZPass tolls",
            description="Amount your spouse paid in 2025 for tolls through an E-ZPass MA account for commuting to and from work (Schedule Y, Line 15 Worksheet).",
        )
        sp_commuting = fact(
            context,
            "spouse_commuter_qualifying_costs",
            type="money",
            label="Spouse's 2025 qualifying commuting costs",
            description="Amount your spouse paid in 2025 for qualifying public transit, commuter rail, commuter boat, regional transit authority passes, or qualifying bike commuting expenses (Schedule Y, Line 15 Worksheet).",
        )
    ev_sched = embedded("Schedule Y")
    ev_line = embedded("15 Commuter deduction. See instructions.")
    ev_total_before = embedded("Total before")
    ev_adjustments = embedded("adjustments")
    ev_col = embedded("col. a")
    ev_total = embedded("Total")
    ev_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
        "Complete the Schedule Y, Line 15 Worksheet through\nitem 6 and enter that amount in col umn A (see\nSchedule Y, line 15 instructions).",
    )
    if (
        tp_tolls is None
        and tp_commuting is None
        and sp_tolls is None
        and sp_commuting is None
    ):
        return no_value(
            evidence=[
                ev_sched,
                ev_line,
                ev_total_before,
                ev_adjustments,
                ev_col,
                ev_total,
                ev_instr,
            ]
        )
    tp_tolls_amt = dollars(0) if tp_tolls is None else tp_tolls
    tp_commuting_amt = dollars(0) if tp_commuting is None else tp_commuting
    tp_ded = min(
        dollars(750),
        max(dollars(0), (tp_tolls_amt + tp_commuting_amt) - dollars(150)),
    )
    sp_ded = dollars(0)
    if status == "married_filing_jointly":
        sp_tolls_amt = dollars(0) if sp_tolls is None else sp_tolls
        sp_commuting_amt = dollars(0) if sp_commuting is None else sp_commuting
        sp_ded = min(
            dollars(750),
            max(dollars(0), (sp_tolls_amt + sp_commuting_amt) - dollars(150)),
        )
    return value(
        tp_ded + sp_ded,
        evidence=[
            ev_sched,
            ev_line,
            ev_total_before,
            ev_adjustments,
            ev_col,
            ev_total,
            ev_instr,
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_39",
    type="money",
    mode="calculated",
    provides="commuter_deduction_resident_period",
)
def commuter_deduction_resident_period(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_38",
        type="money",
        blank="zero",
    )
    ratio = semantic_value(
        context,
        "part_year_residency_ratio",
        type="rate",
    )
    result = dollars(0) if ratio is None else round_dollars(col_a * ratio)
    return value(
        result,
        evidence=[
            embedded("Schedule Y"),
            embedded("15 Commuter deduction. See instructions."),
            embedded("resident period"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Mul ti ply the amount\nin column A by Form 1-NR/PY, line 3 and enter the\nresult in column B.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_40",
    type="money",
    mode="calculated",
    provides="commuter_deduction_nonresident_period",
)
def commuter_deduction_nonresident_period(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_38",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_39",
        type="money",
        blank="zero",
    )
    return value(
        col_a - col_b,
        evidence=[
            embedded("Schedule Y"),
            embedded("15 Commuter deduction. See instructions."),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. c"),
            embedded("subtract col. b"),
            embedded("from col. a"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Subtract the amount in column\nB from column A and enter the result in column C.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_41",
    type="money",
    mode="calculated",
    provides="commuter_deduction_nonresident_period_prorated",
)
def commuter_deduction_nonresident_period_prorated(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_c = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_40",
        type="money",
        blank="zero",
    )
    ratio = semantic_value(
        context,
        "nonresident_deduction_and_exemption_ratio",
        type="rate",
    )
    result = dollars(0) if ratio is None else round_dollars(col_c * ratio)
    return value(
        result,
        evidence=[
            embedded("Schedule Y"),
            embedded("15 Commuter deduction. See instructions."),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. d"),
            embedded("multiply col. c by"),
            embedded("Form 1-NR/PY, line 14g"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Multiply the column C amount by Form 1-NR/PY, line\n14g and enter the result in column D.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_42",
    type="money",
    mode="calculated",
    provides="commuter_deduction_total_adjusted",
)
def commuter_deduction_total_adjusted(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_39",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_41",
        type="money",
        blank="zero",
    )
    return value(
        col_b + col_d,
        evidence=[
            embedded("Schedule Y"),
            embedded("15 Commuter deduction. See instructions."),
            embedded("Total before"),
            embedded("adjustments"),
            embedded("col. e"),
            embedded("add col\u2019s. b and d"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Add col umn B\nand column D and enter the result in column E and in\nSchedule Y, line 15.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_43",
    type="money",
    mode="calculated",
    provides="prepaid_tuition_college_savings_total_before_adjustments",
)
def prepaid_tuition_college_savings_total_before_adjustments(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    contributions = fact(
        context,
        "massachusetts_prepaid_tuition_or_529_contributions",
        type="money",
        label="Qualifying Massachusetts prepaid tuition or 529 college savings program contributions",
        description="Total qualifying contributions paid in 2025 to a Massachusetts prepaid tuition or 529 college savings program (Schedule Y, line 18a instructions).",
    )
    ev_sched = embedded("Schedule Y")
    ev_line = embedded(
        "18a Prepaid tuition or college savings program deduction. See instructions."
    )
    ev_total_before = embedded("Total before")
    ev_adjustments = embedded("adjustments")
    ev_col = embedded("col. a")
    ev_total = embedded("Total")
    ev_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
        "In column A enter the allowable amount of prepaid\ntuition or college savings plan or Student Loan Re\u00ad\npayment Assistance Deduction (see Schedule Y,\nline 18 instructions).",
    )
    if contributions is None:
        return no_value(
            evidence=[
                ev_sched,
                ev_line,
                ev_total_before,
                ev_adjustments,
                ev_col,
                ev_total,
                ev_instr,
            ]
        )
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    cap = (
        dollars(2000)
        if status == "married_filing_jointly"
        else dollars(1000)
    )
    result = min(max(dollars(0), contributions), cap)
    return value(
        result,
        evidence=[
            ev_sched,
            ev_line,
            ev_total_before,
            ev_adjustments,
            ev_col,
            ev_total,
            ev_instr,
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_44",
    type="money",
    mode="calculated",
    provides="prepaid_tuition_college_savings_resident_period",
)
def prepaid_tuition_college_savings_resident_period(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_43",
        type="money",
        blank="zero",
    )
    ratio = semantic_value(
        context,
        "part_year_residency_ratio",
        type="rate",
    )
    result = dollars(0) if ratio is None else round_dollars(col_a * ratio)
    return value(
        result,
        evidence=[
            embedded("Schedule Y"),
            embedded(
                "18a Prepaid tuition or college savings program deduction. See instructions."
            ),
            embedded("resident period"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Multiply the amount in col\u00ad\numn A by Form 1-NR/PY, line 3 and enter the re\u00ad\nsult in column B.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_45",
    type="money",
    mode="calculated",
    provides="prepaid_tuition_college_savings_nonresident_period",
)
def prepaid_tuition_college_savings_nonresident_period(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_43",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_44",
        type="money",
        blank="zero",
    )
    return value(
        col_a - col_b,
        evidence=[
            embedded("Schedule Y"),
            embedded(
                "18a Prepaid tuition or college savings program deduction. See instructions."
            ),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. c"),
            embedded("subtract col. b"),
            embedded("from col. a"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Subtract the amount in column\nB from column A and enter the result in column\nC.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_46",
    type="money",
    mode="calculated",
    provides="prepaid_tuition_college_savings_nonresident_period_prorated",
)
def prepaid_tuition_college_savings_nonresident_period_prorated(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_c = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_45",
        type="money",
        blank="zero",
    )
    ratio = semantic_value(
        context,
        "nonresident_deduction_and_exemption_ratio",
        type="rate",
    )
    result = dollars(0) if ratio is None else round_dollars(col_c * ratio)
    return value(
        result,
        evidence=[
            embedded("Schedule Y"),
            embedded(
                "18a Prepaid tuition or college savings program deduction. See instructions."
            ),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. d"),
            embedded("multiply col. c by"),
            embedded("Form 1-NR/PY, line 14g"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Multiply the column C amount by Form 1-NR/\nPY, line 14g and enter the result in column D.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_47",
    type="money",
    mode="calculated",
    provides="prepaid_tuition_college_savings_total_adjusted",
)
def prepaid_tuition_college_savings_total_adjusted(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_44",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_46",
        type="money",
        blank="zero",
    )
    return value(
        col_b + col_d,
        evidence=[
            embedded("Schedule Y"),
            embedded(
                "18a Prepaid tuition or college savings program deduction. See instructions."
            ),
            embedded("Total before"),
            embedded("adjustments"),
            embedded("col. e"),
            embedded("add col\u2019s. b and d"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Add\ncolumn B and column D and enter the result in\ncolumn E and in Schedule Y, line 18.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_48",
    type="money",
    mode="calculated",
    provides="student_loan_repayment_assistance_total_before_adjustments",
)
def student_loan_repayment_assistance_total_before_adjustments(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    ev_sched = embedded("Schedule Y")
    ev_line = embedded(
        "18b Student loan repayment assistance deduction. See instructions."
    )
    ev_total_before = embedded("Total before")
    ev_adjustments = embedded("adjustments")
    ev_col = embedded("col. a")
    ev_total = embedded("Total")
    ev_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
        "In column A enter the allowable amount of prepaid\ntuition or college savings plan or Student Loan Re\u00ad\npayment Assistance Deduction (see Schedule Y,\nline 18 instructions).",
    )
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    assistance = fact(
        context,
        "employer_student_loan_repayment_assistance_irc_221",
        type="money",
        label="Employer-provided student loan repayment assistance under IRC \u00a7 221",
        description="Total 2025 employer-provided student loan repayment assistance under IRC \u00a7 221 (Schedule Y, line 18b instructions).",
    )
    spouse_assistance = None
    if status == "married_filing_jointly":
        spouse_assistance = fact(
            context,
            "spouse_employer_student_loan_repayment_assistance_irc_221",
            type="money",
            label="Spouse's employer-provided student loan repayment assistance under IRC \u00a7 221",
            description="Spouse's 2025 employer-provided student loan repayment assistance under IRC \u00a7 221.",
        )
    if assistance is None and spouse_assistance is None:
        return no_value(
            evidence=[
                ev_sched,
                ev_line,
                ev_total_before,
                ev_adjustments,
                ev_col,
                ev_total,
                ev_instr,
            ]
        )
    tp_ded = max(dollars(0), assistance - dollars(5250)) if assistance is not None else dollars(0)
    sp_ded = max(dollars(0), spouse_assistance - dollars(5250)) if spouse_assistance is not None else dollars(0)
    result = tp_ded + sp_ded
    return value(
        result,
        evidence=[
            ev_sched,
            ev_line,
            ev_total_before,
            ev_adjustments,
            ev_col,
            ev_total,
            ev_instr,
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_49",
    type="money",
    mode="calculated",
    provides="student_loan_repayment_assistance_resident_period",
)
def student_loan_repayment_assistance_resident_period(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_48",
        type="money",
        blank="zero",
    )
    ratio = semantic_value(
        context,
        "part_year_residency_ratio",
        type="rate",
    )
    result = dollars(0) if ratio is None else round_dollars(col_a * ratio)
    return value(
        result,
        evidence=[
            embedded("Schedule Y"),
            embedded(
                "18b Student loan repayment assistance deduction. See instructions."
            ),
            embedded("resident period"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Multiply the amount in col\u00ad\numn A by Form 1-NR/PY, line 3 and enter the re\u00ad\nsult in column B.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_50",
    type="money",
    mode="calculated",
    provides="student_loan_repayment_assistance_nonresident_period",
)
def student_loan_repayment_assistance_nonresident_period(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_48",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_49",
        type="money",
        blank="zero",
    )
    return value(
        col_a - col_b,
        evidence=[
            embedded("Schedule Y"),
            embedded(
                "18b Student loan repayment assistance deduction. See instructions."
            ),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. c"),
            embedded("subtract col. b"),
            embedded("from col. a"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Subtract the amount in column\nB from column A and enter the result in column\nC.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_51",
    type="money",
    mode="calculated",
    provides="student_loan_repayment_assistance_nonresident_period_prorated",
)
def student_loan_repayment_assistance_nonresident_period_prorated(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_c = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_50",
        type="money",
        blank="zero",
    )
    ratio = semantic_value(
        context,
        "nonresident_deduction_and_exemption_ratio",
        type="rate",
    )
    result = dollars(0) if ratio is None else round_dollars(col_c * ratio)
    return value(
        result,
        evidence=[
            embedded("Schedule Y"),
            embedded(
                "18b Student loan repayment assistance deduction. See instructions."
            ),
            embedded("Massachusetts"),
            embedded("nonresident period"),
            embedded("col. d"),
            embedded("multiply col. c by"),
            embedded("Form 1-NR/PY, line 14g"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Multiply the column C amount by Form 1-NR/\nPY, line 14g and enter the result in column D.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_rnr.page_3.field_52",
    type="money",
    mode="calculated",
    provides="student_loan_repayment_assistance_total_adjusted",
)
def student_loan_repayment_assistance_total_adjusted(context):
    _rnr_residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if _rnr_residency != "both_nonresident_and_part_year_resident":
        return no_value(
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\nyou received while a Massachusetts resident.",
                )
            ]
        )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_49",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ma.source_documents.2025_schedule_rnr.page_3.field_51",
        type="money",
        blank="zero",
    )
    return value(
        col_b + col_d,
        evidence=[
            embedded("Schedule Y"),
            embedded(
                "18b Student loan repayment assistance deduction. See instructions."
            ),
            embedded("Total before"),
            embedded("adjustments"),
            embedded("col. e"),
            embedded("add col\u2019s. b and d"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Add\ncolumn B and column D and enter the result in\ncolumn E and in Schedule Y, line 18.",
            ),
        ],
    )
