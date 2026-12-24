@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_1", type="text", mode="user_entry")
def taxpayer_name_entry(context):
    val = fact(context, "taxpayer_name", type="text", label="Name as shown on income tax return or sales and use tax return")
    source = embedded("Name as shown on income tax return or sales and use tax return")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_2", type="text", mode="user_entry")
def taxpayer_id_entry(context):
    val = fact(context, "taxpayer_id", type="text", label="Social Security or employer identification number")
    source = embedded("Social Security or employer identification number")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_3", type="text", mode="user_entry")
def spouse_name_entry(context):
    val = fact(context, "spouse_name", type="text", label="Spouse’s name as shown on income tax return, if applicable")
    source = embedded("Spouse’s name as shown on income tax return, if applicable")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_4", type="text", mode="user_entry")
def spouse_ssn_entry(context):
    val = fact(context, "spouse_ssn", type="text", label="Spouse’s Social Security number")
    source = embedded("Spouse’s Social Security number")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_5", type="date", mode="user_entry")
def purchase_delivery_date_item_1(context):
    val = fact(context, "purchase_delivery_date.item_1", type="date", label="Date item or service was delivered or brought into New York")
    source = embedded("Date item or")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_6", type="text", mode="user_entry")
def purchase_description_item_1(context):
    val = fact(context, "purchase_description.item_1", type="text", label="Description of item or service purchased")
    source = embedded("purchased")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_7", type="text", mode="user_entry")
def seller_name_and_address_item_1(context):
    val = fact(context, "seller_name_and_address.item_1", type="text", label="Seller’s name and address")
    source = embedded("Seller’s name and address")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_8", type="text", mode="user_entry")
def delivery_and_use_address_item_1(context):
    val = fact(context, "delivery_and_use_address.item_1", type="text", label="Delivery address and address of use (if different from delivery address)")
    source = embedded("Delivery address and")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_9", type="money", mode="user_entry")
def purchase_price_item_1(context):
    val = fact(context, "purchase_price.item_1", type="money", label="Purchase price")
    source = embedded("Purchase price")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_10", type="money", mode="user_entry")
def tax_paid_to_another_jurisdiction_item_1(context):
    val = fact(context, "tax_paid_to_another_jurisdiction.item_1", type="money", label="Tax paid to another taxing jurisdiction, if any")
    source = embedded("Tax paid to")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_11", type="money", mode="calculated", provides="tax_due_to_nys_row_1")
def tax_due_to_nys_row_1(context):
    purchase_price = field(context, "ny.source_documents.it135_2025_fill_in.page_1.field_9", type="money")
    tax_paid = field(context, "ny.source_documents.it135_2025_fill_in.page_1.field_10", type="money", blank="zero")
    rate = fact(
        context,
        "sales_tax_rate.item_1",
        type="rate",
        label="Sales and use tax rate from Publication 718",
        description="Sales and use tax rate from Publication 718 for the delivery address or address of use",
    )
    source = embedded("Tax due")
    if purchase_price is None or rate is None:
        return no_value(evidence=[source])
    tentative_tax = round_dollars(purchase_price * rate)
    result = max(dollars(0), tentative_tax - tax_paid)
    return value(result, evidence=[source, embedded("to NYS")])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_12", type="date", mode="user_entry")
def purchase_delivery_date_item_2(context):
    val = fact(context, "purchase_delivery_date.item_2", type="date", label="Date item or service was delivered or brought into New York")
    source = embedded("Date item or")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_13", type="text", mode="user_entry")
def purchase_description_item_2(context):
    val = fact(context, "purchase_description.item_2", type="text", label="Description of item or service purchased")
    source = embedded("purchased")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_14", type="text", mode="user_entry")
def seller_name_and_address_item_2(context):
    val = fact(context, "seller_name_and_address.item_2", type="text", label="Seller’s name and address")
    source = embedded("Seller’s name and address")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_15", type="text", mode="user_entry")
def delivery_and_use_address_item_2(context):
    val = fact(context, "delivery_and_use_address.item_2", type="text", label="Delivery address and address of use (if different from delivery address)")
    source = embedded("Delivery address and")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_16", type="money", mode="user_entry")
def purchase_price_item_2(context):
    val = fact(context, "purchase_price.item_2", type="money", label="Purchase price")
    source = embedded("Purchase price")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_17", type="money", mode="user_entry")
def tax_paid_to_another_jurisdiction_item_2(context):
    val = fact(context, "tax_paid_to_another_jurisdiction.item_2", type="money", label="Tax paid to another taxing jurisdiction, if any")
    source = embedded("Tax paid to")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_18", type="money", mode="calculated", provides="tax_due_to_nys_row_2")
