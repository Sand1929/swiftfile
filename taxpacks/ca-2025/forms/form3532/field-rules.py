@field_rule(target='ca.source_documents.2025_3532.page_1.field_1', type='text', mode='copied')
def taxpayer_name_as_shown_on_return(context):
    evidence = [embedded('Name(s) as shown on tax return'), embedded('Attach to your California Form 540, Form 540NR, or Form 540 2EZ.')]
    form540_name = semantic_value(context, 'taxpayer.name', type='text')
    if form540_name is not None:
        return value(form540_name, evidence=[embedded('Name(s) as shown on tax return'), embedded('Attach to your California Form 540, Form 540NR, or Form 540 2EZ.')])
    form540nr_name = semantic_value(context, 'ca.form540nr.taxpayer.name', type='text')
    if form540nr_name is not None:
        return value(form540nr_name, evidence=[embedded('Name(s) as shown on tax return'), embedded('Attach to your California Form 540, Form 540NR, or Form 540 2EZ.')])
    form540_2ez_name = semantic_value(context, 'side_2_taxpayer_name', type='text')
    if form540_2ez_name is not None:
        return value(form540_2ez_name, evidence=[embedded('Name(s) as shown on tax return'), embedded('Attach to your California Form 540, Form 540NR, or Form 540 2EZ.')])
    return no_value(evidence=[embedded('Name(s) as shown on tax return'), embedded('Attach to your California Form 540, Form 540NR, or Form 540 2EZ.')])

@field_rule(target='ca.source_documents.2025_3532.page_1.field_2', type='text', mode='copied')
def taxpayer_ssn_or_itin(context):
    evidence = [embedded('SSN or ITIN'), embedded('Attach to your California Form 540, Form 540NR, or Form 540 2EZ.')]
    form540_2ez_ssn = semantic_value(context, 'side_2_taxpayer_ssn_or_itin', type='text')
    if form540_2ez_ssn is not None:
        return value(form540_2ez_ssn, evidence=[embedded('SSN or ITIN'), embedded('Attach to your California Form 540, Form 540NR, or Form 540 2EZ.')])
    form540_name = semantic_value(context, 'taxpayer.name', type='text')
    form540_agi = semantic_value(context, 'ca_adjusted_gross_income', type='money')
    form540_exemptions = semantic_value(context, 'exemptions.total_amount', type='money')
    form540_active = form540_name is not None or form540_agi is not None or form540_exemptions is not None
    form540nr_name = semantic_value(context, 'ca.form540nr.taxpayer.name', type='text')
    form540nr_agi = semantic_value(context, 'ca.form540nr.adjusted_gross_income_all_sources', type='money')
    form540nr_exemptions = semantic_value(context, 'ca.form540nr.total_exemption_amount', type='money')
    form540nr_active = form540nr_name is not None or form540nr_agi is not None or form540nr_exemptions is not None
    if form540nr_active and (not form540_active):
        ssn = fact(context, 'taxpayer_ssn', type='text', label='Your SSN or ITIN', description='Your Social Security Number or Individual Taxpayer Identification Number as shown on Form 540NR.')
    else:
        ssn = fact(context, 'taxpayer_ssn', type='text', label='Your SSN or ITIN', description='Your Social Security Number or Individual Taxpayer Identification Number as shown on Form 540.')
    if ssn is None:
        return no_value(evidence=[embedded('SSN or ITIN'), embedded('Attach to your California Form 540, Form 540NR, or Form 540 2EZ.')])
    return value(ssn, evidence=[embedded('SSN or ITIN'), embedded('Attach to your California Form 540, Form 540NR, or Form 540 2EZ.')])

@field_rule(target="ca.source_documents.2025_3532.page_1.field_3", type="date", mode="user_entry")
def hoh_lived_with_spouse_period_1_from(context):
    status = choice(
        context,
        "hoh_marital_status",
        label="Marital status during 2025",
        options={
            "annulled": "Marriage/RDP was annulled",
            "divorced_or_legally_separated": "Received final decree of divorce, legal separation, dissolution, or termination by 12/31/2025",
            "married_did_not_live_with_spouse": "Legally married/RDP and did not live with spouse/RDP during 2025",
            "married_lived_with_spouse": "Legally married/RDP and lived with spouse/RDP during 2025",
            "not_legally_married": "Not legally married/RDP during 2025",
            "surviving_spouse": "Surviving spouse/RDP (spouse/RDP died before 01/01/2025)",
        },
    )
    source = embedded("List the beginning FROM date as a two digit month/two digit day/four digit year.")
    if status != "married_lived_with_spouse":
        return no_value(evidence=[source])
    start = fact(
        context,
        "hoh_marital_status_lived_with_spouse_period_start.period_1",
        type="date",
        label="First period living with spouse/RDP: start date",
        description="Beginning date of the first period in 2025 when you lived with your spouse/RDP.",
    )
    return value(start, evidence=[source, embedded("From:")])


