@field_rule(target='federal.source_documents.f8829.page_1.field_1', type='text', mode='user_entry')
def proprietor_name_f8829(context):
    name = fact(context, 'proprietor_name', type='text', label='Name(s) of proprietor(s)')
    return value(name, evidence=[embedded('Name(s) of proprietor(s)')])

@field_rule(target='federal.source_documents.f8829.page_1.field_2', type='text', mode='user_entry')
def taxpayer_ssn_f8829(context):
    ssn = fact(context, 'taxpayer_ssn', type='text', label='Your social security number')
    return value(ssn, evidence=[embedded('Your social security number')])

@field_rule(target='federal.source_documents.f8829.page_1.field_3', type='whole_number', mode='user_entry')
def business_area_f8829(context):
    area = fact(context, 'business_area', type='whole_number', label='Area used regularly and exclusively for business, regularly for daycare, or for storage of inventory or product samples (see instructions)')
    return value(area, evidence=[embedded('Area used regularly and exclusively for business, regularly for daycare, or for storage of inventory')])

@field_rule(target='federal.source_documents.f8829.page_1.field_4', type='whole_number', mode='user_entry')
def total_home_area_f8829(context):
    area = fact(context, 'total_home_area', type='whole_number', label='Total area of home')
    return value(area, evidence=[embedded('Total area of home')])

@field_rule(target='federal.source_documents.f8829.page_1.field_5', type='rate', mode='calculated', provides='business_area_percentage')
def business_area_percentage_f8829(context):
    line_1 = field(context, 'federal.source_documents.f8829.page_1.field_3', type='whole_number')
    line_2 = field(context, 'federal.source_documents.f8829.page_1.field_4', type='whole_number')
    evidence = [embedded('Divide line 1 by line 2. Enter the result as a percentage')]
    if line_1 is None or line_2 is None or line_2 <= 0:
        return no_value(evidence=[embedded('Divide line 1 by line 2. Enter the result as a percentage')])
    return value(min(1.0, max(0.0, line_1 / line_2)), evidence=[embedded('Divide line 1 by line 2. Enter the result as a percentage')])

@field_rule(target="federal.source_documents.f8829.page_1.field_6", type="whole_number", mode="user_entry")
def daycare_hours_used_f8829(context):
    ev = [
        embedded("Multiply days used for daycare during year by hours used per day"),
        instruction("federal.source_documents.i8829.section_0012", "Enter the total number of hours the facility was used for daycare\nduring the year."),
    ]
    not_exclusive = fact(context, "daycare_facility_not_used_exclusively_for_business", type="boolean",
                         label="Is your home used as a daycare facility that is not used exclusively for business?")
    if not not_exclusive:
        return no_value(evidence=ev)
    hours = fact(context, "daycare_hours_used", type="whole_number",
                 label="Hours used for daycare during the year",
                 description="Multiply the days used for daycare during the year by the hours used per day.")
    return value(hours, evidence=ev)


@field_rule(target="federal.source_documents.f8829.page_1.field_7", type="whole_number", mode="user_entry")
def total_daycare_available_hours_f8829(context):
    ev = [
        embedded("see instructions; otherwise, enter 8,760"),
        instruction("federal.source_documents.i8829.section_0013", "you must prorate the number of hours based on the number of\ndays the home was available for daycare."),
    ]
    not_exclusive = fact(context, "daycare_facility_not_used_exclusively_for_business", type="boolean",
                         label="Is your home used as a daycare facility that is not used exclusively for business?")
    if not not_exclusive:
        return no_value(evidence=ev)
    hours = fact(context, "total_daycare_available_hours", type="whole_number",
                 label="Total hours available for daycare during the year",
                 description="Enter 8,760 unless you started or stopped using your home for daycare during the year. If you did, multiply 24 hours by the number of days the home was available for daycare.")
    return value(hours, evidence=ev)


@field_rule(target="federal.source_documents.f8829.page_1.field_8", type="rate", mode="calculated", provides="daycare_time_percentage")
def daycare_time_percentage_f8829(context):
    src = embedded("Divide line 4 by line 5. Enter the result as a decimal amount")
    not_exclusive = fact(context, "daycare_facility_not_used_exclusively_for_business", type="boolean",
                         label="Is your home used as a daycare facility that is not used exclusively for business?")
    if not not_exclusive:
        return no_value(evidence=[src, embedded("For daycare facilities not used exclusively for business, multiply line 6 by")])
    line_4 = field(context, "federal.source_documents.f8829.page_1.field_6", type="whole_number")
    line_5 = field(context, "federal.source_documents.f8829.page_1.field_7", type="whole_number")
    if line_4 is None or line_5 is None or line_5 == 0:
        return no_value(evidence=[src])
    return value(line_4 / line_5, evidence=[src])


@field_rule(target="federal.source_documents.f8829.page_1.field_9", type="rate", mode="calculated", provides="business_percentage")
def business_percentage_f8829(context):
    src = embedded("Business percentage. For daycare facilities not used exclusively for business, multiply line 6 by")
    src2 = embedded("line 3 (enter the result as a percentage). All others, enter the amount from line 3")
    line_3 = field(context, "federal.source_documents.f8829.page_1.field_5", type="rate")
    if line_3 is None:
        return no_value(evidence=[src, src2])
    not_exclusive = fact(context, "daycare_facility_not_used_exclusively_for_business", type="boolean",
                         label="Is your home used as a daycare facility that is not used exclusively for business?")
    if not_exclusive:
        line_6 = field(context, "federal.source_documents.f8829.page_1.field_8", type="rate")
        if line_6 is None:
            return no_value(evidence=[src, src2])
        has_both_areas = fact(
            context,
            "daycare_has_both_exclusive_and_partly_business_areas",
            type="boolean",
            label="Does your daycare facility include both areas used exclusively for business and other areas used only partly for business?",
        )
        if has_both_areas:
            total_area = field(context, "federal.source_documents.f8829.page_1.field_4", type="whole_number")
            excl_area = fact(context, "exclusive_daycare_business_area", type="whole_number", label="Area used regularly and exclusively for daycare business")
            part_area = fact(context, "partly_business_daycare_area", type="whole_number", label="Area used regularly but only partly for daycare business")
            if total_area is None or total_area == 0 or excl_area is None or part_area is None:
                return no_value(evidence=[src, src2])
            return value(min(1.0, (excl_area / total_area) + (part_area / total_area) * line_6), evidence=[src, src2])
        return value(min(1.0, line_6 * line_3), evidence=[src, src2])
    return value(min(1.0, line_3), evidence=[src2])


