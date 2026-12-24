@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_1",
    type="text",
    mode="copied",
)
def taxpayer_ssn_hci(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security Number",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0001",
        "Your Social Security Number",
    )
    if ssn is None:
        return no_value(evidence=[cite])
    return value(ssn, evidence=[cite])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_2",
    type="text",
    mode="copied",
)
def taxpayer_name_as_shown_on_return_hci(context):
    name = fact(
        context,
        "taxpayer.name_as_shown_on_return",
        type="text",
        label="Name(s) as shown on Virginia return",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0001",
        "Name(s) as shown on Virginia return",
    )
    if name is None:
        return no_value(evidence=[cite])
    return value(name, evidence=[cite])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_3",
    type="boolean",
    mode="user_entry",
)
def share_info_dmas_vdss_eligibility(context):
    consented = fact(
        context,
        "share_info_dmas_vdss",
        type="boolean",
        label="Department of Medical Assistance Services (DMAS) and the Department of Social Services (VDSS), to determine eligibility for medical assistance services.",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0001",
        "Department of Medical Assistance Services (DMAS) and the Department of Social Services (VDSS), to determine\neligibility for medical assistance services.",
    )
    if consented is None:
        return no_value(evidence=[cite])
    return value(consented, evidence=[cite])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_4",
    type="boolean",
    mode="user_entry",
)
def share_info_vhbe_eligibility(context):
    consented = fact(
        context,
        "share_info_vhbe",
        type="boolean",
        label="Virginia Health Benefit Exchange (VHBE) to determine eligibility for health coverage through Virginia’s Insurance Marketplace.",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0001",
        "Virginia Health Benefit Exchange (VHBE) to determine eligibility for health coverage through Virginia’s Insurance\nMarketplace.",
    )
    if consented is None:
        return no_value(evidence=[cite])
    return value(consented, evidence=[cite])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_5",
    type="choice",
    mode="choice",
)
def preferred_contact_method_email(context):
    selected = choice(
        context,
        "preferred_contact_method",
        label="Preferred method of contact",
        options={
            "email": "Email",
            "spouse_email": "Spouse’s Email",
            "phone": "Phone",
            "mail": "Mail",
        },
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0002",
        "Indicate your preferred method of contact by filling in the appropriate oval below and providing your information.\n\nEmail",
    )
    if selected == "email":
        return value("email", evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_6",
    type="text",
    mode="user_entry",
)
def taxpayer_email_hci(context):
    selected = choice(
        context,
        "preferred_contact_method",
        label="Preferred method of contact",
        options={
            "email": "Email",
            "spouse_email": "Spouse’s Email",
            "phone": "Phone",
            "mail": "Mail",
        },
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0002",
        "Email\nEmail address",
    )
    if selected != "email":
        return no_value(evidence=[cite])
    email = fact(
        context,
        "taxpayer.email",
        type="text",
        label="Your email address",
        description="Email address for contact about medical assistance or health coverage eligibility",
    )
    if email is None:
        return no_value(evidence=[cite])
    return value(email, evidence=[cite])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_7",
    type="choice",
    mode="choice",
)
def preferred_contact_method_spouse_email(context):
    selected = choice(
        context,
        "preferred_contact_method",
        label="Preferred method of contact",
        options={
            "email": "Email",
            "spouse_email": "Spouse’s Email",
            "phone": "Phone",
            "mail": "Mail",
        },
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0002",
        "Indicate your preferred method of contact by filling in the appropriate oval below and providing your information.",
    )
    if selected == "spouse_email":
        return value("spouse_email", evidence=[cite, embedded("Spouse’s Email")])
    return no_value(evidence=[cite])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_8",
    type="text",
    mode="user_entry",
)
def spouse_email_hci(context):
    selected = choice(
        context,
        "preferred_contact_method",
        label="Preferred method of contact",
        options={
            "email": "Email",
            "spouse_email": "Spouse’s Email",
            "phone": "Phone",
            "mail": "Mail",
        },
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0002",
        "Spouse’s Email\nEmail address",
    )
    if selected != "spouse_email":
        return no_value(evidence=[cite])
    email = fact(
        context,
        "spouse.email",
        type="text",
        label="Spouse’s email address",
        description="Spouse’s email address for contact about medical assistance or health coverage eligibility",
    )
    if email is None:
        return no_value(evidence=[cite])
    return value(email, evidence=[cite])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_9",
    type="choice",
    mode="choice",
)
def preferred_contact_method_phone(context):
    selected = choice(
        context,
        "preferred_contact_method",
        label="Preferred method of contact",
        options={
            "email": "Email",
            "spouse_email": "Spouse’s Email",
            "phone": "Phone",
            "mail": "Mail",
        },
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0002",
        "Indicate your preferred method of contact by filling in the appropriate oval below and providing your information.",
    )
    if selected == "phone":
        return value("phone", evidence=[cite, embedded("Phone")])
    return no_value(evidence=[cite])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_10",
    type="text",
    mode="user_entry",
)
def taxpayer_daytime_phone_hci(context):
    selected = choice(
        context,
        "preferred_contact_method",
        label="Preferred method of contact",
        options={
            "email": "Email",
            "spouse_email": "Spouse’s Email",
            "phone": "Phone",
            "mail": "Mail",
        },
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0002",
        "Phone\nDaytime number",
    )
    if selected != "phone":
        return no_value(evidence=[cite])
    phone = fact(
        context,
        "taxpayer.daytime_phone",
        type="text",
        label="Daytime phone number",
    )
    if phone is None:
        return no_value(evidence=[cite])
    return value(phone, evidence=[cite])

