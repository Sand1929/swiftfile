@field_rule(target='ca.source_documents.2025_3522.page_1.field_1', type='date', mode='user_entry')
def tax_year_beginning_date(context):
    begin_date = fact(context, 'fiscal_year_begin', type='date', label='Fiscal year beginning date', description='Beginning date (mm/dd/yyyy) for a fiscal year filer; leave blank for calendar year 2025.')
    source = embedded('For calendar year 2025 or fiscal year beginning (mm/dd/yyyy)')
    if begin_date is None:
        return no_value(evidence=[source])
    return value(begin_date, evidence=[source])

@field_rule(target='ca.source_documents.2025_3522.page_1.field_2', type='date', mode='user_entry')
def tax_year_ending_date(context):
    end_date = fact(context, 'fiscal_year_end', type='date', label='Fiscal year ending date', description='Ending date (mm/dd/yyyy) for a fiscal year filer; leave blank for calendar year 2025.')
    source = embedded('and ending (mm/dd/yyyy)')
    if end_date is None:
        return no_value(evidence=[source])
    return value(end_date, evidence=[source])

@field_rule(target='ca.source_documents.2025_3522.page_1.field_3', type='text', mode='user_entry')
def limited_liability_company_name(context):
    name = fact(context, 'llc_name', type='text', label='Limited liability company name', description="Legal name of the LLC. For a Series LLC, append 'Series LLC # ___.' after the name for each series.")
    sources = [embedded('Limited liability company name'), instruction('ca.source_documents.2025_3522.section_0004', 'After the name for each series, write “Series LLC # ___.”')]
    if name is None:
        return no_value(evidence=[embedded('Limited liability company name'), instruction('ca.source_documents.2025_3522.section_0004', 'After the name for each series, write “Series LLC # ___.”')])
    return value(name, evidence=[embedded('Limited liability company name'), instruction('ca.source_documents.2025_3522.section_0004', 'After the name for each series, write “Series LLC # ___.”')])

@field_rule(target='ca.source_documents.2025_3522.page_1.field_4', type='text', mode='user_entry')
def california_sos_file_number(context):
    sos_number = fact(context, 'ca_sos_file_number', type='text', label='California SOS file number', description='12-digit California Secretary of State (SOS) file number assigned upon registration. For Series LLCs after the first series, enter zeroes.')
    sources = [embedded('California Secretary of State (SOS) file number'), instruction('ca.source_documents.2025_3522.section_0004', 'SOS file number (assigned upon registration with the SOS)')]
    if sos_number is None:
        return no_value(evidence=[embedded('California Secretary of State (SOS) file number'), instruction('ca.source_documents.2025_3522.section_0004', 'SOS file number (assigned upon registration with the SOS)')])
    return value(sos_number, evidence=[embedded('California Secretary of State (SOS) file number'), instruction('ca.source_documents.2025_3522.section_0004', 'SOS file number (assigned upon registration with the SOS)')])

@field_rule(target='ca.source_documents.2025_3522.page_1.field_5', type='text', mode='user_entry')
def doing_business_as(context):
    dba = fact(context, 'doing_business_as_name', type='text', label='DBA', description='Doing Business As (DBA) name of the LLC, if applicable.')
    source = embedded('DBA')
    if dba is None:
        return no_value(evidence=[source])
    return value(dba, evidence=[source])

@field_rule(target="ca.source_documents.2025_3522.page_1.field_6", type="text", mode="user_entry")
def federal_employer_identification_number(context):
    fein_val = fact(
        context,
        "fein",
        type="text",
        label="FEIN",
    )
    return value(
        fein_val,
        evidence=[
            embedded("FEIN")
        ],
    )


@field_rule(target="ca.source_documents.2025_3522.page_1.field_7", type="text", mode="user_entry")
def address(context):
    addr = fact(
        context,
        "street_address",
        type="text",
        label="Address (suite, room, PO box, or PMB no.)",
    )
    return value(
        addr,
        evidence=[
            embedded("Address (suite, room, PO box, or PMB no.)")
        ],
    )


