@field_rule(
    target="ny.source_documents.it221_2025_fill_in.page_1.field_1",
    type="text",
    mode="copied",
)
def taxpayer_name(context):
    evidence = embedded("Name(s) as shown on your return")
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on your return",
    )
    if name is None:
        return no_value(evidence=[evidence])
    return value(name, evidence=[evidence])


@field_rule(
    target="ny.source_documents.it221_2025_fill_in.page_1.field_2",
    type="text",
    mode="copied",
)
def taxpayer_ssn(context):
    evidence = embedded("Social Security number")
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security number",
    )
    if ssn is None:
        return no_value(evidence=[evidence])
    return value(ssn, evidence=[evidence])


@field_rule(
    target="ny.source_documents.it221_2025_fill_in.page_1.field_3",
    type="date",
    mode="user_entry",
)
def taxpayer_retirement_date(context):
    evidence = embedded(
        "Date you retired (if after December 31, 1976). Also enter this\n"
        "date in the space provided on the Physician’s statement on page 2."
    )
    ret_date = fact(
        context,
        "retirement_date.taxpayer",
        type="date",
        label="Yourself Date you retired (if after December 31, 1976)",
    )
    if ret_date is None:
        return no_value(evidence=[evidence])
    return value(ret_date, evidence=[evidence])


@field_rule(
    target="ny.source_documents.it221_2025_fill_in.page_1.field_4",
    type="text",
    mode="user_entry",
)
def taxpayer_disability_payer_name(context):
    evidence = embedded("Employer’s name")
    payer = fact(
        context,
        "disability_payer_name.taxpayer",
        type="text",
        label="Yourself Employer’s name (also give payer’s name, if other than employer)",
    )
    if payer is None:
        return no_value(evidence=[evidence])
    return value(payer, evidence=[evidence])


@field_rule(
    target="ny.source_documents.it221_2025_fill_in.page_1.field_5",
    type="date",
    mode="user_entry",
)
def spouse_retirement_date(context):
    evidence = embedded(
        "Date you retired (if after December 31, 1976). Also enter this\n"
        "date in the space provided on the Physician’s statement on page 2."
    )
    ret_date = fact(
        context,
        "retirement_date.spouse",
        type="date",
        label="Your Spouse Date you retired (if after December 31, 1976)",
    )
    if ret_date is None:
        return no_value(evidence=[evidence])
    return value(ret_date, evidence=[evidence])

@field_rule(
    target="ny.source_documents.it221_2025_fill_in.page_1.field_6",
    type="text",
    mode="user_entry",
)
def spouse_disability_payer_name(context):
    evidence = embedded("Your\nSpouse")
    payer = fact(
        context,
        "disability_payer_name.spouse",
        type="text",
        label="Your Spouse Employer’s name (also give payer’s name, if other than employer)",
    )
    if payer is None:
        return no_value(evidence=[evidence])
    return value(payer, evidence=[evidence])


@field_rule(
    target="ny.source_documents.it221_2025_fill_in.page_1.field_7",
    type="boolean",
    mode="user_entry",
)
def did_not_live_with_spouse(context):
    evidence = embedded(
        "Mark an X in the box if you did not live with your spouse during any part of the tax year."
    )
    result = fact(
        context,
        "did_not_live_with_spouse",
        type="boolean",
        label="Mark an X in the box if you did not live with your spouse during any part of the tax year.",
    )
    if result is None:
        return no_value(evidence=[evidence])
    return value(result, evidence=[evidence])


@field_rule(
    target="ny.source_documents.it221_2025_fill_in.page_1.field_8",
    type="money",
    mode="user_entry",
)
def taxpayer_total_disability_pay(context):
    evidence = embedded(
        "1 Enter total disability pay you received during this tax year ..........."
    )
    amount = fact(
        context,
        "total_disability_pay.taxpayer",
        type="money",
        label="Column A (yourself) 1 Enter total disability pay you received during this tax year",
    )
    if amount is None:
        return no_value(evidence=[evidence])
    return value(amount, evidence=[evidence])


@field_rule(
    target="ny.source_documents.it221_2025_fill_in.page_1.field_9",
    type="money",
    mode="user_entry",
)
def spouse_total_disability_pay(context):
    evidence = embedded("Column B (your spouse)")
    amount = fact(
        context,
        "total_disability_pay.spouse",
        type="money",
        label="Column B (your spouse) 1 Enter total disability pay you received during this tax year",
    )
    if amount is None:
        return no_value(evidence=[evidence])
    return value(amount, evidence=[evidence])

@field_rule(target='ny.source_documents.it221_2025_fill_in.page_1.field_10', type='money', mode='calculated', provides='excludable_disability_pay_at_least_100_taxpayer')
def taxpayer_excludable_disability_pay_at_least_100(context):
    evidence = [embedded('Column A (yourself)'), embedded('2 Multiply $100 by the number of weeks for which your disability'), embedded('payments were at least $100. Enter total...................................'), embedded('2')]
    weeks = fact(context, 'disability_weeks_at_least_100.taxpayer', type='whole_number', label='Number of weeks disability payments were at least $100 (yourself)')
    if weeks is None:
        return no_value(evidence=[embedded('Column A (yourself)'), embedded('2 Multiply $100 by the number of weeks for which your disability'), embedded('payments were at least $100. Enter total...................................'), embedded('2')])
    return value(dollars(100) * weeks, evidence=[embedded('Column A (yourself)'), embedded('2 Multiply $100 by the number of weeks for which your disability'), embedded('payments were at least $100. Enter total...................................'), embedded('2')])