@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_11",
    type="choice",
    mode="choice",
)
def preferred_contact_method_mail(context):
    selected = choice(
        context,
        "preferred_contact_method",
        label="Preferred method of contact",
        options={
            "email": "Email",
            "spouse_email": "Spouse’s Email",
            "phone": "Phone",
            "mail": "Mail",
        },
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0002",
        "Indicate your preferred method of contact by filling in the appropriate oval below and providing your information.",
    )
    if selected == "mail":
        return value("mail", evidence=[cite, embedded("Mail")])
    return no_value(evidence=[cite])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_12",
    type="text",
    mode="user_entry",
)
def hci_contact_address_street_entry(context):
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0002",
        "Mail\nProvide address below if different from the information you provided on page one of your Virginia income tax return.",
    )
    selected = choice(
        context,
        "preferred_contact_method",
        label="Preferred method of contact",
        options={
            "email": "Email",
            "spouse_email": "Spouse’s Email",
            "phone": "Phone",
            "mail": "Mail",
        },
    )
    if selected != "mail":
        return no_value(evidence=[cite])
    differs = fact(
        context,
        "hci_contact_address_differs_from_return",
        type="boolean",
        label="Different mailing address for contact?",
        description="Is the address where you want to be contacted different from the address on page one of your return?",
    )
    if differs is not True:
        return no_value(evidence=[cite])
    street = fact(
        context,
        "hci_contact_address.street",
        type="text",
        label="Contact mailing address: number and street",
    )
    if street is None:
        return no_value(evidence=[cite])
    return value(street, evidence=[cite, embedded("Number and Street")])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_13",
    type="text",
    mode="user_entry",
)
def hci_contact_address_city_entry(context):
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0002",
        "Mail\nProvide address below if different from the information you provided on page one of your Virginia income tax return.",
    )
    selected = choice(
        context,
        "preferred_contact_method",
        label="Preferred method of contact",
        options={
            "email": "Email",
            "spouse_email": "Spouse’s Email",
            "phone": "Phone",
            "mail": "Mail",
        },
    )
    if selected != "mail":
        return no_value(evidence=[cite])
    differs = fact(
        context,
        "hci_contact_address_differs_from_return",
        type="boolean",
        label="Different mailing address for contact?",
        description="Is the address where you want to be contacted different from the address on page one of your return?",
    )
    if differs is not True:
        return no_value(evidence=[cite])
    city = fact(
        context,
        "hci_contact_address.city",
        type="text",
        label="Contact mailing address: city, town, or post office",
    )
    if city is None:
        return no_value(evidence=[cite])
    return value(city, evidence=[cite, embedded("City, Town, or Post Office")])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_14",
    type="text",
    mode="user_entry",
)
def hci_contact_address_state_entry(context):
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0002",
        "Mail\nProvide address below if different from the information you provided on page one of your Virginia income tax return.",
    )
    selected = choice(
        context,
        "preferred_contact_method",
        label="Preferred method of contact",
        options={
            "email": "Email",
            "spouse_email": "Spouse’s Email",
            "phone": "Phone",
            "mail": "Mail",
        },
    )
    if selected != "mail":
        return no_value(evidence=[cite])
    differs = fact(
        context,
        "hci_contact_address_differs_from_return",
        type="boolean",
        label="Different mailing address for contact?",
        description="Is the address where you want to be contacted different from the address on page one of your return?",
    )
    if differs is not True:
        return no_value(evidence=[cite])
    state = fact(
        context,
        "hci_contact_address.state",
        type="text",
        label="Contact mailing address: state",
    )
    if state is None:
        return no_value(evidence=[cite])
    return value(state, evidence=[cite, embedded("State")])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_15",
    type="text",
    mode="user_entry",
)
def hci_contact_address_zip_entry(context):
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0002",
        "Mail\nProvide address below if different from the information you provided on page one of your Virginia income tax return.",
    )
    selected = choice(
        context,
        "preferred_contact_method",
        label="Preferred method of contact",
        options={
            "email": "Email",
            "spouse_email": "Spouse’s Email",
            "phone": "Phone",
            "mail": "Mail",
        },
    )
    if selected != "mail":
        return no_value(evidence=[cite])
    differs = fact(
        context,
        "hci_contact_address_differs_from_return",
        type="boolean",
        label="Different mailing address for contact?",
        description="Is the address where you want to be contacted different from the address on page one of your return?",
    )
    if differs is not True:
        return no_value(evidence=[cite])
    zip_code = fact(
        context,
        "hci_contact_address.zip_code",
        type="text",
        label="Contact mailing address: ZIP code",
    )
    if zip_code is None:
        return no_value(evidence=[cite])
    return value(zip_code, evidence=[cite, embedded("ZIP Code")])

