@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_1",
    type="text",
    mode="user_entry",
)
def primary_first_name(context):
    first_name = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Your First Name",
    )
    return value(first_name, evidence=[embedded("Your First Name")])


@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_2",
    type="text",
    mode="user_entry",
)
def primary_middle_initial(context):
    mi = fact(
        context,
        "taxpayer_middle_initial",
        type="text",
        label="MI",
    )
    return value(mi, evidence=[embedded("MI")])


@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_3",
    type="text",
    mode="user_entry",
)
def primary_last_name(context):
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Your Last Name",
    )
    return value(last_name, evidence=[embedded("Your Last Name")])


@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_4",
    type="text",
    mode="user_entry",
)
def primary_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security Number",
    )
    return value(ssn, evidence=[embedded("Your Social Security Number")])


@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_5",
    type="text",
    mode="user_entry",
)
def spouse_first_name(context):
    first_name = fact(
        context,
        "spouse_first_name",
        type="text",
        label="Spouse's First Name",
    )
    return value(first_name, evidence=[embedded("Spouse's First Name")])

@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_6",
    type="text",
    mode="user_entry",
)
def spouse_middle_initial(context):
    mi = fact(
        context,
        "spouse_middle_initial",
        type="text",
        label="MI",
    )
    return value(mi, evidence=[embedded("MI")])


@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_7",
    type="text",
    mode="user_entry",
)
def spouse_last_name(context):
    last_name = fact(
        context,
        "spouse_last_name",
        type="text",
        label="Spouse's Last Name",
    )
    return value(last_name, evidence=[embedded("Spouse's Last Name")])


@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_8",
    type="text",
    mode="user_entry",
)
def spouse_ssn(context):
    ssn = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Spouse's Social Security Number",
    )
    return value(ssn, evidence=[embedded("Spouse's Social Security Number")])