@field_rule(target="ca.source_documents.2025_3532.page_1.field_4", type="date", mode="user_entry")
def hoh_lived_with_spouse_period_1_to(context):
    status = choice(
        context,
        "hoh_marital_status",
        label="Marital status during 2025",
        options={
            "annulled": "Marriage/RDP was annulled",
            "divorced_or_legally_separated": "Received final decree of divorce, legal separation, dissolution, or termination by 12/31/2025",
            "married_did_not_live_with_spouse": "Legally married/RDP and did not live with spouse/RDP during 2025",
            "married_lived_with_spouse": "Legally married/RDP and lived with spouse/RDP during 2025",
            "not_legally_married": "Not legally married/RDP during 2025",
            "surviving_spouse": "Surviving spouse/RDP (spouse/RDP died before 01/01/2025)",
        },
    )
    source = embedded("List the ending TO date as a two digit month/two digit day/four digit year.")
    if status != "married_lived_with_spouse":
        return no_value(evidence=[source])
    end = fact(
        context,
        "hoh_marital_status_lived_with_spouse_period_end.period_1",
        type="date",
        label="First period living with spouse/RDP: end date",
        description="Ending date of the first period in 2025 when you lived with your spouse/RDP.",
    )
    return value(end, evidence=[source, embedded("To:")])


@field_rule(target="ca.source_documents.2025_3532.page_1.field_5", type="date", mode="user_entry")
def hoh_lived_with_spouse_period_2_from(context):
    status = choice(
        context,
        "hoh_marital_status",
        label="Marital status during 2025",
        options={
            "annulled": "Marriage/RDP was annulled",
            "divorced_or_legally_separated": "Received final decree of divorce, legal separation, dissolution, or termination by 12/31/2025",
            "married_did_not_live_with_spouse": "Legally married/RDP and did not live with spouse/RDP during 2025",
            "married_lived_with_spouse": "Legally married/RDP and lived with spouse/RDP during 2025",
            "not_legally_married": "Not legally married/RDP during 2025",
            "surviving_spouse": "Surviving spouse/RDP (spouse/RDP died before 01/01/2025)",
        },
    )
    source = embedded("Second beginning date: List the second FROM date as a two digit month/two digit day/four digit year.")
    if status != "married_lived_with_spouse":
        return no_value(evidence=[source])
    start = fact(
        context,
        "hoh_marital_status_lived_with_spouse_period_start.period_2",
        type="date",
        label="Second period living with spouse/RDP: start date",
        description="Beginning date of the second period in 2025 when you lived with your spouse/RDP, if any.",
    )
    return value(start, evidence=[source, embedded("From:")])


@field_rule(target="ca.source_documents.2025_3532.page_1.field_6", type="date", mode="user_entry")
def hoh_lived_with_spouse_period_2_to(context):
    status = choice(
        context,
        "hoh_marital_status",
        label="Marital status during 2025",
        options={
            "annulled": "Marriage/RDP was annulled",
            "divorced_or_legally_separated": "Received final decree of divorce, legal separation, dissolution, or termination by 12/31/2025",
            "married_did_not_live_with_spouse": "Legally married/RDP and did not live with spouse/RDP during 2025",
            "married_lived_with_spouse": "Legally married/RDP and lived with spouse/RDP during 2025",
            "not_legally_married": "Not legally married/RDP during 2025",
            "surviving_spouse": "Surviving spouse/RDP (spouse/RDP died before 01/01/2025)",
        },
    )
    source = embedded("Second ending date: List the second ending TO date as a two digit month/two digit day/four digit year.")
    if status != "married_lived_with_spouse":
        return no_value(evidence=[source])
    end = fact(
        context,
        "hoh_marital_status_lived_with_spouse_period_end.period_2",
        type="date",
        label="Second period living with spouse/RDP: end date",
        description="Ending date of the second period in 2025 when you lived with your spouse/RDP, if any.",
    )
    return value(end, evidence=[source, embedded("To:")])

@field_rule(target="ca.source_documents.2025_3532.page_1.field_7", type="text", mode="user_entry")
def hoh_qualifying_person_first_name(context):
    first_name = fact(
        context,
        "hoh_qualifying_person_first_name",
        type="text",
        label="Qualifying person's first name",
        description="First name of your qualifying person as shown on their social security card.",
    )
    return value(
        first_name,
        evidence=[
            embedded("First Name."),
            instruction(
                "ca.source_documents.2025_3532_instructions.section_0008",
                "Enter the qualifying person’s name.",
            ),
        ],
    )