def tax_due_to_nys_row_2(context):
    purchase_price = field(context, "ny.source_documents.it135_2025_fill_in.page_1.field_16", type="money")
    tax_paid = field(context, "ny.source_documents.it135_2025_fill_in.page_1.field_17", type="money", blank="zero")
    rate = fact(
        context,
        "sales_tax_rate.item_2",
        type="rate",
        label="Sales and use tax rate from Publication 718",
        description="Sales and use tax rate from Publication 718 for the delivery address or address of use",
    )
    source = embedded("Tax due")
    if purchase_price is None or rate is None:
        return no_value(evidence=[source])
    tentative_tax = round_dollars(purchase_price * rate)
    result = max(dollars(0), tentative_tax - tax_paid)
    return value(result, evidence=[source, embedded("to NYS")])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_19", type="date", mode="user_entry")
def purchase_delivery_date_item_3(context):
    val = fact(context, "purchase_delivery_date.item_3", type="date", label="Date item or service was delivered or brought into New York")
    source = embedded("Date item or")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_20", type="text", mode="user_entry")
def purchase_description_item_3(context):
    val = fact(context, "purchase_description.item_3", type="text", label="Description of item or service purchased")
    source = embedded("purchased")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_21", type="text", mode="user_entry")
def seller_name_and_address_item_3(context):
    val = fact(context, "seller_name_and_address.item_3", type="text", label="Seller’s name and address")
    source = embedded("Seller’s name and address")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_22", type="text", mode="user_entry")
def delivery_and_use_address_item_3(context):
    val = fact(context, "delivery_and_use_address.item_3", type="text", label="Delivery address and address of use (if different from delivery address)")
    source = embedded("Delivery address and")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_23", type="money", mode="user_entry")
def purchase_price_item_3(context):
    val = fact(context, "purchase_price.item_3", type="money", label="Purchase price")
    source = embedded("Purchase price")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_24", type="money", mode="user_entry")
def tax_paid_to_another_jurisdiction_item_3(context):
    val = fact(context, "tax_paid_to_another_jurisdiction.item_3", type="money", label="Tax paid to another taxing jurisdiction, if any")
    source = embedded("Tax paid to")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_25", type="money", mode="calculated", provides="tax_due_to_nys_row_3")
def tax_due_to_nys_row_3(context):
    purchase_price = field(context, "ny.source_documents.it135_2025_fill_in.page_1.field_23", type="money")
    tax_paid = field(context, "ny.source_documents.it135_2025_fill_in.page_1.field_24", type="money", blank="zero")
    rate = fact(
        context,
        "sales_tax_rate.item_3",
        type="rate",
        label="Sales and use tax rate from Publication 718",
        description="Sales and use tax rate from Publication 718 for the delivery address or address of use",
    )
    source = embedded("Tax due")
    if purchase_price is None or rate is None:
        return no_value(evidence=[source])
    tentative_tax = round_dollars(purchase_price * rate)
    result = max(dollars(0), tentative_tax - tax_paid)
    return value(result, evidence=[source, embedded("to NYS")])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_26", type="date", mode="user_entry")
def purchase_delivery_date_item_4(context):
    val = fact(context, "purchase_delivery_date.item_4", type="date", label="Date item or service was delivered or brought into New York")
    source = embedded("Date item or")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_27", type="text", mode="user_entry")
def purchase_description_item_4(context):
    val = fact(context, "purchase_description.item_4", type="text", label="Description of item or service purchased")
    source = embedded("purchased")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_28", type="text", mode="user_entry")
def seller_name_and_address_item_4(context):
    val = fact(context, "seller_name_and_address.item_4", type="text", label="Seller’s name and address")
    source = embedded("Seller’s name and address")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_29", type="text", mode="user_entry")
def delivery_and_use_address_item_4(context):
    val = fact(context, "delivery_and_use_address.item_4", type="text", label="Delivery address and address of use (if different from delivery address)")
    source = embedded("Delivery address and")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_30", type="money", mode="user_entry")
def purchase_price_item_4(context):
    val = fact(context, "purchase_price.item_4", type="money", label="Purchase price")
    source = embedded("Purchase price")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_31", type="money", mode="user_entry")
def tax_paid_to_another_jurisdiction_item_4(context):
    val = fact(context, "tax_paid_to_another_jurisdiction.item_4", type="money", label="Tax paid to another taxing jurisdiction, if any")
    source = embedded("Tax paid to")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_32", type="money", mode="calculated", provides="tax_due_to_nys_row_4")