@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_16",
    type="text",
    mode="user_entry",
)
def dependent_1_first_name_hci(context):
    first_name = fact(
        context,
        "dependent_1.first_name",
        type="text",
        label="First Name",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0003",
        "First Name",
    )
    if first_name is None:
        return no_value(evidence=[cite])
    return value(first_name, evidence=[cite])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_17",
    type="text",
    mode="user_entry",
)
def dependent_1_last_name_hci(context):
    last_name = fact(
        context,
        "dependent_1.last_name",
        type="text",
        label="Last Name",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0003",
        "Last Name",
    )
    if last_name is None:
        return no_value(evidence=[cite])
    return value(last_name, evidence=[cite])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_18",
    type="date",
    mode="user_entry",
)
def dependent_1_birth_date_hci(context):
    birth_date = fact(
        context,
        "dependent_1.date_of_birth",
        type="date",
        label="Birth Date",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0003",
        "Birth Date",
    )
    if birth_date is None:
        return no_value(evidence=[cite])
    return value(birth_date, evidence=[cite])

@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_19",
    type="text",
    mode="user_entry",
)
def dependent_2_first_name_hci(context):
    first_name = fact(
        context,
        "dependent_2.first_name",
        type="text",
        label="First Name",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0003",
        "First Name",
    )
    if first_name is None:
        return no_value(evidence=[cite])
    return value(first_name, evidence=[cite])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_20",
    type="text",
    mode="user_entry",
)
def dependent_2_last_name_hci(context):
    last_name = fact(
        context,
        "dependent_2.last_name",
        type="text",
        label="Last Name",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0003",
        "Last Name",
    )
    if last_name is None:
        return no_value(evidence=[cite])
    return value(last_name, evidence=[cite])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_21",
    type="date",
    mode="user_entry",
)
def dependent_2_birth_date_hci(context):
    birth_date = fact(
        context,
        "dependent_2.date_of_birth",
        type="date",
        label="Birth Date",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0003",
        "Birth Date",
    )
    if birth_date is None:
        return no_value(evidence=[cite])
    return value(birth_date, evidence=[cite])