@field_rule(target="federal.source_documents.f8829.page_1.field_10", type="money", mode="calculated", provides="gross_income_limit")
def gross_income_limit_f8829(context):
    all_from_home = fact(context, "all_gross_income_from_business_use_of_home", type="boolean",
                         label="Is all the gross income from this trade or business from the business use of your home?")
    loss = fact(context, "loss_not_derived_from_business_use_of_home", type="money",
                label="Loss allocable to the business but not to the use of the home (from Form 8949/Schedule D or Form 4797)",
                description="Losses shown on Form 8949 (included in Schedule D) or Form 4797 that are allocable to the trade or business in which you use your home but not allocable to the use of the home.")
    if loss is None:
        loss = dollars(0)
    if all_from_home is not False:
        src = instruction("federal.source_documents.i8829.section_0014",
                          "If all the gross income from your trade or business is from the\nbusiness use of your home, enter on line 8 the amount from\nSchedule(s) C, line 29, plus any gain derived from the business\nuse of your home")
        line_29 = semantic_value(context, "tentative_profit_or_loss", type="money")
        if line_29 is None:
            return no_value(evidence=[src])
        gain = fact(context, "gain_derived_from_business_use_of_home", type="money",
                    label="Gain derived from the business use of your home (from Form 8949/Schedule D or Form 4797)",
                    description="Gain derived from the business use of your home shown on Form 8949 (included on Schedule D) or Form 4797.")
        if gain is None:
            gain = dollars(0)
        return value(line_29 + gain - abs(loss), evidence=[src, embedded("minus any loss from the trade or business not derived from the business use of your home. See instructions.")])
    src = instruction("federal.source_documents.i8829.section_0014",
                      "After\ndetermining the part of your gross income from the business use\nof your home, subtract from that amount the total expenses\nshown on Schedule C, line 28")
    gross_home = fact(context, "gross_income_from_business_use_of_home", type="money",
                      label="Part of gross income from the business use of your home",
                      description="The part of your gross income (Schedule C, line 7, and gains from Form 8949, Schedule D, and Form 4797) from the business use of your home, considering time spent at each location and other facts.")
    if gross_home is None:
        return no_value(evidence=[src])
    line_28 = semantic_value(context, "total_expenses_before_home_business_use", type="money", blank="zero")
    return value(gross_home - line_28 - abs(loss), evidence=[src])

@field_rule(target="federal.source_documents.f8829.page_1.field_11", type="money", mode="user_entry")
def casualty_losses_direct_f8829(context):
    ev = [embedded("Casualty losses (see instructions) .")]
    itemizes = election(context, "elect_to_itemize", label="Do you elect to itemize deductions on Schedule A?")
    itemize_less = fact(context, "elect_to_itemize_less_than_standard_deduction", type="boolean", label="If you elect to itemize deductions even though they are less than your standard deduction, check this box")
    disaster_std = election(context, "claim_disaster_loss_standard_deduction", label="Are you increasing your standard deduction by a net qualified disaster loss?")
    if not (itemizes or itemize_less or disaster_std):
        return no_value(evidence=ev)
    amount = fact(context, "casualty_losses_direct", type="money", label="Casualty losses (see instructions) - (a) Direct expenses")
    return value(amount, evidence=ev)

@field_rule(target="federal.source_documents.f8829.page_1.field_12", type="money", mode="user_entry")
def casualty_losses_indirect_f8829(context):
    ev = [embedded("(b) Indirect expenses")]
    itemizes = election(context, "elect_to_itemize", label="Do you elect to itemize deductions on Schedule A?")
    itemize_less = fact(context, "elect_to_itemize_less_than_standard_deduction", type="boolean", label="If you elect to itemize deductions even though they are less than your standard deduction, check this box")
    disaster_std = election(context, "claim_disaster_loss_standard_deduction", label="Are you increasing your standard deduction by a net qualified disaster loss?")
    if not (itemizes or itemize_less or disaster_std):
        return no_value(evidence=ev)
    amount = fact(context, "casualty_losses_indirect", type="money", label="Casualty losses (see instructions) - (b) Indirect expenses")
    return value(amount, evidence=ev)

@field_rule(target="federal.source_documents.f8829.page_1.field_13", type="money", mode="informational")
def deductible_mortgage_interest_direct_f8829(context):
    return no_value(evidence=[embedded("Deductible mortgage interest (see instructions)")])

@field_rule(target="federal.source_documents.f8829.page_1.field_14", type="money", mode="user_entry")
def deductible_mortgage_interest_indirect_f8829(context):
    ev = [embedded("Deductible mortgage interest (see instructions)")]
    itemizes = election(context, "elect_to_itemize", label="Do you elect to itemize deductions on Schedule A?")
    itemize_less = fact(context, "elect_to_itemize_less_than_standard_deduction", type="boolean", label="If you elect to itemize deductions even though they are less than your standard deduction, check this box")
    if not (itemizes or itemize_less):
        return no_value(evidence=ev)
    amount = fact(context, "deductible_mortgage_interest_indirect", type="money", label="Deductible mortgage interest (see instructions) - (b) Indirect expenses")
    return value(amount, evidence=ev)

