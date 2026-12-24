@field_rule(
    target="md.source_documents.2025_form_pv.page_1.field_1",
    type="text",
    mode="user_entry"
)
def pv_taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security Number"
    )
    ev = embedded("Your Social Security Number")
    if ssn is None:
        return no_value(evidence=[ev])
    return value(ssn, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_pv.page_1.field_2",
    type="text",
    mode="user_entry"
)
def pv_spouse_ssn(context):
    ssn = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Spouse's Social Security Number"
    )
    ev = embedded("If Joint Return, Spouse's Social Security Number")
    if ssn is None:
        return no_value(evidence=[ev])
    return value(ssn, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_pv.page_1.field_3",
    type="text",
    mode="user_entry"
)
def pv_taxpayer_first_name(context):
    first_name = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Your First Name"
    )
    ev = embedded("Your First Name")
    if first_name is None:
        return no_value(evidence=[ev])
    return value(first_name, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_pv.page_1.field_4",
    type="text",
    mode="user_entry"
)
def pv_taxpayer_middle_initial(context):
    mi = fact(
        context,
        "taxpayer_middle_initial",
        type="text",
        label="Your Middle Initial"
    )
    ev = embedded("MI")
    if mi is None:
        return no_value(evidence=[ev])
    return value(mi, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_pv.page_1.field_5",
    type="text",
    mode="user_entry"
)
def pv_taxpayer_last_name(context):
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Your Last Name"
    )
    ev = embedded("Your Last name")
    if last_name is None:
        return no_value(evidence=[ev])
    return value(last_name, evidence=[ev])

@field_rule(target='md.source_documents.2025_form_pv.page_1.field_6', type='text', mode='user_entry')
def pv_spouse_first_name(context):
    first_name = fact(context, 'spouse_first_name', type='text', label="If Joint Return, Spouse's First Name")
    ev = embedded("If Joint Return, Spouse's First Name")
    if first_name is None:
        return no_value(evidence=[ev])
    return value(first_name, evidence=[ev])

@field_rule(target='md.source_documents.2025_form_pv.page_1.field_7', type='text', mode='user_entry')
def pv_spouse_middle_initial(context):
    mi = fact(context, 'spouse_middle_initial', type='text', label="Spouse's Middle Initial")
    ev = embedded('MI')
    if mi is None:
        return no_value(evidence=[ev])
    return value(mi, evidence=[ev])

@field_rule(target='md.source_documents.2025_form_pv.page_1.field_8', type='text', mode='user_entry')
def pv_spouse_last_name(context):
    last_name = fact(context, 'spouse_last_name', type='text', label="Spouse's Last Name")
    ev = embedded("Spouse's Last Name")
    if last_name is None:
        return no_value(evidence=[ev])
    return value(last_name, evidence=[ev])

@field_rule(target='md.source_documents.2025_form_pv.page_1.field_9', type='text', mode='user_entry')
def pv_mailing_address_line_1(context):
    line_1 = fact(context, 'mailing_address_line_1', type='text', label='Current Mailing Address - Line 1 (Street No. and Street Name or PO Box)')
    ev = embedded('Current Mailing Address - Line 1 (Street No. and Street Name or PO Box)')
    if line_1 is None:
        return no_value(evidence=[ev])
    return value(line_1, evidence=[ev])

@field_rule(target='md.source_documents.2025_form_pv.page_1.field_10', type='text', mode='calculated', provides='pv_mailing_address_line_2')
def pv_mailing_address_line_2(context):
    foreign_country = fact(context, 'mailing_address_foreign_country', type='text', label='Foreign Country Name')
    ev_embedded = embedded('Current Mailing Address - Line 2 (Apt. No., Suite No., Floor No.)')
    ev_instruction = instruction('md.source_documents.2025_form_pv.section_0002', 'Enter complete address. If using a foreign address, en\xadter city or town and state or province and ZIP code or\npostal code on “Current Mailing Address - Line 2 (Apt.\nNo., Suite No., Floor No.)” line. Enter the name of the\ncountry on the “City or Town" line. Leave the “State”\nline and “ZIP Code” line blank.')
    ev = [ev_embedded, ev_instruction]
    if foreign_country is not None:
        city = fact(context, 'mailing_address_city', type='text', label='City or Town')
        province = fact(context, 'mailing_address_foreign_province', type='text', label='Foreign Province/State/County')
        postal_code = fact(context, 'mailing_address_foreign_postal_code', type='text', label='Foreign Postal Code')
        if city is not None and province is not None and (postal_code is not None):
            return value(city + ', ' + province + ' ' + postal_code, evidence=[ev_embedded, ev_instruction])
        if city is not None and province is not None:
            return value(city + ', ' + province, evidence=[ev_embedded, ev_instruction])
        if city is not None and postal_code is not None:
            return value(city + ' ' + postal_code, evidence=[ev_embedded, ev_instruction])
        if city is not None:
            return value(city, evidence=[ev_embedded, ev_instruction])
        if province is not None and postal_code is not None:
            return value(province + ' ' + postal_code, evidence=[ev_embedded, ev_instruction])
        if province is not None:
            return value(province, evidence=[ev_embedded, ev_instruction])
        if postal_code is not None:
            return value(postal_code, evidence=[ev_embedded, ev_instruction])
        return no_value(evidence=[ev_embedded, ev_instruction])
    line_2 = fact(context, 'mailing_address_line_2', type='text', label='Current Mailing Address Line 2 (Apt No., Suite No., Floor No.)')
    if line_2 is None:
        return no_value(evidence=[ev_embedded, ev_instruction])
    return value(text(line_2), evidence=[ev_embedded, ev_instruction])