@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_22",
    type="text",
    mode="user_entry",
)
def dependent_3_first_name_hci(context):
    first_name = fact(
        context,
        "dependent_3.first_name",
        type="text",
        label="First Name",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0003",
        "First Name",
    )
    if first_name is None:
        return no_value(evidence=[cite])
    return value(first_name, evidence=[cite])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_23",
    type="text",
    mode="user_entry",
)
def dependent_3_last_name_hci(context):
    last_name = fact(
        context,
        "dependent_3.last_name",
        type="text",
        label="Last Name",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0003",
        "Last Name",
    )
    if last_name is None:
        return no_value(evidence=[cite])
    return value(last_name, evidence=[cite])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_24",
    type="date",
    mode="user_entry",
)
def dependent_3_birth_date_hci(context):
    birth_date = fact(
        context,
        "dependent_3.date_of_birth",
        type="date",
        label="Birth Date",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0003",
        "Birth Date",
    )
    if birth_date is None:
        return no_value(evidence=[cite])
    return value(birth_date, evidence=[cite])

@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_25",
    type="text",
    mode="user_entry",
)
def dependent_4_first_name_hci(context):
    first_name = fact(
        context,
        "dependent_4.first_name",
        type="text",
        label="First Name",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0003",
        "First Name",
    )
    if first_name is None:
        return no_value(evidence=[cite])
    return value(first_name, evidence=[cite])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_26",
    type="text",
    mode="user_entry",
)
def dependent_4_last_name_hci(context):
    last_name = fact(
        context,
        "dependent_4.last_name",
        type="text",
        label="Last Name",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0003",
        "Last Name",
    )
    if last_name is None:
        return no_value(evidence=[cite])
    return value(last_name, evidence=[cite])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_27",
    type="date",
    mode="user_entry",
)
def dependent_4_birth_date_hci(context):
    birth_date = fact(
        context,
        "dependent_4.date_of_birth",
        type="date",
        label="Birth Date",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0003",
        "Birth Date",
    )
    if birth_date is None:
        return no_value(evidence=[cite])
    return value(birth_date, evidence=[cite])

@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_28",
    type="text",
    mode="user_entry",
)
def dependent_5_first_name_hci(context):
    first_name = fact(
        context,
        "dependent_5.first_name",
        type="text",
        label="First Name",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0003",
        "First Name",
    )
    if first_name is None:
        return no_value(evidence=[cite])
    return value(first_name, evidence=[cite])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_29",
    type="text",
    mode="user_entry",
)
def dependent_5_last_name_hci(context):
    last_name = fact(
        context,
        "dependent_5.last_name",
        type="text",
        label="Last Name",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0003",
        "Last Name",
    )
    if last_name is None:
        return no_value(evidence=[cite])
    return value(last_name, evidence=[cite])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_30",
    type="date",
    mode="user_entry",
)
def dependent_5_birth_date_hci(context):
    birth_date = fact(
        context,
        "dependent_5.date_of_birth",
        type="date",
        label="Birth Date",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0003",
        "Birth Date",
    )
    if birth_date is None:
        return no_value(evidence=[cite])
    return value(birth_date, evidence=[cite])

@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_31",
    type="text",
    mode="user_entry",
)
def dependent_6_first_name_hci(context):
    first_name = fact(
        context,
        "dependent_6.first_name",
        type="text",
        label="First Name",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0003",
        "First Name",
    )
    if first_name is None:
        return no_value(evidence=[cite])
    return value(first_name, evidence=[cite])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_32",
    type="text",
    mode="user_entry",
)
def dependent_6_last_name_hci(context):
    last_name = fact(
        context,
        "dependent_6.last_name",
        type="text",
        label="Last Name",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0003",
        "Last Name",
    )
    if last_name is None:
        return no_value(evidence=[cite])
    return value(last_name, evidence=[cite])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_33",
    type="date",
    mode="user_entry",
)
def dependent_6_birth_date_hci(context):
    birth_date = fact(
        context,
        "dependent_6.date_of_birth",
        type="date",
        label="Birth Date",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0003",
        "Birth Date",
    )
    if birth_date is None:
        return no_value(evidence=[cite])
    return value(birth_date, evidence=[cite])