@field_rule(target="federal.source_documents.f8829.page_1.field_15", type="money", mode="calculated", provides="real_estate_taxes_direct")
def real_estate_taxes_direct_f8829(context):
    ev = [embedded("Real estate taxes (see instructions)")]
    home_tax = fact(context, "home_real_estate_taxes_paid", type="money", label="Total real estate taxes paid on your home in 2025")
    if home_tax is None or home_tax <= dollars(0):
        return no_value(evidence=ev)
    itemizes = election(context, "elect_to_itemize", label="Do you elect to itemize deductions on Schedule A?")
    itemize_less = fact(context, "elect_to_itemize_less_than_standard_deduction", type="boolean", label="If you elect to itemize deductions even though they are less than your standard deduction, check this box")
    if not (itemizes or itemize_less):
        return no_value(evidence=ev)
    ws_1 = fact(context, "form8829_line11_ws_personal_income_or_sales_taxes", type="money", label="Personal state and local income or general sales taxes (Line 11 Worksheet, line 1)") or dollars(0)
    ws_3 = fact(context, "form8829_line11_ws_other_real_estate_taxes", type="money", label="Other personal real estate taxes (Line 11 Worksheet, line 3)") or dollars(0)
    ws_4 = fact(context, "form8829_line11_ws_personal_property_taxes", type="money", label="Personal property taxes (Line 11 Worksheet, line 4)") or dollars(0)
    ws_5 = ws_1 + home_tax + ws_3 + ws_4
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    is_mfs = status == "married_filing_separately"
    floor_amt = dollars(5000) if is_mfs else dollars(10000)
    cap_amt = dollars(20000) if is_mfs else dollars(40000)
    if ws_5 <= floor_amt:
        return no_value(evidence=ev)
    line_7 = field(context, "federal.source_documents.f8829.page_1.field_9", type="rate")
    if line_7 is None:
        return no_value(evidence=ev)
    ws_6 = round_cents(home_tax * line_7)
    ws_7a = ws_5 - ws_6
    if ws_7a >= cap_amt:
        ws_8 = floor_amt
    else:
        magi_ok = fact(context, "form8829_line11_ws_magi_at_or_below_threshold", type="boolean", label="Would your MAGI on line 4 of the Schedule A SALT Deduction Worksheet be $500,000 or less ($250,000 or less if MFS)?")
        if magi_ok is not False:
            ws_8 = cap_amt
        else:
            ws_8 = fact(context, "form8829_line11_ws_overall_salt_limit", type="money", label="Overall SALT limit from Step 6 of the Line 11 Worksheet Iteration Instructions") or floor_amt
    ws_9 = max(dollars(0), ws_8 - ws_7a)
    ws_10 = min(ws_6, ws_9)
    return value(ws_10, evidence=ev)

@field_rule(target="federal.source_documents.f8829.page_1.field_16", type="money", mode="calculated", provides="real_estate_taxes_indirect")
def real_estate_taxes_indirect_f8829(context):
    ev = [embedded("(b) Indirect expenses")]
    home_tax = fact(context, "home_real_estate_taxes_paid", type="money", label="Total real estate taxes paid on your home in 2025")
    if home_tax is None or home_tax <= dollars(0):
        return no_value(evidence=ev)
    itemizes = election(context, "elect_to_itemize", label="Do you elect to itemize deductions on Schedule A?")
    itemize_less = fact(context, "elect_to_itemize_less_than_standard_deduction", type="boolean", label="If you elect to itemize deductions even though they are less than your standard deduction, check this box")
    if not (itemizes or itemize_less):
        return no_value(evidence=ev)
    ws_1 = fact(context, "form8829_line11_ws_personal_income_or_sales_taxes", type="money", label="Personal state and local income or general sales taxes (Line 11 Worksheet, line 1)") or dollars(0)
    ws_3 = fact(context, "form8829_line11_ws_other_real_estate_taxes", type="money", label="Other personal real estate taxes (Line 11 Worksheet, line 3)") or dollars(0)
    ws_4 = fact(context, "form8829_line11_ws_personal_property_taxes", type="money", label="Personal property taxes (Line 11 Worksheet, line 4)") or dollars(0)
    ws_5 = ws_1 + home_tax + ws_3 + ws_4
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    floor_amt = dollars(5000) if status == "married_filing_separately" else dollars(10000)
    if ws_5 <= floor_amt:
        return value(home_tax, evidence=ev)
    return no_value(evidence=ev)

@field_rule(target="federal.source_documents.f8829.page_1.field_17", type="money", mode="calculated", provides="direct_expenses_sum_lines_9_10_11")
def direct_expenses_sum_lines_9_10_11_f8829(context):
    line_9a = field(context, "federal.source_documents.f8829.page_1.field_11", type="money", blank="zero")
    line_11a = field(context, "federal.source_documents.f8829.page_1.field_15", type="money", blank="zero")
    ev = embedded("Add lines 9, 10, and 11")
    return value(line_9a + line_11a, evidence=[ev])

@field_rule(target="federal.source_documents.f8829.page_1.field_18", type="money", mode="calculated", provides="indirect_expenses_sum_lines_9_10_11")
def indirect_expenses_sum_lines_9_10_11_f8829(context):
    line_9b = field(context, "federal.source_documents.f8829.page_1.field_12", type="money", blank="zero")
    line_10b = field(context, "federal.source_documents.f8829.page_1.field_14", type="money", blank="zero")
    line_11b = field(context, "federal.source_documents.f8829.page_1.field_16", type="money", blank="zero")
    ev = embedded("Add lines 9, 10, and 11")
    return value(line_9b + line_10b + line_11b, evidence=[ev])

@field_rule(target="federal.source_documents.f8829.page_1.field_19", type="money", mode="calculated", provides="indirect_expenses_lines_9_10_11_business_portion")
def indirect_expenses_lines_9_10_11_business_portion_f8829(context):
    line_12b = field(context, "federal.source_documents.f8829.page_1.field_18", type="money", blank="zero")
    line_7 = field(context, "federal.source_documents.f8829.page_1.field_9", type="rate")
    ev = embedded("Multiply line 12, column (b), by line 7 .")
    if line_7 is None or line_12b is None:
        return no_value(evidence=[ev])
    return value(round_cents(line_12b * line_7), evidence=[ev])