@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_9",
    type="money",
    mode="user_entry",
)
def pension_subtraction_firefighters_policemen(context):
    subtraction_amt = fact(
        context,
        "pension_subtraction_firefighters_policemen",
        type="money",
        label=(
            "Payments from a pension system to fire fighters and policemen for"
            " job-related injuries or disabilities (but not more than the amount"
            " included in your total income)."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "a. Payments from a pension system to fire fighters and policemen"
                " for job-related injuries or disabilities"
            )
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_10",
    type="money",
    mode="user_entry",
)
def pass_through_entities_subtractions(context):
    subtraction_amt = fact(
        context,
        "pass_through_entities_subtractions",
        type="money",
        label=(
            "Net allowable subtractions from income from pass-through entities"
            " not attributable to decoupling"
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "b. Net allowable subtractions from income from pass-through"
                " entities not attributable to decoupling . b."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_11",
    type="money",
    mode="user_entry",
)
def fiduciary_subtractions(context):
    subtraction_amt = fact(
        context,
        "fiduciary_subtractions",
        type="money",
        label="Net subtractions from income reported by a fiduciary.",
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded("c. Net subtractions from income reported by a fiduciary. . . . . . . . . . . . . . . . . . c.")
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_12",
    type="money",
    mode="user_entry",
)
def fiduciary_accumulated_income_distributions_subtraction(context):
    subtraction_amt = fact(
        context,
        "fiduciary_accumulated_income_distributions_subtraction",
        type="money",
        label=(
            "Distributions of accumulated income by a fiduciary, if income tax"
            " has been paid by the fiduciary to the State (but not more than the"
            " amount included in your total income)."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "d. Distributions of accumulated income by a fiduciary, if income tax has been paid by the fiduciary"
            ),
            embedded(
                "to the State (but not more than the amount included in your total income). . . . . . . . . d."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_13",
    type="money",
    mode="user_entry",
)
def maryland_bonds_sale_profit_subtraction(context):
    subtraction_amt = fact(
        context,
        "maryland_bonds_sale_profit_subtraction",
        type="money",
        label=(
            "Profit (without regard to losses) from the sale or exchange of bonds"
            " issued by the State or local governments of Maryland."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "e. Profit (without regard to losses) from the sale or exchange of bonds issued by the State or local"
            ),
            embedded(
                "governments of Maryland. . . . . . . . . . . . . . . . . . . . . . . . . . . e."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_14",
    type="money",
    mode="user_entry",
)
def keogh_plan_pre_1967_benefits_subtraction(context):
    subtraction_amt = fact(
        context,
        "keogh_plan_pre_1967_benefits_subtraction",
        type="money",
        label=(
            "Benefits received from a Keogh plan on which State income tax was"
            " paid prior to 1967. Attach statement."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "f. Benefits received from a Keogh plan on which State income tax was paid prior to 1967."
            ),
            embedded("Attach statement. . . . . . . . . . . . . . . . . . . . . . . . f."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_15",
    type="money",
    mode="user_entry",
)
def work_opportunity_credit_disallowed_wages_subtraction(context):
    subtraction_amt = fact(
        context,
        "work_opportunity_credit_disallowed_wages_subtraction",
        type="money",
        label=(
            "Amount of wages and salaries disallowed as a deduction due to the"
            " Work Opportunity Credit allowed under the Internal Revenue Code Section 51."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "g. Amount of wages and salaries disallowed as a deduction due to the Work Opportunity Credit"
            ),
            embedded(
                "allowed under the Internal Revenue Code Section 51. . . . . . . . . . . . . . . . . g."
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_16",
    type="money",
    mode="user_entry",
)
def blind_reader_expenses_subtraction(context):
    subtraction_amt = fact(
        context,
        "blind_reader_expenses_subtraction",
        type="money",
        label=(
            "Expenses up to $5,000 incurred by a blind person for a reader, or"
            " up to $1,000 incurred by an employer for a reader for a blind"
            " employee."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "h. Expenses up to $5,000 incurred by a blind person for a reader, or up to $1,000 incurred by"
            ),
            embedded(
                "an employer for a reader for a blind employee. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . h."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_17",
    type="money",
    mode="user_entry",
)
def reforestation_timber_expenses_subtraction(context):
    subtraction_amt = fact(
        context,
        "reforestation_timber_expenses_subtraction",
        type="money",
        label=(
            "Expenses incurred for reforestation or timber stand improvement"
            " of commercial forest land"
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "i. Expenses incurred for reforestation or timber stand improvement of commercial forest land . . . . i."
            )
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_18",
    type="money",
    mode="user_entry",
)
def official_vehicle_taxable_income_subtraction(context):
    subtraction_amt = fact(
        context,
        "official_vehicle_taxable_income_subtraction",
        type="money",
        label=(
            "The amount added to taxable income for the use of an official"
            " vehicle by a member of a state, county or local police or fire"
            " department. The amount is listed separately on your W-2."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "j. The amount added to taxable income for the use of an official vehicle by a member of a state,"
            ),
            embedded(
                "county or local police or fire department. The amount is listed separately on your W-2. . . . . . j."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_19",
    type="money",
    mode="user_entry",
)
def child_adoption_subtraction(context):
    subtraction_amt = fact(
        context,
        "child_adoption_subtraction",
        type="money",
        label=(
            "Adoption of a child: $12,000 if the child adopted has a special"
            " need under the SSA; $10,000 for adoption of a child without a"
            " special need."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "k. Adoption of a child: $12,000 if the child adopted has a special need under the SSA; $10,000 for"
            ),
            embedded(
                "adoption of a child without a special need. . . . . . . . . . . . . . . . . . . . . k."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_20",
    type="money",
    mode="user_entry",
)
def enhanced_agricultural_management_equipment_subtraction(context):
    subtraction_amt = fact(
        context,
        "enhanced_agricultural_management_equipment_subtraction",
        type="money",
        label=(
            "Purchase and installation costs of certain enhanced agricultural"
            " management equipment. Attach a copy of the certification."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "l. Purchase and installation costs of certain enhanced agricultural management equipment."
            ),
            embedded(
                "Attach a copy of the certification. . . . . . . . . . . . . . . . . . . . . . . . l."
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_21",
    type="money",
    mode="copied",
)
def deductible_artists_contribution_subtraction(context):
    subtraction_amt = semantic_value(
        context,
        "artwork_contribution_subtraction.subtraction_amount",
        type="money",
    )
    source = embedded(
        "m. Deductible artist’s contribution. Complete and attach Form 502AC . . . . . . . . . . . m."
    )
    if subtraction_amt is None:
        return no_value(evidence=[source])
    return value(subtraction_amt, evidence=[source])


@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_22",
    type="money",
    mode="user_entry",
)
def length_of_service_award_program_payment_subtraction(context):
    subtraction_amt = fact(
        context,
        "length_of_service_award_program_payment_subtraction",
        type="money",
        label=(
            "Payment received under a fire, rescue, or ambulance personnel"
            " length of service award program that is funded by any county or"
            " municipal corporation of the State."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "n. Payment received under a fire, rescue, or ambulance personnel length of service award program"
            ),
            embedded(
                "that is funded by any county or municipal corporation of the State. . . . . . . . . . . . n."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_23",
    type="money",
    mode="user_entry",
)
def farm_products_donated_gleaning_subtraction(context):
    subtraction_amt = fact(
        context,
        "farm_products_donated_gleaning_subtraction",
        type="money",
        label=(
            "Value of farm products you donated to a gleaning cooperative."
            " Attach a copy of the certification."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "o. Value of farm products you donated to a gleaning cooperative."
            ),
            embedded(
                "Attach a copy of the certification. . . . . . . . . . . . . . . . . . . . . . . o."
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_24",
    type="money",
    mode="calculated",
    provides="overseas_military_subtraction",
)
def overseas_military_subtraction(context):
    form_line = embedded(
        "p. Overseas military subtraction (Use worksheet from Instruction 13.)."
    )
    inst_p = instruction(
        "md.source_documents.2025_resident_booklet.section_0005",
        "Up to $15,000 of military pay included in your federal adjusted\n"
        "gross income that you received while in the active service of\n"
        "any branch of the Uniform Services, including as a member of\n"
        "a reserve component called to active duty during the taxable\n"
        "year, and which is attributable to service outside the boundar-\n"
        "ies of the U.S. or its possessions. To compute the subtraction,\n"
        "follow the directions on the MILITARY OVERSEAS INCOME\n"
        "WORKSHEET (13B). If your total military pay exceeds $30,000,\n"
        "you do not qualify for the subtraction.",
    )
    ws_spouse = instruction(
        "md.source_documents.2025_resident_booklet.section_0006",
        "When both you and your spouse qualify for this military\n"
        "subtraction, complete separate computations for each\n"
        "spouse.",
    )
    ws_line_1 = instruction(
        "md.source_documents.2025_resident_booklet.section_0006",
        "1. ENTER the amount of military pay included in\n"
        "your federal adjusted gross income\n"
        "attributable to service outside the U.S.\n"
        "If greater than $15,000, enter $15,000.",
    )
    ws_line_2 = instruction(
        "md.source_documents.2025_resident_booklet.section_0006",
        "2. ENTER total military pay received\nduring the tax year",
    )
    ws_line_3 = instruction(
        "md.source_documents.2025_resident_booklet.section_0006",
        "3. Maximum subtraction . . . . . . $ 15,000",
    )
    ws_line_4 = instruction(
        "md.source_documents.2025_resident_booklet.section_0006",
        "4. SUBTRACT the amount on Line 3 from Line 2.\n"
        "If this amount is less than zero (0), enter\n"
        "zero (0)",
    )
    ws_line_5 = instruction(
        "md.source_documents.2025_resident_booklet.section_0006",
        "5. SUBTRACT Line 4 from Line 1. This is your\n"
        "subtraction from income. If the amount is zero\n"
        "(0) or less, you are not eligible for this\n"
        "subtraction. INCLUDE this amount on\n"
        "Line p of Form 502SU",
    )

    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": (
                "Married filing joint return or spouse had no income"
            ),
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )

    max_subtraction = dollars(15000)
    total_pay_limit = dollars(30000)
    zero = dollars(0)

    taxpayer_overseas_pay = fact(
        context,
        "taxpayer_overseas_military_pay",
        type="money",
        label="Your military pay attributable to service outside the U.S.",
        description=(
            "Military pay included in your federal adjusted gross income"
            " received while in active service of any branch of the Uniform"
            " Services (including a reserve component called to active duty)"
            " attributable to service outside the U.S. or its possessions"
            " (Worksheet 13B, Line 1)."
        ),
    )

    taxpayer_subtraction = zero
    if taxpayer_overseas_pay is not None and taxpayer_overseas_pay > zero:
        taxpayer_total_pay = fact(
            context,
            "taxpayer_total_military_pay",
            type="money",
            label="Your total military pay received during the tax year",
            description=(
                "Total military pay you received during the tax year"
                " (Worksheet 13B, Line 2)."
            ),
        )
        if (
            taxpayer_total_pay is not None
            and taxpayer_total_pay <= total_pay_limit
        ):
            tp_line_1 = min(taxpayer_overseas_pay, max_subtraction)
            tp_line_4 = max(zero, taxpayer_total_pay - max_subtraction)
            tp_line_5 = tp_line_1 - tp_line_4
            if tp_line_5 > zero:
                taxpayer_subtraction = tp_line_5

    spouse_subtraction = zero
    if filing_status == "married_filing_jointly":
        spouse_overseas_pay = fact(
            context,
            "spouse_overseas_military_pay",
            type="money",
            label=(
                "Spouse's military pay attributable to service outside the U.S."
            ),
            description=(
                "Spouse's military pay included in federal adjusted gross"
                " income received while in active service of any branch of the"
                " Uniform Services (including a reserve component called to"
                " active duty) attributable to service outside the U.S. or its"
                " possessions (Worksheet 13B, Line 1)."
            ),
        )
        if spouse_overseas_pay is not None and spouse_overseas_pay > zero:
            spouse_total_pay = fact(
                context,
                "spouse_total_military_pay",
                type="money",
                label=(
                    "Spouse's total military pay received during the tax year"
                ),
                description=(
                    "Total military pay your spouse received during the tax"
                    " year (Worksheet 13B, Line 2)."
                ),
            )
            if (
                spouse_total_pay is not None
                and spouse_total_pay <= total_pay_limit
            ):
                sp_line_1 = min(spouse_overseas_pay, max_subtraction)
                sp_line_4 = max(zero, spouse_total_pay - max_subtraction)
                sp_line_5 = sp_line_1 - sp_line_4
                if sp_line_5 > zero:
                    spouse_subtraction = sp_line_5

    total_subtraction = taxpayer_subtraction + spouse_subtraction
    if total_subtraction <= zero:
        return no_value(
            evidence=[
                form_line,
                inst_p,
                ws_spouse,
                ws_line_1,
                ws_line_2,
                ws_line_3,
                ws_line_4,
                ws_line_5,
            ]
        )
    return value(
        total_subtraction,
        evidence=[
            form_line,
            inst_p,
            ws_spouse,
            ws_line_1,
            ws_line_2,
            ws_line_3,
            ws_line_4,
            ws_line_5,
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_25",
    type="money",
    mode="copied",
)
def unreimbursed_vehicle_travel_expenses_subtraction(context):
    subtraction_amt = semantic_value(
        context,
        "charitable_vehicle_expenses_subtraction",
        type="money",
    )
    source = embedded(
        "q. Unreimbursed vehicle travel expenses. Complete and attach Form 502V. . . . . . . . . q."
    )
    if subtraction_amt is None:
        return no_value(evidence=[source])
    return value(subtraction_amt, evidence=[source])


@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_26",
    type="money",
    mode="user_entry",
)
def state_retirement_pickup_contribution_subtraction(context):
    subtraction_amt = fact(
        context,
        "state_retirement_pickup_contribution_subtraction",
        type="money",
        label=(
            "Amount of pickup contribution shown on Form 1099R from the State"
            " retirement or pension systems included in federal adjusted gross"
            " income."
        ),
        description=(
            "Limited to the amount of pickup contribution or the taxable"
            " pension, whichever is less. Any unused amount may be carried"
            " forward to the next year."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "r. Amount of pickup contribution shown on Form 1099R from the"
                " State retirement or pension"
            ),
            embedded("systems included in federal adjusted gross income."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_27",
    type="money",
    mode="user_entry",
)
def dependent_child_investment_income_subtraction(context):
    subtraction_amt = fact(
        context,
        "dependent_child_investment_income_subtraction",
        type="money",
        label=(
            "Amount of interest and dividend income (including capital gain"
            " distributions) of a dependent child that is included in the"
            " parent’s federal gross income under the Internal Revenue Code"
            " Section 1(g)(7)."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "s. Amount of interest and dividend income (including capital"
                " gain distributions) of a dependent"
            ),
            embedded(
                "child that is included in the parent’s federal gross income"
                " under the Internal Revenue Code Section"
            ),
            embedded("1(g)(7)."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_28",
    type="money",
    mode="user_entry",
)
def relocation_assistance_payments_subtraction(context):
    subtraction_amt = fact(
        context,
        "relocation_assistance_payments_subtraction",
        type="money",
        label=(
            "Relocation and assistance payments received from the State of"
            " Maryland under Title 12 Subtitle 2 of the Real Property Article."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "t. Relocation and assistance payments received from the State"
                " of Maryland under Title 12"
            ),
            embedded("Subtitle 2 of the Real Property Article."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_29",
    type="money",
    mode="user_entry",
)
def military_retirement_income_subtraction(context):
    subtraction_amt = fact(
        context,
        "military_retirement_income_subtraction",
        type="money",
        label=(
            "Military Retirement Income. Individuals at least 55 years of age"
            " on the last day of the taxable year may subtract up to $20,000 of"
            " military retirement income received in the taxable year."
            " Individuals under the age of 55 on the last day of the taxable"
            " year may subtract up to $12,500 of military retirement income"
            " received in the taxable year."
        ),
        description=(
            "Retirement income, including death benefits, received as a result"
            " of military service, up to $20,000 if at least age 55 on the last"
            " day of the taxable year or up to $12,500 if under age 55."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "u. Military Retirement Income. Individuals at least 55 years"
                " of age on the last day of the taxable year"
            ),
            embedded(
                "may subtract up to $20,000 of military retirement income"
                " received in the taxable year. Individuals"
            ),
            embedded(
                "under the age of 55 on the last day of the taxable year may"
                " subtract up to $12,500 of military"
            ),
            embedded("retirement income received in the taxable year.."),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_30",
    type="money",
    mode="user_entry",
)
def public_safety_employee_retirement_income_subtraction(context):
    subtraction_amt = fact(
        context,
        "public_safety_employee_retirement_income_subtraction",
        type="money",
        label=(
            "Public safety employee retirement income subtraction (up to"
            " $15,000, age 55 or older)"
        ),
        description=(
            "Up to $15,000 in taxable income from a qualified employee"
            " retirement system under IRC Section 401(a), 403, or 457(b)"
            " attributable to service as a retired correctional officer, law"
            " enforcement officer, or fire, rescue, or emergency services"
            " personnel of the United States, Maryland, or a Maryland"
            " political subdivision, for a taxpayer age 55 or older on the"
            " last day of the taxable year."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "v. Up to $15,000 in income from an employee retirement system"
                " that is attributable to service as a"
            ),
            embedded(
                "public safety employee for a taxpayer who is age 55 or older"
                " on the last day of the taxable year. .v."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_31",
    type="money",
    mode="user_entry",
)
def volunteer_public_safety_personnel_subtraction(context):
    subtraction_amt = fact(
        context,
        "volunteer_public_safety_personnel_subtraction",
        type="money",
        label=(
            "Volunteer police, fire, rescue, and EMS personnel subtraction"
            " (Louis L. Goldstein Program)"
        ),
        description=(
            "The Honorable Louis L. Goldstein Volunteer Police, Fire, Rescue"
            " and Emergency Medical Services Personnel Subtraction"
            " Modification Program: $7,000 for each taxpayer certified as a"
            " qualifying volunteer by a qualifying public safety organization."
            " Attach a copy of the certification."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "va. The Honorable Louis L. Goldstein Volunteer Police, Fire,"
                " Rescue and Emergency Medical Services"
            ),
            embedded(
                "Personnel Subtraction Modification Program. Attach a copy of"
                " the certification."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_32",
    type="money",
    mode="user_entry",
)
def foster_parent_unreimbursed_expenses_subtraction(context):
    subtraction_amt = fact(
        context,
        "foster_parent_unreimbursed_expenses_subtraction",
        type="money",
        label="Unreimbursed foster parent expenses (up to $1,500)",
        description=(
            "Up to $1,500 of necessary, approved unreimbursed expenses"
            " incurred by a qualified foster parent (including a kinship"
            " parent) on behalf of a foster child."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "w. Unreimbursed expenses incurred by a foster parent on behalf"
                " of a foster child."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_1.field_33",
    type="money",
    mode="user_entry",
)
def prepaid_college_trust_advanced_tuition_payments_subtraction(context):
    subtraction_amt = fact(
        context,
        "prepaid_college_trust_advanced_tuition_payments_subtraction",
        type="money",
        label=(
            "Maryland Prepaid College Trust advanced tuition payments (up to"
            " $2,500 per contract)"
        ),
        description=(
            "Up to $2,500 per contract purchased for advanced tuition payments"
            " made to the Maryland Prepaid College Trust. See Administrative"
            " Release 32."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "xa. Up to $2,500 per contract purchased for advanced tuition"
                " payments made to the Maryland"
            ),
            embedded("Prepaid College Trust. See Administrative Release 32."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_2.field_1",
    type="money",
    mode="user_entry",
)
def college_investment_plan_contributions_subtraction(context):
    subtraction_amt = fact(
        context,
        "college_investment_plan_contributions_subtraction",
        type="money",
        label=(
            "Maryland College Investment Plan contributions (up to $2,500 per"
            " contributor per beneficiary)"
        ),
        description=(
            "Up to $2,500 per account contributor per beneficiary of total"
            " amounts contributed to investment accounts under the Maryland"
            " College Investment Plan (not allowed if the account holder"
            " received a State contribution under Section 18-19A-04.1 of the"
            " Education Article during the taxable year)."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "xb. Up to $2,500 per account contributor per beneficiary of"
                " the total of all amounts contributed to"
            ),
            embedded(
                "investment accounts under the Maryland College Investment"
                " Plan."
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502su.page_2.field_2",
    type="money",
    mode="user_entry",
)
def able_account_distribution_subtraction(context):
    subtraction_amt = fact(
        context,
        "able_account_distribution_subtraction",
        type="money",
        label="Maryland ABLE account qualified distribution included in FAGI",
        description=(
            "Any amount included in federal adjusted gross income as a result"
            " of a distribution to a designated beneficiary from a Maryland"
            " ABLE account, unless it is a refund or non-qualified"
            " distribution."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "xc. Any amount included in federal adjusted gross income as a"
                " result of a distribution to a designated"
            ),
            embedded(
                "beneficiary from a Maryland ABLE account, unless it is a"
                " refund or non-qualified distribution. . . xc."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_2.field_3",
    type="money",
    mode="user_entry",
)
def able_program_contributions_subtraction(context):
    subtraction_amt = fact(
        context,
        "able_program_contributions_subtraction",
        type="money",
        label=(
            "Maryland ABLE Program contributions (up to $2,500 per contributor"
            " per beneficiary)"
        ),
        description=(
            "Up to $2,500 per ABLE account contributor per beneficiary of the"
            " total of all amounts contributed under the Maryland ABLE Program"
            " (excess contributions may be carried over for up to 10"
            " succeeding taxable years)."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "xd. Up to $2,500 per ABLE account contributor per beneficiary"
                " of the total of all amounts contributed"
            ),
            embedded(
                "under the Maryland ABLE Program. . . . . . . . . . . . . . ."
                " . . . . . . . . . xd."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_2.field_4",
    type="money",
    mode="user_entry",
)
def state_contribution_investment_account_subtraction(context):
    subtraction_amt = fact(
        context,
        "state_contribution_investment_account_subtraction",
        type="money",
        label=(
            "State contribution to Maryland College Investment Plan account"
            " included in FAGI"
        ),
        description=(
            "An amount included in federal adjusted gross income contributed"
            " by the State into an investment account under §18-19A-04.1 of"
            " the Education Article during the taxable year."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "xe. An amount included in federal adjusted gross income"
                " contributed by the State into an investment"
            ),
            embedded(
                "account under §18-19A-04.1 of the Education Article during"
                " the taxable year.. . . . . . . . xe."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_2.field_5",
    type="money",
    mode="user_entry",
)
def holocaust_victim_reparation_income_subtraction(context):
    subtraction_amt = fact(
        context,
        "holocaust_victim_reparation_income_subtraction",
        type="money",
        label="Holocaust victim reparation or seized property income",
        description=(
            "Any income that is related to tangible or intangible property"
            " that was seized, misappropriated, or lost as a result of the"
            " actions or policies of Nazi Germany towards a Holocaust victim."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "y. Any income that is related to tangible or intangible"
                " property that was seized, misappropriated or"
            ),
            embedded(
                "lost as a result of the actions or policies of Nazi Germany"
                " towards a Holocaust victim. . . . . . y."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_2.field_6",
    type="money",
    mode="user_entry",
)
def elevator_handrails_expenses_subtraction(context):
    subtraction_amt = fact(
        context,
        "elevator_handrails_expenses_subtraction",
        type="money",
        label=(
            "Expenses to buy and install elevator handrails in a healthcare"
            " facility"
        ),
        description=(
            "Expenses incurred to buy and install handrails in an existing"
            " elevator in a qualified healthcare facility or other building in"
            " which at least 50% of the space is used for medical purposes."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "z. Expenses incurred to buy and install handrails in an"
                " existing elevator in a qualified healthcare"
            ),
            embedded(
                "facility or other building in which at least 50% of the space"
                " is used for medical purposes. . . . . z."
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502su.page_2.field_7",
    type="money",
    mode="user_entry",
)
def law_enforcement_firefighter_death_benefit_subtraction(context):
    subtraction_amt = fact(
        context,
        "law_enforcement_firefighter_death_benefit_subtraction",
        type="money",
        label=(
            "Law enforcement officer or firefighter death benefit or pension"
            " payment"
        ),
        description=(
            "Payments from a pension system, or a death benefit required by a"
            " Maryland municipal or county collective bargaining agreement, to"
            " the surviving spouse or other beneficiary of a law enforcement"
            " officer or firefighter whose death arises out of or in the"
            " course of their employment."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "aa. Payments from a pension system, or a death benefit"
                " required by a Maryland municipal or county"
            ),
            embedded(
                "collective bargaining agreement, to the surviving spouse or"
                " other beneficiary of a law enforcement"
            ),
            embedded(
                "officer or firefighter whose death arises out of or in the"
                " course of their employment.. . . . . . aa."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_2.field_8",
    type="money",
    mode="user_entry",
)
def us_government_obligations_income_subtraction(context):
    subtraction_amt = fact(
        context,
        "us_government_obligations_income_subtraction",
        type="money",
        label="Income from U.S. Government obligations",
        description=(
            "Interest on U.S. Savings Bonds and other U.S. obligations,"
            " capital gains from the sale or exchange of U.S. obligations, and"
            " the portion of mutual fund dividends attributable to interest or"
            " capital gain from U.S. Government obligations (excluding income"
            " from Government National Mortgage Association securities)."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "ab. Income from U.S. Government obligations (See Instruction"
                " 13.). . . . . . . . . . . . . ab."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_2.field_9",
    type="money",
    mode="calculated",
    provides="decoupling_depreciation_allowances_subtraction",
)
def decoupling_depreciation_allowances_subtraction(context):
    form_line_1 = embedded(
        "bb. Net subtraction modification to Maryland taxable income when"
        " claiming the federal depreciation"
    )
    form_line_2 = embedded(
        "allowances from which the State of Maryland has decoupled. Do not"
        " include depreciation"
    )
    form_line_3 = embedded(
        "under IRC section 168(n) reported under subtraction code dc. Complete"
        " and attach"
    )
    form_line_4 = embedded(
        "Form 500DM. See Technical Bulletin 38. . . . . . . . . . . . . . . ."
        " . . . . . . bb."
    )
    inst_bb = instruction(
        "md.source_documents.2025_resident_booklet.section_0011",
        "bb. Net subtraction modification to Maryland taxable income\n\n"
        "when claiming the federal depreciation allowances from\n"
        "which the State of Maryland has decoupled. Do not in-\n"
        "clude depreciation under IRC section 168(n) reported\n"
        "under subtraction code dc. Complete and attach Form\n"
        "500DM. See Technical Bulletin 38.",
    )
    diff = semantic_value(
        context,
        "depreciation_deductions_difference",
        type="money",
    )
    if diff is None or diff >= dollars(0):
        return no_value(
            evidence=[
                form_line_1,
                form_line_2,
                form_line_3,
                form_line_4,
                inst_bb,
            ]
        )
    return value(
        abs(diff),
        evidence=[
            form_line_1,
            form_line_2,
            form_line_3,
            form_line_4,
            inst_bb,
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_2.field_10",
    type="money",
    mode="calculated",
    provides="decoupling_nol_carryback_farming_loss_subtraction",
)
def decoupling_nol_carryback_farming_loss_subtraction(context):
    form_line_1 = embedded(
        "cc. Net subtraction modification to Maryland taxable income when"
        " using the federal special 2-year"
    )
    form_line_2 = embedded(
        "carryback (farming loss only) period for a net operating loss under"
        " federal law compared to Maryland"
    )
    form_line_3 = embedded(
        "taxable income without regard to federal provisions. Complete and"
        " attach Form 500DM.. . . cc."
    )
    inst_cc = instruction(
        "md.source_documents.2025_resident_booklet.section_0011",
        "cc. Net subtraction modification to Maryland taxable income\n\n"
        "when the federal special 2-year carryback (farming loss\n"
        "only) period was used for a net operating loss under federal\n"
        "law compared to Maryland taxable income without regard\n"
        "to federal provisions. Complete and attach Form 500DM.",
    )
    diff = semantic_value(
        context,
        "nol_deductions_difference",
        type="money",
    )
    if diff is None or diff >= dollars(0):
        return no_value(
            evidence=[form_line_1, form_line_2, form_line_3, inst_cc]
        )
    return value(
        abs(diff),
        evidence=[form_line_1, form_line_2, form_line_3, inst_cc],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_2.field_11",
    type="money",
    mode="calculated",
    provides="decoupling_reacquisition_debt_instrument_deferred_income_subtraction",
)
def decoupling_reacquisition_debt_instrument_deferred_income_subtraction(context):
    form_line_1 = embedded(
        "cd. Net subtraction modification to Maryland taxable income resulting"
        " from the federal ratable"
    )
    form_line_2 = embedded(
        "inclusion of deferred income arising from business indebtedness"
        " discharged by reacquisition of"
    )
    form_line_3 = embedded(
        "a debt instrument. Complete and attach Form 500DM. See Technical"
        " Bulletin 38. . . . . . cd."
    )
    inst_cd = instruction(
        "md.source_documents.2025_resident_booklet.section_0011",
        "cd. Net subtraction modification to Maryland taxable income re-\n\n"
        "sulting from the federal ratable inclusion of deferred income\n"
        "arising from business indebtedness discharged by reacquisi-\n"
        "tion of a debt instrument. Complete and attach Form 500DM.",
    )
    diff = semantic_value(
        context,
        "discharge_of_business_indebtedness_difference",
        type="money",
    )
    if diff is None or diff >= dollars(0):
        return no_value(
            evidence=[form_line_1, form_line_2, form_line_3, inst_cd]
        )
    return value(
        abs(diff),
        evidence=[form_line_1, form_line_2, form_line_3, inst_cd],
    )

@field_rule(
    target="md.source_documents.2025_form_502su.page_2.field_12",
    type="money",
    mode="calculated",
    provides="decoupling_domestic_re_expensing_subtraction",
)
def decoupling_domestic_re_expensing_subtraction(context):
    form_line_1 = embedded(
        "da. Net subtraction modification from expensing domestic R&E. Complete"
        " and attach Form 500DM."
    )
    form_line_2 = embedded(
        "See Technical Bulletin 38. . . . . . . . . . . . . . . . . . . . . ."
        " . . . . . da."
    )
    inst_da = instruction(
        "md.source_documents.2025_resident_booklet.section_0011",
        "da.\n"
        "Subtraction modification attributable to decoupling\n"
        "from full expensing of domestic research and experi-\n"
        "mental expenditures on the federal return. Complete\n"
        "and attach Form 500DM. See Form 500DM instructions for\n"
        "amortization rules.",
    )
    diff = semantic_value(
        context,
        "expensing_domestic_re_difference",
        type="money",
    )
    if diff is None or diff >= dollars(0):
        return no_value(evidence=[form_line_1, form_line_2, inst_da])
    return value(abs(diff), evidence=[form_line_1, form_line_2, inst_da])


@field_rule(
    target="md.source_documents.2025_form_502su.page_2.field_13",
    type="money",
    mode="user_entry",
)
def arts_and_entertainment_district_artist_income_subtraction(context):
    subtraction_amt = fact(
        context,
        "form_502ae.subtraction_amount",
        type="money",
        label=(
            "Qualifying residing artist income derived within an arts and"
            " entertainment district"
        ),
        description=(
            "Income derived within an arts and entertainment district by a"
            " qualifying residing artist from the publication, production, or"
            " sale of an artistic work that the artist created, wrote,"
            " composed, or executed. Complete and attach Form 502AE."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "dd. Income derived within arts and entertainment district(s)"
                " by a qualifying residing artist."
            ),
            embedded(
                "Complete and attach Form 502AE. . . . . . . . . . . . . . . ."
                " . . . . . . . dd."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_2.field_14",
    type="money",
    mode="calculated",
    provides="decoupling_original_issue_discounts_deferral_subtraction",
)
def decoupling_original_issue_discounts_deferral_subtraction(context):
    form_line_1 = embedded(
        "de. Net subtraction modification to Maryland taxable income resulting"
        " from the federal deferral of deduction"
    )
    form_line_2 = embedded(
        "for original issue discounts. Note: This is a reporting change."
        " Complete and attach Form 500DM. . de."
    )
    inst_de = instruction(
        "md.source_documents.2025_resident_booklet.section_0011",
        "de.\n"
        "Net subtraction modification to Maryland taxable in-\n"
        "come resulting from the federal deferral of deduction\n"
        "for original issue discounts. Note: This is a reporting\n"
        "change. Complete and attach Form 500DM.",
    )
    diff = semantic_value(
        context,
        "original_issue_discounts_difference",
        type="money",
    )
    if diff is None or diff >= dollars(0):
        return no_value(evidence=[form_line_1, form_line_2, inst_de])
    return value(abs(diff), evidence=[form_line_1, form_line_2, inst_de])


@field_rule(
    target="md.source_documents.2025_form_502su.page_2.field_15",
    type="money",
    mode="user_entry",
)
def decoupling_other_items_subtraction(context):
    subtraction_amt = fact(
        context,
        "decoupling_other_items_subtraction",
        type="money",
        label="Net subtraction modification from other decoupling items",
        description=(
            "Net subtraction modification from other items affected by"
            " decoupling not reported elsewhere. Complete and attach Form"
            " 500DM. See Technical Bulletin 38."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "dm. Net subtraction modification from other items affected by"
                " decoupling not reported elsewhere. Complete"
            ),
            embedded(
                "and attach Form 500DM. See Technical Bulletin 38 . . . . . ."
                " . . . . . . . . . . . dm."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_2.field_16",
    type="money",
    mode="user_entry",
)
def solar_energy_grant_subtraction(context):
    subtraction_amt = fact(
        context,
        "solar_energy_grant_subtraction",
        type="money",
        label="Maryland Solar Energy Grant Program amount included in income",
        description=(
            "Amount received as a grant under the Solar Energy Grant Program"
            " administered by the Maryland Energy Administration, but not more"
            " than the amount included in your total income."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "ee. Amount received as a grant under the Solar Energy Grant"
                " Program administered by the Maryland"
            ),
            embedded(
                "Energy Administration but not more than the amount included"
                " in your total income. . . . . . ee."
            ),
        ],
    )

@field_rule(target='md.source_documents.2025_form_502su.page_2.field_17', type='money', mode='user_entry')
def nitrogen_removal_technology_sewage_system_subtraction(context):
    subtraction_amt = fact(context, 'nitrogen_removal_technology_sewage_system_subtraction', type='money', label='Nitrogen removal technology sewage disposal system cost difference not covered by Maryland payment assistance', description="Cost difference between a conventional on-site sewage disposal system and a system utilizing nitrogen removal technology (under Environment Article § 9-1108) not covered by the Department of the Environment's payment assistance program, after applying for assistance.")
    return value(subtraction_amt, evidence=[embedded('ff. Amount of the cost difference between a conventional on-site sewage disposal system and a'), embedded('system that utilizes nitrogen removal technology, for which the Department of Environment’s'), embedded('payment assistance program does not cover. . . . . . . . . . . . . . . . . . . . . ff.')])

@field_rule(target='md.source_documents.2025_form_502su.page_2.field_18', type='money', mode='calculated', provides='us_obligations_exemption_phaseout_adjustment_subtraction')
def us_obligations_exemption_phaseout_adjustment_subtraction(context):
    form_line_1 = embedded('hh. Net subtraction to adjust phase out of exemptions as a result of including U.S. obligations in')
    form_line_2 = embedded('your adjusted gross income. . . . . . . . . . . . . . . . . . . . . . . . . . hh.')
    inst_hh = instruction('md.source_documents.2025_resident_booklet.section_0011', 'If you have received income from\nU.S. obligations and your federal adjusted gross income\nexceeds $100,000 ($150,000 if filing joint, head of house-\nhold, or qualifying surviving spouse, enter the difference, if\nany, between the exemption amount based on your federal\nadjusted gross income and the exemption amount based\nupon your federal adjusted gross income after subtracting\nyour U.S. obligations using the EXEMPTION ADJUSTMENT\nWORKSHEET (13C).\n\nIf the amount is greater than zero (0), enter this amount as a\nsubtraction on Line hh of Form 502SU.')
    ws_line_1 = instruction('md.source_documents.2025_resident_booklet.section_0008', 'Line 1: ENTER the exemption amount to be reported on Line 19 of Form 502 using Exemption Amount Chart (10A).\n(If you are a part-year resident, enter the amount to be reported on Line 19 before it is prorated.)')
    ws_line_2 = instruction('md.source_documents.2025_resident_booklet.section_0008', 'Line 2: ENTER your federal adjusted gross income as reported on Line 1 of your Form 502')
    ws_line_3 = instruction('md.source_documents.2025_resident_booklet.section_0008', 'Line 3: ENTER your income from U.S. obligations (Line ab, Form 502SU)')
    ws_line_4 = instruction('md.source_documents.2025_resident_booklet.section_0008', 'Line 4: SUBTRACT amount on Line 3 from amount reported on Line 2.')
    ws_line_5 = instruction('md.source_documents.2025_resident_booklet.section_0008', 'Line 5: RECALCULATE your exemption amount from Exemption Amount Chart (10A), using the income from Line 4.\nRemember to add your $1,000 exemptions for age and blindness if applicable.')
    ws_line_6 = instruction('md.source_documents.2025_resident_booklet.section_0008', 'Line 6: SUBTRACT the exemption amount calculated on Line 1 from the exemption amount calculated on Line 5.\nIf the amount is less than zero (0), enter zero (0).')
    ev = [form_line_1, form_line_2, inst_hh, ws_line_1, ws_line_2, ws_line_3, ws_line_4, ws_line_5, ws_line_6]
    us_obligations = field(context, 'md.source_documents.2025_form_502su.page_2.field_8', type='money')
    if us_obligations is None or us_obligations <= dollars(0):
        return no_value(evidence=[form_line_1, form_line_2, inst_hh, ws_line_1, ws_line_2, ws_line_3, ws_line_4, ws_line_5, ws_line_6])
    fagi = fact(context, 'federal_adjusted_gross_income', type='money', label='Adjusted gross income from your federal return')
    filing_status = choice(context, 'filing_status', label='Filing status', options={'single': 'Single', 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': 'Married filing separately', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse', 'dependent_taxpayer': 'Dependent taxpayer'})
    if fagi is None or filing_status is None:
        return no_value(evidence=[form_line_1, form_line_2, inst_hh, ws_line_1, ws_line_2, ws_line_3, ws_line_4, ws_line_5, ws_line_6])
    if filing_status in ('married_filing_jointly', 'head_of_household', 'qualifying_surviving_spouse'):
        threshold = dollars(150000)
    else:
        threshold = dollars(100000)
    if fagi <= threshold:
        return no_value(evidence=[form_line_1, form_line_2, inst_hh, ws_line_1, ws_line_2, ws_line_3, ws_line_4, ws_line_5, ws_line_6])
    adjusted_fagi = fagi - us_obligations
    if adjusted_fagi >= fagi:
        return no_value(evidence=[form_line_1, form_line_2, inst_hh, ws_line_1, ws_line_2, ws_line_3, ws_line_4, ws_line_5, ws_line_6])
    total_exemptions_count = semantic_value(context, 'exemptions_total_count', type='whole_number')
    if total_exemptions_count is None:
        return no_value(evidence=[form_line_1, form_line_2, inst_hh, ws_line_1, ws_line_2, ws_line_3, ws_line_4, ws_line_5, ws_line_6])
    age_or_blind_count = semantic_value(context, 'exemptions_age_or_blind_count', type='whole_number', blank='zero')
    regular_exemption_count = total_exemptions_count - age_or_blind_count
    if regular_exemption_count <= 0:
        return no_value(evidence=[form_line_1, form_line_2, inst_hh, ws_line_1, ws_line_2, ws_line_3, ws_line_4, ws_line_5, ws_line_6])
    original_exemption_amount = semantic_value(context, 'exemption_total_amount', type='money', blank='zero')
    age_or_blind_amount = semantic_value(context, 'exemption_age_or_blind_amount', type='money', blank='zero')
    recalculated_per_exemption = fact(context, 'worksheet_13c_chart_10a_exemption_amount', type='money', label='Per-exemption amount from Exemption Amount Chart (10A) for reduced federal AGI (2025 Maryland Resident Income Tax Return Instructions, Instruction 10)', description='Dollar amount per regular/dependent exemption from Exemption Amount Chart (10A) in Instruction 10 of the 2025 Maryland Resident Income Tax Return Instructions using federal adjusted gross income minus U.S. obligations income (Worksheet 13C, Line 4 and Line 5).')
    if recalculated_per_exemption is None:
        return no_value(evidence=[form_line_1, form_line_2, inst_hh, ws_line_1, ws_line_2, ws_line_3, ws_line_4, ws_line_5, ws_line_6])
    recalculated_exemption_amount = recalculated_per_exemption * regular_exemption_count + age_or_blind_amount
    adjustment = recalculated_exemption_amount - original_exemption_amount
    if adjustment <= dollars(0):
        return no_value(evidence=[form_line_1, form_line_2, inst_hh, ws_line_1, ws_line_2, ws_line_3, ws_line_4, ws_line_5, ws_line_6])
    return value(adjustment, evidence=[form_line_1, form_line_2, inst_hh, ws_line_1, ws_line_2, ws_line_3, ws_line_4, ws_line_5, ws_line_6])

@field_rule(target='md.source_documents.2025_form_502su.page_2.field_19', type='money', mode='user_entry')
def build_america_bond_interest_subtraction(context):
    subtraction_amt = fact(context, 'build_america_bond_interest_subtraction', type='money', label='Build America Bond interest included in federal AGI', description='Interest on any Build America Bond that is included in your federal adjusted gross income. See Administrative Release 13.')
    return value(subtraction_amt, evidence=[embedded('ii. Interest on any Build America Bond that is included in your federal adjusted gross income. See'), embedded('Administrative Release 13 . . . . . . . . . . . . . . . . . . . . . . . . . . . ii.')])

@field_rule(target='md.source_documents.2025_form_502su.page_2.field_20', type='money', mode='user_entry')
def mdot_acquisition_principal_residence_gain_subtraction(context):
    subtraction_amt = fact(context, 'mdot_acquisition_principal_residence_gain_subtraction', type='money', label='Gain from MDOT payment for acquiring part of principal residence property', description='Gain resulting from a payment from the Maryland Department of Transportation as a result of the acquisition of a portion of the property on which your principal residence is located.')
    return value(subtraction_amt, evidence=[embedded('jj. Gain resulting from a payment from the Maryland Department of Transportation as a result of'), embedded('the acquisition of a portion of the property on which your principal residence is located . . . . . jj.')])

@field_rule(target='md.source_documents.2025_form_502su.page_2.field_21', type='money', mode='user_entry')
def qualified_conservation_program_expenses_subtraction(context):
    subtraction_amt = fact(context, 'qualified_conservation_program_expenses_subtraction', type='money', label='Qualified Forest Conservation and Management Plan expenses (up to $500)', description='Qualified conservation program expenses up to $500 for an application approved by the Department of Natural Resources to enter into a Forest Conservation and Management Plan.')
    return value(subtraction_amt, evidence=[embedded('kk. Qualified conservation program expenses up to $500 for an application approved by the'), embedded('Department of Natural Resources to enter into a Forest Conservation and Management Plan. . . kk.')])

@field_rule(
    target="md.source_documents.2025_form_502su.page_2.field_22",
    type="money",
    mode="user_entry",
)
def foreclosure_settlement_payment_subtraction(context):
    subtraction_amt = fact(
        context,
        "foreclosure_settlement_payment_subtraction",
        type="money",
        label="Foreclosure settlement payment negotiated by the Maryland Attorney General",
        description=(
            "Payment received as a result of a foreclosure settlement"
            " negotiated by the Maryland Attorney General."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "ll. Payment received as a result of a foreclosure settlement"
                " negotiated by the Maryland Attorney General. ll."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_2.field_23",
    type="text",
    mode="copied",
)
def page_2_taxpayer_name(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name of taxpayer(s)",
    )
    source = embedded("NAME")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="md.source_documents.2025_form_502su.page_2.field_24",
    type="text",
    mode="copied",
)
def page_2_taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security Number",
    )
    source = embedded("SSN")
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])


@field_rule(
    target="md.source_documents.2025_form_502su.page_3.field_1",
    type="money",
    mode="user_entry",
)
def claimant_unlawful_discrimination_noneconomic_damages_subtraction(context):
    subtraction_amt = fact(
        context,
        "claimant_unlawful_discrimination_noneconomic_damages_subtraction",
        type="money",
        label="Noneconomic damages for a claim of unlawful discrimination",
        description=(
            "Amount received by a claimant for noneconomic damages as a result"
            " of a claim of unlawful discrimination under Internal Revenue"
            " Code Section 62(e)."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "mm. Amount received by a claimant for noneconomic damages as"
                " a result of a claim of unlawful"
            ),
            embedded(
                "discrimination. . . . . . . . . . . . . . . . . . . . . . ."
                " . . . . . . . . mm."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_3.field_2",
    type="money",
    mode="user_entry",
)
def discharged_student_loan_indebtedness_subtraction(context):
    subtraction_amt = fact(
        context,
        "discharged_student_loan_indebtedness_subtraction",
        type="money",
        label="Discharged student loan indebtedness",
        description=(
            "Amount of student loan indebtedness discharged. Attach a copy of"
            " the notice stating that the loans have been discharged."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "nn. Amount of student loan indebtedness discharged. Attach"
                " notice . . . . . . . . . . . . nn."
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502su.page_3.field_3",
    type="money",
    mode="user_entry",
)
def law_enforcement_officer_high_crime_area_subtraction(context):
    subtraction_amt = fact(
        context,
        "law_enforcement_officer_high_crime_area_subtraction",
        type="money",
        label=(
            "Income earned by an eligible law enforcement officer in a"
            " high-crime area (up to $5,000)"
        ),
        description=(
            "Up to $5,000 of income earned by an eligible law enforcement"
            " officer residing in a Maryland political subdivision with a"
            " crime rate that exceeds the State's crime rate (see Instruction"
            " 13, code oo)."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "oo. Up to $5,000 of income earned by an eligible law"
                " enforcement officer residing in a Maryland political"
            ),
            embedded(
                "subdivision with a crime rate that exceeds the state’s crime"
                " rate (See Instructions.). . . . . . oo."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_3.field_4",
    type="money",
    mode="user_entry",
)
def olympic_medal_prize_money_subtraction(context):
    subtraction_amt = fact(
        context,
        "olympic_medal_prize_money_subtraction",
        type="money",
        label=(
            "Olympic, Paralympic, Special Olympics, or Deaflympic medal value"
            " and prize money"
        ),
        description=(
            "Amount included in federal adjusted gross income for the value of"
            " any medal given by the International Olympic Committee,"
            " International Paralympic Committee, Special Olympics"
            " International Committee, or International Committee of Sports"
            " for the Deaf, and any prize money or honoraria received from the"
            " United States Olympic Committee from a performance at the"
            " Olympic Games, Paralympic Games, Special Olympic Games, or"
            " Deaflympic Games."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "pp. The value of any medal given by the International Olympic"
                " Committee, the International"
            ),
            embedded(
                "Paralympic Committee, the Special Olympics International"
                " Committee, or the International"
            ),
            embedded(
                "Committee of Sports for the Deaf AND any prize money or"
                " honoraria received from the United"
            ),
            embedded(
                "States Olympic Committee from a performance at the Olympic"
                " Games, the Paralympic Games,"
            ),
            embedded(
                "the Special Olympic Games, or the Deaflympic Games. . . . . ."
                " . . . . . . . . . . . pp."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_3.field_5",
    type="money",
    mode="user_entry",
)
def qualified_principal_residence_indebtedness_subtraction(context):
    subtraction_amt = fact(
        context,
        "qualified_principal_residence_indebtedness_subtraction",
        type="money",
        label="Qualified principal residence indebtedness included in federal AGI",
        description=(
            "Amount of qualified principal residence indebtedness included in"
            " federal adjusted gross income that was allowable as an exclusion"
            " under the Mortgage Forgiveness Debt Relief Act of 2007, as"
            " amended (up to $100,000 for single or married filing separately;"
            " up to $200,000 for married filing jointly, head of household, or"
            " qualifying surviving spouse)."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "qq. Amount of qualified principal residence indebtedness"
                " included in federal adjusted gross income"
            ),
            embedded(
                "that was allowable as an exclusion under the Mortgage"
                " Forgiveness Debt Relief Act of 2007, as"
            ),
            embedded(
                "amended . . . . . . . . . . . . . . . . . . . . . . . . . . ."
                " . . . . . . qq."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_3.field_6",
    type="money",
    mode="user_entry",
)
def perpetual_conservation_easement_compensation_subtraction(context):
    subtraction_amt = fact(
        context,
        "perpetual_conservation_easement_compensation_subtraction",
        type="money",
        label=(
            "Compensation from sale of a perpetual conservation easement in"
            " Maryland (up to $50,000 per individual)"
        ),
        description=(
            "Amount included in federal adjusted gross income for the first"
            " $50,000 of compensation received by an individual during the"
            " taxable year in exchange for the sale of a perpetual"
            " conservation easement on real property located in Maryland (if"
            " filing jointly, each individual may claim up to $50,000)."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "rr. Up to $50,000 of compensation received by an individual"
                " during the taxable year in exchange for"
            ),
            embedded(
                "the sale of a perpetual conservation easement on real"
                " property located in Maryland. Any amount"
            ),
            embedded(
                "included in federal adjusted gross income for the first"
                " $50,000 of compensation received by an"
            ),
            embedded(
                "individual during the taxable year in exchange for the sale"
                " of a perpetual conservation easement"
            ),
            embedded(
                "on real property located in the State of Maryland.. . . . . ."
                " . . . . . . . . . . . . rr."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_3.field_7",
    type="money",
    mode="user_entry",
)
def living_organ_donor_unreimbursed_expenses_subtraction(context):
    subtraction_amt = fact(
        context,
        "living_organ_donor_unreimbursed_expenses_subtraction",
        type="money",
        label=(
            "Qualified unreimbursed living organ donation expenses (up to"
            " $10,000 per individual)"
        ),
        description=(
            "Up to $10,000 of qualified unreimbursed travel expenses, lodging"
            " expenses, child or elder care expenses, medical expenses, or"
            " lost wages paid or incurred during the taxable year attributable"
            " to the donation of all or part of one or more of the"
            " individual's liver, kidney, pancreas, intestine, lung, or bone"
            " marrow to another individual for organ transplant (if filing"
            " jointly, each individual may claim up to $10,000)."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "ss. Up to $10,000 of certain qualified unreimbursed expenses"
                " paid or incurred attributable to the"
            ),
            embedded(
                "donation of certain organs for organ transplantation by a"
                " living individual . . . . . . . . . . ss."
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502su.page_3.field_8",
    type="money",
    mode="user_entry",
)
def teacher_classroom_supplies_unreimbursed_expenses_subtraction(context):
    subtraction_amt = fact(
        context,
        "teacher_classroom_supplies_unreimbursed_expenses_subtraction",
        type="money",
        label=(
            "Full-time K-12 teacher unreimbursed classroom supplies expenses"
            " (up to $250 per teacher)"
        ),
        description=(
            "Up to $250 of unreimbursed expenses paid or incurred during the"
            " taxable year by a full-time Maryland K-12 classroom teacher for"
            " classroom supplies (excluding any expense deducted from federal"
            " adjusted gross income under IRC §62; if filing jointly, each"
            " qualifying teacher may claim up to $250)."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "tt. Up to $250 of certain unreimbursed expenses paid or"
                " incurred by a full time K-12 teacher for the"
            ),
            embedded(
                "purchase of certain classroom supplies. . . . . . . . . . ."
                " . . . . . . . . . . . tt."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_3.field_9",
    type="money",
    mode="user_entry",
)
def racing_facility_redevelopment_gain_income_subtraction(context):
    subtraction_amt = fact(
        context,
        "racing_facility_redevelopment_gain_income_subtraction",
        type="money",
        label=(
            "Gain or income from redevelopment of Laurel Park, Pimlico Race"
            " Course, or Bowie Race Course Training Center"
        ),
        description=(
            "Gain recognized as a result of the sale of property for the"
            " redevelopment within Laurel Park, Pimlico Race Course, and/or"
            " Bowie Race Course Training Center, and income recognized"
            " directly or indirectly from state or Baltimore City investment"
            " in the sites."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "uu. Gain recognized as the result of the sale of property"
                " for the redevelopment within Laurel Park,"
            ),
            embedded(
                "Pimlico Race Course, and/or Bowie Race Course Training"
                " Center, and for the amount of income"
            ),
            embedded(
                "recognized directly or indirectly by the state investment in"
                " the sites... . . . . . . . . . . uu."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_3.field_10",
    type="money",
    mode="user_entry",
)
def howard_county_rental_subsidy_subtraction(context):
    subtraction_amt = fact(
        context,
        "howard_county_rental_subsidy_subtraction",
        type="money",
        label=(
            "Howard County \"Live Where You Work\" rental expense subsidy"
        ),
        description=(
            "Value of a subsidy for rental expenses received by a resident of"
            " Howard County under the \"Live Where You Work\" program of the"
            " Downtown Columbia Plan."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "vv. The value of a subsidy for rental expenses received by a"
                " resident of Howard County under the"
            ),
            embedded(
                '"Live Where You Work" program of the Downtown Columbia Plan.'
                " For more information,"
            ),
            embedded(
                "visit marylandcomptroller.gov.. . . . . . . . . . . . . . ."
                " . . . . . . . . . vv."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_3.field_11",
    type="money",
    mode="calculated",
    provides="first_time_homebuyer_savings_account_total_subtraction",
)
def first_time_homebuyer_savings_account_total_subtraction(context):
    form_line = embedded(
        "ww. Total First-Time Homebuyer Savings Account (enter the sum of"
        " Lines ww1 and ww2 here).. . . ww."
    )
    inst_ww = instruction(
        "md.source_documents.2025_resident_booklet.section_0011",
        "Enter the total of Lines ww1 and ww2\non Line ww.",
    )
    line_ww1 = field(
        context,
        "md.source_documents.2025_form_502su.page_3.field_12",
        type="money",
        blank="zero",
    )
    line_ww2 = field(
        context,
        "md.source_documents.2025_form_502su.page_3.field_13",
        type="money",
        blank="zero",
    )
    total = line_ww1 + line_ww2
    if total <= dollars(0):
        return no_value(evidence=[form_line, inst_ww])
    return value(total, evidence=[form_line, inst_ww])


@field_rule(
    target="md.source_documents.2025_form_502su.page_3.field_12",
    type="money",
    mode="user_entry",
)
def first_time_homebuyer_savings_account_contributions(context):
    contributions = fact(
        context,
        "first_time_homebuyer_savings_account_contributions",
        type="money",
        label=(
            "Contributions to a First-Time Homebuyer Savings Account without"
            " interest (up to $5,000)"
        ),
        description=(
            "Amount contributed during the taxable year to a designated"
            " First-Time Homebuyer Savings Account without interest, up to"
            " $5,000."
        ),
    )
    return value(
        contributions,
        evidence=[
            embedded(
                "ww1. Enter amount contributed to a First Time Home Buyers"
                " Savings Account without interest."
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502su.page_3.field_13",
    type="money",
    mode="user_entry",
)
def first_time_homebuyer_savings_account_interest(context):
    interest = fact(
        context,
        "first_time_homebuyer_savings_account_interest",
        type="money",
        label="Interest earned from a First-Time Homebuyer Savings Account",
        description=(
            "Amount of interest and other income earned during the taxable year"
            " on the principal of a designated First-Time Homebuyer Savings"
            " Account (total earnings may not exceed $50,000 during the 10-year"
            " period)."
        ),
    )
    return value(
        interest,
        evidence=[
            embedded(
                "ww2. Enter amount of interest earned from First Time Home"
                " Buyers Savings Account."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_3.field_14",
    type="money",
    mode="user_entry",
)
def diaper_hygiene_products_donation_subtraction(context):
    subtraction_amt = fact(
        context,
        "diaper_hygiene_products_donation_subtraction",
        type="money",
        label=(
            "Donations of disposable diapers, hygiene products, or monetary"
            " gifts to qualified charitable entities (up to $1,000)"
        ),
        description=(
            "Up to $1,000 for donations of certain disposable diapers, certain"
            " hygiene products, and certain monetary gifts made during the"
            " taxable year to qualified charitable entities registered with"
            " the Comptroller. Attach documentation listing the value of the"
            " donation and the name of each qualified charitable entity."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "xx. Up to $1,000 for donations of certain disposable diapers,"
                " certain hygiene products, and certain"
            ),
            embedded(
                "monetary gifts made by a taxpayer during the taxable year to"
                " certain qualified charitable entities."
            ),
            embedded("Attach documentation.."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_3.field_15",
    type="money",
    mode="user_entry",
)
def centenarian_resident_income_subtraction(context):
    subtraction_amt = fact(
        context,
        "centenarian_resident_income_subtraction",
        type="money",
        label=(
            "Income of a resident taxpayer age 100 or older at year-end (up to"
            " $100,000)"
        ),
        description=(
            "Up to $100,000 of income received during the taxable year by a"
            " Maryland resident taxpayer who is at least 100 years of age at"
            " the end of the taxable year."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "ya. Amount of income up to $100,000 for resident taxpayers"
                " who are at least 100 years of age at the"
            ),
            embedded("end of the taxable year (See Instructions.)."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_3.field_16",
    type="money",
    mode="user_entry",
)
def cannabis_business_expenses_subtraction(context):
    subtraction_amt = fact(
        context,
        "cannabis_business_expenses_subtraction",
        type="money",
        label=(
            "Ordinary and necessary expenses for a State-licensed or"
            " registered cannabis business"
        ),
        description=(
            "Amount of ordinary and necessary expenses, including a reasonable"
            " allowance for salaries or compensation, paid or incurred during"
            " the taxable year in carrying on a trade or business as a State"
            " licensed or registered cannabis grower, processor, dispensary,"
            " or other cannabis establishment, only if disallowed under IRC"
            " Section 280E."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "yb. Ordinary and necessary expenses for state licensed or"
                " registered cannabis businesses (See Instructions.) yb."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_3.field_17",
    type="text",
    mode="user_entry",
)
def cannabis_business_license_or_registration_number(context):
    license_number = fact(
        context,
        "cannabis_business_license_or_registration_number",
        type="text",
        label=(
            "Maryland Cannabis Administration Business License or Registration"
            " Number"
        ),
        description=(
            "Maryland Cannabis Administration business license or registration"
            " number required when claiming the Line yb subtraction (only one"
            " number is required if claiming expenses under multiple licenses"
            " or registrations)."
        ),
    )
    return value(
        license_number,
        evidence=[
            embedded(
                "Enter Maryland Cannabis Administration Business License or"
                " Registration Number:"
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502su.page_3.field_18",
    type="money",
    mode="user_entry",
)
def union_dues_subtraction(context):
    subtraction_amt = fact(
        context,
        "union_dues_subtraction",
        type="money",
        label="Union dues paid (not deducted as a business expense)",
        description=(
            "Amount of dues paid for union membership included in federal"
            " adjusted gross income that would have been deductible on the"
            " federal return as an unreimbursed employee expense prior to tax"
            " year 2018 (excluding portions for sick, accident, or death"
            " benefits, pension funds, or lobbying and political activities,"
            " and excluding union dues claimed as a self-employed business"
            " expense)."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "yc. Amount of Union Dues (See Instructions.) . . . . . . . ."
                " . . . . . . . . . . . . . . . . . . . . . . . . . . . . yc."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_3.field_19",
    type="money",
    mode="user_entry",
)
def francis_scott_key_bridge_collapse_benefit_payment_subtraction(context):
    subtraction_amt = fact(
        context,
        "francis_scott_key_bridge_collapse_benefit_payment_subtraction",
        type="money",
        label="Francis Scott Key Bridge collapse benefit payment",
        description=(
            "Amount of the benefit payment provided to an individual or the"
            " family member of an individual as a result of the individual"
            " being injured or killed in the collapse of the Francis Scott Key"
            " Bridge."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "yd. Amount of the benefit payment provided to an individual"
                " or the family member of an individual as a"
            ),
            embedded(
                "result of the individual being injured or killed in the"
                " collapse of the Francis Scott Key Bridge. . . . . yd."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_3.field_20",
    type="money",
    mode="user_entry",
)
def fallen_workers_scholarship_fund_tuition_assistance_subtraction(context):
    subtraction_amt = fact(
        context,
        "fallen_workers_scholarship_fund_tuition_assistance_subtraction",
        type="money",
        label="Fallen Workers Scholarship Fund tuition assistance",
        description=(
            "Amount of tuition assistance provided to the taxpayer through the"
            " Fallen Workers Scholarship Fund (paid under the Fallen"
            " Transportation Workers Scholarship Program to an eligible"
            " dependent or surviving spouse of a fallen transportation"
            " worker)."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "ye. Amount of tuition assistance provided to the taxpayer"
                " through the Fallen Workers Scholarship Fund. . ye."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_3.field_21",
    type="money",
    mode="user_entry",
)
def legislative_energy_relief_refunds_subtraction(context):
    subtraction_amt = fact(
        context,
        "legislative_energy_relief_refunds_subtraction",
        type="money",
        label="Legislative Energy Relief Refunds included in federal AGI",
        description=(
            "Amount of income included in federal adjusted gross income"
            " attributable to refunds or credits applied to your electricity"
            " bill as Legislative Energy Relief Refunds (do not include any"
            " refund amounts not reported as income on your federal income tax"
            " return)."
        ),
    )
    return value(
        subtraction_amt,
        evidence=[
            embedded(
                "yf. Amount of income included in federal adjusted gross"
                " income attributable to refunds or credits"
            ),
            embedded(
                "applied to your electricity bill as “Legislative Energy"
                " Relief Refunds.” Do not include any refund"
            ),
            embedded(
                "amounts that you did not report as income on your federal"
                " income tax return. . . . . . . . yf."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502su.page_3.field_22",
    type="money",
    mode="calculated",
    provides="subtractions_from_form_502su",
)
def subtractions_from_form_502su(context):
    line_a = field(context, "md.source_documents.2025_form_502su.page_1.field_9", type="money", blank="zero")
    line_b = field(context, "md.source_documents.2025_form_502su.page_1.field_10", type="money", blank="zero")
    line_c = field(context, "md.source_documents.2025_form_502su.page_1.field_11", type="money", blank="zero")
    line_d = field(context, "md.source_documents.2025_form_502su.page_1.field_12", type="money", blank="zero")
    line_e = field(context, "md.source_documents.2025_form_502su.page_1.field_13", type="money", blank="zero")
    line_f = field(context, "md.source_documents.2025_form_502su.page_1.field_14", type="money", blank="zero")
    line_g = field(context, "md.source_documents.2025_form_502su.page_1.field_15", type="money", blank="zero")
    line_h = field(context, "md.source_documents.2025_form_502su.page_1.field_16", type="money", blank="zero")
    line_i = field(context, "md.source_documents.2025_form_502su.page_1.field_17", type="money", blank="zero")
    line_j = field(context, "md.source_documents.2025_form_502su.page_1.field_18", type="money", blank="zero")
    line_k = field(context, "md.source_documents.2025_form_502su.page_1.field_19", type="money", blank="zero")
    line_l = field(context, "md.source_documents.2025_form_502su.page_1.field_20", type="money", blank="zero")
    line_m = field(context, "md.source_documents.2025_form_502su.page_1.field_21", type="money", blank="zero")
    line_n = field(context, "md.source_documents.2025_form_502su.page_1.field_22", type="money", blank="zero")
    line_o = field(context, "md.source_documents.2025_form_502su.page_1.field_23", type="money", blank="zero")
    line_p = field(context, "md.source_documents.2025_form_502su.page_1.field_24", type="money", blank="zero")
    line_q = field(context, "md.source_documents.2025_form_502su.page_1.field_25", type="money", blank="zero")
    line_r = field(context, "md.source_documents.2025_form_502su.page_1.field_26", type="money", blank="zero")
    line_s = field(context, "md.source_documents.2025_form_502su.page_1.field_27", type="money", blank="zero")
    line_t = field(context, "md.source_documents.2025_form_502su.page_1.field_28", type="money", blank="zero")
    line_u = field(context, "md.source_documents.2025_form_502su.page_1.field_29", type="money", blank="zero")
    line_v = field(context, "md.source_documents.2025_form_502su.page_1.field_30", type="money", blank="zero")
    line_va = field(context, "md.source_documents.2025_form_502su.page_1.field_31", type="money", blank="zero")
    line_w = field(context, "md.source_documents.2025_form_502su.page_1.field_32", type="money", blank="zero")
    line_xa = field(context, "md.source_documents.2025_form_502su.page_1.field_33", type="money", blank="zero")

    line_xb = field(context, "md.source_documents.2025_form_502su.page_2.field_1", type="money", blank="zero")
    line_xc = field(context, "md.source_documents.2025_form_502su.page_2.field_2", type="money", blank="zero")
    line_xd = field(context, "md.source_documents.2025_form_502su.page_2.field_3", type="money", blank="zero")
    line_xe = field(context, "md.source_documents.2025_form_502su.page_2.field_4", type="money", blank="zero")
    line_y = field(context, "md.source_documents.2025_form_502su.page_2.field_5", type="money", blank="zero")
    line_z = field(context, "md.source_documents.2025_form_502su.page_2.field_6", type="money", blank="zero")
    line_aa = field(context, "md.source_documents.2025_form_502su.page_2.field_7", type="money", blank="zero")
    line_ab = field(context, "md.source_documents.2025_form_502su.page_2.field_8", type="money", blank="zero")
    line_bb = field(context, "md.source_documents.2025_form_502su.page_2.field_9", type="money", blank="zero")
    line_cc = field(context, "md.source_documents.2025_form_502su.page_2.field_10", type="money", blank="zero")
    line_cd = field(context, "md.source_documents.2025_form_502su.page_2.field_11", type="money", blank="zero")
    line_da = field(context, "md.source_documents.2025_form_502su.page_2.field_12", type="money", blank="zero")
    line_dd = field(context, "md.source_documents.2025_form_502su.page_2.field_13", type="money", blank="zero")
    line_de = field(context, "md.source_documents.2025_form_502su.page_2.field_14", type="money", blank="zero")
    line_dm = field(context, "md.source_documents.2025_form_502su.page_2.field_15", type="money", blank="zero")
    line_ee = field(context, "md.source_documents.2025_form_502su.page_2.field_16", type="money", blank="zero")
    line_ff = field(context, "md.source_documents.2025_form_502su.page_2.field_17", type="money", blank="zero")
    line_hh = field(context, "md.source_documents.2025_form_502su.page_2.field_18", type="money", blank="zero")
    line_ii = field(context, "md.source_documents.2025_form_502su.page_2.field_19", type="money", blank="zero")
    line_jj = field(context, "md.source_documents.2025_form_502su.page_2.field_20", type="money", blank="zero")
    line_kk = field(context, "md.source_documents.2025_form_502su.page_2.field_21", type="money", blank="zero")
    line_ll = field(context, "md.source_documents.2025_form_502su.page_2.field_22", type="money", blank="zero")

    line_mm = field(context, "md.source_documents.2025_form_502su.page_3.field_1", type="money", blank="zero")
    line_nn = field(context, "md.source_documents.2025_form_502su.page_3.field_2", type="money", blank="zero")
    line_oo = field(context, "md.source_documents.2025_form_502su.page_3.field_3", type="money", blank="zero")
    line_pp = field(context, "md.source_documents.2025_form_502su.page_3.field_4", type="money", blank="zero")
    line_qq = field(context, "md.source_documents.2025_form_502su.page_3.field_5", type="money", blank="zero")
    line_rr = field(context, "md.source_documents.2025_form_502su.page_3.field_6", type="money", blank="zero")
    line_ss = field(context, "md.source_documents.2025_form_502su.page_3.field_7", type="money", blank="zero")
    line_tt = field(context, "md.source_documents.2025_form_502su.page_3.field_8", type="money", blank="zero")
    line_uu = field(context, "md.source_documents.2025_form_502su.page_3.field_9", type="money", blank="zero")
    line_vv = field(context, "md.source_documents.2025_form_502su.page_3.field_10", type="money", blank="zero")
    line_ww = field(context, "md.source_documents.2025_form_502su.page_3.field_11", type="money", blank="zero")
    line_xx = field(context, "md.source_documents.2025_form_502su.page_3.field_14", type="money", blank="zero")
    line_ya = field(context, "md.source_documents.2025_form_502su.page_3.field_15", type="money", blank="zero")
    line_yb = field(context, "md.source_documents.2025_form_502su.page_3.field_16", type="money", blank="zero")
    line_yc = field(context, "md.source_documents.2025_form_502su.page_3.field_18", type="money", blank="zero")
    line_yd = field(context, "md.source_documents.2025_form_502su.page_3.field_19", type="money", blank="zero")
    line_ye = field(context, "md.source_documents.2025_form_502su.page_3.field_20", type="money", blank="zero")
    line_yf = field(context, "md.source_documents.2025_form_502su.page_3.field_21", type="money", blank="zero")

    page_1_total = (
        line_a
        + line_b
        + line_c
        + line_d
        + line_e
        + line_f
        + line_g
        + line_h
        + line_i
        + line_j
        + line_k
        + line_l
        + line_m
        + line_n
        + line_o
        + line_p
        + line_q
        + line_r
        + line_s
        + line_t
        + line_u
        + line_v
        + line_va
        + line_w
        + line_xa
    )
    page_2_total = (
        line_xb
        + line_xc
        + line_xd
        + line_xe
        + line_y
        + line_z
        + line_aa
        + line_ab
        + line_bb
        + line_cc
        + line_cd
        + line_da
        + line_dd
        + line_de
        + line_dm
        + line_ee
        + line_ff
        + line_hh
        + line_ii
        + line_jj
        + line_kk
        + line_ll
    )
    page_3_total = (
        line_mm
        + line_nn
        + line_oo
        + line_pp
        + line_qq
        + line_rr
        + line_ss
        + line_tt
        + line_uu
        + line_vv
        + line_ww
        + line_xx
        + line_ya
        + line_yb
        + line_yc
        + line_yd
        + line_ye
        + line_yf
    )
    total = page_1_total + page_2_total + page_3_total

    return value(
        total,
        evidence=[
            embedded(
                "TOTAL. Add Lines a. through yf. and enter this amount on"
                " Line 13 of Form 502 with the"
            ),
            embedded("appropriate code letters."),
            embedded("TOTAL 1."),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502su.page_3.field_23",
    type="text",
    mode="copied",
)
def page_3_taxpayer_name(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name of taxpayer(s)",
    )
    source = embedded("NAME")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="md.source_documents.2025_form_502su.page_3.field_24",
    type="text",
    mode="copied",
)
def page_3_taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security Number",
    )
    source = embedded("SSN")
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])