def tax_due_to_nys_row_4(context):
    purchase_price = field(context, "ny.source_documents.it135_2025_fill_in.page_1.field_30", type="money")
    tax_paid = field(context, "ny.source_documents.it135_2025_fill_in.page_1.field_31", type="money", blank="zero")
    rate = fact(
        context,
        "sales_tax_rate.item_4",
        type="rate",
        label="Sales and use tax rate from Publication 718",
        description="Sales and use tax rate from Publication 718 for the delivery address or address of use",
    )
    source = embedded("Tax due")
    if purchase_price is None or rate is None:
        return no_value(evidence=[source])
    tentative_tax = round_dollars(purchase_price * rate)
    result = max(dollars(0), tentative_tax - tax_paid)
    return value(result, evidence=[source, embedded("to NYS")])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_33", type="date", mode="user_entry")
def purchase_delivery_date_item_5(context):
    val = fact(context, "purchase_delivery_date.item_5", type="date", label="Date item or service was delivered or brought into New York")
    source = embedded("Date item or")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_34", type="text", mode="user_entry")
def purchase_description_item_5(context):
    val = fact(context, "purchase_description.item_5", type="text", label="Description of item or service purchased")
    source = embedded("purchased")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_35", type="text", mode="user_entry")
def seller_name_and_address_item_5(context):
    val = fact(context, "seller_name_and_address.item_5", type="text", label="Seller’s name and address")
    source = embedded("Seller’s name and address")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_36", type="text", mode="user_entry")
def delivery_and_use_address_item_5(context):
    val = fact(context, "delivery_and_use_address.item_5", type="text", label="Delivery address and address of use (if different from delivery address)")
    source = embedded("Delivery address and")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_37", type="money", mode="user_entry")
def purchase_price_item_5(context):
    val = fact(context, "purchase_price.item_5", type="money", label="Purchase price")
    source = embedded("Purchase price")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_38", type="money", mode="user_entry")
def tax_paid_to_another_jurisdiction_item_5(context):
    val = fact(context, "tax_paid_to_another_jurisdiction.item_5", type="money", label="Tax paid to another taxing jurisdiction, if any")
    source = embedded("Tax paid to")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_39", type="money", mode="calculated", provides="tax_due_to_nys_row_5")
def tax_due_to_nys_row_5(context):
    purchase_price = field(context, "ny.source_documents.it135_2025_fill_in.page_1.field_37", type="money")
    tax_paid = field(context, "ny.source_documents.it135_2025_fill_in.page_1.field_38", type="money", blank="zero")
    rate = fact(
        context,
        "sales_tax_rate.item_5",
        type="rate",
        label="Sales and use tax rate from Publication 718",
        description="Sales and use tax rate from Publication 718 for the delivery address or address of use",
    )
    source = embedded("Tax due")
    if purchase_price is None or rate is None:
        return no_value(evidence=[source])
    tentative_tax = round_dollars(purchase_price * rate)
    result = max(dollars(0), tentative_tax - tax_paid)
    return value(result, evidence=[source, embedded("to NYS")])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_40", type="date", mode="user_entry")
def purchase_delivery_date_item_6(context):
    val = fact(context, "purchase_delivery_date.item_6", type="date", label="Date item or service was delivered or brought into New York")
    source = embedded("Date item or")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_41", type="text", mode="user_entry")
def purchase_description_item_6(context):
    val = fact(context, "purchase_description.item_6", type="text", label="Description of item or service purchased")
    source = embedded("purchased")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_42", type="text", mode="user_entry")
def seller_name_and_address_item_6(context):
    val = fact(context, "seller_name_and_address.item_6", type="text", label="Seller’s name and address")
    source = embedded("Seller’s name and address")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_43", type="text", mode="user_entry")
def delivery_and_use_address_item_6(context):
    val = fact(context, "delivery_and_use_address.item_6", type="text", label="Delivery address and address of use (if different from delivery address)")
    source = embedded("Delivery address and")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_44", type="money", mode="user_entry")
def purchase_price_item_6(context):
    val = fact(context, "purchase_price.item_6", type="money", label="Purchase price")
    source = embedded("Purchase price")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_45", type="money", mode="user_entry")
def tax_paid_to_another_jurisdiction_item_6(context):
    val = fact(context, "tax_paid_to_another_jurisdiction.item_6", type="money", label="Tax paid to another taxing jurisdiction, if any")
    source = embedded("Tax paid to")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_46", type="money", mode="calculated", provides="tax_due_to_nys_row_6")