@field_rule(target="ca.source_documents.2025_3522.page_1.field_8", type="text", mode="user_entry")
def city_location(context):
    city_val = fact(
        context,
        "city",
        type="text",
        label="City",
    )
    return value(
        city_val,
        evidence=[
            embedded("City")
        ],
    )


@field_rule(target="ca.source_documents.2025_3522.page_1.field_9", type="text", mode="user_entry")
def state_abbreviation(context):
    state_val = fact(
        context,
        "state",
        type="text",
        label="State",
    )
    return value(
        state_val,
        evidence=[
            embedded("State")
        ],
    )


@field_rule(target="ca.source_documents.2025_3522.page_1.field_10", type="text", mode="user_entry")
def postal_code(context):
    zip_val = fact(
        context,
        "zip_code",
        type="text",
        label="ZIP code",
    )
    return value(
        zip_val,
        evidence=[
            embedded("ZIP code")
        ],
    )

@field_rule(target="ca.source_documents.2025_3522.page_1.field_11", type="text", mode="user_entry")
def telephone_number_entry(context):
    phone = fact(
        context,
        "telephone_number",
        type="text",
        label="Telephone",
        description="10-digit telephone number for the LLC.",
    )
    source = embedded("Telephone")
    if phone is None:
        return no_value(evidence=[source])
    return value(phone, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3522.page_1.field_12",
    type="money",
    mode="calculated",
    provides="payment_amount",
)
def amount_of_payment(context):
    amount_label = embedded("Amount of payment")
    general_info = instruction(
        "ca.source_documents.2025_3522.section_0001",
        "Use form FTB 3522, LLC Tax Voucher, to pay the annual limited liability company\n(LLC) tax of $800 for taxable year 2025.",
    )
    who_must_pay = instruction(
        "ca.source_documents.2025_3522.section_0002",
        "Every LLC that is doing business in California or that has articles of organization\naccepted or a certificate of registration issued by the SOS is subject to the $800\nannual LLC tax.",
    )
    cancellation_note = instruction(
        "ca.source_documents.2025_3522.section_0002",
        "The tax must be paid for each taxable year until a certificate of\ncancellation of registration or of articles of organization is filed with the SOS.",
    )
    exempt_501c_note = instruction(
        "ca.source_documents.2025_3522.section_0002",
        "Internal Revenue Code Sections 501(c)(2) and 501(c)(25) and California Revenue\nand Taxation Code Sections 23701h and 23701x is exempt from the annual LLC tax.",
    )
    deployed_military_note = instruction(
        "ca.source_documents.2025_3522.section_0002",
        "an LLC that is a small business solely owned by a deployed member of the\nUnited States Armed Forces shall not be subject to the annual tax if the owner\nis deployed during the taxable year and the LLC operates at a loss or ceases\noperation.",
    )
    no_payment_due_note = embedded("IF NO PAYMENT IS DUE, DO NOT MAIL THIS VOUCHER")
    electronic_payment_note = instruction(
        "ca.source_documents.2025_3522.section_0005",
        "If no payment is due or paid electronically, do not mail this\nvoucher.",
    )

    doing_business = fact(
        context,
        "llc_doing_business_in_california",
        type="boolean",
        label="Doing business in California",
        description="Whether the LLC is doing business in California during the 2025 taxable year.",
    )
    if not doing_business:
        has_articles = fact(
            context,
            "llc_articles_accepted_by_sos",
            type="boolean",
            label="Articles of organization accepted by California SOS",
            description="Whether the LLC has articles of organization accepted by the California Secretary of State (SOS).",
        )
        if not has_articles:
            has_registration = fact(
                context,
                "llc_certificate_of_registration_issued_by_sos",
                type="boolean",
                label="Certificate of registration issued by California SOS",
                description="Whether the LLC has a certificate of registration issued by the California Secretary of State (SOS).",
            )
            if not has_registration:
                has_registration = fact(
                    context,
                    "llc_certificate_of_registration_issued",
                    type="boolean",
                    label="Does the LLC have a certificate of registration issued by the California Secretary of State (SOS)?",
                )
            if not has_registration:
                return no_value(evidence=[general_info, who_must_pay])

    taxed_as_corporation = fact(
        context,
        "llc_taxed_as_corporation",
        type="boolean",
        label="LLC taxed as a corporation",
        description="Whether the LLC has elected to be taxed as a corporation for California tax purposes.",
    )
    if taxed_as_corporation:
        return no_value(evidence=[general_info])

    exempt_501c_top = fact(
        context,
        "llc_exempt_501c2_or_501c25",
        type="boolean",
        label="Exempt under IRC 501(c)(2) or 501(c)(25)",
        description="Whether the LLC is exempt from the annual LLC tax under IRC Section 501(c)(2) or 501(c)(25) and R&TC Section 23701h or 23701x.",
    ) or fact(
        context,
        "llc_is_501c2_or_501c25_title_holding_entity",
        type="boolean",
        label="Is the LLC described in IRC Section 501(c)(2) or 501(c)(25) (R&TC Section 23701h or 23701x)?",
    )
    if exempt_501c_top:
        return no_value(evidence=[exempt_501c_note])

    annual_llc_tax = semantic_value(context, "annual_llc_tax", type="money")
    if annual_llc_tax is not None and annual_llc_tax <= dollars(0):
        return no_value(evidence=[who_must_pay, no_payment_due_note])

    if annual_llc_tax is None:
        exempt_501c = fact(
            context,
            "llc_exempt_501c2_or_501c25",
            type="boolean",
            label="Exempt under IRC 501(c)(2) or 501(c)(25)",
            description="Whether the LLC is exempt from the annual LLC tax under IRC Section 501(c)(2) or 501(c)(25) and R&TC Section 23701h or 23701x.",
        )
        if exempt_501c:
            return no_value(evidence=[exempt_501c_note])

        ca_total_income = semantic_value(
            context,
            "schedule_iw_total_california_income",
            type="money",
        )
        if ca_total_income is None or ca_total_income <= dollars(250000):
            deployed_owner = fact(
                context,
                "llc_solely_owned_by_deployed_service_member",
                type="boolean",
                label="Small business solely owned by deployed service member",
                description="Whether the LLC is a small business solely owned by a deployed member of the U.S. Armed Forces who was deployed during the taxable year.",
            )
            if deployed_owner:
                loss_or_ceased = fact(
                    context,
                    "llc_operated_at_loss_or_ceased_operation",
                    type="boolean",
                    label="Operated at a loss or ceased operation",
                    description="Whether the LLC operated at a loss or ceased operation during the taxable year.",
                )
                if loss_or_ceased:
                    return no_value(evidence=[deployed_military_note])

    if not doing_business:
        exempt_15_day = fact(
            context,
            "llc_exempt_15_day_rule",
            type="boolean",
            label="Qualifies for 15-day rule exemption",
            description="Whether the LLC did not conduct business in California during the taxable year and its taxable year was 15 days or less.",
        )
        if exempt_15_day:
            return no_value(evidence=[who_must_pay, no_payment_due_note])

        exempt_final_cancel = fact(
            context,
            "llc_exempt_final_return_cancellation",
            type="boolean",
            label="Qualifies for final-return cancellation exemption",
            description="Whether the LLC qualifies for the annual tax exemption after filing a timely final return and canceling registration with the California SOS.",
        )
        if exempt_final_cancel:
            return no_value(evidence=[cancellation_note, no_payment_due_note])

    already_paid = fact(
        context,
        "llc_annual_tax_already_paid",
        type="boolean",
        label="2025 annual LLC tax already paid",
        description="Whether the 2025 annual LLC tax has already been paid or satisfied so that no payment is due.",
    )
    if already_paid:
        return no_value(evidence=[no_payment_due_note, electronic_payment_note])

    pay_by_check = election(
        context,
        "form3522_pay_by_check_or_money_order",
        label="Pay 2025 annual LLC tax by check or money order?",
        description="Select Yes to pay the 2025 annual LLC tax by check or money order with form FTB 3522; select No if paying electronically (Web Pay, EFW, or credit card).",
    )
    if not pay_by_check:
        return no_value(evidence=[electronic_payment_note])

    return value(dollars(800), evidence=[amount_label, general_info, who_must_pay])