@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_34",
    type="text",
    mode="user_entry",
)
def dependent_7_first_name_hci(context):
    first_name = fact(
        context,
        "dependent_7.first_name",
        type="text",
        label="First Name",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0003",
        "First Name",
    )
    if first_name is None:
        return no_value(evidence=[cite])
    return value(first_name, evidence=[cite])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_35",
    type="text",
    mode="user_entry",
)
def dependent_7_last_name_hci(context):
    last_name = fact(
        context,
        "dependent_7.last_name",
        type="text",
        label="Last Name",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0003",
        "Last Name",
    )
    if last_name is None:
        return no_value(evidence=[cite])
    return value(last_name, evidence=[cite])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_36",
    type="date",
    mode="user_entry",
)
def dependent_7_birth_date_hci(context):
    birth_date = fact(
        context,
        "dependent_7.date_of_birth",
        type="date",
        label="Birth Date",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0003",
        "Birth Date",
    )
    if birth_date is None:
        return no_value(evidence=[cite])
    return value(birth_date, evidence=[cite])

@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_37",
    type="text",
    mode="user_entry",
)
def dependent_8_first_name_hci(context):
    first_name = fact(
        context,
        "dependent_8.first_name",
        type="text",
        label="First Name",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0003",
        "First Name",
    )
    if first_name is None:
        return no_value(evidence=[cite])
    return value(first_name, evidence=[cite])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_38",
    type="text",
    mode="user_entry",
)
def dependent_8_last_name_hci(context):
    last_name = fact(
        context,
        "dependent_8.last_name",
        type="text",
        label="Last Name",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0003",
        "Last Name",
    )
    if last_name is None:
        return no_value(evidence=[cite])
    return value(last_name, evidence=[cite])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_39",
    type="date",
    mode="user_entry",
)
def dependent_8_birth_date_hci(context):
    birth_date = fact(
        context,
        "dependent_8.date_of_birth",
        type="date",
        label="Birth Date",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0003",
        "Birth Date",
    )
    if birth_date is None:
        return no_value(evidence=[cite])
    return value(birth_date, evidence=[cite])

@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_40",
    type="text",
    mode="user_entry",
)
def dependent_9_first_name_hci(context):
    first_name = fact(
        context,
        "dependent_9.first_name",
        type="text",
        label="First Name",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0003",
        "First Name",
    )
    if first_name is None:
        return no_value(evidence=[cite])
    return value(first_name, evidence=[cite])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_41",
    type="text",
    mode="user_entry",
)
def dependent_9_last_name_hci(context):
    last_name = fact(
        context,
        "dependent_9.last_name",
        type="text",
        label="Last Name",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0003",
        "Last Name",
    )
    if last_name is None:
        return no_value(evidence=[cite])
    return value(last_name, evidence=[cite])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_42",
    type="date",
    mode="user_entry",
)
def dependent_9_birth_date_hci(context):
    birth_date = fact(
        context,
        "dependent_9.date_of_birth",
        type="date",
        label="Birth Date",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0003",
        "Birth Date",
    )
    if birth_date is None:
        return no_value(evidence=[cite])
    return value(birth_date, evidence=[cite])

@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_43",
    type="text",
    mode="user_entry",
)
def dependent_10_first_name_hci(context):
    first_name = fact(
        context,
        "dependent_10.first_name",
        type="text",
        label="First Name",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0003",
        "First Name",
    )
    if first_name is None:
        return no_value(evidence=[cite])
    return value(first_name, evidence=[cite])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_44",
    type="text",
    mode="user_entry",
)
def dependent_10_last_name_hci(context):
    last_name = fact(
        context,
        "dependent_10.last_name",
        type="text",
        label="Last Name",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0003",
        "Last Name",
    )
    if last_name is None:
        return no_value(evidence=[cite])
    return value(last_name, evidence=[cite])


@field_rule(
    target="va.source_documents.2025_schedule_hci.page_1.field_45",
    type="date",
    mode="user_entry",
)
def dependent_10_birth_date_hci(context):
    birth_date = fact(
        context,
        "dependent_10.date_of_birth",
        type="date",
        label="Birth Date",
    )
    cite = instruction(
        "va.source_documents.2025_schedule_hci.section_0003",
        "Birth Date",
    )
    if birth_date is None:
        return no_value(evidence=[cite])
    return value(birth_date, evidence=[cite])