@field_rule(target='ny.source_documents.it221_2025_fill_in.page_1.field_11', type='money', mode='calculated', provides='excludable_disability_pay_at_least_100_spouse')
def spouse_excludable_disability_pay_at_least_100(context):
    evidence = [embedded('Column B (your spouse)'), embedded('2 Multiply $100 by the number of weeks for which your disability'), embedded('payments were at least $100. Enter total...................................'), embedded('2')]
    weeks = fact(context, 'disability_weeks_at_least_100.spouse', type='whole_number', label='Number of weeks disability payments were at least $100 (spouse)')
    if weeks is None:
        return no_value(evidence=[embedded('Column B (your spouse)'), embedded('2 Multiply $100 by the number of weeks for which your disability'), embedded('payments were at least $100. Enter total...................................'), embedded('2')])
    return value(dollars(100) * weeks, evidence=[embedded('Column B (your spouse)'), embedded('2 Multiply $100 by the number of weeks for which your disability'), embedded('payments were at least $100. Enter total...................................'), embedded('2')])

@field_rule(target='ny.source_documents.it221_2025_fill_in.page_1.field_12', type='money', mode='calculated', provides='excludable_disability_pay_less_than_100_taxpayer')
def taxpayer_excludable_disability_pay_less_than_100(context):
    evidence = [embedded('Column A (yourself)'), embedded('3 If you received disability payments of less than $100 for any'), embedded('week, enter the total amount you received for all such weeks...'), embedded('3')]
    amount = record(context, 'disability_payments_less_than_100.taxpayer', type='money', label='Total disability payments received of less than $100 for any week (yourself)')
    if amount is None:
        return no_value(evidence=[embedded('Column A (yourself)'), embedded('3 If you received disability payments of less than $100 for any'), embedded('week, enter the total amount you received for all such weeks...'), embedded('3')])
    return value(amount, evidence=[embedded('Column A (yourself)'), embedded('3 If you received disability payments of less than $100 for any'), embedded('week, enter the total amount you received for all such weeks...'), embedded('3')])

@field_rule(target='ny.source_documents.it221_2025_fill_in.page_1.field_13', type='money', mode='calculated', provides='excludable_disability_pay_less_than_100_spouse')
def spouse_excludable_disability_pay_less_than_100(context):
    evidence = [embedded('Column B (your spouse)'), embedded('3 If you received disability payments of less than $100 for any'), embedded('week, enter the total amount you received for all such weeks...'), embedded('3')]
    amount = record(context, 'disability_payments_less_than_100.spouse', type='money', label='Total disability payments received of less than $100 for any week (spouse)')
    if amount is None:
        return no_value(evidence=[embedded('Column B (your spouse)'), embedded('3 If you received disability payments of less than $100 for any'), embedded('week, enter the total amount you received for all such weeks...'), embedded('3')])
    return value(amount, evidence=[embedded('Column B (your spouse)'), embedded('3 If you received disability payments of less than $100 for any'), embedded('week, enter the total amount you received for all such weeks...'), embedded('3')])