def tax_due_to_nys_row_6(context):
    purchase_price = field(context, "ny.source_documents.it135_2025_fill_in.page_1.field_44", type="money")
    tax_paid = field(context, "ny.source_documents.it135_2025_fill_in.page_1.field_45", type="money", blank="zero")
    rate = fact(
        context,
        "sales_tax_rate.item_6",
        type="rate",
        label="Sales and use tax rate from Publication 718",
        description="Sales and use tax rate from Publication 718 for the delivery address or address of use",
    )
    source = embedded("Tax due")
    if purchase_price is None or rate is None:
        return no_value(evidence=[source])
    tentative_tax = round_dollars(purchase_price * rate)
    result = max(dollars(0), tentative_tax - tax_paid)
    return value(result, evidence=[source, embedded("to NYS")])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_47", type="date", mode="user_entry")
def purchase_delivery_date_item_7(context):
    val = fact(context, "purchase_delivery_date.item_7", type="date", label="Date item or service was delivered or brought into New York")
    source = embedded("Date item or")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_48", type="text", mode="user_entry")
def purchase_description_item_7(context):
    val = fact(context, "purchase_description.item_7", type="text", label="Description of item or service purchased")
    source = embedded("purchased")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_49", type="text", mode="user_entry")
def seller_name_and_address_item_7(context):
    val = fact(context, "seller_name_and_address.item_7", type="text", label="Seller’s name and address")
    source = embedded("Seller’s name and address")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_50", type="text", mode="user_entry")
def delivery_and_use_address_item_7(context):
    val = fact(context, "delivery_and_use_address.item_7", type="text", label="Delivery address and address of use (if different from delivery address)")
    source = embedded("Delivery address and")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_51", type="money", mode="user_entry")
def purchase_price_item_7(context):
    val = fact(context, "purchase_price.item_7", type="money", label="Purchase price")
    source = embedded("Purchase price")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_52", type="money", mode="user_entry")
def tax_paid_to_another_jurisdiction_item_7(context):
    val = fact(context, "tax_paid_to_another_jurisdiction.item_7", type="money", label="Tax paid to another taxing jurisdiction, if any")
    source = embedded("Tax paid to")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_53", type="money", mode="calculated", provides="tax_due_to_nys_row_7")
def tax_due_to_nys_row_7(context):
    purchase_price = field(context, "ny.source_documents.it135_2025_fill_in.page_1.field_51", type="money")
    tax_paid = field(context, "ny.source_documents.it135_2025_fill_in.page_1.field_52", type="money", blank="zero")
    rate = fact(
        context,
        "sales_tax_rate.item_7",
        type="rate",
        label="Sales and use tax rate from Publication 718",
        description="Sales and use tax rate from Publication 718 for the delivery address or address of use",
    )
    source = embedded("Tax due")
    if purchase_price is None or rate is None:
        return no_value(evidence=[source])
    tentative_tax = round_dollars(purchase_price * rate)
    result = max(dollars(0), tentative_tax - tax_paid)
    return value(result, evidence=[source, embedded("to NYS")])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_54", type="money", mode="user_entry")
def unlisted_purchases_sales_use_tax_entry(context):
    val = fact(context, "unlisted_purchases_sales_use_tax", type="money", label="Enter the total sales or use tax due on purchases not listed above")
    source = embedded("1 Enter the total sales or use tax due on purchases not listed above.........................................................................")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it135_2025_fill_in.page_1.field_55", type="money", mode="calculated", provides="total_sales_use_tax")
def total_sales_use_tax(context):
    row_1 = field(context, "ny.source_documents.it135_2025_fill_in.page_1.field_11", type="money", blank="zero")
    row_2 = field(context, "ny.source_documents.it135_2025_fill_in.page_1.field_18", type="money", blank="zero")
    row_3 = field(context, "ny.source_documents.it135_2025_fill_in.page_1.field_25", type="money", blank="zero")
    row_4 = field(context, "ny.source_documents.it135_2025_fill_in.page_1.field_32", type="money", blank="zero")
    row_5 = field(context, "ny.source_documents.it135_2025_fill_in.page_1.field_39", type="money", blank="zero")
    row_6 = field(context, "ny.source_documents.it135_2025_fill_in.page_1.field_46", type="money", blank="zero")
    row_7 = field(context, "ny.source_documents.it135_2025_fill_in.page_1.field_53", type="money", blank="zero")
    line_1 = field(context, "ny.source_documents.it135_2025_fill_in.page_1.field_54", type="money", blank="zero")
    source = embedded("2 Total sales or use tax (add the column G amounts; this total must equal the sales or use tax reported on your return).........")
    total = row_1 + row_2 + row_3 + row_4 + row_5 + row_6 + row_7 + line_1
    return value(total, evidence=[source, instruction("ny.source_documents.it135_2025_fill_in.section_0008", "Add the column G amounts.")])