@field_rule(
    target="md.source_documents.2025_form_pv.page_1.field_11",
    type="text",
    mode="calculated",
    provides="pv_mailing_address_city"
)
def pv_mailing_address_city(context):
    foreign_country = fact(
        context,
        "mailing_address_foreign_country",
        type="text",
        label="Foreign Country Name"
    )
    ev_embedded = embedded("City or Town")
    ev_instruction = instruction(
        "md.source_documents.2025_form_pv.section_0002",
        "Enter complete address. If using a foreign address, en\xadter city or town and state or province and ZIP code or\npostal code on “Current Mailing Address - Line 2 (Apt.\nNo., Suite No., Floor No.)” line. Enter the name of the\ncountry on the “City or Town\" line. Leave the “State”\nline and “ZIP Code” line blank."
    )
    if foreign_country is not None:
        return value(foreign_country, evidence=[ev_embedded, ev_instruction])
    city = fact(
        context,
        "mailing_address_city",
        type="text",
        label="City or Town"
    )
    if city is None:
        return no_value(evidence=[ev_embedded, ev_instruction])
    return value(city, evidence=[ev_embedded, ev_instruction])


@field_rule(
    target="md.source_documents.2025_form_pv.page_1.field_12",
    type="text",
    mode="calculated",
    provides="pv_mailing_address_state"
)
def pv_mailing_address_state(context):
    foreign_country = fact(
        context,
        "mailing_address_foreign_country",
        type="text",
        label="Foreign Country Name"
    )
    ev_embedded = embedded("State")
    ev_instruction = instruction(
        "md.source_documents.2025_form_pv.section_0002",
        "Enter complete address. If using a foreign address, en\xadter city or town and state or province and ZIP code or\npostal code on “Current Mailing Address - Line 2 (Apt.\nNo., Suite No., Floor No.)” line. Enter the name of the\ncountry on the “City or Town\" line. Leave the “State”\nline and “ZIP Code” line blank."
    )
    if foreign_country is not None:
        return no_value(evidence=[ev_embedded, ev_instruction])
    state = fact(
        context,
        "mailing_address_state",
        type="text",
        label="State"
    )
    if state is None:
        return no_value(evidence=[ev_embedded, ev_instruction])
    return value(state, evidence=[ev_embedded, ev_instruction])


@field_rule(
    target="md.source_documents.2025_form_pv.page_1.field_13",
    type="text",
    mode="calculated",
    provides="pv_mailing_address_zip"
)
def pv_mailing_address_zip(context):
    foreign_country = fact(
        context,
        "mailing_address_foreign_country",
        type="text",
        label="Foreign Country Name"
    )
    ev_embedded = embedded("ZIP Code +4")
    ev_instruction = instruction(
        "md.source_documents.2025_form_pv.section_0002",
        "Enter complete address. If using a foreign address, en\xadter city or town and state or province and ZIP code or\npostal code on “Current Mailing Address - Line 2 (Apt.\nNo., Suite No., Floor No.)” line. Enter the name of the\ncountry on the “City or Town\" line. Leave the “State”\nline and “ZIP Code” line blank."
    )
    if foreign_country is not None:
        return no_value(evidence=[ev_embedded, ev_instruction])
    zip_code = fact(
        context,
        "mailing_address_zip",
        type="text",
        label="ZIP Code + 4"
    )
    if zip_code is None:
        return no_value(evidence=[ev_embedded, ev_instruction])
    return value(zip_code, evidence=[ev_embedded, ev_instruction])