@field_rule(target='ny.source_documents.it221_2025_fill_in.page_1.field_14', type='money', mode='calculated', provides='excludable_disability_pay_partial_week_taxpayer')
def taxpayer_excludable_disability_pay_partial_week(context):
    evidence = [embedded('Column A (yourself)'), embedded('4 If you received disability payments for less than a week, enter'), embedded('the smaller amount of either the amount you received or the'), embedded('highest exclusion allowable for the period (see instructions)\u2009........'), embedded('4'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 1: Divide $100 by the number of days per week you\nnormally worked before you retired.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 2: Divide the disability pay you received by the number\nof days it covered in that week.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 3: Compare the Step 1 and Step 2 amounts. The daily\nrate for your exclusion for the week is based on the smaller\namount.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 4: Multiply your daily rate by the number of days you\nreceived disability pay in the short week. The result is your\nexclusion for that week.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 5: Add your exclusion for that week to your exclusion for\nany other short weeks. Enter the total on line 4.')]
    pay = fact(context, 'partial_week_disability_pay.taxpayer', type='money', label='Disability pay received for part of a week (yourself)')
    if pay is None:
        return no_value(evidence=[embedded('Column A (yourself)'), embedded('4 If you received disability payments for less than a week, enter'), embedded('the smaller amount of either the amount you received or the'), embedded('highest exclusion allowable for the period (see instructions)\u2009........'), embedded('4'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 1: Divide $100 by the number of days per week you\nnormally worked before you retired.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 2: Divide the disability pay you received by the number\nof days it covered in that week.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 3: Compare the Step 1 and Step 2 amounts. The daily\nrate for your exclusion for the week is based on the smaller\namount.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 4: Multiply your daily rate by the number of days you\nreceived disability pay in the short week. The result is your\nexclusion for that week.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 5: Add your exclusion for that week to your exclusion for\nany other short weeks. Enter the total on line 4.')])
    work_days = fact(context, 'normal_work_days_per_week.taxpayer', type='whole_number', label='Days per week normally worked before retirement (yourself)')
    if work_days is None or work_days == 0:
        return no_value(evidence=[embedded('Column A (yourself)'), embedded('4 If you received disability payments for less than a week, enter'), embedded('the smaller amount of either the amount you received or the'), embedded('highest exclusion allowable for the period (see instructions)\u2009........'), embedded('4'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 1: Divide $100 by the number of days per week you\nnormally worked before you retired.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 2: Divide the disability pay you received by the number\nof days it covered in that week.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 3: Compare the Step 1 and Step 2 amounts. The daily\nrate for your exclusion for the week is based on the smaller\namount.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 4: Multiply your daily rate by the number of days you\nreceived disability pay in the short week. The result is your\nexclusion for that week.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 5: Add your exclusion for that week to your exclusion for\nany other short weeks. Enter the total on line 4.')])
    days_covered = fact(context, 'partial_week_days_covered.taxpayer', type='whole_number', label='Days covered by partial-week disability pay (yourself)')
    if days_covered is None or days_covered == 0:
        return no_value(evidence=[embedded('Column A (yourself)'), embedded('4 If you received disability payments for less than a week, enter'), embedded('the smaller amount of either the amount you received or the'), embedded('highest exclusion allowable for the period (see instructions)\u2009........'), embedded('4'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 1: Divide $100 by the number of days per week you\nnormally worked before you retired.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 2: Divide the disability pay you received by the number\nof days it covered in that week.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 3: Compare the Step 1 and Step 2 amounts. The daily\nrate for your exclusion for the week is based on the smaller\namount.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 4: Multiply your daily rate by the number of days you\nreceived disability pay in the short week. The result is your\nexclusion for that week.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 5: Add your exclusion for that week to your exclusion for\nany other short weeks. Enter the total on line 4.')])
    days_received = fact(context, 'partial_week_days_received.taxpayer', type='whole_number', label='Days disability pay received in the short week (yourself)')
    if days_received is None:
        return no_value(evidence=[embedded('Column A (yourself)'), embedded('4 If you received disability payments for less than a week, enter'), embedded('the smaller amount of either the amount you received or the'), embedded('highest exclusion allowable for the period (see instructions)\u2009........'), embedded('4'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 1: Divide $100 by the number of days per week you\nnormally worked before you retired.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 2: Divide the disability pay you received by the number\nof days it covered in that week.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 3: Compare the Step 1 and Step 2 amounts. The daily\nrate for your exclusion for the week is based on the smaller\namount.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 4: Multiply your daily rate by the number of days you\nreceived disability pay in the short week. The result is your\nexclusion for that week.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 5: Add your exclusion for that week to your exclusion for\nany other short weeks. Enter the total on line 4.')])
    step1_rate = dollars(100) / work_days
    step2_rate = pay / days_covered
    daily_rate = min(step1_rate, step2_rate)
    result = round_dollars(daily_rate * days_received)
    return value(result, evidence=[embedded('Column A (yourself)'), embedded('4 If you received disability payments for less than a week, enter'), embedded('the smaller amount of either the amount you received or the'), embedded('highest exclusion allowable for the period (see instructions)\u2009........'), embedded('4'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 1: Divide $100 by the number of days per week you\nnormally worked before you retired.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 2: Divide the disability pay you received by the number\nof days it covered in that week.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 3: Compare the Step 1 and Step 2 amounts. The daily\nrate for your exclusion for the week is based on the smaller\namount.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 4: Multiply your daily rate by the number of days you\nreceived disability pay in the short week. The result is your\nexclusion for that week.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 5: Add your exclusion for that week to your exclusion for\nany other short weeks. Enter the total on line 4.')])

@field_rule(target='ny.source_documents.it221_2025_fill_in.page_1.field_15', type='money', mode='calculated', provides='excludable_disability_pay_partial_week_spouse')
def spouse_excludable_disability_pay_partial_week(context):
    evidence = [embedded('Column B (your spouse)'), embedded('4 If you received disability payments for less than a week, enter'), embedded('the smaller amount of either the amount you received or the'), embedded('highest exclusion allowable for the period (see instructions)\u2009........'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 1: Divide $100 by the number of days per week you\nnormally worked before you retired.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 2: Divide the disability pay you received by the number\nof days it covered in that week.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 3: Compare the Step 1 and Step 2 amounts. The daily\nrate for your exclusion for the week is based on the smaller\namount.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 4: Multiply your daily rate by the number of days you\nreceived disability pay in the short week. The result is your\nexclusion for that week.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 5: Add your exclusion for that week to your exclusion for\nany other short weeks. Enter the total on line 4.')]
    pay = fact(context, 'partial_week_disability_pay.spouse', type='money', label='Disability pay received for part of a week (spouse)')
    if pay is None:
        return no_value(evidence=[embedded('Column B (your spouse)'), embedded('4 If you received disability payments for less than a week, enter'), embedded('the smaller amount of either the amount you received or the'), embedded('highest exclusion allowable for the period (see instructions)\u2009........'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 1: Divide $100 by the number of days per week you\nnormally worked before you retired.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 2: Divide the disability pay you received by the number\nof days it covered in that week.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 3: Compare the Step 1 and Step 2 amounts. The daily\nrate for your exclusion for the week is based on the smaller\namount.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 4: Multiply your daily rate by the number of days you\nreceived disability pay in the short week. The result is your\nexclusion for that week.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 5: Add your exclusion for that week to your exclusion for\nany other short weeks. Enter the total on line 4.')])
    work_days = fact(context, 'normal_work_days_per_week.spouse', type='whole_number', label='Days per week normally worked before retirement (spouse)')
    if work_days is None or work_days == 0:
        return no_value(evidence=[embedded('Column B (your spouse)'), embedded('4 If you received disability payments for less than a week, enter'), embedded('the smaller amount of either the amount you received or the'), embedded('highest exclusion allowable for the period (see instructions)\u2009........'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 1: Divide $100 by the number of days per week you\nnormally worked before you retired.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 2: Divide the disability pay you received by the number\nof days it covered in that week.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 3: Compare the Step 1 and Step 2 amounts. The daily\nrate for your exclusion for the week is based on the smaller\namount.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 4: Multiply your daily rate by the number of days you\nreceived disability pay in the short week. The result is your\nexclusion for that week.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 5: Add your exclusion for that week to your exclusion for\nany other short weeks. Enter the total on line 4.')])
    days_covered = fact(context, 'partial_week_days_covered.spouse', type='whole_number', label='Days covered by partial-week disability pay (spouse)')
    if days_covered is None or days_covered == 0:
        return no_value(evidence=[embedded('Column B (your spouse)'), embedded('4 If you received disability payments for less than a week, enter'), embedded('the smaller amount of either the amount you received or the'), embedded('highest exclusion allowable for the period (see instructions)\u2009........'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 1: Divide $100 by the number of days per week you\nnormally worked before you retired.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 2: Divide the disability pay you received by the number\nof days it covered in that week.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 3: Compare the Step 1 and Step 2 amounts. The daily\nrate for your exclusion for the week is based on the smaller\namount.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 4: Multiply your daily rate by the number of days you\nreceived disability pay in the short week. The result is your\nexclusion for that week.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 5: Add your exclusion for that week to your exclusion for\nany other short weeks. Enter the total on line 4.')])
    days_received = fact(context, 'partial_week_days_received.spouse', type='whole_number', label='Days disability pay received in the short week (spouse)')
    if days_received is None:
        return no_value(evidence=[embedded('Column B (your spouse)'), embedded('4 If you received disability payments for less than a week, enter'), embedded('the smaller amount of either the amount you received or the'), embedded('highest exclusion allowable for the period (see instructions)\u2009........'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 1: Divide $100 by the number of days per week you\nnormally worked before you retired.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 2: Divide the disability pay you received by the number\nof days it covered in that week.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 3: Compare the Step 1 and Step 2 amounts. The daily\nrate for your exclusion for the week is based on the smaller\namount.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 4: Multiply your daily rate by the number of days you\nreceived disability pay in the short week. The result is your\nexclusion for that week.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 5: Add your exclusion for that week to your exclusion for\nany other short weeks. Enter the total on line 4.')])
    step1_rate = dollars(100) / work_days
    step2_rate = pay / days_covered
    daily_rate = min(step1_rate, step2_rate)
    result = round_dollars(daily_rate * days_received)
    return value(result, evidence=[embedded('Column B (your spouse)'), embedded('4 If you received disability payments for less than a week, enter'), embedded('the smaller amount of either the amount you received or the'), embedded('highest exclusion allowable for the period (see instructions)\u2009........'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 1: Divide $100 by the number of days per week you\nnormally worked before you retired.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 2: Divide the disability pay you received by the number\nof days it covered in that week.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 3: Compare the Step 1 and Step 2 amounts. The daily\nrate for your exclusion for the week is based on the smaller\namount.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 4: Multiply your daily rate by the number of days you\nreceived disability pay in the short week. The result is your\nexclusion for that week.'), instruction('ny.source_documents.it221i_2025.section_0005', 'Step 5: Add your exclusion for that week to your exclusion for\nany other short weeks. Enter the total on line 4.')])

@field_rule(target='ny.source_documents.it221_2025_fill_in.page_1.field_16', type='money', mode='calculated', provides='total_excludable_disability_pay_taxpayer')
def taxpayer_total_excludable_disability_pay(context):
    evidence = [embedded('Column A (yourself)'), embedded('5 Add lines 2, 3, and 4. Enter the total..............................................'), embedded('5')]
    line_1 = field(context, 'ny.source_documents.it221_2025_fill_in.page_1.field_8', type='money')
    line_2 = field(context, 'ny.source_documents.it221_2025_fill_in.page_1.field_10', type='money')
    line_3 = field(context, 'ny.source_documents.it221_2025_fill_in.page_1.field_12', type='money')
    line_4 = field(context, 'ny.source_documents.it221_2025_fill_in.page_1.field_14', type='money')
    if line_1 is None and line_2 is None and (line_3 is None) and (line_4 is None):
        return no_value(evidence=[embedded('Column A (yourself)'), embedded('5 Add lines 2, 3, and 4. Enter the total..............................................'), embedded('5')])
    l2 = field(context, 'ny.source_documents.it221_2025_fill_in.page_1.field_10', type='money', blank='zero')
    l3 = field(context, 'ny.source_documents.it221_2025_fill_in.page_1.field_12', type='money', blank='zero')
    l4 = field(context, 'ny.source_documents.it221_2025_fill_in.page_1.field_14', type='money', blank='zero')
    return value(l2 + l3 + l4, evidence=[embedded('Column A (yourself)'), embedded('5 Add lines 2, 3, and 4. Enter the total..............................................'), embedded('5')])

@field_rule(target='ny.source_documents.it221_2025_fill_in.page_1.field_17', type='money', mode='calculated', provides='total_excludable_disability_pay_spouse')
def spouse_total_excludable_disability_pay(context):
    evidence = [embedded('Column B (your spouse)'), embedded('5 Add lines 2, 3, and 4. Enter the total..............................................')]
    line_1 = field(context, 'ny.source_documents.it221_2025_fill_in.page_1.field_9', type='money')
    line_2 = field(context, 'ny.source_documents.it221_2025_fill_in.page_1.field_11', type='money')
    line_3 = field(context, 'ny.source_documents.it221_2025_fill_in.page_1.field_13', type='money')
    line_4 = field(context, 'ny.source_documents.it221_2025_fill_in.page_1.field_15', type='money')
    if line_1 is None and line_2 is None and (line_3 is None) and (line_4 is None):
        return no_value(evidence=[embedded('Column B (your spouse)'), embedded('5 Add lines 2, 3, and 4. Enter the total..............................................')])
    l2 = field(context, 'ny.source_documents.it221_2025_fill_in.page_1.field_11', type='money', blank='zero')
    l3 = field(context, 'ny.source_documents.it221_2025_fill_in.page_1.field_13', type='money', blank='zero')
    l4 = field(context, 'ny.source_documents.it221_2025_fill_in.page_1.field_15', type='money', blank='zero')
    return value(l2 + l3 + l4, evidence=[embedded('Column B (your spouse)'), embedded('5 Add lines 2, 3, and 4. Enter the total..............................................')])

@field_rule(target='ny.source_documents.it221_2025_fill_in.page_1.field_18', type='money', mode='calculated', provides='total_excludable_disability_pay_combined')
def total_excludable_disability_pay_combined(context):
    evidence = [embedded('6 Add amounts on line 5, columns A and B. Enter the total..............................................................'), embedded('6')]
    col_a = field(context, 'ny.source_documents.it221_2025_fill_in.page_1.field_16', type='money')
    col_b = field(context, 'ny.source_documents.it221_2025_fill_in.page_1.field_17', type='money')
    if col_a is None and col_b is None:
        return no_value(evidence=[embedded('6 Add amounts on line 5, columns A and B. Enter the total..............................................................'), embedded('6')])
    col_a_val = field(context, 'ny.source_documents.it221_2025_fill_in.page_1.field_16', type='money', blank='zero')
    col_b_val = field(context, 'ny.source_documents.it221_2025_fill_in.page_1.field_17', type='money', blank='zero')
    return value(col_a_val + col_b_val, evidence=[embedded('6 Add amounts on line 5, columns A and B. Enter the total..............................................................'), embedded('6')])

@field_rule(target='ny.source_documents.it221_2025_fill_in.page_1.field_19', type='money', mode='copied')
def federal_agi_line_7(context):
    evidence = [embedded('7 Enter amount from Form IT-201, line 19, or'), embedded('Form IT-203, line 19, Federal amount column ...........................................................................'), embedded('7')]
    fagi = semantic_value(context, 'federal_adjusted_gross_income', type='money')
    if fagi is None:
        fagi = semantic_value(context, 'federal_adjusted_gross_income.federal', type='money')
    if fagi is None:
        fagi = fact(context, 'federal_adjusted_gross_income', type='money', label='Federal adjusted gross income')
    if fagi is None:
        return no_value(evidence=[embedded('7 Enter amount from Form IT-201, line 19, or'), embedded('Form IT-203, line 19, Federal amount column ...........................................................................'), embedded('7')])
    return value(fagi, evidence=[embedded('7 Enter amount from Form IT-201, line 19, or'), embedded('Form IT-203, line 19, Federal amount column ...........................................................................'), embedded('7')])

@field_rule(target='ny.source_documents.it221_2025_fill_in.page_1.field_20', type='money', mode='calculated', provides='excess_agi_over_base')
def excess_agi_over_base(context):
    evidence = [embedded('8 Amount used to figure any exclusion decrease\u2009.............................................................................'), embedded('15000.00'), embedded('9 Subtract line 8 from line 7. If line 8 is larger than line 7, enter 0\u2009....................................................'), embedded('9'), instruction('ny.source_documents.it221i_2025.section_0006', 'This exclusion\ngoes down, dollar for dollar, by any amount over $15,000 on\nline 7.')]
    line_7 = field(context, 'ny.source_documents.it221_2025_fill_in.page_1.field_19', type='money')
    if line_7 is None:
        return no_value(evidence=[embedded('8 Amount used to figure any exclusion decrease\u2009.............................................................................'), embedded('15000.00'), embedded('9 Subtract line 8 from line 7. If line 8 is larger than line 7, enter 0\u2009....................................................'), embedded('9'), instruction('ny.source_documents.it221i_2025.section_0006', 'This exclusion\ngoes down, dollar for dollar, by any amount over $15,000 on\nline 7.')])
    line_8 = dollars(15000)
    if line_8 >= line_7:
        return value(dollars(0), evidence=[embedded('8 Amount used to figure any exclusion decrease\u2009.............................................................................'), embedded('15000.00'), embedded('9 Subtract line 8 from line 7. If line 8 is larger than line 7, enter 0\u2009....................................................'), embedded('9'), instruction('ny.source_documents.it221i_2025.section_0006', 'This exclusion\ngoes down, dollar for dollar, by any amount over $15,000 on\nline 7.')])
    return value(line_7 - line_8, evidence=[embedded('8 Amount used to figure any exclusion decrease\u2009.............................................................................'), embedded('15000.00'), embedded('9 Subtract line 8 from line 7. If line 8 is larger than line 7, enter 0\u2009....................................................'), embedded('9'), instruction('ny.source_documents.it221i_2025.section_0006', 'This exclusion\ngoes down, dollar for dollar, by any amount over $15,000 on\nline 7.')])

@field_rule(target='ny.source_documents.it221_2025_fill_in.page_1.field_21', type='money', mode='calculated', provides='allowable_disability_income_exclusion')
def allowable_disability_income_exclusion(context):
    evidence = [embedded('10 Subtract line 9 from line 6. If line 9 is larger than line 6, stop;'), embedded('you cannot claim any disability income exclusion ..................................................................... 10')]
    line_6 = field(context, 'ny.source_documents.it221_2025_fill_in.page_1.field_18', type='money')
    line_9 = field(context, 'ny.source_documents.it221_2025_fill_in.page_1.field_20', type='money')
    if line_6 is None or line_9 is None:
        return no_value(evidence=[embedded('10 Subtract line 9 from line 6. If line 9 is larger than line 6, stop;'), embedded('you cannot claim any disability income exclusion ..................................................................... 10')])
    if line_9 > line_6:
        return no_value(evidence=[embedded('10 Subtract line 9 from line 6. If line 9 is larger than line 6, stop;'), embedded('you cannot claim any disability income exclusion ..................................................................... 10')])
    return value(line_6 - line_9, evidence=[embedded('10 Subtract line 9 from line 6. If line 9 is larger than line 6, stop;'), embedded('you cannot claim any disability income exclusion ..................................................................... 10')])

@field_rule(target='ny.source_documents.it221_2025_fill_in.page_1.field_22', type='money', mode='calculated', provides='disability_income_exclusion_taxpayer')
def disability_income_exclusion_taxpayer(context):
    evidence = [embedded('Column A (yourself)'), embedded('11 Enter line 10 amount in Column A. This is your disability income'), embedded('exclusion. However, if both spouses received disability pay,'), embedded('see instructions for proration. .................................................... 11'), instruction('ny.source_documents.it221i_2025.section_0006', 'Line 11: Enter the amount from line 10 in Column A. This is your\ndisability income exclusion.'), instruction('ny.source_documents.it221i_2025.section_0006', 'If both spouses received disability pay, you must prorate the\namount you entered on line 10 based on the amount of disability\npay received by each spouse (line 1) and entered on line 11 in\nthe appropriate columns.')]
    line_10 = field(context, 'ny.source_documents.it221_2025_fill_in.page_1.field_21', type='money')
    if line_10 is None:
        return no_value(evidence=[embedded('Column A (yourself)'), embedded('11 Enter line 10 amount in Column A. This is your disability income'), embedded('exclusion. However, if both spouses received disability pay,'), embedded('see instructions for proration. .................................................... 11'), instruction('ny.source_documents.it221i_2025.section_0006', 'Line 11: Enter the amount from line 10 in Column A. This is your\ndisability income exclusion.'), instruction('ny.source_documents.it221i_2025.section_0006', 'If both spouses received disability pay, you must prorate the\namount you entered on line 10 based on the amount of disability\npay received by each spouse (line 1) and entered on line 11 in\nthe appropriate columns.')])
    line_1_a = field(context, 'ny.source_documents.it221_2025_fill_in.page_1.field_8', type='money')
    line_1_b = field(context, 'ny.source_documents.it221_2025_fill_in.page_1.field_9', type='money')
    has_a = line_1_a is not None and line_1_a > dollars(0)
    has_b = line_1_b is not None and line_1_b > dollars(0)
    if has_a and has_b:
        total_pay = line_1_a + line_1_b
        taxpayer_amount = round_dollars(line_10 * (line_1_a / total_pay))
        return value(taxpayer_amount, evidence=[embedded('Column A (yourself)'), embedded('11 Enter line 10 amount in Column A. This is your disability income'), embedded('exclusion. However, if both spouses received disability pay,'), embedded('see instructions for proration. .................................................... 11'), instruction('ny.source_documents.it221i_2025.section_0006', 'Line 11: Enter the amount from line 10 in Column A. This is your\ndisability income exclusion.'), instruction('ny.source_documents.it221i_2025.section_0006', 'If both spouses received disability pay, you must prorate the\namount you entered on line 10 based on the amount of disability\npay received by each spouse (line 1) and entered on line 11 in\nthe appropriate columns.')])
    if has_b and (not has_a):
        return no_value(evidence=[embedded('Column A (yourself)'), embedded('11 Enter line 10 amount in Column A. This is your disability income'), embedded('exclusion. However, if both spouses received disability pay,'), embedded('see instructions for proration. .................................................... 11'), instruction('ny.source_documents.it221i_2025.section_0006', 'Line 11: Enter the amount from line 10 in Column A. This is your\ndisability income exclusion.'), instruction('ny.source_documents.it221i_2025.section_0006', 'If both spouses received disability pay, you must prorate the\namount you entered on line 10 based on the amount of disability\npay received by each spouse (line 1) and entered on line 11 in\nthe appropriate columns.')])
    return value(line_10, evidence=[embedded('Column A (yourself)'), embedded('11 Enter line 10 amount in Column A. This is your disability income'), embedded('exclusion. However, if both spouses received disability pay,'), embedded('see instructions for proration. .................................................... 11'), instruction('ny.source_documents.it221i_2025.section_0006', 'Line 11: Enter the amount from line 10 in Column A. This is your\ndisability income exclusion.'), instruction('ny.source_documents.it221i_2025.section_0006', 'If both spouses received disability pay, you must prorate the\namount you entered on line 10 based on the amount of disability\npay received by each spouse (line 1) and entered on line 11 in\nthe appropriate columns.')])

@field_rule(target='ny.source_documents.it221_2025_fill_in.page_1.field_23', type='money', mode='calculated', provides='disability_income_exclusion_spouse')
def disability_income_exclusion_spouse(context):
    evidence = [embedded('Column B (your spouse)'), embedded('11 Enter line 10 amount in Column A. This is your disability income'), embedded('exclusion. However, if both spouses received disability pay,'), embedded('see instructions for proration. .................................................... 11'), instruction('ny.source_documents.it221i_2025.section_0006', 'If both spouses received disability pay, you must prorate the\namount you entered on line 10 based on the amount of disability\npay received by each spouse (line 1) and entered on line 11 in\nthe appropriate columns.')]
    line_10 = field(context, 'ny.source_documents.it221_2025_fill_in.page_1.field_21', type='money')
    if line_10 is None:
        return no_value(evidence=[embedded('Column B (your spouse)'), embedded('11 Enter line 10 amount in Column A. This is your disability income'), embedded('exclusion. However, if both spouses received disability pay,'), embedded('see instructions for proration. .................................................... 11'), instruction('ny.source_documents.it221i_2025.section_0006', 'If both spouses received disability pay, you must prorate the\namount you entered on line 10 based on the amount of disability\npay received by each spouse (line 1) and entered on line 11 in\nthe appropriate columns.')])
    line_1_a = field(context, 'ny.source_documents.it221_2025_fill_in.page_1.field_8', type='money')
    line_1_b = field(context, 'ny.source_documents.it221_2025_fill_in.page_1.field_9', type='money')
    has_a = line_1_a is not None and line_1_a > dollars(0)
    has_b = line_1_b is not None and line_1_b > dollars(0)
    if has_a and has_b:
        total_pay = line_1_a + line_1_b
        spouse_amount = round_dollars(line_10 * (line_1_b / total_pay))
        return value(spouse_amount, evidence=[embedded('Column B (your spouse)'), embedded('11 Enter line 10 amount in Column A. This is your disability income'), embedded('exclusion. However, if both spouses received disability pay,'), embedded('see instructions for proration. .................................................... 11'), instruction('ny.source_documents.it221i_2025.section_0006', 'If both spouses received disability pay, you must prorate the\namount you entered on line 10 based on the amount of disability\npay received by each spouse (line 1) and entered on line 11 in\nthe appropriate columns.')])
    if has_b and (not has_a):
        return value(line_10, evidence=[embedded('Column B (your spouse)'), embedded('11 Enter line 10 amount in Column A. This is your disability income'), embedded('exclusion. However, if both spouses received disability pay,'), embedded('see instructions for proration. .................................................... 11'), instruction('ny.source_documents.it221i_2025.section_0006', 'If both spouses received disability pay, you must prorate the\namount you entered on line 10 based on the amount of disability\npay received by each spouse (line 1) and entered on line 11 in\nthe appropriate columns.')])
    return no_value(evidence=[embedded('Column B (your spouse)'), embedded('11 Enter line 10 amount in Column A. This is your disability income'), embedded('exclusion. However, if both spouses received disability pay,'), embedded('see instructions for proration. .................................................... 11'), instruction('ny.source_documents.it221i_2025.section_0006', 'If both spouses received disability pay, you must prorate the\namount you entered on line 10 based on the amount of disability\npay received by each spouse (line 1) and entered on line 11 in\nthe appropriate columns.')])

@field_rule(target='ny.source_documents.it221_2025_fill_in.page_1.field_24', type='boolean', mode='user_entry')
def previously_filed_physician_statement_continued_disability(context):
    evidence = [embedded('Statement of permanent and total disability'), embedded('If you filed a Physician’s statement for this disability for tax year 1984, or you filed a Physician’s statement for tax\nyears after 1984 and your physician marked an X in box B on the Physician’s statement, and due to your continued\ndisabled condition you were unable to engage in any substantial gainful activity in this tax year, mark an X in this box ...........')]
    result = fact(context, 'previously_filed_physician_statement_continued_disability', type='boolean', label='Statement of permanent and total disability: If you filed a Physician’s statement for this disability for tax year 1984, or you filed a Physician’s statement for tax years after 1984 and your physician marked an X in box B on the Physician’s statement, and due to your continued disabled condition you were unable to engage in any substantial gainful activity in this tax year, mark an X in this box')
    if result is None:
        return no_value(evidence=[embedded('Statement of permanent and total disability'), embedded('If you filed a Physician’s statement for this disability for tax year 1984, or you filed a Physician’s statement for tax\nyears after 1984 and your physician marked an X in box B on the Physician’s statement, and due to your continued\ndisabled condition you were unable to engage in any substantial gainful activity in this tax year, mark an X in this box ...........')])
    return value(result, evidence=[embedded('Statement of permanent and total disability'), embedded('If you filed a Physician’s statement for this disability for tax year 1984, or you filed a Physician’s statement for tax\nyears after 1984 and your physician marked an X in box B on the Physician’s statement, and due to your continued\ndisabled condition you were unable to engage in any substantial gainful activity in this tax year, mark an X in this box ...........')])

@field_rule(target='ny.source_documents.it221_2025_fill_in.page_2.field_1', type='text', mode='user_entry')
def patient_name(context):
    evidence = [embedded('I certify that:\n\nName of patient')]
    name = fact(context, 'patient_name', type='text', label='Name of patient')
    if name is None:
        return no_value(evidence=[embedded('I certify that:\n\nName of patient')])
    return value(name, evidence=[embedded('I certify that:\n\nName of patient')])

@field_rule(target='ny.source_documents.it221_2025_fill_in.page_2.field_2', type='date', mode='user_entry')
def patient_retirement_date(context):
    evidence = [embedded('Date retired if after December 31, 1976 (mmddyyyy)')]
    ret_date = fact(context, 'patient_retirement_date', type='date', label='Date retired if after December 31, 1976 (mmddyyyy)')
    if ret_date is None:
        return no_value(evidence=[embedded('Date retired if after December 31, 1976 (mmddyyyy)')])
    return value(ret_date, evidence=[embedded('Date retired if after December 31, 1976 (mmddyyyy)')])

@field_rule(target='ny.source_documents.it221_2025_fill_in.page_2.field_3', type='choice', mode='choice')
def physician_statement_certification_type_box_a(context):
    evidence = [embedded('Mark an X in box A or B below and sign. Mark only one box.'), embedded('A\nThe disability has lasted or can be expected\nto last continuously for at least a year.............')]
    cert_type = choice(context, 'physician_statement_certification_type', label='Physician statement certification type', options={'A': 'The disability has lasted or can be expected to last continuously for at least a year', 'B': 'There is no reasonable probability that the disabled condition will ever improve'})
    if cert_type == 'A':
        return value('A', evidence=[embedded('Mark an X in box A or B below and sign. Mark only one box.'), embedded('A\nThe disability has lasted or can be expected\nto last continuously for at least a year.............')])
    return no_value(evidence=[embedded('Mark an X in box A or B below and sign. Mark only one box.'), embedded('A\nThe disability has lasted or can be expected\nto last continuously for at least a year.............')])

@field_rule(target='ny.source_documents.it221_2025_fill_in.page_2.field_4', type='date', mode='user_entry')
def physician_signature_date_box_a(context):
    evidence = [embedded('Physician’s signature\nDate')]
    sig_date = fact(context, 'physician_signature_date.box_a', type='date', label='A Physician’s signature Date')
    if sig_date is None:
        return no_value(evidence=[embedded('Physician’s signature\nDate')])
    return value(sig_date, evidence=[embedded('Physician’s signature\nDate')])

@field_rule(target='ny.source_documents.it221_2025_fill_in.page_2.field_5', type='choice', mode='choice')
def physician_statement_certification_type_box_b(context):
    evidence = [embedded('Mark an X in box A or B below and sign. Mark only one box.'), embedded('B\nThere is no reasonable probability that the\ndisabled condition will ever improve...............')]
    cert_type = choice(context, 'physician_statement_certification_type', label='Physician statement certification type', options={'A': 'The disability has lasted or can be expected to last continuously for at least a year', 'B': 'There is no reasonable probability that the disabled condition will ever improve'})
    if cert_type == 'B':
        return value('B', evidence=[embedded('Mark an X in box A or B below and sign. Mark only one box.'), embedded('B\nThere is no reasonable probability that the\ndisabled condition will ever improve...............')])
    return no_value(evidence=[embedded('Mark an X in box A or B below and sign. Mark only one box.'), embedded('B\nThere is no reasonable probability that the\ndisabled condition will ever improve...............')])

@field_rule(target='ny.source_documents.it221_2025_fill_in.page_2.field_6', type='date', mode='user_entry')
def physician_signature_date_box_b(context):
    evidence = [embedded('Physician’s signature\nDate')]
    sig_date = fact(context, 'physician_signature_date.box_b', type='date', label='B Physician’s signature Date')
    if sig_date is None:
        return no_value(evidence=[embedded('Physician’s signature\nDate')])
    return value(sig_date, evidence=[embedded('Physician’s signature\nDate')])

@field_rule(target='ny.source_documents.it221_2025_fill_in.page_2.field_7', type='text', mode='user_entry')
def physician_name(context):
    evidence = [embedded('Physician’s name (print or type)')]
    name = fact(context, 'physician_name', type='text', label='Physician’s name (print or type)')
    if name is None:
        return no_value(evidence=[embedded('Physician’s name (print or type)')])
    return value(name, evidence=[embedded('Physician’s name (print or type)')])

@field_rule(target='ny.source_documents.it221_2025_fill_in.page_2.field_8', type='text', mode='user_entry')
def physician_address(context):
    evidence = [embedded('Physician’s address')]
    addr = fact(context, 'physician_address', type='text', label='Physician’s address')
    if addr is None:
        return no_value(evidence=[embedded('Physician’s address')])
    return value(addr, evidence=[embedded('Physician’s address')])
