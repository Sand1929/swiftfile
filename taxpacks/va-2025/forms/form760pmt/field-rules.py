@field_rule(target='va.source_documents.2025_form_760_pmt.page_1.field_1', type='text', mode='user_entry')
def payment_coupon_your_ssn(context):
    ssn = fact(context, 'taxpayer_ssn', type='text', label='Your Social Security Number', description='Your Social Security Number matching your 2025 Virginia income tax return.')
    return value(ssn, evidence=[embedded('Your Social Security Number'), instruction('va.source_documents.2025_form_760_pmt.section_0003', 'Your Social Security Number (SSN) and Spouse’s SSN (if filing a joint return).')])

@field_rule(target='va.source_documents.2025_form_760_pmt.page_1.field_2', type='text', mode='user_entry')
def payment_coupon_spouse_ssn(context):
    evidence_items = [embedded('Spouse’s Social Security Number'), instruction('va.source_documents.2025_form_760_pmt.section_0003', 'Your Social Security Number (SSN) and Spouse’s SSN (if filing a joint return).')]
    status = choice(context, 'filing_status', label='Filing status', description='Filing status claimed on your 2025 Virginia individual income tax return.', options={'single': 'Single', 'married_filing_jointly': 'Married filing jointly', 'married_filing_separately': 'Married filing separately', 'married_filing_combined': 'Married filing separately on a combined return', 'married_spouse_no_income': 'Married, spouse has no income'})
    if status in ('married_filing_jointly', 'married_filing_combined'):
        spouse_ssn = fact(context, 'spouse_ssn', type='text', label='Spouse’s Social Security Number', description='Spouse’s Social Security Number matching your joint or combined 2025 Virginia income tax return.')
        return value(spouse_ssn, evidence=[embedded('Spouse’s Social Security Number'), instruction('va.source_documents.2025_form_760_pmt.section_0003', 'Your Social Security Number (SSN) and Spouse’s SSN (if filing a joint return).')])
    return no_value(evidence=[embedded('Spouse’s Social Security Number'), instruction('va.source_documents.2025_form_760_pmt.section_0003', 'Your Social Security Number (SSN) and Spouse’s SSN (if filing a joint return).')])

@field_rule(target='va.source_documents.2025_form_760_pmt.page_1.field_3', type='text', mode='user_entry')
def payment_coupon_names(context):
    name = fact(context, 'taxpayer_name', type='text', label='Name(s)', description='Your name and spouse’s name (if filing a joint return).')
    return value(name, evidence=[embedded('Name(s)'), instruction('va.source_documents.2025_form_760_pmt.section_0003', 'Your name and spouse’s name (if filing a joint return), address, and phone number.')])

@field_rule(target='va.source_documents.2025_form_760_pmt.page_1.field_4', type='text', mode='user_entry')
def payment_coupon_address(context):
    address = fact(context, 'street_address', type='text', label='Address', description='Your mailing street address.')
    return value(address, evidence=[embedded('Address'), instruction('va.source_documents.2025_form_760_pmt.section_0003', 'Your name and spouse’s name (if filing a joint return), address, and phone number.')])

@field_rule(target='va.source_documents.2025_form_760_pmt.page_1.field_5', type='text', mode='user_entry')
def payment_coupon_city(context):
    city = fact(context, 'city', type='text', label='City', description='City for your mailing address.')
    return value(city, evidence=[embedded('City'), instruction('va.source_documents.2025_form_760_pmt.section_0003', 'Your name and spouse’s name (if filing a joint return), address, and phone number.')])

@field_rule(target="va.source_documents.2025_form_760_pmt.page_1.field_6", type="text", mode="user_entry")
def payment_coupon_state(context):
    state_code = fact(
        context,
        "state",
        type="text",
        label="State",
        description="State for your mailing address.",
    )
    return value(
        state_code,
        evidence=[
            embedded("State"),
            instruction(
                "va.source_documents.2025_form_760_pmt.section_0003",
                "Your name and spouse’s name (if filing a joint return), address, and phone number.",
            ),
        ],
    )


@field_rule(target="va.source_documents.2025_form_760_pmt.page_1.field_7", type="text", mode="user_entry")
def payment_coupon_zip_code(context):
    zip_code = fact(
        context,
        "zip_code",
        type="text",
        label="ZIP Code",
        description="ZIP Code for your mailing address.",
    )
    return value(
        zip_code,
        evidence=[
            embedded("ZIP Code"),
            instruction(
                "va.source_documents.2025_form_760_pmt.section_0003",
                "Your name and spouse’s name (if filing a joint return), address, and phone number.",
            ),
        ],
    )


@field_rule(target="va.source_documents.2025_form_760_pmt.page_1.field_8", type="text", mode="user_entry")
def payment_coupon_daytime_phone_number(context):
    phone = fact(
        context,
        "daytime_phone_number",
        type="text",
        label="Daytime Phone Number",
        description="Your daytime phone number.",
    )
    return value(
        phone,
        evidence=[
            embedded("Daytime Phone Number"),
            instruction(
                "va.source_documents.2025_form_760_pmt.section_0003",
                "Your name and spouse’s name (if filing a joint return), address, and phone number.",
            ),
        ],
    )


@field_rule(target="va.source_documents.2025_form_760_pmt.page_1.field_9", type="money", mode="user_entry")
def payment_coupon_amount_of_payment(context):
    amt = fact(
        context,
        "payment_amount",
        type="money",
        label="Amount of Payment",
        description="Amount of the enclosed payment for your previously filed 2025 Virginia individual income tax return.",
    )
    label_quote = embedded("Amount of Payment (round to nearest dollar)")
    cents_quote = embedded(".0 0")
    instr_quote = instruction(
        "va.source_documents.2025_form_760_pmt.section_0003",
        "The amount of the enclosed payment.",
    )
    if amt is None:
        return no_value(evidence=[label_quote, cents_quote, instr_quote])
    return value(round_dollars(amt), evidence=[label_quote, cents_quote, instr_quote])