@field_rule(
    target="md.source_documents.2025_form_pv.page_1.field_14",
    type="choice",
    mode="choice"
)
def pv_payment_type_estimated_502d(context):
    payment_type = choice(
        context,
        "payment_type",
        label="Payment type",
        options={
            "estimated_payment_502d": "Estimated Payment/Quarterly (502D)",
            "extension_payment_502e": "Extension Payment (502E)",
            "resident_return_502": "Payment with resident return (502)",
            "nonresident_return_505": "Payment with nonresident return (505)",
        }
    )
    ev = embedded("Estimated Payment/Quarterly (502D)")
    if payment_type == "estimated_payment_502d":
        return value("estimated_payment_502d", evidence=[ev])
    return no_value(evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_pv.page_1.field_15",
    type="text",
    mode="user_entry"
)
def pv_estimated_payment_tax_year(context):
    tax_year = fact(
        context,
        "estimated_payment_tax_year",
        type="text",
        label="Estimated Payment/Quarterly (502D) Tax Year"
    )
    ev = embedded("Estimated Payment/Quarterly (502D)\nTax Year:")
    if tax_year is None:
        return no_value(evidence=[ev])
    return value(tax_year, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_pv.page_1.field_16",
    type="boolean",
    mode="user_entry"
)
def pv_estimated_payment_first_time_filer_or_status_change(context):
    flag = fact(
        context,
        "estimated_payment_first_time_filer_or_status_change",
        type="boolean",
        label="First time filer or change in filing status"
    )
    ev = embedded("First time filer or change in filing status")
    if flag is None:
        return no_value(evidence=[ev])
    return value(flag, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_pv.page_1.field_17",
    type="choice",
    mode="choice"
)
def pv_payment_type_extension_502e(context):
    payment_type = choice(
        context,
        "payment_type",
        label="Payment type",
        options={
            "estimated_payment_502d": "Estimated Payment/Quarterly (502D)",
            "extension_payment_502e": "Extension Payment (502E)",
            "resident_return_502": "Payment with resident return (502)",
            "nonresident_return_505": "Payment with nonresident return (505)",
        }
    )
    ev = embedded("Extension Payment (502E)")
    if payment_type == "extension_payment_502e":
        return value("extension_payment_502e", evidence=[ev])
    return no_value(evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_pv.page_1.field_18",
    type="text",
    mode="user_entry"
)
def pv_extension_payment_tax_year(context):
    tax_year = fact(
        context,
        "extension_payment_tax_year",
        type="text",
        label="Extension Payment (502E) Tax Year"
    )
    ev = embedded("Extension Payment (502E)\nTax Year:")
    if tax_year is None:
        return no_value(evidence=[ev])
    return value(tax_year, evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_pv.page_1.field_19",
    type="choice",
    mode="choice"
)
def pv_payment_type_resident_502(context):
    payment_type = choice(
        context,
        "payment_type",
        label="Payment type",
        options={
            "estimated_payment_502d": "Estimated Payment/Quarterly (502D)",
            "extension_payment_502e": "Extension Payment (502E)",
            "resident_return_502": "Payment with resident return (502)",
            "nonresident_return_505": "Payment with nonresident return (505)",
        }
    )
    ev = embedded("Payment with resident return (502)")
    if payment_type == "resident_return_502":
        return value("resident_return_502", evidence=[ev])
    return no_value(evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_pv.page_1.field_20",
    type="text",
    mode="user_entry"
)
def pv_resident_return_payment_tax_year(context):
    tax_year = fact(
        context,
        "resident_return_payment_tax_year",
        type="text",
        label="Payment with resident return (502) Tax Year"
    )
    ev = embedded("Payment with resident return (502)\nTax Year:")
    if tax_year is None:
        return no_value(evidence=[ev])
    return value(tax_year, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_pv.page_1.field_21",
    type="choice",
    mode="choice"
)
def pv_payment_type_nonresident_505(context):
    payment_type = choice(
        context,
        "payment_type",
        label="Payment type",
        options={
            "estimated_payment_502d": "Estimated Payment/Quarterly (502D)",
            "extension_payment_502e": "Extension Payment (502E)",
            "resident_return_502": "Payment with resident return (502)",
            "nonresident_return_505": "Payment with nonresident return (505)",
        }
    )
    ev = embedded("Payment with nonresident return (505)")
    if payment_type == "nonresident_return_505":
        return value("nonresident_return_505", evidence=[ev])
    return no_value(evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_pv.page_1.field_22",
    type="text",
    mode="user_entry"
)
def pv_nonresident_return_payment_tax_year(context):
    tax_year = fact(
        context,
        "nonresident_return_payment_tax_year",
        type="text",
        label="Payment with nonresident return (505) Tax Year"
    )
    ev = embedded("Payment with nonresident return (505) Tax Year:")
    if tax_year is None:
        return no_value(evidence=[ev])
    return value(tax_year, evidence=[ev])

