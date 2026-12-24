@field_rule(target="federal.source_documents.f1040sse.page_1.field_1", type="text", mode="user_entry")
def schedule_se_person_name(context):
    name = fact(context, "taxpayer_name", type="text", label="Name of person with self-employment income", description="Name as shown on Form 1040, 1040-SR, 1040-SS, or 1040-NR. On a joint return, use the name of the spouse with self-employment income.")
    return value(name, evidence=[
        embedded("Name of person with self-employment income (as shown on Form 1040, 1040-SR, 1040-SS, or 1040-NR)"),
        instruction("federal.source_documents.i1040sse.section_0010", "Show the name of the spouse with self-employment income on\nSchedule SE."),
    ])


@field_rule(target="federal.source_documents.f1040sse.page_1.field_2", type="text", mode="user_entry")
def schedule_se_person_ssn(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Social security number of the person with self-employment income")
    return value(ssn, evidence=[embedded("Social security number of person"), embedded("with self-employment income")])


@field_rule(target="federal.source_documents.f1040sse.page_1.field_3", type="boolean", mode="user_entry")
def schedule_se_minister_form_4361_other_earnings(context):
    flag = fact(context, "minister_form_4361_other_se_income_flag", type="boolean", label="Minister with approved Form 4361 who had $400 or more of other self-employment earnings?", description="Check if you are a minister, member of a religious order, or Christian Science practitioner, you filed Form 4361, but you had $400 or more of other net earnings from self-employment.")
    return value(flag, evidence=[
        embedded("If you are a minister, member of a religious order, or Christian Science practitioner and you filed Form 4361, but you had"),
        embedded("$400 or more of other net earnings from self-employment, check here and continue with Part I"),
        instruction("federal.source_documents.i1040sse.section_0007", "However, if you had other earnings of $400 or more\nsubject to SE tax, see line A at the top of Schedule SE."),
    ])


@field_rule(target="federal.source_documents.f1040sse.page_1.field_4", type="money", mode="calculated", provides="net_farm_profit_loss")
def schedule_se_line_1a_net_farm_profit(context):
    skip_note = embedded("Skip lines 1a and 1b if you use the farm optional method in Part II. See instructions.")
    line_note = embedded("1 a Net farm profit or (loss) from Schedule F, line 34, and farm partnerships, Schedule K-1 (Form 1065),")
    k1_note = instruction("federal.source_documents.i1040sse.section_0016", "If you were a general or limited partner in a partnership, include on\nline 1a or line 2, whichever applies, the amount of net earnings from\nself-employment from box 14, code A, of Schedule K-1 (Form 1065).")
    use_farm_optional = election(context, "elect_farm_optional_method", label="Use the farm optional method (Schedule SE, Part II)?", description="Elect to figure net farm earnings using the farm optional method on Schedule SE, line 15.")
    if use_farm_optional:
        line_15 = field(context, "federal.source_documents.f1040sse.page_2.field_2", type="money")
        if line_15 is not None:
            return no_value(evidence=[skip_note])
    schedule_f = semantic_value(context, "net_farm_profit_or_loss", type="money")
    k1_farm = fact(context, "farm_partnership_se_earnings_k1_box_14_code_a", type="money", label="Farm partnership net earnings from self-employment, Schedule K-1 (Form 1065), box 14, code A", description="From external Schedule K-1 (Form 1065), box 14, code A, for farm partnerships. General partners: reduce by the expenses described in the Schedule K-1 instructions. Limited partners: include only guaranteed payments for services. Enter losses as negative amounts.")
    if schedule_f is None and k1_farm is None:
        return no_value(evidence=[line_note, k1_note])
    total = dollars(0)
    if schedule_f is not None:
        total = total + schedule_f
    if k1_farm is not None:
        total = total + k1_farm
    return value(total, evidence=[
        line_note,
        embedded("box 14, code A"),
        k1_note,
        instruction("federal.source_documents.i1040sse.section_0016", "General partners should reduce this amount by certain expenses before\nentering it on Schedule SE."),
    ])


@field_rule(target="federal.source_documents.f1040sse.page_1.field_5", type="money", mode="user_entry")
def schedule_se_line_1b_crp_payments(context):
    skip_note = embedded("Skip lines 1a and 1b if you use the farm optional method in Part II. See instructions.")
    crp_rule = instruction("federal.source_documents.i1040sse.section_0015", "If you were receiving social security retirement or social security disability\nbenefits at the time you received your Conservation Reserve Program\n(CRP) payment(s), enter the amount of your taxable CRP payment(s) on\nline 1b.")
    use_farm_optional = election(context, "elect_farm_optional_method", label="Use the farm optional method (Schedule SE, Part II)?", description="Elect to figure net farm earnings using the farm optional method on Schedule SE, line 15.")
    if use_farm_optional:
        line_15 = field(context, "federal.source_documents.f1040sse.page_2.field_2", type="money")
        if line_15 is not None:
            return no_value(evidence=[skip_note])
    receiving_ss = fact(context, "received_social_security_retirement_or_disability_benefits", type="boolean", label="Were you receiving social security retirement or disability benefits when you received Conservation Reserve Program payments?")
    if not receiving_ss:
        return no_value(evidence=[crp_rule])
    crp = fact(context, "conservation_reserve_program_payments", type="money", label="Taxable Conservation Reserve Program (CRP) payments", description="CRP payments included on Schedule F, line 4b, or listed on Schedule K-1 (Form 1065), box 20, code AQ. Enter as a positive amount.")
    return value(crp, evidence=[
        embedded("b If you received social security retirement or disability benefits, enter the amount of Conservation Reserve"),
        embedded("Program payments included on Schedule F, line 4b, or listed on Schedule K-1 (Form 1065), box 20, code AQ"),
        crp_rule,
        instruction("federal.source_documents.i1040sse.section_0016", "Payments you receive from the CRP if you are receiving social\nsecurity benefits for retirement or disability. Deduct these payments on\nline 1b of Schedule SE."),
    ])

@field_rule(target='federal.source_documents.f1040sse.page_1.field_6', type='money', mode='calculated', provides='net_nonfarm_profit_loss')
def schedule_se_line_2_net_nonfarm_profit(context):
    line_note = embedded('Net profit or (loss) from Schedule C, line 31; and Schedule K-1 (Form 1065), box 14, code A (other than')
    optional_note = instruction('federal.source_documents.i1040sse.section_0017', 'Under this method, report in Part II, line 17, two-thirds of your gross')
    use_nonfarm_optional = election(context, 'elect_nonfarm_optional_method', label='Use the nonfarm optional method (Schedule SE, Part II, line 17)?', description='Elect to figure net nonfarm earnings using the nonfarm optional method on Schedule SE, line 17.')
    if use_nonfarm_optional:
        line_17 = field(context, 'federal.source_documents.f1040sse.page_2.field_4', type='money')
        if line_17 is not None:
            return no_value(evidence=[optional_note, embedded('If you elect one or both of the optional methods, enter the total of lines 15 and 17 here')])
    statutory = fact(context, 'statutory_employee', type='boolean', label='Was your Schedule C income reported on Form W-2 with the "Statutory employee" box checked?')
    schedule_c = semantic_value(context, 'net_profit_or_loss', type='money')
    k1_nonfarm = fact(context, 'nonfarm_partnership_se_earnings_k1_box_14_code_a', type='money', label='Nonfarm partnership net earnings from self-employment, Schedule K-1 (Form 1065), box 14, code A', description='From external Schedule K-1 (Form 1065), box 14, code A, other than farm partnerships. General partners: reduce by the expenses described in the Schedule K-1 instructions. Limited partners: include only guaranteed payments for services. Enter losses as negative amounts.')
    minister = fact(context, 'minister_religious_order_se_earnings', type='money', label='Salaries and other income for services as a minister, member of a religious order, or Christian Science practitioner subject to SE tax', description='Do not include church employee income reported on line 5a or retirement benefits from a church plan.')
    housing = fact(context, 'minister_housing_allowance_or_rental_value', type='money', label='Rental value of a home or housing allowance (including utilities) furnished to you as a minister', description='Do not include amounts furnished after retirement.')
    meals = fact(context, 'minister_meals_and_lodging_value', type='money', label="Value of meals and lodging provided to you, your spouse, and dependents for your employer's convenience (ministers)")
    minister_expenses = fact(context, 'minister_unreimbursed_church_employee_expenses', type='money', label='Allowable unreimbursed business expenses you incurred as a minister employed by a church', description='Enter as a positive amount; attach an explanation.')
    foreign_gov = fact(context, 'us_citizen_foreign_government_employee_income', type='money', label='Income as a U.S. citizen employed by a foreign government or international organization for services in the U.S. or its territories')
    found = False
    total = dollars(0)
    if schedule_c is not None and (not statutory):
        total = total + schedule_c
        found = True
    if k1_nonfarm is not None:
        total = total + k1_nonfarm
        found = True
    if minister is not None:
        total = total + minister
        found = True
    if housing is not None:
        total = total + housing
        found = True
    if meals is not None:
        total = total + meals
        found = True
    if foreign_gov is not None:
        total = total + foreign_gov
        found = True
    if minister_expenses is not None:
        total = total - minister_expenses
        found = True
    evidence = [line_note, instruction('federal.source_documents.i1040sse.section_0016', 'If you were a statutory employee, don’t include the net profit or (loss)'), instruction('federal.source_documents.i1040sse.section_0016', 'self-employment from box 14, code A, of Schedule K-1 (Form 1065).'), instruction('federal.source_documents.i1040sse.section_0007', 'If you must pay SE tax, include this income on Schedule SE, line 2.'), instruction('federal.source_documents.i1040sse.section_0007', '• The rental value of a home or an allowance for a home furnished to'), instruction('federal.source_documents.i1040sse.section_0007', '• The value of meals and lodging provided to you, your spouse, and'), instruction('federal.source_documents.i1040sse.section_0007', 'tax, subtract on line 2 the allowable expenses from your self-employment'), instruction('federal.source_documents.i1040sse.section_0007', 'Islands. Report income from this employment on Schedule SE, line 2.')]
    if not found:
        return no_value(evidence=[line_note, instruction('federal.source_documents.i1040sse.section_0016', 'If you were a statutory employee, don’t include the net profit or (loss)'), instruction('federal.source_documents.i1040sse.section_0016', 'self-employment from box 14, code A, of Schedule K-1 (Form 1065).'), instruction('federal.source_documents.i1040sse.section_0007', 'If you must pay SE tax, include this income on Schedule SE, line 2.'), instruction('federal.source_documents.i1040sse.section_0007', '• The rental value of a home or an allowance for a home furnished to'), instruction('federal.source_documents.i1040sse.section_0007', '• The value of meals and lodging provided to you, your spouse, and'), instruction('federal.source_documents.i1040sse.section_0007', 'tax, subtract on line 2 the allowable expenses from your self-employment'), instruction('federal.source_documents.i1040sse.section_0007', 'Islands. Report income from this employment on Schedule SE, line 2.')])
    return value(total, evidence=[line_note, instruction('federal.source_documents.i1040sse.section_0016', 'If you were a statutory employee, don’t include the net profit or (loss)'), instruction('federal.source_documents.i1040sse.section_0016', 'self-employment from box 14, code A, of Schedule K-1 (Form 1065).'), instruction('federal.source_documents.i1040sse.section_0007', 'If you must pay SE tax, include this income on Schedule SE, line 2.'), instruction('federal.source_documents.i1040sse.section_0007', '• The rental value of a home or an allowance for a home furnished to'), instruction('federal.source_documents.i1040sse.section_0007', '• The value of meals and lodging provided to you, your spouse, and'), instruction('federal.source_documents.i1040sse.section_0007', 'tax, subtract on line 2 the allowable expenses from your self-employment'), instruction('federal.source_documents.i1040sse.section_0007', 'Islands. Report income from this employment on Schedule SE, line 2.')])

@field_rule(target='federal.source_documents.f1040sse.page_1.field_7', type='money', mode='calculated', provides='net_earnings_from_self_employment_before_adjustments')
def schedule_se_line_3_combined(context):
    line_1a = field(context, 'federal.source_documents.f1040sse.page_1.field_4', type='money')
    line_1b = field(context, 'federal.source_documents.f1040sse.page_1.field_5', type='money')
    line_2 = field(context, 'federal.source_documents.f1040sse.page_1.field_6', type='money')
    ch11 = fact(context, 'chapter_11_bankruptcy_se_net_profit_or_loss', type='money', label='Chapter 11 bankruptcy net profit or (loss) from self-employment', description="Net profit or loss from self-employment included on the bankruptcy estate's Form 1041 while you were a chapter 11 debtor. Enter losses as negative amounts.")
    community_spouse = fact(context, 'community_income_taxed_to_spouse', type='money', label='Community income taxed to spouse (net profit or loss allocated to your spouse from the business you carried on)', description='Only if you are the spouse who carried on the business. Enter losses as negative amounts.')
    notary = fact(context, 'exempt_notary_net_profit', type='money', label='Net profit as a notary public included on Schedule C (exempt from SE tax)')
    exempt_community = fact(context, 'exempt_community_income_allocated', type='money', label='Exempt community income allocated to you from a business your spouse carried on', description='Net profit or (loss) from Schedule C or F allocated to you as community income that you included on line 1a or 2. Enter losses as negative amounts.')
    evidence = [embedded('Combine lines 1a, 1b, and 2'), instruction('federal.source_documents.i1040sse.section_0008', 'Enter on the dotted line to the left of Schedule SE, line 3, “Chap. 11'), instruction('federal.source_documents.i1040sse.section_0011', 'lines 1a, 1b, and 2. Enter the result on line 3.'), instruction('federal.source_documents.i1040sse.section_0011', '• If the allocated amount is a net profit, subtract it from the total of lines'), instruction('federal.source_documents.i1040sse.section_0016', 'Schedule SE, line 3. Subtract that amount from the total of lines 1a, 1b,')]
    found = False
    total = dollars(0)
    if line_1a is not None:
        total = total + line_1a
        found = True
    if line_1b is not None:
        total = total - line_1b
        found = True
    if line_2 is not None:
        total = total + line_2
        found = True
    if ch11 is not None:
        total = total + ch11
        found = True
    if community_spouse is not None:
        total = total + community_spouse
        found = True
    if notary is not None:
        total = total - notary
        found = True
    if exempt_community is not None:
        total = total - exempt_community
        found = True
    if not found:
        return no_value(evidence=[embedded('Combine lines 1a, 1b, and 2'), instruction('federal.source_documents.i1040sse.section_0008', 'Enter on the dotted line to the left of Schedule SE, line 3, “Chap. 11'), instruction('federal.source_documents.i1040sse.section_0011', 'lines 1a, 1b, and 2. Enter the result on line 3.'), instruction('federal.source_documents.i1040sse.section_0011', '• If the allocated amount is a net profit, subtract it from the total of lines'), instruction('federal.source_documents.i1040sse.section_0016', 'Schedule SE, line 3. Subtract that amount from the total of lines 1a, 1b,')])
    return value(total, evidence=[embedded('Combine lines 1a, 1b, and 2'), instruction('federal.source_documents.i1040sse.section_0008', 'Enter on the dotted line to the left of Schedule SE, line 3, “Chap. 11'), instruction('federal.source_documents.i1040sse.section_0011', 'lines 1a, 1b, and 2. Enter the result on line 3.'), instruction('federal.source_documents.i1040sse.section_0011', '• If the allocated amount is a net profit, subtract it from the total of lines'), instruction('federal.source_documents.i1040sse.section_0016', 'Schedule SE, line 3. Subtract that amount from the total of lines 1a, 1b,')])

@field_rule(target='federal.source_documents.f1040sse.page_1.field_8', type='money', mode='calculated', provides='self_employment_income_regular_method')
def schedule_se_line_4a_regular_method(context):
    line_3 = field(context, 'federal.source_documents.f1040sse.page_1.field_7', type='money')
    note = embedded('If line 3 is more than zero, multiply line 3 by 92.35% (0.9235). Otherwise, enter amount from line 3')
    if line_3 is None:
        return no_value(evidence=[note])
    if line_3 > dollars(0):
        return value(round_cents(line_3 * 0.9235), evidence=[note])
    return value(line_3, evidence=[note])

@field_rule(target='federal.source_documents.f1040sse.page_1.field_9', type='money', mode='calculated', provides='self_employment_income_optional_methods_total')
def schedule_se_line_4b_optional_methods(context):
    note = embedded('If you elect one or both of the optional methods, enter the total of lines 15 and 17 here')
    use_farm = election(context, 'elect_farm_optional_method', label='Use the farm optional method (Schedule SE, Part II)?', description='Elect to figure net farm earnings using the farm optional method on Schedule SE, line 15.')
    use_nonfarm = election(context, 'elect_nonfarm_optional_method', label='Use the nonfarm optional method (Schedule SE, Part II, line 17)?', description='Elect to figure net nonfarm earnings using the nonfarm optional method on Schedule SE, line 17.')
    if not use_farm and (not use_nonfarm):
        return no_value(evidence=[note])
    line_15 = field(context, 'federal.source_documents.f1040sse.page_2.field_2', type='money')
    line_17 = field(context, 'federal.source_documents.f1040sse.page_2.field_4', type='money')
    if line_15 is None and line_17 is None:
        return no_value(evidence=[note])
    total = dollars(0)
    if use_farm and line_15 is not None:
        total = total + line_15
    if use_nonfarm and line_17 is not None:
        total = total + line_17
    return value(total, evidence=[note])

@field_rule(target='federal.source_documents.f1040sse.page_1.field_10', type='money', mode='calculated', provides='total_net_earnings_from_self_employment')
def schedule_se_line_4c_total_net_earnings(context):
    note = embedded('c Combine lines 4a and 4b. If less than $400, stop; you don’t owe self-employment tax. Exception: If')
    church_note = embedded('less than $400 and you had church employee income, enter -0- and continue')
    church_only = instruction('federal.source_documents.i1040sse.section_0015', 'skip lines 1 through 4b. Enter -0- on line 4c, and go to')
    line_4a = field(context, 'federal.source_documents.f1040sse.page_1.field_8', type='money')
    line_4b = field(context, 'federal.source_documents.f1040sse.page_1.field_9', type='money')
    church = fact(context, 'church_employee_income', type='money', label='Church employee income from Form W-2', description='Wages as an employee (other than as a minister) of a church or qualified church-controlled organization that elected exemption from employer social security and Medicare taxes.')
    has_church = church is not None and church > dollars(0)
    if line_4a is None and line_4b is None:
        if has_church:
            return value(dollars(0), evidence=[church_only, church_note])
        return no_value(evidence=[note])
    total = dollars(0)
    if line_4a is not None:
        total = total + line_4a
    if line_4b is not None:
        total = total + line_4b
    if total < dollars(400):
        if has_church:
            return value(dollars(0), evidence=[note, church_note])
        line_1b = field(context, 'federal.source_documents.f1040sse.page_1.field_5', type='money')
        if line_1b is not None and line_1b > dollars(0):
            line_1a = field(context, 'federal.source_documents.f1040sse.page_1.field_4', type='money', blank='zero')
            line_2 = field(context, 'federal.source_documents.f1040sse.page_1.field_6', type='money', blank='zero')
            if line_1a + line_2 >= dollars(434):
                return value(total, evidence=[note, instruction('federal.source_documents.i1040sse.section_0015', 'If both lines 4a and 4c are less than $400 and you have an amount on'), instruction('federal.source_documents.i1040sse.section_0015', '• If the total of lines 1a and 2 is $434 or more, file Schedule SE')])
        return no_value(evidence=[note])
    return value(total, evidence=[note])

@field_rule(target='federal.source_documents.f1040sse.page_1.field_11', type='money', mode='user_entry')
def church_employee_income(context):
    val = fact(context, 'church_employee_income', type='money', label='Enter your church employee income from Form W-2. See instructions for definition of church employee income')
    cites = [embedded('5'), embedded('a Enter your church employee income from Form W-2. See instructions for'), embedded('definition of church employee income'), embedded('5a')]
    if val is None:
        return no_value(evidence=[embedded('5'), embedded('a Enter your church employee income from Form W-2. See instructions for'), embedded('definition of church employee income'), embedded('5a')])
    return value(val, evidence=[embedded('5'), embedded('a Enter your church employee income from Form W-2. See instructions for'), embedded('definition of church employee income'), embedded('5a')])

@field_rule(target='federal.source_documents.f1040sse.page_1.field_12', type='money', mode='calculated', provides='church_employee_income_net_earnings')
def church_employee_income_net_earnings(context):
    line_5a = field(context, 'federal.source_documents.f1040sse.page_1.field_11', type='money')
    cites = [embedded('b'), embedded('Multiply line 5a by 92.35% (0.9235). If less than $100, enter -0-'), embedded('5b')]
    if line_5a is None:
        return no_value(evidence=[embedded('b'), embedded('Multiply line 5a by 92.35% (0.9235). If less than $100, enter -0-'), embedded('5b')])
    amt = round_cents(line_5a * 0.9235)
    if amt < dollars(100):
        return value(dollars(0), evidence=[embedded('b'), embedded('Multiply line 5a by 92.35% (0.9235). If less than $100, enter -0-'), embedded('5b')])
    return value(amt, evidence=[embedded('b'), embedded('Multiply line 5a by 92.35% (0.9235). If less than $100, enter -0-'), embedded('5b')])

@field_rule(target='federal.source_documents.f1040sse.page_1.field_13', type='money', mode='calculated', provides='total_self_employment_and_church_earnings')
def total_self_employment_and_church_earnings(context):
    line_4c = field(context, 'federal.source_documents.f1040sse.page_1.field_10', type='money')
    line_5a = field(context, 'federal.source_documents.f1040sse.page_1.field_11', type='money')
    cites = [embedded('6'), embedded('Add lines 4c and 5b')]
    if (line_4c is None or line_4c < dollars(400)) and (line_5a is None or line_5a <= dollars(0)):
        return no_value(evidence=cites)
    val_4c = line_4c if line_4c is not None else dollars(0)
    val_5b = field(context, 'federal.source_documents.f1040sse.page_1.field_12', type='money', blank='zero')
    return value(val_4c + val_5b, evidence=cites)

@field_rule(target='federal.source_documents.f1040sse.page_1.field_14', type='money', mode='calculated', provides='social_security_wage_base_limit')
def social_security_wage_base_limit(context):
    cites = [embedded('7'), embedded('Maximum amount of combined wages and self-employment earnings subject to social security tax or'), embedded('the 6.2% portion of the 7.65% railroad retirement (tier 1) tax for 2025'), embedded('$176,100')]
    return value(dollars(176100), evidence=cites)

@field_rule(target='federal.source_documents.f1040sse.page_1.field_15', type='money', mode='user_entry')
def social_security_wages_and_tips_w2(context):
    cites = [embedded('Total social security wages and tips (total of boxes 3 and 7 on Form(s) W-2)'), embedded('and railroad retirement (tier 1) compensation. If $176,100 or more, skip lines'), embedded('8b through 10, and go to line 11'), embedded('8a')]
    line_6 = field(context, 'federal.source_documents.f1040sse.page_1.field_13', type='money')
    if line_6 is None:
        return no_value(evidence=cites)
    val = fact(context, 'social_security_wages_and_tips', type='money', label='Total social security wages and tips (total of boxes 3 and 7 on Form(s) W-2) and railroad retirement (tier 1) compensation. If $176,100 or more, skip lines 8b through 10, and go to line 11')
    if val is None:
        return no_value(evidence=cites)
    return value(val, evidence=cites)

@field_rule(target='federal.source_documents.f1040sse.page_1.field_16', type='money', mode='user_entry')
def unreported_tips_form_4137(context):
    cites = [embedded('b'), embedded('Unreported tips subject to social security tax from Form 4137, line 10'), embedded('8b')]
    line_6 = field(context, 'federal.source_documents.f1040sse.page_1.field_13', type='money')
    if line_6 is None:
        return no_value(evidence=cites)
    line_8a = field(context, 'federal.source_documents.f1040sse.page_1.field_15', type='money')
    if line_8a is not None and line_8a >= dollars(176100):
        return no_value(evidence=cites)
    val = fact(context, 'unreported_tips_subject_to_social_security_tax', type='money', label='Unreported tips subject to social security tax from Form 4137, line 10')
    if val is None:
        return no_value(evidence=cites)
    return value(val, evidence=cites)

@field_rule(target='federal.source_documents.f1040sse.page_1.field_17', type='money', mode='user_entry')
def wages_subject_to_se_tax_form_8919(context):
    cites = [embedded('c'), embedded('Wages subject to social security tax from Form 8919, line 10'), embedded('8c')]
    line_6 = field(context, 'federal.source_documents.f1040sse.page_1.field_13', type='money')
    if line_6 is None:
        return no_value(evidence=cites)
    line_8a = field(context, 'federal.source_documents.f1040sse.page_1.field_15', type='money')
    if line_8a is not None and line_8a >= dollars(176100):
        return no_value(evidence=cites)
    val = fact(context, 'wages_subject_to_social_security_tax_uncollected', type='money', label='Wages subject to social security tax from Form 8919, line 10')
    if val is None:
        return no_value(evidence=cites)
    return value(val, evidence=cites)

@field_rule(target='federal.source_documents.f1040sse.page_1.field_18', type='money', mode='calculated', provides='total_social_security_wages_and_tips')
def total_social_security_wages_and_tips_se(context):
    skip_cites = [embedded('and railroad retirement (tier 1) compensation. If $176,100 or more, skip lines'), embedded('8b through 10, and go to line 11')]
    cites = [embedded('d'), embedded('Add lines 8a, 8b, and 8c'), embedded('8d')]
    line_6 = field(context, 'federal.source_documents.f1040sse.page_1.field_13', type='money')
    if line_6 is None:
        return no_value(evidence=cites)
    line_8a = field(context, 'federal.source_documents.f1040sse.page_1.field_15', type='money')
    if line_8a is not None and line_8a >= dollars(176100):
        return no_value(evidence=skip_cites)
    line_8b = field(context, 'federal.source_documents.f1040sse.page_1.field_16', type='money')
    line_8c = field(context, 'federal.source_documents.f1040sse.page_1.field_17', type='money')
    if line_8a is None and line_8b is None and (line_8c is None):
        return no_value(evidence=cites)
    val_8a = line_8a if line_8a is not None else dollars(0)
    val_8b = line_8b if line_8b is not None else dollars(0)
    val_8c = line_8c if line_8c is not None else dollars(0)
    return value(val_8a + val_8b + val_8c, evidence=cites)

@field_rule(target='federal.source_documents.f1040sse.page_1.field_19', type='money', mode='calculated', provides='social_security_wage_base_remaining')
def social_security_wage_base_remaining_se(context):
    skip_cites = [embedded('and railroad retirement (tier 1) compensation. If $176,100 or more, skip lines'), embedded('8b through 10, and go to line 11')]
    cites = [embedded('9'), embedded('Subtract line 8d from line 7. If zero or less, enter -0- here and on line 10 and go to line 11')]
    line_6 = field(context, 'federal.source_documents.f1040sse.page_1.field_13', type='money')
    if line_6 is None:
        return no_value(evidence=cites)
    line_8a = field(context, 'federal.source_documents.f1040sse.page_1.field_15', type='money')
    if line_8a is not None and line_8a >= dollars(176100):
        return no_value(evidence=skip_cites)
    line_7 = field(context, 'federal.source_documents.f1040sse.page_1.field_14', type='money')
    if line_7 is None:
        return no_value(evidence=cites)
    line_8d = field(context, 'federal.source_documents.f1040sse.page_1.field_18', type='money', blank='zero')
    diff = line_7 - line_8d
    if diff <= 0:
        return value(dollars(0), evidence=cites)
    return value(diff, evidence=cites)

@field_rule(target='federal.source_documents.f1040sse.page_1.field_20', type='money', mode='calculated', provides='self_employment_social_security_tax')
def self_employment_social_security_tax(context):
    line_4c = field(context, 'federal.source_documents.f1040sse.page_1.field_10', type='money')
    church_income = field(context, 'federal.source_documents.f1040sse.page_1.field_11', type='money')
    stop_evidence = [embedded('c Combine lines 4a and 4b. If less than $400, stop; you don’t owe self-employment tax. Exception: If'), embedded('less than $400 and you had church employee income, enter -0- and continue')]
    if line_4c is None and (church_income is None or church_income <= 0):
        return no_value(evidence=[embedded('c Combine lines 4a and 4b. If less than $400, stop; you don’t owe self-employment tax. Exception: If'), embedded('less than $400 and you had church employee income, enter -0- and continue')])
    if line_4c is not None and line_4c < dollars(400) and (church_income is None or church_income <= 0):
        return no_value(evidence=[embedded('c Combine lines 4a and 4b. If less than $400, stop; you don’t owe self-employment tax. Exception: If'), embedded('less than $400 and you had church employee income, enter -0- and continue')])
    line_8a = field(context, 'federal.source_documents.f1040sse.page_1.field_15', type='money')
    skip_cites = [embedded('and railroad retirement (tier 1) compensation. If $176,100 or more, skip lines'), embedded('8b through 10, and go to line 11')]
    if line_8a is not None and line_8a >= dollars(176100):
        return no_value(evidence=[embedded('and railroad retirement (tier 1) compensation. If $176,100 or more, skip lines'), embedded('8b through 10, and go to line 11')])
    line_6 = field(context, 'federal.source_documents.f1040sse.page_1.field_13', type='money')
    line_9 = field(context, 'federal.source_documents.f1040sse.page_1.field_19', type='money')
    cites = [embedded('10'), embedded('Multiply the smaller of line 6 or line 9 by 12.4% (0.124)')]
    if line_6 is None or line_9 is None:
        return no_value(evidence=[embedded('10'), embedded('Multiply the smaller of line 6 or line 9 by 12.4% (0.124)')])
    smaller = min(line_6, line_9)
    if smaller <= 0:
        return value(dollars(0), evidence=[embedded('10'), embedded('Multiply the smaller of line 6 or line 9 by 12.4% (0.124)')])
    return value(round_cents(smaller * 0.124), evidence=[embedded('10'), embedded('Multiply the smaller of line 6 or line 9 by 12.4% (0.124)')])

@field_rule(target='federal.source_documents.f1040sse.page_1.field_21', type='money', mode='calculated', provides='self_employment_medicare_tax')
def self_employment_medicare_tax(context):
    line_4c = field(context, 'federal.source_documents.f1040sse.page_1.field_10', type='money')
    church_income = field(context, 'federal.source_documents.f1040sse.page_1.field_11', type='money')
    stop_evidence = [embedded('c Combine lines 4a and 4b. If less than $400, stop; you don’t owe self-employment tax. Exception: If'), embedded('less than $400 and you had church employee income, enter -0- and continue')]
    if line_4c is None and (church_income is None or church_income <= 0):
        return no_value(evidence=[embedded('c Combine lines 4a and 4b. If less than $400, stop; you don’t owe self-employment tax. Exception: If'), embedded('less than $400 and you had church employee income, enter -0- and continue')])
    if line_4c is not None and line_4c < dollars(400) and (church_income is None or church_income <= 0):
        return no_value(evidence=[embedded('c Combine lines 4a and 4b. If less than $400, stop; you don’t owe self-employment tax. Exception: If'), embedded('less than $400 and you had church employee income, enter -0- and continue')])
    line_6 = field(context, 'federal.source_documents.f1040sse.page_1.field_13', type='money')
    cites = [embedded('11'), embedded('Multiply line 6 by 2.9% (0.029)')]
    if line_6 is None:
        return no_value(evidence=[embedded('11'), embedded('Multiply line 6 by 2.9% (0.029)')])
    if line_6 <= 0:
        return value(dollars(0), evidence=[embedded('11'), embedded('Multiply line 6 by 2.9% (0.029)')])
    return value(round_cents(line_6 * 0.029), evidence=[embedded('11'), embedded('Multiply line 6 by 2.9% (0.029)')])

@field_rule(target='federal.source_documents.f1040sse.page_1.field_22', type='money', mode='calculated', provides='self_employment_tax')
def self_employment_tax(context):
    line_10 = field(context, 'federal.source_documents.f1040sse.page_1.field_20', type='money')
    line_11 = field(context, 'federal.source_documents.f1040sse.page_1.field_21', type='money')
    cites = [embedded('12'), embedded('Self-employment tax. Add lines 10 and 11. Enter here and on Schedule 2 (Form 1040), line 4, or'), embedded('Form 1040-SS, Part I, line 3')]
    if line_10 is None and line_11 is None:
        return no_value(evidence=[embedded('12'), embedded('Self-employment tax. Add lines 10 and 11. Enter here and on Schedule 2 (Form 1040), line 4, or'), embedded('Form 1040-SS, Part I, line 3')])
    val_10 = field(context, 'federal.source_documents.f1040sse.page_1.field_20', type='money', blank='zero')
    val_11 = field(context, 'federal.source_documents.f1040sse.page_1.field_21', type='money', blank='zero')
    return value(val_10 + val_11, evidence=[embedded('12'), embedded('Self-employment tax. Add lines 10 and 11. Enter here and on Schedule 2 (Form 1040), line 4, or'), embedded('Form 1040-SS, Part I, line 3')])

@field_rule(target='federal.source_documents.f1040sse.page_1.field_23', type='money', mode='calculated', provides='deductible_part_of_self_employment_tax')
def deductible_part_of_self_employment_tax(context):
    line_12 = field(context, 'federal.source_documents.f1040sse.page_1.field_22', type='money')
    cites = [embedded('13'), embedded('Deduction for one-half of self-employment tax.'), embedded('Multiply line 12 by 50% (0.50). Enter here and on Schedule 1 (Form 1040),'), embedded('line 15')]
    if line_12 is None:
        return no_value(evidence=[embedded('13'), embedded('Deduction for one-half of self-employment tax.'), embedded('Multiply line 12 by 50% (0.50). Enter here and on Schedule 1 (Form 1040),'), embedded('line 15')])
    return value(round_cents(line_12 * 0.5), evidence=[embedded('13'), embedded('Deduction for one-half of self-employment tax.'), embedded('Multiply line 12 by 50% (0.50). Enter here and on Schedule 1 (Form 1040),'), embedded('line 15')])

@field_rule(target='federal.source_documents.f1040sse.page_2.field_1', type='money', mode='calculated', provides='optional_methods_maximum_income')
def optional_methods_maximum_income(context):
    cites = [embedded('14'), embedded('Maximum income for optional methods'), embedded('$7,240')]
    return value(dollars(7240), evidence=[embedded('14'), embedded('Maximum income for optional methods'), embedded('$7,240')])

@field_rule(target="federal.source_documents.f1040sse.page_2.field_2", type="money", mode="calculated", provides="farm_optional_method_net_earnings")
def schedule_se_line_15_farm_optional_method(context):
    line_note = embedded("Enter the smaller of: two-thirds (2/3) of gross farm income1 (not less than zero) or $7,240. Also, include")
    eligibility = instruction("federal.source_documents.i1040sse.section_0017", "You may use this method to figure your net\nearnings from farm self-employment if your gross farm income was\n$10,860 or less or your net farm profits were less than $7,840.")
    net_def = instruction("federal.source_documents.i1040sse.section_0017", "The amount you would have entered on Schedule SE, line 1b, had\nyou not used the optional method.")
    method = instruction("federal.source_documents.i1040sse.section_0017", "Under this method, report in Part II, line 15, two-thirds of your gross\nfarm income, up to $7,240, as your net earnings.")
    use_farm = election(context, "elect_farm_optional_method", label="Use the farm optional method (Schedule SE, Part II)?", description="Elect to figure net farm earnings using the farm optional method on Schedule SE, line 15.")
    if not use_farm:
        return no_value(evidence=[line_note])
    sched_f_gross = semantic_value(context, "gross_farm_income", type="money")
    k1_gross = fact(context, "farm_partnership_gross_farm_income_k1_box_14_code_b", type="money", label="Farm partnership gross farming income, Schedule K-1 (Form 1065), box 14, code B", description="Your share of gross farm income from external Schedule K-1 (Form 1065), box 14, code B.")
    if sched_f_gross is None and k1_gross is None:
        return no_value(evidence=[line_note, eligibility])
    gross = dollars(0)
    if sched_f_gross is not None:
        gross = gross + sched_f_gross
    if k1_gross is not None:
        gross = gross + k1_gross
    sched_f_net = semantic_value(context, "net_farm_profit_or_loss", type="money")
    k1_net = fact(context, "farm_partnership_se_earnings_k1_box_14_code_a", type="money", label="Farm partnership net earnings from self-employment, Schedule K-1 (Form 1065), box 14, code A", description="From external Schedule K-1 (Form 1065), box 14, code A, for farm partnerships. General partners: reduce by the expenses described in the Schedule K-1 instructions. Limited partners: include only guaranteed payments for services. Enter losses as negative amounts.")
    net = dollars(0)
    if sched_f_net is not None:
        net = net + sched_f_net
    if k1_net is not None:
        net = net + k1_net
    receiving_ss = fact(context, "received_social_security_retirement_or_disability_benefits", type="boolean", label="Were you receiving social security retirement or disability benefits when you received Conservation Reserve Program payments?")
    if receiving_ss:
        crp = fact(context, "conservation_reserve_program_payments", type="money", label="Taxable Conservation Reserve Program (CRP) payments", description="CRP payments included on Schedule F, line 4b, or listed on Schedule K-1 (Form 1065), box 20, code AQ. Enter as a positive amount.")
        if crp is not None:
            net = net - crp
    if not (gross <= dollars(10860) or net < dollars(7840)):
        return no_value(evidence=[eligibility, net_def])
    two_thirds = round_cents(max(gross * 2 / 3, dollars(0)))
    return value(min(two_thirds, dollars(7240)), evidence=[line_note, eligibility, net_def, method])


@field_rule(target="federal.source_documents.f1040sse.page_2.field_3", type="money", mode="calculated", provides="optional_methods_remaining_limit")
def schedule_se_line_16_remaining_limit(context):
    note = embedded("Subtract line 15 from line 14")
    use_nonfarm = election(context, "elect_nonfarm_optional_method", label="Use the nonfarm optional method (Schedule SE, Part II, line 17)?", description="Elect to figure net nonfarm earnings using the nonfarm optional method on Schedule SE, line 17.")
    if not use_nonfarm:
        return no_value(evidence=[note])
    line_14 = field(context, "federal.source_documents.f1040sse.page_2.field_1", type="money")
    if line_14 is None:
        return no_value(evidence=[note])
    line_15 = field(context, "federal.source_documents.f1040sse.page_2.field_2", type="money", blank="zero")
    return value(line_14 - line_15, evidence=[note])


@field_rule(target="federal.source_documents.f1040sse.page_2.field_4", type="money", mode="calculated", provides="nonfarm_optional_method_net_earnings")
def schedule_se_line_17_nonfarm_optional_method(context):
    line_note = embedded("Enter the smaller of: two-thirds (2/3) of gross nonfarm income4 (not less than zero) or the amount on")
    eligibility = instruction("federal.source_documents.i1040sse.section_0017", "figure your net earnings from nonfarm self-employment if your net\nnonfarm profits were less than $7,840 and also less than 72.189% of\nyour gross nonfarm income.")
    regular = instruction("federal.source_documents.i1040sse.section_0017", "were $400 or more in 2 of the 3 consecutive taxable years immediately\npreceding the year you use the nonfarm optional method.")
    five_years = instruction("federal.source_documents.i1040sse.section_0017", "You can use the nonfarm optional method to figure your earnings\nfrom self-employment for only 5 years.")
    method = instruction("federal.source_documents.i1040sse.section_0017", "Under this method, report in Part II, line 17, two-thirds of your gross\nnonfarm income, up to the amount on line 16, as your net earnings.")
    use_nonfarm = election(context, "elect_nonfarm_optional_method", label="Use the nonfarm optional method (Schedule SE, Part II, line 17)?", description="Elect to figure net nonfarm earnings using the nonfarm optional method on Schedule SE, line 17.")
    if not use_nonfarm:
        return no_value(evidence=[line_note])
    statutory = fact(context, "statutory_employee", type="boolean", label='Was your Schedule C income reported on Form W-2 with the "Statutory employee" box checked?')
    sched_c_net = None if statutory else semantic_value(context, "net_profit_or_loss", type="money")
    k1_net = fact(context, "nonfarm_partnership_se_earnings_k1_box_14_code_a", type="money", label="Nonfarm partnership net earnings from self-employment, Schedule K-1 (Form 1065), box 14, code A", description="From external Schedule K-1 (Form 1065), box 14, code A, other than farm partnerships. General partners: reduce by the expenses described in the Schedule K-1 instructions. Limited partners: include only guaranteed payments for services. Enter losses as negative amounts.")
    net = dollars(0)
    if sched_c_net is not None:
        net = net + sched_c_net
    if k1_net is not None:
        net = net + k1_net
    sched_c_gross = None if statutory else semantic_value(context, "gross_income", type="money")
    k1_gross = fact(context, "nonfarm_partnership_gross_income_k1_box_14_code_c", type="money", label="Nonfarm partnership gross nonfarm income, Schedule K-1 (Form 1065), box 14, code C", description="Your share of gross nonfarm income from external Schedule K-1 (Form 1065), box 14, code C.")
    if sched_c_gross is None and k1_gross is None:
        return no_value(evidence=[line_note, eligibility])
    gross = dollars(0)
    if sched_c_gross is not None:
        gross = gross + sched_c_gross
    if k1_gross is not None:
        gross = gross + k1_gross
    if not (net < dollars(7840) and net < gross * 0.72189):
        return no_value(evidence=[eligibility])
    regularly = fact(context, "net_se_earnings_400_in_2_of_prior_3_years", type="boolean", label="Did you have net earnings from self-employment of $400 or more in at least 2 of the 3 prior tax years?")
    if not regularly:
        return no_value(evidence=[regular])
    under_limit = fact(context, "nonfarm_optional_method_used_fewer_than_five_times", type="boolean", label="Have you used the nonfarm optional method fewer than five times in prior years?")
    if not under_limit:
        return no_value(evidence=[five_years])
    line_16 = field(context, "federal.source_documents.f1040sse.page_2.field_3", type="money")
    if line_16 is None:
        return no_value(evidence=[line_note, method])
    two_thirds = max(gross * 2 / 3, dollars(0))
    return value(round_cents(max(min(two_thirds, line_16), dollars(0))), evidence=[line_note, embedded("line 16. Also, include this amount on line 4b above"), eligibility, regular, five_years, method])
