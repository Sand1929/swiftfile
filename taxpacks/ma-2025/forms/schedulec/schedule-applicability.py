@decision_rule(target="ma.schedulec", kind="schedule")
def schedule_c_requirement(context):
    is_statutory_employee = fact(
        context,
        "income_reported_on_w2_statutory_employee",
        type="boolean",
        label="Fill in if this income was reported to you on Form W-2 and the “Statutory employee” box on that form was checked",
    )
    if is_statutory_employee:
        return outcome(
            "required",
            reason="Schedule C is required because income was reported on Form W-2 with the Statutory employee box checked.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_instructions.section_0001",
                    "report your income and expenses related to that\nincome on Schedule C.",
                )
            ],
        )

    interest_or_dividend_on_us_c = fact(
        context,
        "interest_or_dividend_reported_on_us_schedule_c",
        type="boolean",
        label="Fill in if interest or dividend reported on U.S. Schedule C, lines 1 and/or 6",
    )
    if interest_or_dividend_on_us_c:
        return outcome(
            "required",
            reason="Schedule C is required because interest (other than from Massachusetts banks) or dividend income was reported on U.S. Schedule C, lines 1 and/or 6.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_instructions.section_0002",
                    "and dividend income reported on U.S.\nSchedule C, lines 1 and/or 6, fill in the oval and\nenter that amount in the space provided and in\nMassachusetts Schedule B, line 3.",
                )
            ],
        )

    gross_receipts = fact(
        context,
        "gross_receipts_or_sales",
        type="money",
        label="1 a. Gross receipts or sales.",
    )
    other_bus_income = fact(
        context,
        "other_income",
        type="money",
        label="4 Other income. Do not include interest income (other than from Mass. banks) and dividends",
    )
    has_gross_receipts = gross_receipts is not None and gross_receipts != dollars(0)
    has_other_bus_income = other_bus_income is not None and other_bus_income != dollars(0)
    if has_gross_receipts or has_other_bus_income:
        return outcome(
            "required",
            reason="Schedule C is required to report gross receipts, sales, or other business income.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_instructions.section_0003",
                    "In the boxes provided, enter gross receipts or\nsales from your business.",
                ),
                instruction(
                    "ma.source_documents.2025_form_1_instructions.section_0004",
                    "If you received bartering income, you must report\nthe fair market value of goods or services received\nin payment for your goods and services in line 4.",
                ),
            ],
        )

    returns_and_allowances = fact(
        context,
        "returns_and_allowances",
        type="money",
        label="b. Returns and allowances",
    )
    business_use_of_home = fact(
        context,
        "business_use_of_home_expenses",
        type="money",
        label="29 Expenses for business use of your home",
    )
    abandoned_building_deduction = fact(
        context,
        "abandoned_building_renovation_deduction",
        type="money",
        label="30 Abandoned Building Renovation Deduction",
    )
    has_suspended_pal = fact(
        context,
        "has_suspended_pal_related_to_schedule",
        type="boolean",
        label="Fill in if you have any suspended PAL related to this schedule. See instructions and line 36",
    )
    has_allowable_prior_year_pal = False
    if has_suspended_pal:
        allowable_prior_year_pal = fact(
            context,
            "allowable_prior_year_suspended_pal",
            type="money",
            label="36 Allowable prior-year suspended PAL you are applying",
        )
        has_allowable_prior_year_pal = (
            allowable_prior_year_pal is not None
            and allowable_prior_year_pal != dollars(0)
        )
    operated_sole_proprietorship = fact(
        context,
        "operated_sole_proprietorship_with_income_or_deductions",
        type="boolean",
        label="Did you operate a sole proprietorship business or profession (in Massachusetts if a nonresident or part-year resident) with business income, deductions, expenses, or losses?",
    )

    exp_advertising = fact(context, "advertising_expense", type="money", label="Advertising expenses")
    exp_bad_debts = fact(context, "bad_debts_from_sales_or_services", type="money", label="Bad debts from sales or services")
    exp_car_truck = fact(context, "car_and_truck_expenses", type="money", label="Car and truck expenses")
    exp_commissions = fact(context, "commissions_and_fees", type="money", label="Commissions and fees")
    exp_contract_labor = fact(context, "contract_labor", type="money", label="Contract labor")
    exp_depletion = fact(context, "depletion_expense", type="money", label="Depletion")
    exp_depreciation = fact(context, "depreciation_and_section_179_deduction", type="money", label="Depreciation and Section 179 deduction")
    exp_emp_benefits = fact(context, "employee_benefit_programs", type="money", label="Employee benefit programs (other than in line 17)")
    exp_insurance = fact(context, "insurance_other_than_health", type="money", label="Insurance (other than health)")
    exp_mortgage_int = fact(context, "mortgage_interest_paid_to_financial_institutions", type="money", label="Mortgage interest paid to financial institutions")
    exp_other_int = fact(context, "other_interest_expense", type="money", label="Other business interest")
    exp_legal_prof = fact(context, "legal_and_professional_services", type="money", label="Legal and professional services")
    exp_office = fact(context, "office_expense", type="money", label="Office expense")
    exp_pension = fact(context, "pension_and_profit_sharing_plans", type="money", label="Pension and profit-sharing plans")
    exp_rent_veh = fact(context, "rent_or_lease_vehicles_machinery_and_equipment", type="money", label="Rent or lease of vehicles, machinery, and equipment")
    exp_rent_other = fact(context, "rent_or_lease_other_business_property", type="money", label="Rent or lease of other business property")
    exp_repairs = fact(context, "repairs_and_maintenance_expense", type="money", label="Repairs and maintenance")
    exp_supplies = fact(context, "supplies_expense", type="money", label="Supplies (not included on Schedule C-1)")
    exp_taxes = fact(context, "taxes_and_licenses_expense", type="money", label="Taxes and licenses")
    exp_travel = fact(context, "travel_expense", type="money", label="Travel")
    meals_100 = fact(context, "business_meals_100_percent_expenses", type="money", label="Actual business meal expenses qualifying for 100% deduction")
    meals_80 = fact(context, "business_meals_80_percent_dot_expenses", type="money", label="Actual business meal expenses subject to DOT hours-of-service limits")
    meals_50 = fact(context, "business_meals_50_percent_expenses", type="money", label="Actual general business meal expenses")
    exp_utilities = fact(context, "utilities_expense", type="money", label="Utilities")
    exp_wages = fact(context, "wages_expense", type="money", label="Wages (before U.S. jobs credit)")
    exp_other = fact(context, "other_expenses", type="money", label="Other expenses")

    deductible_meals = (
        (meals_100 if meals_100 is not None else dollars(0))
        + (meals_80 if meals_80 is not None else dollars(0)) * 0.80
        + (meals_50 if meals_50 is not None else dollars(0)) * 0.50
    )
    total_expenses = (
        (exp_advertising if exp_advertising is not None else dollars(0))
        + (exp_bad_debts if exp_bad_debts is not None else dollars(0))
        + (exp_car_truck if exp_car_truck is not None else dollars(0))
        + (exp_commissions if exp_commissions is not None else dollars(0))
        + (exp_contract_labor if exp_contract_labor is not None else dollars(0))
        + (exp_depletion if exp_depletion is not None else dollars(0))
        + (exp_depreciation if exp_depreciation is not None else dollars(0))
        + (exp_emp_benefits if exp_emp_benefits is not None else dollars(0))
        + (exp_insurance if exp_insurance is not None else dollars(0))
        + (exp_mortgage_int if exp_mortgage_int is not None else dollars(0))
        + (exp_other_int if exp_other_int is not None else dollars(0))
        + (exp_legal_prof if exp_legal_prof is not None else dollars(0))
        + (exp_office if exp_office is not None else dollars(0))
        + (exp_pension if exp_pension is not None else dollars(0))
        + (exp_rent_veh if exp_rent_veh is not None else dollars(0))
        + (exp_rent_other if exp_rent_other is not None else dollars(0))
        + (exp_repairs if exp_repairs is not None else dollars(0))
        + (exp_supplies if exp_supplies is not None else dollars(0))
        + (exp_taxes if exp_taxes is not None else dollars(0))
        + (exp_travel if exp_travel is not None else dollars(0))
        + deductible_meals
        + (exp_utilities if exp_utilities is not None else dollars(0))
        + (exp_wages if exp_wages is not None else dollars(0))
        + (exp_other if exp_other is not None else dollars(0))
    )

    inv_beg = fact(context, "inventory_at_beginning_of_year", type="money", label="Inventory at beginning of year")
    cogs_purchases = fact(context, "purchases", type="money", label="Purchases")
    cogs_personal = fact(context, "items_withdrawn_for_personal_use", type="money", label="Items withdrawn for personal use")
    cogs_labor = fact(context, "cost_of_labor", type="money", label="Cost of labor (do not include salary paid to yourself)")
    cogs_materials = fact(context, "materials_and_supplies", type="money", label="Materials and supplies")
    cogs_other = fact(context, "other_costs", type="money", label="Other costs (enclose statement)")
    inv_end = fact(context, "inventory_at_end_of_year", type="money", label="Inventory at end of year")
    cost_of_goods_sold = (
        (inv_beg if inv_beg is not None else dollars(0))
        + (cogs_purchases if cogs_purchases is not None else dollars(0))
        - (cogs_personal if cogs_personal is not None else dollars(0))
        + (cogs_labor if cogs_labor is not None else dollars(0))
        + (cogs_materials if cogs_materials is not None else dollars(0))
        + (cogs_other if cogs_other is not None else dollars(0))
        - (inv_end if inv_end is not None else dollars(0))
    )

    has_business_deductions_or_losses = (
        total_expenses != dollars(0)
        or cost_of_goods_sold != dollars(0)
        or (returns_and_allowances is not None and returns_and_allowances != dollars(0))
        or (business_use_of_home is not None and business_use_of_home != dollars(0))
        or (
            abandoned_building_deduction is not None
            and abandoned_building_deduction != dollars(0)
        )
        or has_allowable_prior_year_pal
    )
    if has_business_deductions_or_losses or operated_sole_proprietorship:
        return outcome(
            "required",
            reason="Schedule C is required because the taxpayer operated a sole proprietorship business with business deductions, expenses, or losses.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "If you owned\nmore than one business, you must complete a\nseparate Schedule C for each business.",
                ),
                instruction(
                    "ma.source_documents.2025_form_1_instructions.section_0016",
                    "Subtract the total of line 29 and line 30 from line\n28. If a profit enter here and on line 34. If a loss\nenter here and go to line 32.",
                ),
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0025",
                    "If you are claiming prior-year PAL,\nenter the amount of those allowable prior-year\nsuspended PAL you are applying in line 36.",
                ),
            ],
        )

    return outcome(
        "not_applicable",
        reason="Schedule C is not applicable because the taxpayer has no statutory employee income, U.S. Schedule C interest or dividend income, business receipts, other business income, or sole proprietorship business deductions, expenses, or losses.",
        evidence=[
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0001",
                "report your income and expenses related to that\nincome on Schedule C.",
            ),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0002",
                "and dividend income reported on U.S.\nSchedule C, lines 1 and/or 6, fill in the oval and\nenter that amount in the space provided and in\nMassachusetts Schedule B, line 3.",
            ),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0003",
                "In the boxes provided, enter gross receipts or\nsales from your business.",
            ),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0016",
                "Subtract the total of line 29 and line 30 from line\n28. If a profit enter here and on line 34. If a loss\nenter here and go to line 32.",
            ),
        ],
    )