@field_rule(target="federal.source_documents.f8829.page_1.field_20", type="money", mode="calculated", provides="total_direct_and_indirect_mortgage_taxes_casualty")
def total_direct_and_indirect_mortgage_taxes_casualty_f8829(context):
    line_12a = field(context, "federal.source_documents.f8829.page_1.field_17", type="money", blank="zero")
    line_13 = field(context, "federal.source_documents.f8829.page_1.field_19", type="money", blank="zero")
    ev = embedded("Add line 12, column (a), and line 13")
    return value(line_12a + line_13, evidence=[ev])

@field_rule(target="federal.source_documents.f8829.page_1.field_21", type="money", mode="calculated", provides="income_limit_after_line_14")
def income_limit_after_line_14_f8829(context):
    line_8 = field(context, "federal.source_documents.f8829.page_1.field_10", type="money")
    line_14 = field(context, "federal.source_documents.f8829.page_1.field_20", type="money", blank="zero")
    ev = embedded("Subtract line 14 from line 8. If zero or less, enter -0-")
    if line_8 is None:
        return no_value(evidence=[ev])
    if line_8 <= line_14:
        return value(dollars(0), evidence=[ev])
    return value(line_8 - line_14, evidence=[ev])

@field_rule(target="federal.source_documents.f8829.page_1.field_22", type="money", mode="user_entry")
def excess_mortgage_interest_direct_f8829(context):
    amount = fact(context, "excess_mortgage_interest_direct", type="money", label="Excess mortgage interest (see instructions) - (a) Direct expenses")
    return value(amount, evidence=[embedded("Excess mortgage interest (see instructions)")])

@field_rule(target="federal.source_documents.f8829.page_1.field_23", type="money", mode="user_entry")
def excess_mortgage_interest_indirect_f8829(context):
    amount = fact(context, "excess_mortgage_interest_indirect", type="money", label="Excess mortgage interest (see instructions) - (b) Indirect expenses")
    return value(amount, evidence=[embedded("Excess mortgage interest (see instructions)")])

@field_rule(target="federal.source_documents.f8829.page_1.field_24", type="money", mode="calculated", provides="excess_real_estate_taxes_direct")
def excess_real_estate_taxes_direct_f8829(context):
    ev = [embedded("Excess real estate taxes (see instructions)")]
    home_tax = fact(context, "home_real_estate_taxes_paid", type="money", label="Total real estate taxes paid on your home in 2025")
    if home_tax is None or home_tax <= dollars(0):
        return no_value(evidence=ev)
    itemizes = election(context, "elect_to_itemize", label="Do you elect to itemize deductions on Schedule A?")
    itemize_less = fact(context, "elect_to_itemize_less_than_standard_deduction", type="boolean", label="If you elect to itemize deductions even though they are less than your standard deduction, check this box")
    if not (itemizes or itemize_less):
        return no_value(evidence=ev)
    line_11a = field(context, "federal.source_documents.f8829.page_1.field_15", type="money")
    if line_11a is None:
        return no_value(evidence=ev)
    line_7 = field(context, "federal.source_documents.f8829.page_1.field_9", type="rate")
    if line_7 is None:
        return no_value(evidence=ev)
    ws_6 = round_cents(home_tax * line_7)
    return value(max(dollars(0), ws_6 - line_11a), evidence=ev)

@field_rule(target="federal.source_documents.f8829.page_1.field_25", type="money", mode="calculated", provides="excess_real_estate_taxes_indirect")
def excess_real_estate_taxes_indirect_f8829(context):
    ev = [embedded("Excess real estate taxes (see instructions)")]
    home_tax = fact(context, "home_real_estate_taxes_paid", type="money", label="Total real estate taxes paid on your home in 2025")
    if home_tax is None or home_tax <= dollars(0):
        return no_value(evidence=ev)
    itemizes = election(context, "elect_to_itemize", label="Do you elect to itemize deductions on Schedule A?")
    itemize_less = fact(context, "elect_to_itemize_less_than_standard_deduction", type="boolean", label="If you elect to itemize deductions even though they are less than your standard deduction, check this box")
    if not (itemizes or itemize_less):
        return value(home_tax, evidence=ev)
    return no_value(evidence=ev)

@field_rule(target="federal.source_documents.f8829.page_1.field_26", type="money", mode="user_entry")
def insurance_direct_f8829(context):
    amount = fact(context, "insurance_direct", type="money", label="Insurance - (a) Direct expenses")
    return value(amount, evidence=[embedded("Insurance")])

@field_rule(target="federal.source_documents.f8829.page_1.field_27", type="money", mode="user_entry")
def insurance_indirect_f8829(context):
    amount = fact(context, "insurance_indirect", type="money", label="Insurance - (b) Indirect expenses")
    return value(amount, evidence=[embedded("Insurance")])

@field_rule(target="federal.source_documents.f8829.page_1.field_28", type="money", mode="user_entry")
def rent_direct_f8829(context):
    amount = fact(context, "rent_direct", type="money", label="Rent - (a) Direct expenses")
    return value(amount, evidence=[embedded("Rent")])

@field_rule(target="federal.source_documents.f8829.page_1.field_29", type="money", mode="user_entry")
def rent_indirect_f8829(context):
    amount = fact(context, "rent_indirect", type="money", label="Rent - (b) Indirect expenses")
    return value(amount, evidence=[embedded("Rent")])

@field_rule(target="federal.source_documents.f8829.page_1.field_30", type="money", mode="user_entry")
def repairs_and_maintenance_direct_f8829(context):
    amount = fact(context, "repairs_and_maintenance_direct", type="money", label="Repairs and maintenance - (a) Direct expenses")
    return value(amount, evidence=[embedded("Repairs and maintenance")])

@field_rule(target="federal.source_documents.f8829.page_1.field_31", type="money", mode="user_entry")
def repairs_and_maintenance_indirect_f8829(context):
    amount = fact(context, "repairs_and_maintenance_indirect", type="money", label="Repairs and maintenance - (b) Indirect expenses")
    return value(amount, evidence=[embedded("Repairs and maintenance")])

