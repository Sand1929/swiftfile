@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_1",
    type="text",
    mode="copied",
)
def names_as_shown_on_form_it_203(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name as shown on income tax return or sales and use tax return",
    )
    return value(name, evidence=[embedded("Name(s) and occupation(s) as shown on Form IT-203")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_2",
    type="text",
    mode="copied",
)
def occupations_as_shown_on_form_it_203(context):
    occupation = fact(
        context,
        "taxpayer_occupation",
        type="text",
        label="Your occupation",
    )
    return value(occupation, evidence=[embedded("Name(s) and occupation(s) as shown on Form IT-203")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_3",
    type="text",
    mode="copied",
)
def your_social_security_number(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security number",
    )
    return value(ssn, evidence=[embedded("Your Social Security number")])

@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_4",
    type="whole_number",
    mode="user_entry",
)
def wage_allocation_total_days_job_1(context):
    days = fact(
        context,
        "wage_allocation_total_days.job_1",
        type="whole_number",
        label="1a Total days (see instructions)",
    )
    return value(days, evidence=[embedded("1a Total days (see instructions)")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_5",
    type="whole_number",
    mode="user_entry",
)
def wage_allocation_nonworking_saturdays_sundays_job_1(context):
    days = fact(
        context,
        "wage_allocation_nonworking_saturdays_sundays.job_1",
        type="whole_number",
        label="1b Saturdays and Sundays (not worked)",
    )
    return value(days, evidence=[embedded("1b Saturdays and Sundays (not worked)")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_6",
    type="whole_number",
    mode="user_entry",
)
def wage_allocation_nonworking_holidays_job_1(context):
    days = fact(
        context,
        "wage_allocation_nonworking_holidays.job_1",
        type="whole_number",
        label="1c Holidays (not worked)",
    )
    return value(days, evidence=[embedded("1c Holidays (not worked)")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_7",
    type="whole_number",
    mode="user_entry",
)
def wage_allocation_nonworking_sick_leave_job_1(context):
    days = fact(
        context,
        "wage_allocation_nonworking_sick_leave.job_1",
        type="whole_number",
        label="1d Sick leave",
    )
    return value(days, evidence=[embedded("1d Sick leave")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_8",
    type="whole_number",
    mode="user_entry",
)
def wage_allocation_nonworking_vacation_job_1(context):
    days = fact(
        context,
        "wage_allocation_nonworking_vacation.job_1",
        type="whole_number",
        label="1e Vacation",
    )
    return value(days, evidence=[embedded("1e Vacation")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_9",
    type="whole_number",
    mode="user_entry",
)
def wage_allocation_nonworking_other_days_job_1(context):
    days = fact(
        context,
        "wage_allocation_nonworking_other_days.job_1",
        type="whole_number",
        label="1f Other nonworking days",
    )
    return value(days, evidence=[embedded("1f Other nonworking days")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_10",
    type="whole_number",
    mode="calculated",
    provides="wage_allocation_total_nonworking_days_job_1",
)
def wage_allocation_total_nonworking_days_calc_job_1(context):
    source = embedded("1g Total nonworking days (add lines 1b through 1f)")
    line_1a = field(context, "ny.source_documents.it203b_2025_fill_in.page_1.field_4", type="whole_number")
    line_1b_raw = field(context, "ny.source_documents.it203b_2025_fill_in.page_1.field_5", type="whole_number")
    line_1c_raw = field(context, "ny.source_documents.it203b_2025_fill_in.page_1.field_6", type="whole_number")
    line_1d_raw = field(context, "ny.source_documents.it203b_2025_fill_in.page_1.field_7", type="whole_number")
    line_1e_raw = field(context, "ny.source_documents.it203b_2025_fill_in.page_1.field_8", type="whole_number")
    line_1f_raw = field(context, "ny.source_documents.it203b_2025_fill_in.page_1.field_9", type="whole_number")
    if (
        line_1a is None
        and line_1b_raw is None
        and line_1c_raw is None
        and line_1d_raw is None
        and line_1e_raw is None
        and line_1f_raw is None
    ):
        return no_value(evidence=[source])
    line_1b = field(context, "ny.source_documents.it203b_2025_fill_in.page_1.field_5", type="whole_number", blank="zero")
    line_1c = field(context, "ny.source_documents.it203b_2025_fill_in.page_1.field_6", type="whole_number", blank="zero")
    line_1d = field(context, "ny.source_documents.it203b_2025_fill_in.page_1.field_7", type="whole_number", blank="zero")
    line_1e = field(context, "ny.source_documents.it203b_2025_fill_in.page_1.field_8", type="whole_number", blank="zero")
    line_1f = field(context, "ny.source_documents.it203b_2025_fill_in.page_1.field_9", type="whole_number", blank="zero")
    return value(line_1b + line_1c + line_1d + line_1e + line_1f, evidence=[source])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_11",
    type="whole_number",
    mode="calculated",
    provides="wage_allocation_total_days_worked_job_1",
)
def wage_allocation_total_days_worked_calc_job_1(context):
    source = embedded("1h Total days worked in year at this job (subtract line 1g from line 1a)")
    line_1a = field(context, "ny.source_documents.it203b_2025_fill_in.page_1.field_4", type="whole_number")
    line_1g = field(context, "ny.source_documents.it203b_2025_fill_in.page_1.field_10", type="whole_number", blank="zero")
    if line_1a is None:
        return no_value(evidence=[source])
    return value(line_1a - line_1g, evidence=[source])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_12",
    type="whole_number",
    mode="user_entry",
)
def wage_allocation_days_worked_outside_nys_job_1(context):
    days = fact(
        context,
        "wage_allocation_days_worked_outside_nys.job_1",
        type="whole_number",
        label="1i Total days included in line 1h worked outside New York State",
    )
    return value(days, evidence=[embedded("1i Total days included in line 1h worked outside New York State")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_13",
    type="whole_number",
    mode="user_entry",
)
def wage_allocation_days_worked_at_home_job_1(context):
    days = fact(
        context,
        "wage_allocation_days_worked_at_home.job_1",
        type="whole_number",
        label="1j Enter number of days worked at home included in line 1i amount",
    )
    return value(days, evidence=[embedded("1j Enter number of days worked at home included in line 1i amount")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_14",
    type="whole_number",
    mode="calculated",
    provides="wage_allocation_days_worked_outside_nys_net_home_job_1",
)
def wage_allocation_days_worked_outside_nys_net_home_calc_job_1(context):
    source = embedded("1k Subtract line 1j from line 1i")
    line_1i = field(context, "ny.source_documents.it203b_2025_fill_in.page_1.field_12", type="whole_number")
    line_1j = field(context, "ny.source_documents.it203b_2025_fill_in.page_1.field_13", type="whole_number", blank="zero")
    if line_1i is None:
        return no_value(evidence=[source])
    return value(line_1i - line_1j, evidence=[source])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_15",
    type="whole_number",
    mode="calculated",
    provides="wage_allocation_days_worked_in_nys_job_1",
)
def wage_allocation_days_worked_in_nys_calc_job_1(context):
    source = embedded("1l Days worked in New York State (subtract line 1k from line 1h)")
    line_1h = field(context, "ny.source_documents.it203b_2025_fill_in.page_1.field_11", type="whole_number")
    line_1k = field(context, "ny.source_documents.it203b_2025_fill_in.page_1.field_14", type="whole_number", blank="zero")
    if line_1h is None:
        return no_value(evidence=[source])
    return value(line_1h - line_1k, evidence=[source])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_16",
    type="whole_number",
    mode="copied",
)
def wage_allocation_days_from_line_1h_copied_job_1(context):
    source = embedded("1m Enter number of days from line 1h above")
    val = field(
        context,
        "ny.source_documents.it203b_2025_fill_in.page_1.field_11",
        type="whole_number",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_17",
    type="rate",
    mode="calculated",
    provides="wage_allocation_nys_percentage_job_1",
)
def wage_allocation_nys_percentage_calc_job_1(context):
    source = embedded("1n Divide line 1l by line 1m; round the result to the fourth decimal place")
    line_1l = field(context, "ny.source_documents.it203b_2025_fill_in.page_1.field_15", type="whole_number")
    line_1m = field(context, "ny.source_documents.it203b_2025_fill_in.page_1.field_16", type="whole_number")
    if line_1l is None or line_1m is None or line_1m <= 0:
        return no_value(evidence=[source])
    return value(round_rate(min(max(0, line_1l), line_1m) / line_1m, 4), evidence=[source])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_18",
    type="money",
    mode="user_entry",
)
def wage_allocation_wages_to_allocate_job_1(context):
    wages = fact(
        context,
        "wage_allocation_wages_to_allocate.job_1",
        type="money",
        label="1o Wages, salaries, tips, etc. (to be allocated)",
    )
    return value(wages, evidence=[embedded("1o Wages, salaries, tips, etc. (to be allocated)")])

@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_19",
    type="money",
    mode="calculated",
    provides="wage_allocation_nys_allocated_wage_income_job_1",
)
def wage_allocation_nys_allocated_wage_income_calc_job_1(context):
    source = embedded("1p New York State allocated wage and salary income (multiply line 1n by line 1o)")
    line_1n = field(
        context,
        "ny.source_documents.it203b_2025_fill_in.page_1.field_17",
        type="rate",
    )
    line_1o = field(
        context,
        "ny.source_documents.it203b_2025_fill_in.page_1.field_18",
        type="money",
    )
    if line_1n is None or line_1o is None:
        return no_value(evidence=[source])
    return value(round_cents(line_1n * line_1o), evidence=[source])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_20",
    type="boolean",
    mode="user_entry",
)
def living_quarters_maintained_entire_year(context):
    maintained = fact(
        context,
        "living_quarters_maintained_entire_year_indicator",
        type="boolean",
        label="Mark an X in the box if NYS living quarters were maintained for you or by you for the entire tax year",
    )
    return value(
        maintained,
        evidence=[
            embedded("Mark an X in the box if NYS living quarters were maintained for you or by you for the entire tax year")
        ],
    )


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_21",
    type="text",
    mode="user_entry",
)
def living_quarters_street_address_1(context):
    address = fact(
        context,
        "living_quarters_street_address.living_quarters_1",
        type="text",
        label="A – Street address",
    )
    return value(address, evidence=[embedded("A – Street address")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_22",
    type="text",
    mode="user_entry",
)
def living_quarters_city_1(context):
    city_val = fact(
        context,
        "living_quarters_city.living_quarters_1",
        type="text",
        label="B – City, village, or post office",
    )
    return value(city_val, evidence=[embedded("B – City, village, or post office")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_23",
    type="text",
    mode="user_entry",
)
def living_quarters_zip_code_1(context):
    zip_code_val = fact(
        context,
        "living_quarters_zip_code.living_quarters_1",
        type="text",
        label="D – ZIP code",
    )
    return value(zip_code_val, evidence=[embedded("D – ZIP code")])

@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_24",
    type="boolean",
    mode="user_entry",
)
def living_quarters_still_maintained_1(context):
    maintained = fact(
        context,
        "living_quarters_still_maintained_indicator.living_quarters_1",
        type="boolean",
        label="For column E, mark an X in the box if the living quarters are still maintained for or by you.",
    )
    return value(
        maintained,
        evidence=[
            embedded("For column E, mark an X in the box if the living quarters are still maintained for or by you.")
        ],
    )


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_25",
    type="text",
    mode="user_entry",
)
def living_quarters_street_address_2(context):
    address = fact(
        context,
        "living_quarters_street_address.living_quarters_2",
        type="text",
        label="A – Street address",
    )
    return value(address, evidence=[embedded("A – Street address")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_26",
    type="text",
    mode="user_entry",
)
def living_quarters_city_2(context):
    city_val = fact(
        context,
        "living_quarters_city.living_quarters_2",
        type="text",
        label="B – City, village, or post office",
    )
    return value(city_val, evidence=[embedded("B – City, village, or post office")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_27",
    type="text",
    mode="user_entry",
)
def living_quarters_zip_code_2(context):
    zip_code_val = fact(
        context,
        "living_quarters_zip_code.living_quarters_2",
        type="text",
        label="D – ZIP code",
    )
    return value(zip_code_val, evidence=[embedded("D – ZIP code")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_28",
    type="boolean",
    mode="user_entry",
)
def living_quarters_still_maintained_2(context):
    maintained = fact(
        context,
        "living_quarters_still_maintained_indicator.living_quarters_2",
        type="boolean",
        label="For column E, mark an X in the box if the living quarters are still maintained for or by you.",
    )
    return value(
        maintained,
        evidence=[
            embedded("For column E, mark an X in the box if the living quarters are still maintained for or by you.")
        ],
    )

@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_29",
    type="text",
    mode="user_entry",
)
def living_quarters_street_address_3(context):
    address = fact(
        context,
        "living_quarters_street_address.living_quarters_3",
        type="text",
        label="A – Street address",
    )
    return value(address, evidence=[embedded("A – Street address")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_30",
    type="text",
    mode="user_entry",
)
def living_quarters_city_3(context):
    city_val = fact(
        context,
        "living_quarters_city.living_quarters_3",
        type="text",
        label="B – City, village, or post office",
    )
    return value(city_val, evidence=[embedded("B – City, village, or post office")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_31",
    type="text",
    mode="user_entry",
)
def living_quarters_zip_code_3(context):
    zip_code_val = fact(
        context,
        "living_quarters_zip_code.living_quarters_3",
        type="text",
        label="D – ZIP code",
    )
    return value(zip_code_val, evidence=[embedded("D – ZIP code")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_32",
    type="boolean",
    mode="user_entry",
)
def living_quarters_still_maintained_3(context):
    maintained = fact(
        context,
        "living_quarters_still_maintained_indicator.living_quarters_3",
        type="boolean",
        label="For column E, mark an X in the box if the living quarters are still maintained for or by you.",
    )
    return value(
        maintained,
        evidence=[
            embedded("For column E, mark an X in the box if the living quarters are still maintained for or by you.")
        ],
    )


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_33",
    type="text",
    mode="user_entry",
)
def living_quarters_street_address_4(context):
    address = fact(
        context,
        "living_quarters_street_address.living_quarters_4",
        type="text",
        label="A – Street address",
    )
    return value(address, evidence=[embedded("A – Street address")])

@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_34",
    type="text",
    mode="user_entry",
)
def living_quarters_city_4(context):
    city_val = fact(
        context,
        "living_quarters_city.living_quarters_4",
        type="text",
        label="B – City, village, or post office",
    )
    return value(city_val, evidence=[embedded("B – City, village, or post office")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_35",
    type="text",
    mode="user_entry",
)
def living_quarters_zip_code_4(context):
    zip_code_val = fact(
        context,
        "living_quarters_zip_code.living_quarters_4",
        type="text",
        label="D – ZIP code",
    )
    return value(zip_code_val, evidence=[embedded("D – ZIP code")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_36",
    type="boolean",
    mode="user_entry",
)
def living_quarters_still_maintained_4(context):
    maintained = fact(
        context,
        "living_quarters_still_maintained_indicator.living_quarters_4",
        type="boolean",
        label="For column E, mark an X in the box if the living quarters are still maintained for or by you.",
    )
    return value(
        maintained,
        evidence=[
            embedded("For column E, mark an X in the box if the living quarters are still maintained for or by you.")
        ],
    )


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_1.field_37",
    type="whole_number",
    mode="user_entry",
)
def days_spent_in_nys_tax_year(context):
    days = fact(
        context,
        "days_spent_in_nys",
        type="whole_number",
        label="Enter the number of days spent in New York State in this tax year",
    )
    return value(
        days,
        evidence=[embedded("Enter the number of days spent in New York State in this tax year")],
    )


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_1",
    type="text",
    mode="copied",
)
def enter_your_social_security_number_page_2(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security number",
    )
    return value(ssn, evidence=[embedded("Enter your Social Security number")])

@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_2",
    type="choice",
    mode="choice",
)
def claimed_as_dependent_indicator_yes(context):
    answer = choice(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        label="1 Are you claimed as a dependent on another taxpayer’s New York State tax return for this tax year?",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if answer == "yes":
        return value("yes", evidence=[embedded("Yes")])
    return no_value(evidence=[embedded("Yes")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_3",
    type="choice",
    mode="choice",
)
def claimed_as_dependent_indicator_no(context):
    answer = choice(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        label="1 Are you claimed as a dependent on another taxpayer’s New York State tax return for this tax year?",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if answer == "no":
        return value("no", evidence=[embedded("No")])
    return no_value(evidence=[embedded("No")])

@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_4",
    type="text",
    mode="user_entry",
)
def eligible_student_1_first_name(context):
    first_name = fact(
        context,
        "college_tuition_student_first_name.student_1",
        type="text",
        label="Eligible student 1 A First name",
    )
    return value(first_name, evidence=[embedded("First name")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_5",
    type="text",
    mode="user_entry",
)
def eligible_student_1_middle_initial(context):
    mi = fact(
        context,
        "college_tuition_student_middle_initial.student_1",
        type="text",
        label="Eligible student 1 A MI",
    )
    return value(mi, evidence=[embedded("MI")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_6",
    type="text",
    mode="user_entry",
)
def eligible_student_1_last_name(context):
    last_name = fact(
        context,
        "college_tuition_student_last_name.student_1",
        type="text",
        label="Eligible student 1 A Last name",
    )
    return value(last_name, evidence=[embedded("Last name")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_7",
    type="text",
    mode="user_entry",
)
def eligible_student_1_suffix(context):
    suffix = fact(
        context,
        "college_tuition_student_suffix.student_1",
        type="text",
        label="Eligible student 1 A Suffix",
    )
    return value(suffix, evidence=[embedded("Suffix")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_8",
    type="text",
    mode="user_entry",
)
def eligible_student_1_ssn(context):
    ssn = fact(
        context,
        "college_tuition_student_ssn.student_1",
        type="text",
        label="Eligible student 1 B Social Security number",
    )
    return value(ssn, evidence=[embedded("B Social Security number")])

@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_9",
    type="date",
    mode="user_entry",
)
def eligible_student_1_dob(context):
    dob = fact(
        context,
        "college_tuition_student_dob.student_1",
        type="date",
        label="Eligible student 1 C Date of birth (mmddyyyy)",
    )
    return value(dob, evidence=[embedded("C Date of birth (mmddyyyy)")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_10",
    type="choice",
    mode="choice",
)
def eligible_student_1_claimed_as_dependent_yes(context):
    ans = choice(
        context,
        "college_tuition_student_claimed_as_dependent_indicator.student_1",
        label="Eligible student 1 D Is the student claimed as a dependent on your NYS return?",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if ans == "yes":
        return value("yes", evidence=[embedded("Yes")])
    return no_value(evidence=[embedded("Yes")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_11",
    type="choice",
    mode="choice",
)
def eligible_student_1_claimed_as_dependent_no(context):
    ans = choice(
        context,
        "college_tuition_student_claimed_as_dependent_indicator.student_1",
        label="Eligible student 1 D Is the student claimed as a dependent on your NYS return?",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if ans == "no":
        return value("no", evidence=[embedded("No")])
    return no_value(evidence=[embedded("No")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_12",
    type="text",
    mode="user_entry",
)
def eligible_student_1_college_ein(context):
    ein = fact(
        context,
        "college_tuition_college_ein.student_1",
        type="text",
        label="Eligible student 1 E EIN of college or university (see instructions)",
    )
    return value(ein, evidence=[embedded("EIN of college or university (see instructions)")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_13",
    type="text",
    mode="user_entry",
)
def eligible_student_1_college_name(context):
    name = fact(
        context,
        "college_tuition_college_name.student_1",
        type="text",
        label="Eligible student 1 F Name of college or university (see instructions)",
    )
    return value(name, evidence=[embedded("Name of college or university (see instructions)")])

@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_14",
    type="choice",
    mode="choice",
)
def eligible_student_1_undergraduate_expenses_yes(context):
    ans = choice(
        context,
        "college_tuition_undergraduate_expenses_indicator.student_1",
        label="Eligible student 1 G Were expenses for undergraduate tuition? (see instructions)",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if ans == "yes":
        return value("yes", evidence=[embedded("Yes")])
    return no_value(evidence=[embedded("Yes")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_15",
    type="choice",
    mode="choice",
)
def eligible_student_1_undergraduate_expenses_no(context):
    ans = choice(
        context,
        "college_tuition_undergraduate_expenses_indicator.student_1",
        label="Eligible student 1 G Were expenses for undergraduate tuition? (see instructions)",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if ans == "no":
        return value("no", evidence=[embedded("No")])
    return no_value(evidence=[embedded("No")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_16",
    type="money",
    mode="user_entry",
)
def eligible_student_1_qualified_expenses(context):
    expenses = fact(
        context,
        "college_tuition_qualified_expenses.student_1",
        type="money",
        label="Eligible student 1 H Amount of qualified college tuition expenses (see instructions)",
    )
    return value(
        expenses,
        evidence=[
            embedded("H Amount of qualified college tuition"),
            embedded("expenses (see instructions)"),
        ],
    )

@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_17",
    type="money",
    mode="calculated",
    provides="college_tuition_allowable_expenses_student_1",
)
def college_tuition_allowable_expenses_student_1_calc(context):
    source_embedded = embedded("of line H or 10,000")
    source_instr = instruction(
        "ny.source_documents.it203i_2025.section_0009",
        "Enter for each student listed on line A the lesser of $10,000\nor the amount of qualified college tuition expenses shown on\nline H.",
    )
    line_h = field(
        context,
        "ny.source_documents.it203b_2025_fill_in.page_2.field_16",
        type="money",
    )
    if line_h is None:
        return no_value(evidence=[source_embedded, source_instr])
    return value(
        min(line_h, dollars(10000)),
        evidence=[source_embedded, source_instr],
    )

@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_18",
    type="text",
    mode="user_entry",
)
def eligible_student_2_first_name(context):
    first_name = fact(
        context,
        "college_tuition_student_first_name.student_2",
        type="text",
        label="Eligible student 2 A First name",
    )
    return value(first_name, evidence=[embedded("First name")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_19",
    type="text",
    mode="user_entry",
)
def eligible_student_2_middle_initial(context):
    mi = fact(
        context,
        "college_tuition_student_middle_initial.student_2",
        type="text",
        label="Eligible student 2 A MI",
    )
    return value(mi, evidence=[embedded("MI")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_20",
    type="text",
    mode="user_entry",
)
def eligible_student_2_last_name(context):
    last_name = fact(
        context,
        "college_tuition_student_last_name.student_2",
        type="text",
        label="Eligible student 2 A Last name",
    )
    return value(last_name, evidence=[embedded("Last name")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_21",
    type="text",
    mode="user_entry",
)
def eligible_student_2_suffix(context):
    suffix = fact(
        context,
        "college_tuition_student_suffix.student_2",
        type="text",
        label="Eligible student 2 A Suffix",
    )
    return value(suffix, evidence=[embedded("Suffix")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_22",
    type="text",
    mode="user_entry",
)
def eligible_student_2_ssn(context):
    ssn = fact(
        context,
        "college_tuition_student_ssn.student_2",
        type="text",
        label="Eligible student 2 B Social Security number",
    )
    return value(ssn, evidence=[embedded("B Social Security number")])

@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_23",
    type="date",
    mode="user_entry",
)
def eligible_student_2_dob(context):
    dob = fact(
        context,
        "college_tuition_student_dob.student_2",
        type="date",
        label="Eligible student 2 C Date of birth (mmddyyyy)",
    )
    return value(dob, evidence=[embedded("C Date of birth (mmddyyyy)")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_24",
    type="choice",
    mode="choice",
)
def eligible_student_2_claimed_as_dependent_yes(context):
    ans = choice(
        context,
        "college_tuition_student_claimed_as_dependent_indicator.student_2",
        label="Eligible student 2 D Is the student claimed as a dependent on your NYS return? (see instructions)",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if ans == "yes":
        return value("yes", evidence=[embedded("Yes")])
    return no_value(evidence=[embedded("Yes")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_25",
    type="choice",
    mode="choice",
)
def eligible_student_2_claimed_as_dependent_no(context):
    ans = choice(
        context,
        "college_tuition_student_claimed_as_dependent_indicator.student_2",
        label="Eligible student 2 D Is the student claimed as a dependent on your NYS return? (see instructions)",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if ans == "no":
        return value("no", evidence=[embedded("No")])
    return no_value(evidence=[embedded("No")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_26",
    type="text",
    mode="user_entry",
)
def eligible_student_2_college_ein(context):
    ein = fact(
        context,
        "college_tuition_college_ein.student_2",
        type="text",
        label="Eligible student 2 E EIN of college or university (see instructions)",
    )
    return value(ein, evidence=[embedded("EIN of college or university (see instructions)")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_27",
    type="text",
    mode="user_entry",
)
def eligible_student_2_college_name(context):
    name = fact(
        context,
        "college_tuition_college_name.student_2",
        type="text",
        label="Eligible student 2 F Name of college or university (see instructions)",
    )
    return value(name, evidence=[embedded("Name of college or university (see instructions)")])

@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_28",
    type="choice",
    mode="choice",
)
def eligible_student_2_undergraduate_expenses_yes(context):
    ans = choice(
        context,
        "college_tuition_undergraduate_expenses_indicator.student_2",
        label="Eligible student 2 G Were expenses for undergraduate tuition? (see instructions)",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if ans == "yes":
        return value("yes", evidence=[embedded("Yes")])
    return no_value(evidence=[embedded("Yes")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_29",
    type="choice",
    mode="choice",
)
def eligible_student_2_undergraduate_expenses_no(context):
    ans = choice(
        context,
        "college_tuition_undergraduate_expenses_indicator.student_2",
        label="Eligible student 2 G Were expenses for undergraduate tuition? (see instructions)",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if ans == "no":
        return value("no", evidence=[embedded("No")])
    return no_value(evidence=[embedded("No")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_30",
    type="money",
    mode="user_entry",
)
def eligible_student_2_qualified_expenses(context):
    expenses = fact(
        context,
        "college_tuition_qualified_expenses.student_2",
        type="money",
        label="Eligible student 2 H Amount of qualified college tuition expenses (see instructions)",
    )
    return value(
        expenses,
        evidence=[
            embedded("H Amount of qualified college tuition"),
            embedded("expenses (see instructions)"),
        ],
    )

@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_31",
    type="money",
    mode="calculated",
    provides="college_tuition_allowable_expenses_student_2",
)
def college_tuition_allowable_expenses_student_2_calc(context):
    source_embedded = embedded("of line H or 10,000")
    source_instr = instruction(
        "ny.source_documents.it203i_2025.section_0009",
        "Enter for each student listed on line A the lesser of $10,000\nor the amount of qualified college tuition expenses shown on\nline H.",
    )
    line_h = field(
        context,
        "ny.source_documents.it203b_2025_fill_in.page_2.field_30",
        type="money",
    )
    if line_h is None:
        return no_value(evidence=[source_embedded, source_instr])
    return value(
        min(line_h, dollars(10000)),
        evidence=[source_embedded, source_instr],
    )

@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_32",
    type="text",
    mode="user_entry",
)
def eligible_student_3_first_name(context):
    first_name = fact(
        context,
        "college_tuition_student_first_name.student_3",
        type="text",
        label="Eligible student 3 A First name",
    )
    return value(first_name, evidence=[embedded("First name")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_33",
    type="text",
    mode="user_entry",
)
def eligible_student_3_middle_initial(context):
    mi = fact(
        context,
        "college_tuition_student_middle_initial.student_3",
        type="text",
        label="Eligible student 3 A MI",
    )
    return value(mi, evidence=[embedded("MI")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_34",
    type="text",
    mode="user_entry",
)
def eligible_student_3_last_name(context):
    last_name = fact(
        context,
        "college_tuition_student_last_name.student_3",
        type="text",
        label="Eligible student 3 A Last name",
    )
    return value(last_name, evidence=[embedded("Last name")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_35",
    type="text",
    mode="user_entry",
)
def eligible_student_3_suffix(context):
    suffix = fact(
        context,
        "college_tuition_student_suffix.student_3",
        type="text",
        label="Eligible student 3 A Suffix",
    )
    return value(suffix, evidence=[embedded("Suffix")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_36",
    type="text",
    mode="user_entry",
)
def eligible_student_3_ssn(context):
    ssn = fact(
        context,
        "college_tuition_student_ssn.student_3",
        type="text",
        label="Eligible student 3 B Social Security number",
    )
    return value(ssn, evidence=[embedded("B Social Security number")])

@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_37",
    type="date",
    mode="user_entry",
)
def eligible_student_3_dob(context):
    dob = fact(
        context,
        "college_tuition_student_dob.student_3",
        type="date",
        label="Eligible student 3 C Date of birth (mmddyyyy)",
    )
    return value(dob, evidence=[embedded("C Date of birth (mmddyyyy)")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_38",
    type="choice",
    mode="choice",
)
def eligible_student_3_claimed_as_dependent_yes(context):
    ans = choice(
        context,
        "college_tuition_student_claimed_as_dependent_indicator.student_3",
        label="Eligible student 3 D Is the student claimed as a dependent on your NYS return? (see instructions)",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if ans == "yes":
        return value("yes", evidence=[embedded("Yes")])
    return no_value(evidence=[embedded("Yes")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_39",
    type="choice",
    mode="choice",
)
def eligible_student_3_claimed_as_dependent_no(context):
    ans = choice(
        context,
        "college_tuition_student_claimed_as_dependent_indicator.student_3",
        label="Eligible student 3 D Is the student claimed as a dependent on your NYS return? (see instructions)",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if ans == "no":
        return value("no", evidence=[embedded("No")])
    return no_value(evidence=[embedded("No")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_40",
    type="text",
    mode="user_entry",
)
def eligible_student_3_college_ein(context):
    ein = fact(
        context,
        "college_tuition_college_ein.student_3",
        type="text",
        label="Eligible student 3 E EIN of college or university (see instructions)",
    )
    return value(ein, evidence=[embedded("EIN of college or university (see instructions)")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_41",
    type="text",
    mode="user_entry",
)
def eligible_student_3_college_name(context):
    name = fact(
        context,
        "college_tuition_college_name.student_3",
        type="text",
        label="Eligible student 3 F Name of college or university (see instructions)",
    )
    return value(name, evidence=[embedded("Name of college or university (see instructions)")])

@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_42",
    type="choice",
    mode="choice",
)
def eligible_student_3_undergraduate_expenses_yes(context):
    ans = choice(
        context,
        "college_tuition_undergraduate_expenses_indicator.student_3",
        label="Eligible student 3 G Were expenses for undergraduate tuition? (see instructions)",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if ans == "yes":
        return value("yes", evidence=[embedded("Yes")])
    return no_value(evidence=[embedded("Yes")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_43",
    type="choice",
    mode="choice",
)
def eligible_student_3_undergraduate_expenses_no(context):
    ans = choice(
        context,
        "college_tuition_undergraduate_expenses_indicator.student_3",
        label="Eligible student 3 G Were expenses for undergraduate tuition? (see instructions)",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if ans == "no":
        return value("no", evidence=[embedded("No")])
    return no_value(evidence=[embedded("No")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_44",
    type="money",
    mode="user_entry",
)
def eligible_student_3_qualified_expenses(context):
    expenses = fact(
        context,
        "college_tuition_qualified_expenses.student_3",
        type="money",
        label="Eligible student 3 H Amount of qualified college tuition expenses (see instructions)",
    )
    return value(
        expenses,
        evidence=[
            embedded("H Amount of qualified college tuition"),
            embedded("expenses (see instructions)"),
        ],
    )

@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_45",
    type="money",
    mode="calculated",
    provides="college_tuition_allowable_expenses_student_3",
)
def college_tuition_allowable_expenses_student_3_calc(context):
    source_embedded = embedded("of line H or 10,000 .....")
    source_instr = instruction(
        "ny.source_documents.it203i_2025.section_0009",
        "Enter for each student listed on line A the lesser of $10,000\nor the amount of qualified college tuition expenses shown on\nline H.",
    )
    line_h = field(
        context,
        "ny.source_documents.it203b_2025_fill_in.page_2.field_44",
        type="money",
    )
    if line_h is None:
        return no_value(evidence=[source_embedded, source_instr])
    return value(
        min(line_h, dollars(10000)),
        evidence=[source_embedded, source_instr],
    )

@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_2.field_46",
    type="money",
    mode="calculated",
    provides="college_tuition_itemized_deduction",
)
def college_tuition_itemized_deduction_calc(context):
    source = embedded("2 College tuition itemized deduction (total the line I amounts for all eligible students; include amounts from any additional sheets).")
    s1 = field(context, "ny.source_documents.it203b_2025_fill_in.page_2.field_17", type="money")
    s2 = field(context, "ny.source_documents.it203b_2025_fill_in.page_2.field_31", type="money")
    s3 = field(context, "ny.source_documents.it203b_2025_fill_in.page_2.field_45", type="money")
    if s1 is None and s2 is None and s3 is None:
        return no_value(evidence=[source])
    s1_val = field(context, "ny.source_documents.it203b_2025_fill_in.page_2.field_17", type="money", blank="zero")
    s2_val = field(context, "ny.source_documents.it203b_2025_fill_in.page_2.field_31", type="money", blank="zero")
    s3_val = field(context, "ny.source_documents.it203b_2025_fill_in.page_2.field_45", type="money", blank="zero")
    return value(s1_val + s2_val + s3_val, evidence=[source])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_1",
    type="text",
    mode="copied",
)
def enter_your_social_security_number_page_3(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security number",
    )
    return value(ssn, evidence=[embedded("Enter your Social Security number")])

@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_2",
    type="whole_number",
    mode="user_entry",
)
def wage_allocation_total_days_job_2(context):
    days = fact(
        context,
        "wage_allocation_total_days.job_2",
        type="whole_number",
        label="2a Total days (see instructions)",
    )
    return value(days, evidence=[embedded("2a Total days (see instructions)")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_3",
    type="whole_number",
    mode="user_entry",
)
def wage_allocation_nonworking_saturdays_sundays_job_2(context):
    days = fact(
        context,
        "wage_allocation_nonworking_saturdays_sundays.job_2",
        type="whole_number",
        label="2b Saturdays and Sundays (not worked)",
    )
    return value(days, evidence=[embedded("2b Saturdays and Sundays (not worked)")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_4",
    type="whole_number",
    mode="user_entry",
)
def wage_allocation_nonworking_holidays_job_2(context):
    days = fact(
        context,
        "wage_allocation_nonworking_holidays.job_2",
        type="whole_number",
        label="2c Holidays (not worked)",
    )
    return value(days, evidence=[embedded("2c Holidays (not worked)")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_5",
    type="whole_number",
    mode="user_entry",
)
def wage_allocation_nonworking_sick_leave_job_2(context):
    days = fact(
        context,
        "wage_allocation_nonworking_sick_leave.job_2",
        type="whole_number",
        label="2d Sick leave",
    )
    return value(days, evidence=[embedded("2d Sick leave")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_6",
    type="whole_number",
    mode="user_entry",
)
def wage_allocation_nonworking_vacation_job_2(context):
    days = fact(
        context,
        "wage_allocation_nonworking_vacation.job_2",
        type="whole_number",
        label="2e Vacation",
    )
    return value(days, evidence=[embedded("2e Vacation")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_7",
    type="whole_number",
    mode="user_entry",
)
def wage_allocation_nonworking_other_days_job_2(context):
    days = fact(
        context,
        "wage_allocation_nonworking_other_days.job_2",
        type="whole_number",
        label="2f Other nonworking days",
    )
    return value(days, evidence=[embedded("2f Other nonworking days")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_8",
    type="whole_number",
    mode="calculated",
    provides="wage_allocation_total_nonworking_days_job_2",
)
def wage_allocation_total_nonworking_days_calc_job_2(context):
    source = embedded("2g Total nonworking days (add lines 2b through 2f)")
    line_2a = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_2", type="whole_number")
    line_2b_raw = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_3", type="whole_number")
    line_2c_raw = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_4", type="whole_number")
    line_2d_raw = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_5", type="whole_number")
    line_2e_raw = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_6", type="whole_number")
    line_2f_raw = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_7", type="whole_number")
    if (
        line_2a is None
        and line_2b_raw is None
        and line_2c_raw is None
        and line_2d_raw is None
        and line_2e_raw is None
        and line_2f_raw is None
    ):
        return no_value(evidence=[source])
    line_2b = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_3", type="whole_number", blank="zero")
    line_2c = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_4", type="whole_number", blank="zero")
    line_2d = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_5", type="whole_number", blank="zero")
    line_2e = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_6", type="whole_number", blank="zero")
    line_2f = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_7", type="whole_number", blank="zero")
    return value(line_2b + line_2c + line_2d + line_2e + line_2f, evidence=[source])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_9",
    type="whole_number",
    mode="calculated",
    provides="wage_allocation_total_days_worked_job_2",
)
def wage_allocation_total_days_worked_calc_job_2(context):
    source = embedded("2h Total days worked in year at this job (subtract line 2g from line 2a)")
    line_2a = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_2", type="whole_number")
    line_2g = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_8", type="whole_number", blank="zero")
    if line_2a is None:
        return no_value(evidence=[source])
    return value(line_2a - line_2g, evidence=[source])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_10",
    type="whole_number",
    mode="user_entry",
)
def wage_allocation_days_worked_outside_nys_job_2(context):
    days = fact(
        context,
        "wage_allocation_days_worked_outside_nys.job_2",
        type="whole_number",
        label="2i Total days included in line 2h worked outside New York State",
    )
    return value(days, evidence=[embedded("2i Total days included in line 2h worked outside New York State")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_11",
    type="whole_number",
    mode="user_entry",
)
def wage_allocation_days_worked_at_home_job_2(context):
    days = fact(
        context,
        "wage_allocation_days_worked_at_home.job_2",
        type="whole_number",
        label="2j Enter number of days worked at home included in line 2i amount",
    )
    return value(days, evidence=[embedded("2j Enter number of days worked at home included in line 2i amount")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_12",
    type="whole_number",
    mode="calculated",
    provides="wage_allocation_days_worked_outside_nys_net_home_job_2",
)
def wage_allocation_days_worked_outside_nys_net_home_calc_job_2(context):
    source = embedded("2k Subtract line 2j from line 2i")
    line_2i = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_10", type="whole_number")
    line_2j = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_11", type="whole_number", blank="zero")
    if line_2i is None:
        return no_value(evidence=[source])
    return value(line_2i - line_2j, evidence=[source])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_13",
    type="whole_number",
    mode="calculated",
    provides="wage_allocation_days_worked_in_nys_job_2",
)
def wage_allocation_days_worked_in_nys_calc_job_2(context):
    source = embedded("2l Days worked in New York State (subtract line 2k from line 2h)")
    line_2h = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_9", type="whole_number")
    line_2k = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_12", type="whole_number", blank="zero")
    if line_2h is None:
        return no_value(evidence=[source])
    return value(line_2h - line_2k, evidence=[source])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_14",
    type="whole_number",
    mode="copied",
)
def wage_allocation_days_from_line_2h_copied_job_2(context):
    source = embedded("2m Enter number of days from line 2h above")
    val = field(
        context,
        "ny.source_documents.it203b_2025_fill_in.page_3.field_9",
        type="whole_number",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_15",
    type="rate",
    mode="calculated",
    provides="wage_allocation_nys_percentage_job_2",
)
def wage_allocation_nys_percentage_calc_job_2(context):
    source = embedded("2n Divide line 2l by line 2m; round the result to the fourth decimal place")
    line_2l = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_13", type="whole_number")
    line_2m = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_14", type="whole_number")
    if line_2l is None or line_2m is None or line_2m <= 0:
        return no_value(evidence=[source])
    return value(round_rate(min(max(0, line_2l), line_2m) / line_2m, 4), evidence=[source])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_16",
    type="money",
    mode="user_entry",
)
def wage_allocation_wages_to_allocate_job_2(context):
    wages = fact(
        context,
        "wage_allocation_wages_to_allocate.job_2",
        type="money",
        label="2o Wages, salaries, tips, etc. (to be allocated)",
    )
    return value(wages, evidence=[embedded("2o Wages, salaries, tips, etc. (to be allocated)")])

@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_17",
    type="money",
    mode="calculated",
    provides="wage_allocation_nys_allocated_wage_income_job_2",
)
def wage_allocation_nys_allocated_wage_income_calc_job_2(context):
    source = embedded("2p New York State allocated wage and salary income (multiply line 2n by line 2o)")
    line_2n = field(
        context,
        "ny.source_documents.it203b_2025_fill_in.page_3.field_15",
        type="rate",
    )
    line_2o = field(
        context,
        "ny.source_documents.it203b_2025_fill_in.page_3.field_16",
        type="money",
    )
    if line_2n is None or line_2o is None:
        return no_value(evidence=[source])
    return value(round_cents(line_2n * line_2o), evidence=[source])

@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_18",
    type="whole_number",
    mode="user_entry",
)
def wage_allocation_total_days_job_3(context):
    days = fact(
        context,
        "wage_allocation_total_days.job_3",
        type="whole_number",
        label="3a Total days (see instructions)",
    )
    return value(days, evidence=[embedded("3a Total days (see instructions)")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_19",
    type="whole_number",
    mode="user_entry",
)
def wage_allocation_nonworking_saturdays_sundays_job_3(context):
    days = fact(
        context,
        "wage_allocation_nonworking_saturdays_sundays.job_3",
        type="whole_number",
        label="3b Saturdays and Sundays (not worked)",
    )
    return value(days, evidence=[embedded("3b Saturdays and Sundays (not worked)")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_20",
    type="whole_number",
    mode="user_entry",
)
def wage_allocation_nonworking_holidays_job_3(context):
    days = fact(
        context,
        "wage_allocation_nonworking_holidays.job_3",
        type="whole_number",
        label="3c Holidays (not worked)",
    )
    return value(days, evidence=[embedded("3c Holidays (not worked)")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_21",
    type="whole_number",
    mode="user_entry",
)
def wage_allocation_nonworking_sick_leave_job_3(context):
    days = fact(
        context,
        "wage_allocation_nonworking_sick_leave.job_3",
        type="whole_number",
        label="3d Sick leave",
    )
    return value(days, evidence=[embedded("3d Sick leave")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_22",
    type="whole_number",
    mode="user_entry",
)
def wage_allocation_nonworking_vacation_job_3(context):
    days = fact(
        context,
        "wage_allocation_nonworking_vacation.job_3",
        type="whole_number",
        label="3e Vacation",
    )
    return value(days, evidence=[embedded("3e Vacation")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_23",
    type="whole_number",
    mode="user_entry",
)
def wage_allocation_nonworking_other_days_job_3(context):
    days = fact(
        context,
        "wage_allocation_nonworking_other_days.job_3",
        type="whole_number",
        label="3f Other nonworking days",
    )
    return value(days, evidence=[embedded("3f Other nonworking days")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_24",
    type="whole_number",
    mode="calculated",
    provides="wage_allocation_total_nonworking_days_job_3",
)
def wage_allocation_total_nonworking_days_calc_job_3(context):
    source = embedded("3g Total nonworking days (add lines 3b through 3f)")
    line_3a = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_18", type="whole_number")
    line_3b_raw = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_19", type="whole_number")
    line_3c_raw = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_20", type="whole_number")
    line_3d_raw = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_21", type="whole_number")
    line_3e_raw = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_22", type="whole_number")
    line_3f_raw = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_23", type="whole_number")
    if (
        line_3a is None
        and line_3b_raw is None
        and line_3c_raw is None
        and line_3d_raw is None
        and line_3e_raw is None
        and line_3f_raw is None
    ):
        return no_value(evidence=[source])
    line_3b = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_19", type="whole_number", blank="zero")
    line_3c = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_20", type="whole_number", blank="zero")
    line_3d = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_21", type="whole_number", blank="zero")
    line_3e = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_22", type="whole_number", blank="zero")
    line_3f = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_23", type="whole_number", blank="zero")
    return value(line_3b + line_3c + line_3d + line_3e + line_3f, evidence=[source])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_25",
    type="whole_number",
    mode="calculated",
    provides="wage_allocation_total_days_worked_job_3",
)
def wage_allocation_total_days_worked_calc_job_3(context):
    source = embedded("3h Total days worked in year at this job (subtract line 3g from line 3a)")
    line_3a = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_18", type="whole_number")
    line_3g = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_24", type="whole_number", blank="zero")
    if line_3a is None:
        return no_value(evidence=[source])
    return value(line_3a - line_3g, evidence=[source])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_26",
    type="whole_number",
    mode="user_entry",
)
def wage_allocation_days_worked_outside_nys_job_3(context):
    days = fact(
        context,
        "wage_allocation_days_worked_outside_nys.job_3",
        type="whole_number",
        label="3i Total days included in line 3h worked outside New York State",
    )
    return value(days, evidence=[embedded("3i Total days included in line 3h worked outside New York State")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_27",
    type="whole_number",
    mode="user_entry",
)
def wage_allocation_days_worked_at_home_job_3(context):
    days = fact(
        context,
        "wage_allocation_days_worked_at_home.job_3",
        type="whole_number",
        label="3j Enter number of days worked at home included in line 3i amount",
    )
    return value(days, evidence=[embedded("3j Enter number of days worked at home included in line 3i amount")])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_28",
    type="whole_number",
    mode="calculated",
    provides="wage_allocation_days_worked_outside_nys_net_home_job_3",
)
def wage_allocation_days_worked_outside_nys_net_home_calc_job_3(context):
    source = embedded("3k Subtract line 3j from line 3i")
    line_3i = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_26", type="whole_number")
    line_3j = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_27", type="whole_number", blank="zero")
    if line_3i is None:
        return no_value(evidence=[source])
    return value(line_3i - line_3j, evidence=[source])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_29",
    type="whole_number",
    mode="calculated",
    provides="wage_allocation_days_worked_in_nys_job_3",
)
def wage_allocation_days_worked_in_nys_calc_job_3(context):
    source = embedded("3l Days worked in New York State (subtract line 3k from line 3h)")
    line_3h = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_25", type="whole_number")
    line_3k = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_28", type="whole_number", blank="zero")
    if line_3h is None:
        return no_value(evidence=[source])
    return value(line_3h - line_3k, evidence=[source])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_30",
    type="whole_number",
    mode="copied",
)
def wage_allocation_days_from_line_3h_copied_job_3(context):
    source = embedded("3m Enter number of days from line 3h above")
    val = field(
        context,
        "ny.source_documents.it203b_2025_fill_in.page_3.field_25",
        type="whole_number",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_31",
    type="rate",
    mode="calculated",
    provides="wage_allocation_nys_percentage_job_3",
)
def wage_allocation_nys_percentage_calc_job_3(context):
    source = embedded("3n Divide line 3l by line 3m; round the result to the fourth decimal place")
    line_3l = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_29", type="whole_number")
    line_3m = field(context, "ny.source_documents.it203b_2025_fill_in.page_3.field_30", type="whole_number")
    if line_3l is None or line_3m is None or line_3m <= 0:
        return no_value(evidence=[source])
    return value(round_rate(min(max(0, line_3l), line_3m) / line_3m, 4), evidence=[source])


@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_32",
    type="money",
    mode="user_entry",
)
def wage_allocation_wages_to_allocate_job_3(context):
    wages = fact(
        context,
        "wage_allocation_wages_to_allocate.job_3",
        type="money",
        label="3o Wages, salaries, tips, etc. (to be allocated)",
    )
    return value(wages, evidence=[embedded("3o Wages, salaries, tips, etc. (to be allocated)")])

@field_rule(
    target="ny.source_documents.it203b_2025_fill_in.page_3.field_33",
    type="money",
    mode="calculated",
    provides="wage_allocation_nys_allocated_wage_income_job_3",
)
def wage_allocation_nys_allocated_wage_income_calc_job_3(context):
    source = embedded("3p New York State allocated wage and salary income (multiply line 3n by line 3o)")
    line_3n = field(
        context,
        "ny.source_documents.it203b_2025_fill_in.page_3.field_31",
        type="rate",
    )
    line_3o = field(
        context,
        "ny.source_documents.it203b_2025_fill_in.page_3.field_32",
        type="money",
    )
    if line_3n is None or line_3o is None:
        return no_value(evidence=[source])
    return value(round_cents(line_3n * line_3o), evidence=[source])