@field_rule(target="ca.source_documents.2025_3532.page_1.field_8", type="text", mode="user_entry")
def hoh_qualifying_person_last_name(context):
    last_name = fact(
        context,
        "hoh_qualifying_person_last_name",
        type="text",
        label="Qualifying person's last name",
        description="Last name of your qualifying person as shown on their social security card.",
    )
    return value(
        last_name,
        evidence=[
            embedded("Last Name."),
            instruction(
                "ca.source_documents.2025_3532_instructions.section_0008",
                "Enter the qualifying person’s name.",
            ),
        ],
    )


@field_rule(target="ca.source_documents.2025_3532.page_1.field_9", type="text", mode="user_entry")
def hoh_qualifying_person_ssn(context):
    ssn = fact(
        context,
        "hoh_qualifying_person_ssn",
        type="text",
        label="Qualifying person's SSN or ITIN",
        description="Social Security Number (SSN) of your qualifying person, or ITIN if they cannot get an SSN. Enter 'Died' if born and died in 2025 without an SSN or ITIN.",
    )
    if ssn in ("Died", "DIED", "died"):
        died_ev = instruction(
            "ca.source_documents.2025_3532_instructions.section_0008",
            "enter “Died” and attach a copy of the person’s birth and death certiﬁcates.",
        )
        supporting(
            context,
            "hoh_qualifying_person_birth_and_death_certificates",
            type="text",
            label="Copy of qualifying person's birth and death certificates",
            evidence=[died_ev],
        )
        require(
            context,
            "hoh_qualifying_person_birth_and_death_certificates",
            evidence=[died_ev],
        )
    return value(
        ssn,
        evidence=[
            embedded("SSN."),
            instruction(
                "ca.source_documents.2025_3532_instructions.section_0008",
                "Enter the qualifying person’s Social Security Number (SSN).",
            ),
        ],
    )