@field_rule(target="federal.source_documents.f8829.page_1.field_32", type="money", mode="user_entry")
def utilities_direct_f8829(context):
    amount = fact(context, "utilities_direct", type="money", label="Utilities - (a) Direct expenses")
    return value(amount, evidence=[embedded("21 Utilities 21"), embedded("(a) Direct expenses")])

@field_rule(target="federal.source_documents.f8829.page_1.field_33", type="money", mode="user_entry")
def utilities_indirect_f8829(context):
    amount = fact(context, "utilities_indirect", type="money", label="Utilities - (b) Indirect expenses")
    return value(amount, evidence=[embedded("21 Utilities 21"), embedded("(b) Indirect expenses")])

@field_rule(target="federal.source_documents.f8829.page_1.field_34", type="money", mode="user_entry")
def other_expenses_direct_f8829(context):
    amount = fact(context, "other_expenses_direct", type="money", label="Other expenses (see instructions) - (a) Direct expenses")
    return value(amount, evidence=[embedded("Other expenses (see instructions)"), embedded("(a) Direct expenses")])

@field_rule(target="federal.source_documents.f8829.page_1.field_35", type="money", mode="user_entry")
def other_expenses_indirect_f8829(context):
    amount = fact(context, "other_expenses_indirect", type="money", label="Other expenses (see instructions) - (b) Indirect expenses")
    return value(amount, evidence=[embedded("Other expenses (see instructions)"), embedded("(b) Indirect expenses")])

@field_rule(target="federal.source_documents.f8829.page_1.field_36", type="money", mode="calculated", provides="direct_expenses_sum_lines_16_22")
def direct_expenses_sum_lines_16_22_f8829(context):
    line_16a = field(context, "federal.source_documents.f8829.page_1.field_22", type="money", blank="zero")
    line_17a = field(context, "federal.source_documents.f8829.page_1.field_24", type="money", blank="zero")
    line_18a = field(context, "federal.source_documents.f8829.page_1.field_26", type="money", blank="zero")
    line_19a = field(context, "federal.source_documents.f8829.page_1.field_28", type="money", blank="zero")
    line_20a = field(context, "federal.source_documents.f8829.page_1.field_30", type="money", blank="zero")
    line_21a = field(context, "federal.source_documents.f8829.page_1.field_32", type="money", blank="zero")
    line_22a = field(context, "federal.source_documents.f8829.page_1.field_34", type="money", blank="zero")
    ev1 = embedded("Add lines 16 through 22")
    ev2 = embedded("(a) Direct expenses")
    return value(line_16a + line_17a + line_18a + line_19a + line_20a + line_21a + line_22a, evidence=[ev1, ev2])

@field_rule(target="federal.source_documents.f8829.page_1.field_37", type="money", mode="calculated", provides="indirect_expenses_sum_lines_16_22")
def indirect_expenses_sum_lines_16_22_f8829(context):
    line_16b = field(context, "federal.source_documents.f8829.page_1.field_23", type="money", blank="zero")
    line_17b = field(context, "federal.source_documents.f8829.page_1.field_25", type="money", blank="zero")
    line_18b = field(context, "federal.source_documents.f8829.page_1.field_27", type="money", blank="zero")
    line_19b = field(context, "federal.source_documents.f8829.page_1.field_29", type="money", blank="zero")
    line_20b = field(context, "federal.source_documents.f8829.page_1.field_31", type="money", blank="zero")
    line_21b = field(context, "federal.source_documents.f8829.page_1.field_33", type="money", blank="zero")
    line_22b = field(context, "federal.source_documents.f8829.page_1.field_35", type="money", blank="zero")
    ev1 = embedded("Add lines 16 through 22")
    ev2 = embedded("(b) Indirect expenses")
    return value(line_16b + line_17b + line_18b + line_19b + line_20b + line_21b + line_22b, evidence=[ev1, ev2])

@field_rule(target="federal.source_documents.f8829.page_1.field_38", type="money", mode="calculated", provides="indirect_expenses_lines_16_22_business_portion")
def indirect_expenses_lines_16_22_business_portion_f8829(context):
    line_23b = field(context, "federal.source_documents.f8829.page_1.field_37", type="money", blank="zero")
    line_7 = field(context, "federal.source_documents.f8829.page_1.field_9", type="rate")
    ev = embedded("Multiply line 23, column (b), by line 7")
    if line_7 is None or line_23b is None:
        return no_value(evidence=[ev])
    return value(round_cents(line_23b * line_7), evidence=[ev])

@field_rule(target="federal.source_documents.f8829.page_1.field_39", type="money", mode="user_entry")
def prior_year_operating_expenses_carryover_f8829(context):
    amount = fact(context, "prior_year_operating_expenses_carryover", type="money", label="Carryover of prior year operating expenses (see instructions)")
    return value(amount, evidence=[embedded("Carryover of prior year operating expenses (see instructions)")])

@field_rule(target="federal.source_documents.f8829.page_1.field_40", type="money", mode="calculated", provides="total_operating_expenses")
def total_operating_expenses_f8829(context):
    line_23a = field(context, "federal.source_documents.f8829.page_1.field_36", type="money", blank="zero")
    line_24 = field(context, "federal.source_documents.f8829.page_1.field_38", type="money", blank="zero")
    line_25 = field(context, "federal.source_documents.f8829.page_1.field_39", type="money", blank="zero")
    ev = embedded("26 Add line 23, column (a), line 24, and line 25")
    return value(line_23a + line_24 + line_25, evidence=[ev])

@field_rule(target="federal.source_documents.f8829.page_1.field_41", type="money", mode="calculated", provides="allowable_operating_expenses")
def allowable_operating_expenses_f8829(context):
    line_15 = field(context, "federal.source_documents.f8829.page_1.field_21", type="money")
    line_26 = field(context, "federal.source_documents.f8829.page_1.field_40", type="money")
    ev = embedded("27 Allowable operating expenses. Enter the smaller of line 15 or line 26")
    if line_15 is None or line_26 is None:
        return no_value(evidence=[ev])
    return value(min(line_15, line_26), evidence=[ev])