@field_rule(target='md.source_documents.2025_form_pv.page_1.field_23', type='whole_number', mode='calculated', provides='pv_payment_amount_dollars')
def pv_payment_amount_dollars(context):
    ev_embedded = embedded('Dollars')
    ev_amt = embedded('Amount you are paying by check or money order.')
    ev_instruction = instruction('md.source_documents.2025_form_pv.section_0002', 'Enter the exact amount of your payment in dollars and\ncents.')
    ev = [ev_embedded, ev_amt, ev_instruction]
    payment_type = choice(context, 'payment_type', label='Payment type', options={'estimated_payment_502d': 'Estimated Payment/Quarterly (502D)', 'extension_payment_502e': 'Extension Payment (502E)', 'resident_return_502': 'Payment with resident return (502)', 'nonresident_return_505': 'Payment with nonresident return (505)'})
    amount = None
    if payment_type == 'resident_return_502':
        amount = semantic_value(context, 'total_amount_due', type='money')
        if amount is None:
            amount = semantic_value(context, 'balance_due', type='money')
    elif payment_type == 'nonresident_return_505':
        amount = semantic_value(context, 'nonresident_total_amount_due', type='money')
        if amount is None:
            amount = semantic_value(context, 'balance_due_after_adjustments', type='money')
    else:
        amount = semantic_value(context, 'total_amount_due', type='money')
        if amount is None:
            amount = semantic_value(context, 'nonresident_total_amount_due', type='money')
    if amount is None or amount < dollars(1):
        return no_value(evidence=[ev_embedded, ev_amt, ev_instruction])
    dollars_part = whole_number(amount / dollars(1))
    return value(dollars_part, evidence=[ev_embedded, ev_amt, ev_instruction])

@field_rule(target='md.source_documents.2025_form_pv.page_1.field_24', type='whole_number', mode='calculated', provides='pv_payment_amount_cents')
def pv_payment_amount_cents(context):
    ev_embedded = embedded('Cents')
    ev_amt = embedded('Amount you are paying by check or money order.')
    ev_instruction = instruction('md.source_documents.2025_form_pv.section_0002', 'Enter the exact amount of your payment in dollars and\ncents.')
    ev_100 = instruction('md.source_documents.2025_pv_worksheet.section_0002', '$100,000')
    ev = [ev_embedded, ev_amt, ev_instruction, ev_100]
    dollars_field = field(context, 'md.source_documents.2025_form_pv.page_1.field_23', type='whole_number')
    if dollars_field is None:
        return no_value(evidence=[ev_embedded, ev_amt, ev_instruction, ev_100])
    payment_type = choice(context, 'payment_type', label='Payment type', options={'estimated_payment_502d': 'Estimated Payment/Quarterly (502D)', 'extension_payment_502e': 'Extension Payment (502E)', 'resident_return_502': 'Payment with resident return (502)', 'nonresident_return_505': 'Payment with nonresident return (505)'})
    if payment_type == 'nonresident_return_505':
        cents_amount = semantic_value(context, 'total_amount_due_cents', type='money')
        if cents_amount is None:
            cents_bal = semantic_value(context, 'balance_due_cents', type='whole_number')
            if cents_bal is not None:
                cents_amount = dollars(cents_bal)
        if cents_amount is not None:
            if cents_amount >= dollars(1):
                return value(whole_number(cents_amount / dollars(1)), evidence=[ev_embedded, ev_amt, ev_instruction, ev_100])
            if cents_amount > dollars(0):
                cents_part = whole_number(round_cents(cents_amount) / cents(1))
                return value(cents_part, evidence=[ev_embedded, ev_amt, ev_instruction, ev_100])
            return value(whole_number(0), evidence=[ev_embedded, ev_amt, ev_instruction, ev_100])
    amount = None
    if payment_type == 'resident_return_502':
        amount = semantic_value(context, 'total_amount_due', type='money')
        if amount is None:
            amount = semantic_value(context, 'balance_due', type='money')
    else:
        amount = semantic_value(context, 'total_amount_due', type='money')
        if amount is None:
            amount = semantic_value(context, 'nonresident_total_amount_due', type='money')
    if amount is not None:
        diff = amount - dollars(dollars_field)
        if diff > dollars(0):
            cents_part = whole_number(round_cents(diff) / cents(1))
            return value(cents_part, evidence=[ev_embedded, ev_amt, ev_instruction, ev_100])
    return value(whole_number(0), evidence=[ev_embedded, ev_amt, ev_instruction, ev_100])