@field_rule(target="ca.source_documents.2025_3532.page_1.field_10", type="date", mode="user_entry")
def hoh_qualifying_person_dob(context):
    dob = fact(
        context,
        "hoh_qualifying_person_dob",
        type="date",
        label="Qualifying person's date of birth",
        description="Date of birth (mm/dd/yyyy) of your qualifying person.",
    )
    return value(
        dob,
        evidence=[
            embedded(
                "DOB (mm/dd/yyyy) If your qualifying person is age 19 or older in 2025, go to line 3a. If not, go to line 4.."
            ),
            instruction(
                "ca.source_documents.2025_3532_instructions.section_0008",
                "Enter the qualifying person’s date of birth (mm/dd/yyyy) in the space provided.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3532.page_1.field_11",
    type="boolean",
    mode="calculated",
    provides="hoh_qualifying_person_student_under_24_yes",
)
def hoh_qualifying_person_student_under_24_yes(context):
    dob = field(context, "ca.source_documents.2025_3532.page_1.field_10", type="date")
    age_gate = embedded(
        "DOB (mm/dd/yyyy) If your qualifying person is age 19 or older in 2025, go to line 3a. If not, go to line 4.."
    )
    line_3a = embedded(
        "Line 3a. Was your qualifying person a full time student under age 24 in 2025?"
    )
    instr = instruction(
        "ca.source_documents.2025_3532_instructions.section_0008",
        "Your qualifying child must be under 19 years of age or a full-time student under 24 years of age.",
    )
    if dob is None or dob > date("2007-01-01"):
        return no_value(evidence=[age_gate])
    if dob <= date("2002-01-01"):
        return value(boolean(False), evidence=[age_gate, line_3a, instr])
    is_student = fact(
        context,
        "hoh_qualifying_person_full_time_student",
        type="boolean",
        label="Was your qualifying person a full-time student in 2025?",
        description="Indicate whether your qualifying person was a full-time student during 2025.",
    )
    if is_student is None:
        return no_value(evidence=[age_gate, line_3a, instr])
    if is_student:
        return value(boolean(True), evidence=[age_gate, line_3a, instr])
    return value(boolean(False), evidence=[age_gate, line_3a, instr])


@field_rule(
    target="ca.source_documents.2025_3532.page_1.field_12",
    type="boolean",
    mode="calculated",
    provides="hoh_qualifying_person_student_under_24_no",
)
def hoh_qualifying_person_student_under_24_no(context):
    dob = field(context, "ca.source_documents.2025_3532.page_1.field_10", type="date")
    age_gate = embedded(
        "DOB (mm/dd/yyyy) If your qualifying person is age 19 or older in 2025, go to line 3a. If not, go to line 4.."
    )
    line_3a = embedded(
        "Line 3a. Was your qualifying person a full time student under age 24 in 2025?"
    )
    instr = instruction(
        "ca.source_documents.2025_3532_instructions.section_0008",
        "Your qualifying child must be under 19 years of age or a full-time student under 24 years of age.",
    )
    if dob is None or dob > date("2007-01-01"):
        return no_value(evidence=[age_gate])
    if dob <= date("2002-01-01"):
        return value(boolean(True), evidence=[age_gate, line_3a, instr])
    is_student = fact(
        context,
        "hoh_qualifying_person_full_time_student",
        type="boolean",
        label="Was your qualifying person a full-time student in 2025?",
        description="Indicate whether your qualifying person was a full-time student during 2025.",
    )
    if is_student is None:
        return no_value(evidence=[age_gate, line_3a, instr])
    if is_student:
        return value(boolean(False), evidence=[age_gate, line_3a, instr])
    return value(boolean(True), evidence=[age_gate, line_3a, instr])


@field_rule(target="ca.source_documents.2025_3532.page_1.field_13", type="choice", mode="choice")
def hoh_qualifying_person_permanently_disabled_yes(context):
    dob = field(context, "ca.source_documents.2025_3532.page_1.field_10", type="date")
    age_gate = embedded(
        "DOB (mm/dd/yyyy) If your qualifying person is age 19 or older in 2025, go to line 3a. If not, go to line 4.."
    )
    line_3b = embedded(
        "Line 3b. Was your qualifying person permanently and totally disabled in 2025?"
    )
    instr = instruction(
        "ca.source_documents.2025_3532_instructions.section_0008",
        "meets the age test if he or she is permanently and totally disabled at any time during the calendar year.",
    )
    if dob is None or dob > date("2007-01-01"):
        return no_value(evidence=[age_gate])
    disabled = choice(
        context,
        "hoh_qualifying_person_permanently_disabled",
        label="Was your qualifying person permanently and totally disabled in 2025?",
        options={
            "yes": "Yes",
            "no": "No",
        },
        description="Indicate whether your qualifying person was permanently and totally disabled at any time during 2025.",
    )
    if disabled == "yes":
        return value("yes", evidence=[age_gate, line_3b, embedded("Yes"), instr])
    return no_value(evidence=[age_gate, line_3b, instr])


@field_rule(target="ca.source_documents.2025_3532.page_1.field_14", type="choice", mode="choice")
def hoh_qualifying_person_permanently_disabled_no(context):
    dob = field(context, "ca.source_documents.2025_3532.page_1.field_10", type="date")
    age_gate = embedded(
        "DOB (mm/dd/yyyy) If your qualifying person is age 19 or older in 2025, go to line 3a. If not, go to line 4.."
    )
    line_3b = embedded(
        "Line 3b. Was your qualifying person permanently and totally disabled in 2025?"
    )
    instr = instruction(
        "ca.source_documents.2025_3532_instructions.section_0008",
        "meets the age test if he or she is permanently and totally disabled at any time during the calendar year.",
    )
    if dob is None or dob > date("2007-01-01"):
        return no_value(evidence=[age_gate])
    disabled = choice(
        context,
        "hoh_qualifying_person_permanently_disabled",
        label="Was your qualifying person permanently and totally disabled in 2025?",
        options={
            "yes": "Yes",
            "no": "No",
        },
        description="Indicate whether your qualifying person was permanently and totally disabled at any time during 2025.",
    )
    if disabled == "no":
        return value("no", evidence=[age_gate, line_3b, embedded("No"), instr])
    return no_value(evidence=[age_gate, line_3b, instr])

@field_rule(target="ca.source_documents.2025_3532.page_1.field_15", type="money", mode="user_entry")
def hoh_qualifying_person_gross_income(context):
    gross_income = fact(
        context,
        "hoh_qualifying_person_gross_income",
        type="money",
        label="Qualifying person's 2025 gross income",
        description="Gross income of your qualifying person in 2025 that is taxable for federal income tax purposes (excluding nontaxable income such as welfare benefits or the nontaxable portion of social security benefits).",
    )
    return value(
        gross_income,
        evidence=[
            embedded("4 Enter qualifying person’s gross income in 2025. See instructions."),
            instruction(
                "ca.source_documents.2025_3532_instructions.section_0008",
                "Generally, gross\nincome for HOH purposes only includes income that is taxable for federal income tax purposes.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3532.page_1.field_16",
    type="whole_number",
    mode="calculated",
    provides="hoh_qualifying_person_days_lived_with_taxpayer",
)
def hoh_qualifying_person_days_lived_with_taxpayer(context):
    dob = field(context, "ca.source_documents.2025_3532.page_1.field_10", type="date")
    line_5_ev = embedded(
        "5 Number of days your qualifying person lived with you during 2025. See instructions."
    )
    temp_abs_ev = embedded(
        "When calculating the total number of days your qualifying person lived with you, you may include any days your qualifying person was temporarily\nabsent from your home. For example, illness, education, business, vacations, military service, and incarceration."
    )
    birth_death_ev = embedded(
        "In the event of a birth or death of\nyour qualifying person during the year, enter 365 days (or 366 days if it is a leap year)."
    )
    year_days_instr = instruction(
        "ca.source_documents.2025_3532_instructions.section_0008",
        "A year has 365 days, and more than half the year is 183 days.",
    )
    guidelines_instr = instruction(
        "ca.source_documents.2025_3532_instructions.section_0008",
        "To determine how many days your home was your qualifying person’s main home, follow these guidelines:",
    )
    birth_death_instr = instruction(
        "ca.source_documents.2025_3532_instructions.section_0008",
        "event of a birth or death of your qualifying person during the year, enter 365 days. Note: A year is 365 days, a leap\nyear is 366 days.",
    )

    if dob is not None and dob >= date("2025-01-01") and dob <= date("2025-12-31"):
        return value(
            whole_number(365),
            evidence=[line_5_ev, birth_death_ev, birth_death_instr],
        )

    lived_until_death = fact(
        context,
        "hoh_qualifying_person_lived_with_taxpayer_until_death_in_2025",
        type="boolean",
        label="Did your qualifying person live with you until dying during 2025?",
        description="Indicate whether your qualifying person lived with you in your home until their death during 2025.",
    )
    if lived_until_death:
        return value(
            whole_number(365),
            evidence=[line_5_ev, birth_death_ev, birth_death_instr],
        )

    status = choice(
        context,
        "hoh_marital_status",
        label="Marital status during 2025",
        options={
            "annulled": "Marriage/RDP was annulled",
            "divorced_or_legally_separated": "Received final decree of divorce, legal separation, dissolution, or termination by 12/31/2025",
            "married_did_not_live_with_spouse": "Legally married/RDP and did not live with spouse/RDP during 2025",
            "married_lived_with_spouse": "Legally married/RDP and lived with spouse/RDP during 2025",
            "not_legally_married": "Not legally married/RDP during 2025",
            "surviving_spouse": "Surviving spouse/RDP (spouse/RDP died before 01/01/2025)",
        },
    )
    if status is None:
        return no_value(evidence=[line_5_ev, guidelines_instr])

    if status in ("divorced_or_legally_separated", "married_lived_with_spouse"):
        half_days_instr = instruction(
            "ca.source_documents.2025_3532_instructions.section_0008",
            "Half the number of days that you, your spouse/RDP, and your qualifying person lived together in your home.",
        )
        without_spouse_instr = instruction(
            "ca.source_documents.2025_3532_instructions.section_0008",
            "All of the days that you and your qualifying person lived together in your home without your spouse/RDP.",
        )
        days_with_spouse = fact(
            context,
            "hoh_qualifying_person_days_lived_with_taxpayer_and_spouse",
            type="whole_number",
            label="Days in 2025 you, your spouse/RDP, and qualifying person lived together",
            description="Number of days in 2025 that you, your spouse/RDP, and your qualifying person lived together in your home (including temporary absences).",
        )
        days_without_spouse = fact(
            context,
            "hoh_qualifying_person_days_lived_with_taxpayer_without_spouse",
            type="whole_number",
            label="Days in 2025 you and qualifying person lived together without spouse/RDP",
            description="Number of days in 2025 that you and your qualifying person lived together in your home without your spouse/RDP (including temporary absences).",
        )
        if days_with_spouse is None and days_without_spouse is None:
            return no_value(
                evidence=[line_5_ev, temp_abs_ev, half_days_instr, without_spouse_instr]
            )
        with_spouse = whole_number(0) if days_with_spouse is None else days_with_spouse
        without_spouse = (
            whole_number(0) if days_without_spouse is None else days_without_spouse
        )
        total_days = min((with_spouse // 2) + without_spouse, whole_number(365))
        return value(
            total_days,
            evidence=[
                line_5_ev,
                temp_abs_ev,
                year_days_instr,
                half_days_instr,
                without_spouse_instr,
            ],
        )

    unmarried_instr = instruction(
        "ca.source_documents.2025_3532_instructions.section_0008",
        "count all of the days that your qualifying\nperson lived with you in your home.",
    )
    days_lived = fact(
        context,
        "hoh_qualifying_person_days_lived_in_home",
        type="whole_number",
        label="Total days qualifying person lived with you in 2025",
        description="Total number of days your qualifying person lived with you during 2025, including temporary absences such as illness, education, business, vacations, military service, and incarceration.",
    )
    if days_lived is None:
        return no_value(evidence=[line_5_ev, temp_abs_ev, unmarried_instr])
    return value(
        min(days_lived, whole_number(365)),
        evidence=[line_5_ev, temp_abs_ev, year_days_instr, unmarried_instr],
    )

@field_rule(target="ca.source_documents.2025_3532.page_1.field_17", type="choice", mode="choice")
def hoh_marital_status_not_legally_married(context):
    status = choice(
        context,
        "hoh_marital_status",
        label="Marital status during 2025",
        options={
            "annulled": "Marriage/RDP was annulled",
            "divorced_or_legally_separated": "Received final decree of divorce, legal separation, dissolution, or termination by 12/31/2025",
            "married_did_not_live_with_spouse": "Legally married/RDP and did not live with spouse/RDP during 2025",
            "married_lived_with_spouse": "Legally married/RDP and lived with spouse/RDP during 2025",
            "not_legally_married": "Not legally married/RDP during 2025",
            "surviving_spouse": "Surviving spouse/RDP (spouse/RDP died before 01/01/2025)",
        },
    )
    source = embedded("Not legally married/RDP during 2025")
    if status == "not_legally_married":
        return value("not_legally_married", evidence=[source])
    return no_value(evidence=[source])


@field_rule(target="ca.source_documents.2025_3532.page_1.field_18", type="choice", mode="choice")
def hoh_marital_status_surviving_spouse(context):
    status = choice(
        context,
        "hoh_marital_status",
        label="Marital status during 2025",
        options={
            "annulled": "Marriage/RDP was annulled",
            "divorced_or_legally_separated": "Received final decree of divorce, legal separation, dissolution, or termination by 12/31/2025",
            "married_did_not_live_with_spouse": "Legally married/RDP and did not live with spouse/RDP during 2025",
            "married_lived_with_spouse": "Legally married/RDP and lived with spouse/RDP during 2025",
            "not_legally_married": "Not legally married/RDP during 2025",
            "surviving_spouse": "Surviving spouse/RDP (spouse/RDP died before 01/01/2025)",
        },
    )
    source = embedded("Surviving spouse/RDP (my spouse/RDP died before 01/01/2025).")
    if status == "surviving_spouse":
        return value("surviving_spouse", evidence=[source])
    return no_value(evidence=[source])


@field_rule(target="ca.source_documents.2025_3532.page_1.field_19", type="choice", mode="choice")
def hoh_marital_status_annulled(context):
    status = choice(
        context,
        "hoh_marital_status",
        label="Marital status during 2025",
        options={
            "annulled": "Marriage/RDP was annulled",
            "divorced_or_legally_separated": "Received final decree of divorce, legal separation, dissolution, or termination by 12/31/2025",
            "married_did_not_live_with_spouse": "Legally married/RDP and did not live with spouse/RDP during 2025",
            "married_lived_with_spouse": "Legally married/RDP and lived with spouse/RDP during 2025",
            "not_legally_married": "Not legally married/RDP during 2025",
            "surviving_spouse": "Surviving spouse/RDP (spouse/RDP died before 01/01/2025)",
        },
    )
    source = embedded("Marriage/RDP was annulled.")
    if status == "annulled":
        return value("annulled", evidence=[source])
    return no_value(evidence=[source])


@field_rule(target="ca.source_documents.2025_3532.page_1.field_20", type="choice", mode="choice")
def hoh_marital_status_divorced_or_separated(context):
    status = choice(
        context,
        "hoh_marital_status",
        label="Marital status during 2025",
        options={
            "annulled": "Marriage/RDP was annulled",
            "divorced_or_legally_separated": "Received final decree of divorce, legal separation, dissolution, or termination by 12/31/2025",
            "married_did_not_live_with_spouse": "Legally married/RDP and did not live with spouse/RDP during 2025",
            "married_lived_with_spouse": "Legally married/RDP and lived with spouse/RDP during 2025",
            "not_legally_married": "Not legally married/RDP during 2025",
            "surviving_spouse": "Surviving spouse/RDP (spouse/RDP died before 01/01/2025)",
        },
    )
    source = embedded("Received final decree of divorce, legal separation, dissolution, or termination of marriage/RDP by 12/31/2025.")
    if status == "divorced_or_legally_separated":
        return value("divorced_or_legally_separated", evidence=[source])
    return no_value(evidence=[source])


@field_rule(target="ca.source_documents.2025_3532.page_1.field_21", type="choice", mode="choice")
def hoh_marital_status_married_not_living_with_spouse(context):
    status = choice(
        context,
        "hoh_marital_status",
        label="Marital status during 2025",
        options={
            "annulled": "Marriage/RDP was annulled",
            "divorced_or_legally_separated": "Received final decree of divorce, legal separation, dissolution, or termination by 12/31/2025",
            "married_did_not_live_with_spouse": "Legally married/RDP and did not live with spouse/RDP during 2025",
            "married_lived_with_spouse": "Legally married/RDP and lived with spouse/RDP during 2025",
            "not_legally_married": "Not legally married/RDP during 2025",
            "surviving_spouse": "Surviving spouse/RDP (spouse/RDP died before 01/01/2025)",
        },
    )
    source = embedded("Legally married/RDP and did not live with spouse/RDP during 2025.")
    if status == "married_did_not_live_with_spouse":
        return value("married_did_not_live_with_spouse", evidence=[source])
    return no_value(evidence=[source])


@field_rule(target="ca.source_documents.2025_3532.page_1.field_22", type="choice", mode="choice")
def hoh_marital_status_married_living_with_spouse(context):
    status = choice(
        context,
        "hoh_marital_status",
        label="Marital status during 2025",
        options={
            "annulled": "Marriage/RDP was annulled",
            "divorced_or_legally_separated": "Received final decree of divorce, legal separation, dissolution, or termination by 12/31/2025",
            "married_did_not_live_with_spouse": "Legally married/RDP and did not live with spouse/RDP during 2025",
            "married_lived_with_spouse": "Legally married/RDP and lived with spouse/RDP during 2025",
            "not_legally_married": "Not legally married/RDP during 2025",
            "surviving_spouse": "Surviving spouse/RDP (spouse/RDP died before 01/01/2025)",
        },
    )
    source = embedded("Legally married/RDP and lived with spouse/RDP during 2025. List the beginning and ending dates for each period when you")
    if status == "married_lived_with_spouse":
        return value("married_lived_with_spouse", evidence=[source])
    return no_value(evidence=[source])

@field_rule(
    target="ca.source_documents.2025_3532.page_1.field_23",
    type="choice",
    mode="choice",
)
def hoh_qualifying_person_relationship_son_daughter(context):
    selected = choice(
        context,
        "hoh_qualifying_person_relationship",
        label="Qualifying person's relationship to you",
        options={
            "eligible_foster_child": "Eligible foster child",
            "father_mother_stepfather_stepmother": "Father, mother, stepfather, or stepmother",
            "grandchild_sibling_nephew_niece": "Grandchild, brother, sister, half brother, half sister, stepbrother, stepsister, nephew, or niece",
            "other_extended_relative": "Grandfather, grandmother, son-in-law, daughter-in-law, father-in-law, mother-in-law, brother-in-law, sister-in-law, uncle, or aunt",
            "son_daughter_stepson_stepdaughter": "Son, daughter, stepson, or stepdaughter",
        },
    )
    if selected == "son_daughter_stepson_stepdaughter":
        return value(
            "son_daughter_stepson_stepdaughter",
            evidence=[
                embedded("a Son, daughter, stepson, or stepdaughter."),
                embedded("2a"),
            ],
        )
    return no_value(
        evidence=[
            embedded("a Son, daughter, stepson, or stepdaughter."),
            embedded("2a"),
        ]
    )


@field_rule(
    target="ca.source_documents.2025_3532.page_1.field_24",
    type="choice",
    mode="choice",
)
def hoh_qualifying_person_relationship_grandchild_sibling(context):
    selected = choice(
        context,
        "hoh_qualifying_person_relationship",
        label="Qualifying person's relationship to you",
        options={
            "eligible_foster_child": "Eligible foster child",
            "father_mother_stepfather_stepmother": "Father, mother, stepfather, or stepmother",
            "grandchild_sibling_nephew_niece": "Grandchild, brother, sister, half brother, half sister, stepbrother, stepsister, nephew, or niece",
            "other_extended_relative": "Grandfather, grandmother, son-in-law, daughter-in-law, father-in-law, mother-in-law, brother-in-law, sister-in-law, uncle, or aunt",
            "son_daughter_stepson_stepdaughter": "Son, daughter, stepson, or stepdaughter",
        },
    )
    if selected == "grandchild_sibling_nephew_niece":
        return value(
            "grandchild_sibling_nephew_niece",
            evidence=[
                embedded(
                    "b Grandchild, brother, sister, half brother, half sister, stepbrother, stepsister, nephew, or niece."
                ),
                embedded("2b"),
            ],
        )
    return no_value(
        evidence=[
            embedded(
                "b Grandchild, brother, sister, half brother, half sister, stepbrother, stepsister, nephew, or niece."
            ),
            embedded("2b"),
        ]
    )


@field_rule(
    target="ca.source_documents.2025_3532.page_1.field_25",
    type="choice",
    mode="choice",
)
def hoh_qualifying_person_relationship_foster_child(context):
    selected = choice(
        context,
        "hoh_qualifying_person_relationship",
        label="Qualifying person's relationship to you",
        options={
            "eligible_foster_child": "Eligible foster child",
            "father_mother_stepfather_stepmother": "Father, mother, stepfather, or stepmother",
            "grandchild_sibling_nephew_niece": "Grandchild, brother, sister, half brother, half sister, stepbrother, stepsister, nephew, or niece",
            "other_extended_relative": "Grandfather, grandmother, son-in-law, daughter-in-law, father-in-law, mother-in-law, brother-in-law, sister-in-law, uncle, or aunt",
            "son_daughter_stepson_stepdaughter": "Son, daughter, stepson, or stepdaughter",
        },
    )
    if selected == "eligible_foster_child":
        return value(
            "eligible_foster_child",
            evidence=[
                embedded("c Eligible foster child."),
                embedded("2c"),
            ],
        )
    return no_value(
        evidence=[
            embedded("c Eligible foster child."),
            embedded("2c"),
        ]
    )


@field_rule(
    target="ca.source_documents.2025_3532.page_1.field_26",
    type="choice",
    mode="choice",
)
def hoh_qualifying_person_relationship_father_mother(context):
    selected = choice(
        context,
        "hoh_qualifying_person_relationship",
        label="Qualifying person's relationship to you",
        options={
            "eligible_foster_child": "Eligible foster child",
            "father_mother_stepfather_stepmother": "Father, mother, stepfather, or stepmother",
            "grandchild_sibling_nephew_niece": "Grandchild, brother, sister, half brother, half sister, stepbrother, stepsister, nephew, or niece",
            "other_extended_relative": "Grandfather, grandmother, son-in-law, daughter-in-law, father-in-law, mother-in-law, brother-in-law, sister-in-law, uncle, or aunt",
            "son_daughter_stepson_stepdaughter": "Son, daughter, stepson, or stepdaughter",
        },
    )
    if selected == "father_mother_stepfather_stepmother":
        return value(
            "father_mother_stepfather_stepmother",
            evidence=[
                embedded("d Father, mother, stepfather, or stepmother"),
                embedded("2d"),
            ],
        )
    return no_value(
        evidence=[
            embedded("d Father, mother, stepfather, or stepmother"),
            embedded("2d"),
        ]
    )


@field_rule(
    target="ca.source_documents.2025_3532.page_1.field_27",
    type="choice",
    mode="choice",
)
def hoh_qualifying_person_relationship_other_extended_relative(context):
    selected = choice(
        context,
        "hoh_qualifying_person_relationship",
        label="Qualifying person's relationship to you",
        options={
            "eligible_foster_child": "Eligible foster child",
            "father_mother_stepfather_stepmother": "Father, mother, stepfather, or stepmother",
            "grandchild_sibling_nephew_niece": "Grandchild, brother, sister, half brother, half sister, stepbrother, stepsister, nephew, or niece",
            "other_extended_relative": "Grandfather, grandmother, son-in-law, daughter-in-law, father-in-law, mother-in-law, brother-in-law, sister-in-law, uncle, or aunt",
            "son_daughter_stepson_stepdaughter": "Son, daughter, stepson, or stepdaughter",
        },
    )
    if selected == "other_extended_relative":
        return value(
            "other_extended_relative",
            evidence=[
                embedded(
                    "e Grandfather, grandmother, son-in-law, daughter-in-law, father-in-law, mother-in-law, brother-in-law,"
                ),
                embedded("sister-in-law, uncle, or aunt."),
                embedded("2e"),
            ],
        )
    return no_value(
        evidence=[
            embedded(
                "e Grandfather, grandmother, son-in-law, daughter-in-law, father-in-law, mother-in-law, brother-in-law,"
            ),
            embedded("sister-in-law, uncle, or aunt."),
            embedded("2e"),
        ]
    )