@field_rule(target="federal.source_documents.f8829.page_1.field_42", type="money", mode="calculated", provides="limit_on_excess_casualty_losses_and_depreciation")
def limit_on_excess_casualty_losses_and_depreciation_f8829(context):
    line_15 = field(context, "federal.source_documents.f8829.page_1.field_21", type="money")
    line_27 = field(context, "federal.source_documents.f8829.page_1.field_41", type="money")
    ev = embedded("28 Limit on excess casualty losses and depreciation. Subtract line 27 from line 15")
    if line_15 is None or line_27 is None:
        return no_value(evidence=[ev])
    return value(line_15 - line_27, evidence=[ev])

@field_rule(target="federal.source_documents.f8829.page_1.field_43", type="money", mode="user_entry")
def excess_casualty_losses_f8829(context):
    amount = fact(context, "excess_casualty_losses", type="money", label="Excess casualty losses (see instructions)")
    return value(amount, evidence=[embedded("29 Excess casualty losses (see instructions)")])

@field_rule(target="federal.source_documents.f8829.page_1.field_44", type="money", mode="calculated", provides="home_depreciation")
def home_depreciation_f8829(context):
    line_42 = field(context, "federal.source_documents.f8829.page_1.field_56", type="money")
    ev = embedded("30 Depreciation of your home from line 42 below")
    if line_42 is None:
        return no_value(evidence=[ev])
    return value(line_42, evidence=[ev])

@field_rule(target="federal.source_documents.f8829.page_1.field_45", type="money", mode="user_entry")
def prior_year_excess_casualty_losses_and_depreciation_carryover_f8829(context):
    amount = fact(context, "prior_year_excess_casualty_losses_and_depreciation_carryover", type="money", label="Carryover of prior year excess casualty losses and depreciation (see instructions)")
    return value(amount, evidence=[embedded("31 Carryover of prior year excess casualty losses and depreciation (see instructions)")])

@field_rule(target="federal.source_documents.f8829.page_1.field_46", type="money", mode="calculated", provides="total_excess_casualty_losses_and_depreciation")
def total_excess_casualty_losses_and_depreciation_f8829(context):
    line_29 = field(context, "federal.source_documents.f8829.page_1.field_43", type="money", blank="zero")
    line_30 = field(context, "federal.source_documents.f8829.page_1.field_44", type="money", blank="zero")
    line_31 = field(context, "federal.source_documents.f8829.page_1.field_45", type="money", blank="zero")
    ev = embedded("32 Add lines 29 through 31")
    return value(line_29 + line_30 + line_31, evidence=[ev])

@field_rule(target="federal.source_documents.f8829.page_1.field_47", type="money", mode="calculated", provides="allowable_excess_casualty_losses_and_depreciation")
def allowable_excess_casualty_losses_and_depreciation_f8829(context):
    line_28 = field(context, "federal.source_documents.f8829.page_1.field_42", type="money")
    line_32 = field(context, "federal.source_documents.f8829.page_1.field_46", type="money")
    ev = embedded("33 Allowable excess casualty losses and depreciation. Enter the smaller of line 28 or line 32")
    if line_28 is None or line_32 is None:
        return no_value(evidence=[ev])
    return value(min(line_28, line_32), evidence=[ev])

@field_rule(target="federal.source_documents.f8829.page_1.field_48", type="money", mode="calculated", provides="total_allowable_home_expenses")
def total_allowable_home_expenses_f8829(context):
    line_14 = field(context, "federal.source_documents.f8829.page_1.field_20", type="money", blank="zero")
    line_27 = field(context, "federal.source_documents.f8829.page_1.field_41", type="money", blank="zero")
    line_33 = field(context, "federal.source_documents.f8829.page_1.field_47", type="money", blank="zero")
    ev = embedded("34 Add lines 14, 27, and 33")
    return value(line_14 + line_27 + line_33, evidence=[ev])

@field_rule(target="federal.source_documents.f8829.page_1.field_49", type="money", mode="calculated", provides="casualty_loss_portion")
def casualty_loss_portion_f8829(context):
    line_9a = field(context, "federal.source_documents.f8829.page_1.field_11", type="money", blank="zero")
    line_9b = field(context, "federal.source_documents.f8829.page_1.field_12", type="money", blank="zero")
    line_7 = field(context, "federal.source_documents.f8829.page_1.field_9", type="rate")
    line_29 = field(context, "federal.source_documents.f8829.page_1.field_43", type="money", blank="zero")
    line_31 = field(context, "federal.source_documents.f8829.page_1.field_45", type="money", blank="zero")
    line_33 = field(context, "federal.source_documents.f8829.page_1.field_47", type="money", blank="zero")
    ev = embedded("35 Casualty loss portion, if any, from lines 14 and 33. Carry amount to Form 4684. See instructions")
    indirect_casualty = round_cents(line_9b * line_7) if line_7 is not None else dollars(0)
    casualty_14 = line_9a + indirect_casualty
    prior_casualty = dollars(0)
    if line_31 > dollars(0):
        raw_prior = fact(
            context,
            "prior_year_excess_casualty_loss_carryover",
            type="money",
            label="Portion of line 31 carryover attributable to prior-year excess casualty losses",
        ) or dollars(0)
        prior_casualty = min(line_31, max(dollars(0), raw_prior))
    casualty_33 = min(line_29 + prior_casualty, line_33)
    return value(casualty_14 + casualty_33, evidence=[ev])

@field_rule(target="federal.source_documents.f8829.page_1.field_50", type="money", mode="calculated", provides="allowable_expenses_for_business_use_of_home")
def allowable_expenses_for_business_use_of_home_f8829(context):
    line_34 = field(context, "federal.source_documents.f8829.page_1.field_48", type="money")
    line_35 = field(context, "federal.source_documents.f8829.page_1.field_49", type="money", blank="zero")
    ev = embedded("Allowable expenses for business use of your home. Subtract line 35 from line 34. Enter here")
    if line_34 is None:
        return no_value(evidence=[ev])
    return value(line_34 - line_35, evidence=[ev])

@field_rule(target="federal.source_documents.f8829.page_1.field_51", type="money", mode="user_entry")
def home_basis_or_fair_market_value_f8829(context):
    amount = fact(
        context,
        "home_basis_or_fair_market_value",
        type="money",
        label="Enter the smaller of your home’s adjusted basis or its fair market value. See instructions",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "Enter the smaller of your home’s adjusted basis or its fair market value. See instructions"
            )
        ],
    )


@field_rule(target="federal.source_documents.f8829.page_1.field_52", type="money", mode="user_entry")
def land_value_included_in_home_basis_f8829(context):
    amount = fact(
        context,
        "land_value_included_in_home_basis",
        type="money",
        label="Value of land included on line 37",
    )
    return value(
        amount, evidence=[embedded("Value of land included on line 37 .")]
    )


@field_rule(target="federal.source_documents.f8829.page_1.field_53", type="money", mode="calculated", provides="building_basis")
def building_basis_f8829(context):
    line_37 = field(
        context, "federal.source_documents.f8829.page_1.field_51", type="money"
    )
    line_38 = field(
        context,
        "federal.source_documents.f8829.page_1.field_52",
        type="money",
        blank="zero",
    )
    ev = embedded("Basis of building. Subtract line 38 from line 37")
    if line_37 is None:
        return no_value(evidence=[ev])
    return value(max(dollars(0), line_37 - line_38), evidence=[ev])


@field_rule(target="federal.source_documents.f8829.page_1.field_54", type="money", mode="calculated", provides="business_basis_of_building")
def business_basis_of_building_f8829(context):
    line_39 = field(
        context, "federal.source_documents.f8829.page_1.field_53", type="money"
    )
    line_7 = field(
        context, "federal.source_documents.f8829.page_1.field_9", type="rate"
    )
    ev = embedded("Business basis of building. Multiply line 39 by line 7 .")
    if line_39 is None or line_7 is None:
        return no_value(evidence=[ev])
    return value(round_cents(line_39 * line_7), evidence=[ev])

@field_rule(target="federal.source_documents.f8829.page_1.field_55", type="rate", mode="calculated", provides="home_depreciation_percentage")
def home_depreciation_percentage_f8829(context):
    ev_form = embedded("41 Depreciation percentage (see instructions) 41 %")
    ev_ten = embedded("Add lines 9, 10, and 11")
    ev_inst = instruction("federal.source_documents.i8829.section_0030", "THEN enter the following\npercentage on line 41...")
    ev_simplified = instruction("federal.source_documents.i8829.section_0030", "Simplified method used for 2024. If you used the simplified\nmethod for 2024, use the preceding table to find the percentage\nto enter.")
    line_40 = field(context, "federal.source_documents.f8829.page_1.field_54", type="money")
    if line_40 is None or line_40 <= dollars(0):
        return no_value(evidence=[ev_form])
    period = choice(
        context,
        "federal.form8829.first_used_period",
        label="When did you first use your home for business?",
        description="Month in 2025, or the earlier period, when you first used your home for business",
        options={
            "january_2025": "January 2025",
            "february_2025": "February 2025",
            "march_2025": "March 2025",
            "april_2025": "April 2025",
            "may_2025": "May 2025",
            "june_2025": "June 2025",
            "july_2025": "July 2025",
            "august_2025": "August 2025",
            "september_2025": "September 2025",
            "october_2025": "October 2025",
            "november_2025": "November 2025",
            "december_2025": "December 2025",
            "after_1993_05_12_and_before_2025": "After May 12, 1993, and before 2025",
            "after_1993_05_12_and_before_1994_with_binding_contract": "After May 12, 1993, and before 1994, with construction started or binding contract before May 13, 1993",
            "after_1993_05_12_and_stopped_before_year_end": "After May 12, 1993, and stopped business use before the end of the year",
            "after_1986_and_before_1993_05_13": "After 1986 and before May 13, 1993",
            "before_1987": "Before 1987",
        },
    )
    if period is None:
        return no_value(evidence=[ev_form, ev_inst])
    cell_text = lookup(context, "federal.form8829.line41_depreciation_percentage", keys=[period], type="text", column="percentage")
    if cell_text is None:
        return no_value(evidence=[ev_form, ev_inst])
    if "Pub" in cell_text:
        ev_pub = instruction("federal.source_documents.i8829.section_0030", "the percentage given in\nPub. 946.")
        ev_pub534 = instruction("federal.source_documents.i8829.section_0030", "Pub. 534, Depreciating Property\nPlaced in Service Before 1987.")
        pct = fact(
            context,
            "home_depreciation_percentage_from_publication",
            type="rate",
            label="Home depreciation percentage from IRS publication",
            description="Depreciation percentage for your home figured using IRS Pub. 946 (or Pub. 534, Depreciating Property Placed in Service Before 1987, if first used before 1987)",
        )
        if pct is None:
            return no_value(evidence=[ev_form, ev_inst, ev_pub, ev_pub534])
        return value(pct, evidence=[ev_form, ev_inst, ev_pub, ev_pub534])
    result = None
    for d1 in range(10):
        for d2 in range(10):
            for d3 in range(10):
                for d4 in range(10):
                    candidate = digit(d1, 1, 1) + "." + digit(d2, 1, 1) + digit(d3, 1, 1) + digit(d4, 1, 1) + "%"
                    if candidate in cell_text:
                        result = (d1 + d2 / 10 + d3 / 10 / 10 + d4 / 10 / 10 / 10) / 10 / 10
    if result is None:
        return no_value(evidence=[ev_form, ev_inst, ev_ten])
    return value(result, evidence=[ev_form, ev_inst, ev_simplified, ev_ten])

@field_rule(target="federal.source_documents.f8829.page_1.field_56", type="money", mode="calculated", provides="allowable_depreciation_of_home")
def allowable_depreciation_of_home_f8829(context):
    ev_form = embedded("Depreciation allowable (see instructions). Multiply line 40 by line 41. Enter here and on line 30 above")
    ev_ten = embedded("Add lines 9, 10, and 11")
    ev_no_additions = instruction("federal.source_documents.i8829.section_0031", "If no additions and improvements were placed in service after\nyou began using your home for business, multiply line 40 by the\npercentage on line 41.")
    ev_total = instruction("federal.source_documents.i8829.section_0031", "Attach a statement showing your computation and include the\namount you figured in the total for line 42.")
    ev_month_table = instruction("federal.source_documents.i8829.section_0030", "THEN enter the following\npercentage on line 41...")

    line_40 = field(context, "federal.source_documents.f8829.page_1.field_54", type="money")
    line_41 = field(context, "federal.source_documents.f8829.page_1.field_55", type="rate")
    has_base = line_40 is not None and line_41 is not None
    base = line_40 * line_41 if has_base else dollars(0)

    condition = choice(
        context,
        "us.fed.form8829.additions_placed_in_service_condition",
        label="When were home additions or improvements placed in service?",
        description="Additions and improvements used at least partly for business that were placed in service after you began using your home for business",
        options={
            "none": "No additions or improvements placed in service after business use began",
            "during_2025_after_business_use_began": "During 2025, after business use began",
            "after_1993_05_12_and_before_2025": "After May 12, 1993, and before 2025",
            "after_1993_05_12_and_before_1994_with_binding_contract_or_construction_before_1993_05_13": "After May 12, 1993, and before 1994, with construction started or binding contract before May 13, 1993",
            "after_1993_05_12_stopped_business_use_before_end_of_year": "After May 12, 1993, and you stopped business use before the end of the year",
            "after_1986_and_before_1993_05_13": "After 1986 and before May 13, 1993",
            "before_1987": "Before 1987",
        },
    )

    additions = dollars(0)
    has_additions = False
    rate_text = None
    if condition is not None and condition != "none":
        cell = lookup(context, "federal.form8829.line42_additions_improvements_depreciation", keys=[condition], type="text", column="depreciation_rate_or_reference")
        if cell is not None:
            if condition == "during_2025_after_business_use_began":
                month = choice(
                    context,
                    "federal.form8829.additions_placed_in_service_month",
                    label="Month in 2025 the additions or improvements were placed in service",
                    options={
                        "january_2025": "January 2025",
                        "february_2025": "February 2025",
                        "march_2025": "March 2025",
                        "april_2025": "April 2025",
                        "may_2025": "May 2025",
                        "june_2025": "June 2025",
                        "july_2025": "July 2025",
                        "august_2025": "August 2025",
                        "september_2025": "September 2025",
                        "october_2025": "October 2025",
                        "november_2025": "November 2025",
                        "december_2025": "December 2025",
                    },
                )
                if month is not None:
                    rate_text = lookup(context, "federal.form8829.line41_depreciation_percentage", keys=[month], type="text", column="percentage")
            elif "Pub" in cell:
                amount = fact(
                    context,
                    "additions_and_improvements_depreciation_from_publication",
                    type="money",
                    label="Depreciation on additions and improvements (from IRS Pub. 946 or Pub. 534)",
                    description="Depreciation allowed on the business part of additions and improvements, figured using IRS Pub. 946 or Pub. 534 (an external publication)",
                )
                if amount is not None:
                    additions = amount
                    has_additions = True
            else:
                rate_text = cell

    if rate_text is not None:
        rate = None
        for d1 in range(10):
            for d2 in range(10):
                for d3 in range(10):
                    for d4 in range(10):
                        candidate = digit(d1, 1, 1) + "." + digit(d2, 1, 1) + digit(d3, 1, 1) + digit(d4, 1, 1) + "%"
                        if candidate in rate_text:
                            rate = (d1 + d2 / 10 + d3 / 10 / 10 + d4 / 10 / 10 / 10) / 10 / 10
        if rate is not None:
            basis = fact(
                context,
                "additions_and_improvements_business_basis",
                type="money",
                label="Business part of cost or other basis of additions and improvements",
                description="Business part of the cost or other basis of additions and improvements placed in service after you began using your home for business",
            )
            if basis is not None:
                additions = basis * rate
                has_additions = True

    if not has_base and not has_additions:
        return no_value(evidence=[ev_form, ev_no_additions])
    return value(round_cents(base + additions), evidence=[ev_form, ev_no_additions, ev_total, ev_month_table, ev_ten])

@field_rule(target="federal.source_documents.f8829.page_1.field_57", type="money", mode="calculated", provides="unallowed_operating_expenses_carryover")
def unallowed_operating_expenses_carryover_f8829(context):
    line_26 = field(context, "federal.source_documents.f8829.page_1.field_40", type="money")
    line_27 = field(context, "federal.source_documents.f8829.page_1.field_41", type="money")
    emb = embedded("Operating expenses. Subtract line 27 from line 26. If less than zero, enter -0-")
    inst = instruction("federal.source_documents.i8829.section_0033", "Figure the amount of operating expenses you can carry over to\n2026 by subtracting line 27 from line 26.")
    if line_26 is None or line_27 is None:
        return no_value(evidence=[emb, inst])
    if line_26 <= line_27:
        return value(dollars(0), evidence=[emb, inst])
    return value(line_26 - line_27, evidence=[emb, inst])

@field_rule(target="federal.source_documents.f8829.page_1.field_58", type="money", mode="calculated", provides="unallowed_excess_casualty_losses_and_depreciation_carryover")
def unallowed_excess_casualty_losses_and_depreciation_carryover_f8829(context):
    line_32 = field(context, "federal.source_documents.f8829.page_1.field_46", type="money")
    line_33 = field(context, "federal.source_documents.f8829.page_1.field_47", type="money")
    emb = embedded("Excess casualty losses and depreciation. Subtract line 33 from line 32. If less than zero, enter -0-")
    inst = instruction("federal.source_documents.i8829.section_0034", "Figure the amount of excess casualty losses and depreciation\nyou can carry over to 2026 by subtracting line 33 from line 32.")
    if line_32 is None or line_33 is None:
        return no_value(evidence=[emb, inst])
    if line_32 <= line_33:
        return value(dollars(0), evidence=[emb, inst])
    return value(line_32 - line_33, evidence=[emb, inst])
