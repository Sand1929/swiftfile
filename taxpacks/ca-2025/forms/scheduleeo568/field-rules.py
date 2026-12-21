@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_1", type="text", mode="copied")
def schedule_eo_llc_name(context):
    name = fact(
        context,
        "llc_name",
        type="text",
        label="Limited liability company name",
        description="Name of the limited liability company as shown on Form 568.",
    )
    source = embedded("Name as shown on tax return")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_2", type="text", mode="copied")
def schedule_eo_ca_sos_file_number(context):
    sos_file_number = fact(
        context,
        "ca_sos_file_number",
        type="text",
        label="California Secretary of State (SOS) file number",
        description="12-digit California Secretary of State (SOS) file number of the LLC.",
    )
    source = embedded("California Secretary of State (SOS) file number")
    if sos_file_number is None:
        return no_value(evidence=[source])
    return value(sos_file_number, evidence=[source])


@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_3", type="text", mode="copied")
def schedule_eo_fein(context):
    fein_number = fact(
        context,
        "fein",
        type="text",
        label="FEIN",
        description="9-digit Federal Employer Identification Number (FEIN) of the LLC.",
    )
    source = embedded("FEIN")
    if fein_number is None:
        return no_value(evidence=[source])
    return value(fein_number, evidence=[source])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_4", type="text", mode="user_entry")
def schedule_eo_part_i_line_1_entity_name(context):
    val = fact(context, "partial_ownership_entity_name.entity_1", type="text", label="Part I Line 1 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_5", type="text", mode="user_entry")
def schedule_eo_part_i_line_1_ca_sos_file_no(context):
    val = fact(context, "partial_ownership_ca_sos_file_number.entity_1", type="text", label="Part I Line 1 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_6", type="text", mode="user_entry")
def schedule_eo_part_i_line_1_fein(context):
    val = fact(context, "partial_ownership_fein.entity_1", type="text", label="Part I Line 1 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_7", type="boolean", mode="user_entry")
def schedule_eo_part_i_line_1_ca_source_income(context):
    val = fact(context, "partial_ownership_ca_source_income.entity_1", type="boolean", label="Part I Line 1 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part I – Partial Ownership List the entities in which the taxpayer holds ownership of less than 100%.")])
    return value(val, evidence=[embedded("Part I – Partial Ownership List the entities in which the taxpayer holds ownership of less than 100%.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_8", type="rate", mode="user_entry")
def schedule_eo_part_i_line_1_profit_percentage(context):
    val = fact(context, "partial_ownership_profit_percentage.entity_1", type="rate", label="Part I Line 1 Profit Percentage")
    if val is None:
        return no_value(evidence=[embedded("Profit")])
    return value(val, evidence=[embedded("Profit")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_9", type="rate", mode="user_entry")
def schedule_eo_part_i_line_1_loss_percentage(context):
    val = fact(context, "partial_ownership_loss_percentage.entity_1", type="rate", label="Part I Line 1 Loss Percentage")
    if val is None:
        return no_value(evidence=[embedded("Loss")])
    return value(val, evidence=[embedded("Loss")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_10", type="text", mode="user_entry")
def schedule_eo_part_i_line_2_entity_name(context):
    val = fact(context, "partial_ownership_entity_name.entity_2", type="text", label="Part I Line 2 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_11", type="text", mode="user_entry")
def schedule_eo_part_i_line_2_ca_sos_file_no(context):
    val = fact(context, "partial_ownership_ca_sos_file_number.entity_2", type="text", label="Part I Line 2 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_12", type="text", mode="user_entry")
def schedule_eo_part_i_line_2_fein(context):
    val = fact(context, "partial_ownership_fein.entity_2", type="text", label="Part I Line 2 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_13", type="boolean", mode="user_entry")
def schedule_eo_part_i_line_2_ca_source_income(context):
    val = fact(context, "partial_ownership_ca_source_income.entity_2", type="boolean", label="Part I Line 2 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part I, Line 2. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part I, Line 2. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_14", type="rate", mode="user_entry")
def schedule_eo_part_i_line_2_profit_percentage(context):
    val = fact(context, "partial_ownership_profit_percentage.entity_2", type="rate", label="Part I Line 2 Profit Percentage")
    if val is None:
        return no_value(evidence=[embedded("Profit")])
    return value(val, evidence=[embedded("Profit")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_15", type="rate", mode="user_entry")
def schedule_eo_part_i_line_2_loss_percentage(context):
    val = fact(context, "partial_ownership_loss_percentage.entity_2", type="rate", label="Part I Line 2 Loss Percentage")
    if val is None:
        return no_value(evidence=[embedded("Loss")])
    return value(val, evidence=[embedded("Loss")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_16", type="text", mode="user_entry")
def schedule_eo_part_i_line_3_entity_name(context):
    val = fact(context, "partial_ownership_entity_name.entity_3", type="text", label="Part I Line 3 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_17", type="text", mode="user_entry")
def schedule_eo_part_i_line_3_ca_sos_file_no(context):
    val = fact(context, "partial_ownership_ca_sos_file_number.entity_3", type="text", label="Part I Line 3 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_18", type="text", mode="user_entry")
def schedule_eo_part_i_line_3_fein(context):
    val = fact(context, "partial_ownership_fein.entity_3", type="text", label="Part I Line 3 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_19", type="boolean", mode="user_entry")
def schedule_eo_part_i_line_3_ca_source_income(context):
    val = fact(context, "partial_ownership_ca_source_income.entity_3", type="boolean", label="Part I Line 3 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part I, Line 3. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part I, Line 3. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_20", type="rate", mode="user_entry")
def schedule_eo_part_i_line_3_profit_percentage(context):
    val = fact(context, "partial_ownership_profit_percentage.entity_3", type="rate", label="Part I Line 3 Profit Percentage")
    if val is None:
        return no_value(evidence=[embedded("Profit")])
    return value(val, evidence=[embedded("Profit")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_21", type="rate", mode="user_entry")
def schedule_eo_part_i_line_3_loss_percentage(context):
    val = fact(context, "partial_ownership_loss_percentage.entity_3", type="rate", label="Part I Line 3 Loss Percentage")
    if val is None:
        return no_value(evidence=[embedded("Loss")])
    return value(val, evidence=[embedded("Loss")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_22", type="text", mode="user_entry")
def schedule_eo_part_i_line_4_entity_name(context):
    val = fact(context, "partial_ownership_entity_name.entity_4", type="text", label="Part I Line 4 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_23", type="text", mode="user_entry")
def schedule_eo_part_i_line_4_ca_sos_file_no(context):
    val = fact(context, "partial_ownership_ca_sos_file_number.entity_4", type="text", label="Part I Line 4 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_24", type="text", mode="user_entry")
def schedule_eo_part_i_line_4_fein(context):
    val = fact(context, "partial_ownership_fein.entity_4", type="text", label="Part I Line 4 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_25", type="boolean", mode="user_entry")
def schedule_eo_part_i_line_4_ca_source_income(context):
    val = fact(context, "partial_ownership_ca_source_income.entity_4", type="boolean", label="Part I Line 4 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part I, Line 4. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part I, Line 4. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_26", type="rate", mode="user_entry")
def schedule_eo_part_i_line_4_profit_percentage(context):
    val = fact(context, "partial_ownership_profit_percentage.entity_4", type="rate", label="Part I Line 4 Profit Percentage")
    if val is None:
        return no_value(evidence=[embedded("Profit")])
    return value(val, evidence=[embedded("Profit")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_27", type="rate", mode="user_entry")
def schedule_eo_part_i_line_4_loss_percentage(context):
    val = fact(context, "partial_ownership_loss_percentage.entity_4", type="rate", label="Part I Line 4 Loss Percentage")
    if val is None:
        return no_value(evidence=[embedded("Loss")])
    return value(val, evidence=[embedded("Loss")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_28", type="text", mode="user_entry")
def schedule_eo_part_i_line_5_entity_name(context):
    val = fact(context, "partial_ownership_entity_name.entity_5", type="text", label="Part I Line 5 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_29", type="text", mode="user_entry")
def schedule_eo_part_i_line_5_ca_sos_file_no(context):
    val = fact(context, "partial_ownership_ca_sos_file_number.entity_5", type="text", label="Part I Line 5 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_30", type="text", mode="user_entry")
def schedule_eo_part_i_line_5_fein(context):
    val = fact(context, "partial_ownership_fein.entity_5", type="text", label="Part I Line 5 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_31", type="boolean", mode="user_entry")
def schedule_eo_part_i_line_5_ca_source_income(context):
    val = fact(context, "partial_ownership_ca_source_income.entity_5", type="boolean", label="Part I Line 5 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part I – Partial Ownership List the entities in which the taxpayer holds ownership of less than 100%.")])
    return value(val, evidence=[embedded("Part I – Partial Ownership List the entities in which the taxpayer holds ownership of less than 100%.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_32", type="rate", mode="user_entry")
def schedule_eo_part_i_line_5_profit_percentage(context):
    val = fact(context, "partial_ownership_profit_percentage.entity_5", type="rate", label="Part I Line 5 Profit Percentage")
    if val is None:
        return no_value(evidence=[embedded("Profit")])
    return value(val, evidence=[embedded("Profit")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_33", type="rate", mode="user_entry")
def schedule_eo_part_i_line_5_loss_percentage(context):
    val = fact(context, "partial_ownership_loss_percentage.entity_5", type="rate", label="Part I Line 5 Loss Percentage")
    if val is None:
        return no_value(evidence=[embedded("Loss")])
    return value(val, evidence=[embedded("Loss")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_34", type="text", mode="user_entry")
def schedule_eo_part_i_line_6_entity_name(context):
    val = fact(context, "partial_ownership_entity_name.entity_6", type="text", label="Part I Line 6 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_35", type="text", mode="user_entry")
def schedule_eo_part_i_line_6_ca_sos_file_no(context):
    val = fact(context, "partial_ownership_ca_sos_file_number.entity_6", type="text", label="Part I Line 6 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_36", type="text", mode="user_entry")
def schedule_eo_part_i_line_6_fein(context):
    val = fact(context, "partial_ownership_fein.entity_6", type="text", label="Part I Line 6 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_37", type="boolean", mode="user_entry")
def schedule_eo_part_i_line_6_ca_source_income(context):
    val = fact(context, "partial_ownership_ca_source_income.entity_6", type="boolean", label="Part I Line 6 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part I, Line 6. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part I, Line 6. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_38", type="rate", mode="user_entry")
def schedule_eo_part_i_line_6_profit_percentage(context):
    val = fact(context, "partial_ownership_profit_percentage.entity_6", type="rate", label="Part I Line 6 Profit Percentage")
    if val is None:
        return no_value(evidence=[embedded("Profit")])
    return value(val, evidence=[embedded("Profit")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_39", type="rate", mode="user_entry")
def schedule_eo_part_i_line_6_loss_percentage(context):
    val = fact(context, "partial_ownership_loss_percentage.entity_6", type="rate", label="Part I Line 6 Loss Percentage")
    if val is None:
        return no_value(evidence=[embedded("Loss")])
    return value(val, evidence=[embedded("Loss")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_40", type="text", mode="user_entry")
def schedule_eo_part_i_line_7_entity_name(context):
    val = fact(context, "partial_ownership_entity_name.entity_7", type="text", label="Part I Line 7 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_41", type="text", mode="user_entry")
def schedule_eo_part_i_line_7_ca_sos_file_no(context):
    val = fact(context, "partial_ownership_ca_sos_file_number.entity_7", type="text", label="Part I Line 7 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_42", type="text", mode="user_entry")
def schedule_eo_part_i_line_7_fein(context):
    val = fact(context, "partial_ownership_fein.entity_7", type="text", label="Part I Line 7 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_43", type="boolean", mode="user_entry")
def schedule_eo_part_i_line_7_ca_source_income(context):
    val = fact(context, "partial_ownership_ca_source_income.entity_7", type="boolean", label="Part I Line 7 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part I, Line 7. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part I, Line 7. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_44", type="rate", mode="user_entry")
def schedule_eo_part_i_line_7_profit_percentage(context):
    val = fact(context, "partial_ownership_profit_percentage.entity_7", type="rate", label="Part I Line 7 Profit Percentage")
    if val is None:
        return no_value(evidence=[embedded("Profit")])
    return value(val, evidence=[embedded("Profit")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_45", type="rate", mode="user_entry")
def schedule_eo_part_i_line_7_loss_percentage(context):
    val = fact(context, "partial_ownership_loss_percentage.entity_7", type="rate", label="Part I Line 7 Loss Percentage")
    if val is None:
        return no_value(evidence=[embedded("Loss")])
    return value(val, evidence=[embedded("Loss")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_46", type="text", mode="user_entry")
def schedule_eo_part_i_line_8_entity_name(context):
    val = fact(context, "partial_ownership_entity_name.entity_8", type="text", label="Part I Line 8 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_47", type="text", mode="user_entry")
def schedule_eo_part_i_line_8_ca_sos_file_no(context):
    val = fact(context, "partial_ownership_ca_sos_file_number.entity_8", type="text", label="Part I Line 8 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_48", type="text", mode="user_entry")
def schedule_eo_part_i_line_8_fein(context):
    val = fact(context, "partial_ownership_fein.entity_8", type="text", label="Part I Line 8 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_49", type="boolean", mode="user_entry")
def schedule_eo_part_i_line_8_ca_source_income(context):
    val = fact(context, "partial_ownership_ca_source_income.entity_8", type="boolean", label="Part I Line 8 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part I, Line 8. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part I, Line 8. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_50", type="rate", mode="user_entry")
def schedule_eo_part_i_line_8_profit_percentage(context):
    val = fact(context, "partial_ownership_profit_percentage.entity_8", type="rate", label="Part I Line 8 Profit Percentage")
    if val is None:
        return no_value(evidence=[embedded("Profit")])
    return value(val, evidence=[embedded("Profit")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_51", type="rate", mode="user_entry")
def schedule_eo_part_i_line_8_loss_percentage(context):
    val = fact(context, "partial_ownership_loss_percentage.entity_8", type="rate", label="Part I Line 8 Loss Percentage")
    if val is None:
        return no_value(evidence=[embedded("Loss")])
    return value(val, evidence=[embedded("Loss")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_52", type="text", mode="user_entry")
def schedule_eo_part_i_line_9_entity_name(context):
    val = fact(context, "partial_ownership_entity_name.entity_9", type="text", label="Part I Line 9 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_53", type="text", mode="user_entry")
def schedule_eo_part_i_line_9_ca_sos_file_no(context):
    val = fact(context, "partial_ownership_ca_sos_file_number.entity_9", type="text", label="Part I Line 9 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_54", type="text", mode="user_entry")
def schedule_eo_part_i_line_9_fein(context):
    val = fact(context, "partial_ownership_fein.entity_9", type="text", label="Part I Line 9 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_55", type="boolean", mode="user_entry")
def schedule_eo_part_i_line_9_ca_source_income(context):
    val = fact(context, "partial_ownership_ca_source_income.entity_9", type="boolean", label="Part I Line 9 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part I, Line 9. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part I, Line 9. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_56", type="rate", mode="user_entry")
def schedule_eo_part_i_line_9_profit_percentage(context):
    val = fact(context, "partial_ownership_profit_percentage.entity_9", type="rate", label="Part I Line 9 Profit Percentage")
    if val is None:
        return no_value(evidence=[embedded("Profit")])
    return value(val, evidence=[embedded("Profit")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_57", type="rate", mode="user_entry")
def schedule_eo_part_i_line_9_loss_percentage(context):
    val = fact(context, "partial_ownership_loss_percentage.entity_9", type="rate", label="Part I Line 9 Loss Percentage")
    if val is None:
        return no_value(evidence=[embedded("Loss")])
    return value(val, evidence=[embedded("Loss")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_58", type="text", mode="user_entry")
def schedule_eo_part_i_line_10_entity_name(context):
    val = fact(context, "partial_ownership_entity_name.entity_10", type="text", label="Part I Line 10 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_59", type="text", mode="user_entry")
def schedule_eo_part_i_line_10_ca_sos_file_no(context):
    val = fact(context, "partial_ownership_ca_sos_file_number.entity_10", type="text", label="Part I Line 10 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_60", type="text", mode="user_entry")
def schedule_eo_part_i_line_10_fein(context):
    val = fact(context, "partial_ownership_fein.entity_10", type="text", label="Part I Line 10 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_61", type="boolean", mode="user_entry")
def schedule_eo_part_i_line_10_ca_source_income(context):
    val = fact(context, "partial_ownership_ca_source_income.entity_10", type="boolean", label="Part I Line 10 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part I, Line 10. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part I, Line 10. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_62", type="rate", mode="user_entry")
def schedule_eo_part_i_line_10_profit_percentage(context):
    val = fact(context, "partial_ownership_profit_percentage.entity_10", type="rate", label="Part I Line 10 Profit Percentage")
    if val is None:
        return no_value(evidence=[embedded("Profit")])
    return value(val, evidence=[embedded("Profit")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_63", type="rate", mode="user_entry")
def schedule_eo_part_i_line_10_loss_percentage(context):
    val = fact(context, "partial_ownership_loss_percentage.entity_10", type="rate", label="Part I Line 10 Loss Percentage")
    if val is None:
        return no_value(evidence=[embedded("Loss")])
    return value(val, evidence=[embedded("Loss")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_64", type="text", mode="user_entry")
def schedule_eo_part_i_line_11_entity_name(context):
    val = fact(context, "partial_ownership_entity_name.entity_11", type="text", label="Part I Line 11 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_65", type="text", mode="user_entry")
def schedule_eo_part_i_line_11_ca_sos_file_no(context):
    val = fact(context, "partial_ownership_ca_sos_file_number.entity_11", type="text", label="Part I Line 11 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_66", type="text", mode="user_entry")
def schedule_eo_part_i_line_11_fein(context):
    val = fact(context, "partial_ownership_fein.entity_11", type="text", label="Part I Line 11 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_67", type="boolean", mode="user_entry")
def schedule_eo_part_i_line_11_ca_source_income(context):
    val = fact(context, "partial_ownership_ca_source_income.entity_11", type="boolean", label="Part I Line 11 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part I, Line 11. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part I, Line 11. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_68", type="rate", mode="user_entry")
def schedule_eo_part_i_line_11_profit_percentage(context):
    val = fact(context, "partial_ownership_profit_percentage.entity_11", type="rate", label="Part I Line 11 Profit Percentage")
    if val is None:
        return no_value(evidence=[embedded("Profit")])
    return value(val, evidence=[embedded("Profit")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_69", type="rate", mode="user_entry")
def schedule_eo_part_i_line_11_loss_percentage(context):
    val = fact(context, "partial_ownership_loss_percentage.entity_11", type="rate", label="Part I Line 11 Loss Percentage")
    if val is None:
        return no_value(evidence=[embedded("Loss")])
    return value(val, evidence=[embedded("Loss")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_70", type="text", mode="user_entry")
def schedule_eo_part_i_line_12_entity_name(context):
    val = fact(context, "partial_ownership_entity_name.entity_12", type="text", label="Part I Line 12 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_71", type="text", mode="user_entry")
def schedule_eo_part_i_line_12_ca_sos_file_no(context):
    val = fact(context, "partial_ownership_ca_sos_file_number.entity_12", type="text", label="Part I Line 12 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_72", type="text", mode="user_entry")
def schedule_eo_part_i_line_12_fein(context):
    val = fact(context, "partial_ownership_fein.entity_12", type="text", label="Part I Line 12 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_73", type="boolean", mode="user_entry")
def schedule_eo_part_i_line_12_ca_source_income(context):
    val = fact(context, "partial_ownership_ca_source_income.entity_12", type="boolean", label="Part I Line 12 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part I, Line 12. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part I, Line 12. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_74", type="rate", mode="user_entry")
def schedule_eo_part_i_line_12_profit_percentage(context):
    val = fact(context, "partial_ownership_profit_percentage.entity_12", type="rate", label="Part I Line 12 Profit Percentage")
    if val is None:
        return no_value(evidence=[embedded("Profit")])
    return value(val, evidence=[embedded("Profit")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_75", type="rate", mode="user_entry")
def schedule_eo_part_i_line_12_loss_percentage(context):
    val = fact(context, "partial_ownership_loss_percentage.entity_12", type="rate", label="Part I Line 12 Loss Percentage")
    if val is None:
        return no_value(evidence=[embedded("Loss")])
    return value(val, evidence=[embedded("Loss")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_76", type="text", mode="user_entry")
def schedule_eo_part_i_line_13_entity_name(context):
    val = fact(context, "partial_ownership_entity_name.entity_13", type="text", label="Part I Line 13 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_77", type="text", mode="user_entry")
def schedule_eo_part_i_line_13_ca_sos_file_no(context):
    val = fact(context, "partial_ownership_ca_sos_file_number.entity_13", type="text", label="Part I Line 13 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_78", type="text", mode="user_entry")
def schedule_eo_part_i_line_13_fein(context):
    val = fact(context, "partial_ownership_fein.entity_13", type="text", label="Part I Line 13 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_79", type="boolean", mode="user_entry")
def schedule_eo_part_i_line_13_ca_source_income(context):
    val = fact(context, "partial_ownership_ca_source_income.entity_13", type="boolean", label="Part I Line 13 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part I, Line 13. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part I, Line 13. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_80", type="rate", mode="user_entry")
def schedule_eo_part_i_line_13_profit_percentage(context):
    val = fact(context, "partial_ownership_profit_percentage.entity_13", type="rate", label="Part I Line 13 Profit Percentage")
    if val is None:
        return no_value(evidence=[embedded("Profit")])
    return value(val, evidence=[embedded("Profit")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_81", type="rate", mode="user_entry")
def schedule_eo_part_i_line_13_loss_percentage(context):
    val = fact(context, "partial_ownership_loss_percentage.entity_13", type="rate", label="Part I Line 13 Loss Percentage")
    if val is None:
        return no_value(evidence=[embedded("Loss")])
    return value(val, evidence=[embedded("Loss")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_82", type="text", mode="user_entry")
def schedule_eo_part_i_line_14_entity_name(context):
    val = fact(context, "partial_ownership_entity_name.entity_14", type="text", label="Part I Line 14 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_83", type="text", mode="user_entry")
def schedule_eo_part_i_line_14_ca_sos_file_no(context):
    val = fact(context, "partial_ownership_ca_sos_file_number.entity_14", type="text", label="Part I Line 14 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_84", type="text", mode="user_entry")
def schedule_eo_part_i_line_14_fein(context):
    val = fact(context, "partial_ownership_fein.entity_14", type="text", label="Part I Line 14 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_85", type="boolean", mode="user_entry")
def schedule_eo_part_i_line_14_ca_source_income(context):
    val = fact(context, "partial_ownership_ca_source_income.entity_14", type="boolean", label="Part I Line 14 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part I, Line 14. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part I, Line 14. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_86", type="rate", mode="user_entry")
def schedule_eo_part_i_line_14_profit_percentage(context):
    val = fact(context, "partial_ownership_profit_percentage.entity_14", type="rate", label="Part I Line 14 Profit Percentage")
    if val is None:
        return no_value(evidence=[embedded("Profit")])
    return value(val, evidence=[embedded("Profit")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_87", type="rate", mode="user_entry")
def schedule_eo_part_i_line_14_loss_percentage(context):
    val = fact(context, "partial_ownership_loss_percentage.entity_14", type="rate", label="Part I Line 14 Loss Percentage")
    if val is None:
        return no_value(evidence=[embedded("Loss")])
    return value(val, evidence=[embedded("Loss")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_88", type="text", mode="user_entry")
def schedule_eo_part_i_line_15_entity_name(context):
    val = fact(context, "partial_ownership_entity_name.entity_15", type="text", label="Part I Line 15 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_89", type="text", mode="user_entry")
def schedule_eo_part_i_line_15_ca_sos_file_no(context):
    val = fact(context, "partial_ownership_ca_sos_file_number.entity_15", type="text", label="Part I Line 15 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_90", type="text", mode="user_entry")
def schedule_eo_part_i_line_15_fein(context):
    val = fact(context, "partial_ownership_fein.entity_15", type="text", label="Part I Line 15 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_91", type="boolean", mode="user_entry")
def schedule_eo_part_i_line_15_ca_source_income(context):
    val = fact(context, "partial_ownership_ca_source_income.entity_15", type="boolean", label="Part I Line 15 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part I, Line 15. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part I, Line 15. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_92", type="rate", mode="user_entry")
def schedule_eo_part_i_line_15_profit_percentage(context):
    val = fact(context, "partial_ownership_profit_percentage.entity_15", type="rate", label="Part I Line 15 Profit Percentage")
    if val is None:
        return no_value(evidence=[embedded("Profit")])
    return value(val, evidence=[embedded("Profit")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_93", type="rate", mode="user_entry")
def schedule_eo_part_i_line_15_loss_percentage(context):
    val = fact(context, "partial_ownership_loss_percentage.entity_15", type="rate", label="Part I Line 15 Loss Percentage")
    if val is None:
        return no_value(evidence=[embedded("Loss")])
    return value(val, evidence=[embedded("Loss")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_94", type="text", mode="user_entry")
def schedule_eo_part_i_line_16_entity_name(context):
    val = fact(context, "partial_ownership_entity_name.entity_16", type="text", label="Part I Line 16 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_95", type="text", mode="user_entry")
def schedule_eo_part_i_line_16_ca_sos_file_no(context):
    val = fact(context, "partial_ownership_ca_sos_file_number.entity_16", type="text", label="Part I Line 16 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_96", type="text", mode="user_entry")
def schedule_eo_part_i_line_16_fein(context):
    val = fact(context, "partial_ownership_fein.entity_16", type="text", label="Part I Line 16 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_97", type="boolean", mode="user_entry")
def schedule_eo_part_i_line_16_ca_source_income(context):
    val = fact(context, "partial_ownership_ca_source_income.entity_16", type="boolean", label="Part I Line 16 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part I, Line 16. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part I, Line 16. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_98", type="rate", mode="user_entry")
def schedule_eo_part_i_line_16_profit_percentage(context):
    val = fact(context, "partial_ownership_profit_percentage.entity_16", type="rate", label="Part I Line 16 Profit Percentage")
    if val is None:
        return no_value(evidence=[embedded("Profit")])
    return value(val, evidence=[embedded("Profit")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_99", type="rate", mode="user_entry")
def schedule_eo_part_i_line_16_loss_percentage(context):
    val = fact(context, "partial_ownership_loss_percentage.entity_16", type="rate", label="Part I Line 16 Loss Percentage")
    if val is None:
        return no_value(evidence=[embedded("Loss")])
    return value(val, evidence=[embedded("Loss")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_100", type="text", mode="user_entry")
def schedule_eo_part_i_line_17_entity_name(context):
    val = fact(context, "partial_ownership_entity_name.entity_17", type="text", label="Part I Line 17 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_101", type="text", mode="user_entry")
def schedule_eo_part_i_line_17_ca_sos_file_no(context):
    val = fact(context, "partial_ownership_ca_sos_file_number.entity_17", type="text", label="Part I Line 17 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_102", type="text", mode="user_entry")
def schedule_eo_part_i_line_17_fein(context):
    val = fact(context, "partial_ownership_fein.entity_17", type="text", label="Part I Line 17 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_103", type="boolean", mode="user_entry")
def schedule_eo_part_i_line_17_ca_source_income(context):
    val = fact(context, "partial_ownership_ca_source_income.entity_17", type="boolean", label="Part I Line 17 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part I, Line 17. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part I, Line 17. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_104", type="rate", mode="user_entry")
def schedule_eo_part_i_line_17_profit_percentage(context):
    val = fact(context, "partial_ownership_profit_percentage.entity_17", type="rate", label="Part I Line 17 Profit Percentage")
    if val is None:
        return no_value(evidence=[embedded("Profit")])
    return value(val, evidence=[embedded("Profit")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_105", type="rate", mode="user_entry")
def schedule_eo_part_i_line_17_loss_percentage(context):
    val = fact(context, "partial_ownership_loss_percentage.entity_17", type="rate", label="Part I Line 17 Loss Percentage")
    if val is None:
        return no_value(evidence=[embedded("Loss")])
    return value(val, evidence=[embedded("Loss")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_106", type="text", mode="user_entry")
def schedule_eo_part_i_line_18_entity_name(context):
    val = fact(context, "partial_ownership_entity_name.entity_18", type="text", label="Part I Line 18 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_107", type="text", mode="user_entry")
def schedule_eo_part_i_line_18_ca_sos_file_no(context):
    val = fact(context, "partial_ownership_ca_sos_file_number.entity_18", type="text", label="Part I Line 18 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_108", type="text", mode="user_entry")
def schedule_eo_part_i_line_18_fein(context):
    val = fact(context, "partial_ownership_fein.entity_18", type="text", label="Part I Line 18 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_109", type="boolean", mode="user_entry")
def schedule_eo_part_i_line_18_ca_source_income(context):
    val = fact(context, "partial_ownership_ca_source_income.entity_18", type="boolean", label="Part I Line 18 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part I, Line 18. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part I, Line 18. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_110", type="rate", mode="user_entry")
def schedule_eo_part_i_line_18_profit_percentage(context):
    val = fact(context, "partial_ownership_profit_percentage.entity_18", type="rate", label="Part I Line 18 Profit Percentage")
    if val is None:
        return no_value(evidence=[embedded("Profit")])
    return value(val, evidence=[embedded("Profit")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_111", type="rate", mode="user_entry")
def schedule_eo_part_i_line_18_loss_percentage(context):
    val = fact(context, "partial_ownership_loss_percentage.entity_18", type="rate", label="Part I Line 18 Loss Percentage")
    if val is None:
        return no_value(evidence=[embedded("Loss")])
    return value(val, evidence=[embedded("Loss")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_112", type="text", mode="user_entry")
def schedule_eo_part_i_line_19_entity_name(context):
    val = fact(context, "partial_ownership_entity_name.entity_19", type="text", label="Part I Line 19 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_113", type="text", mode="user_entry")
def schedule_eo_part_i_line_19_ca_sos_file_no(context):
    val = fact(context, "partial_ownership_ca_sos_file_number.entity_19", type="text", label="Part I Line 19 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_114", type="text", mode="user_entry")
def schedule_eo_part_i_line_19_fein(context):
    val = fact(context, "partial_ownership_fein.entity_19", type="text", label="Part I Line 19 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_115", type="boolean", mode="user_entry")
def schedule_eo_part_i_line_19_ca_source_income(context):
    val = fact(context, "partial_ownership_ca_source_income.entity_19", type="boolean", label="Part I Line 19 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part I, Line 19. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part I, Line 19. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_116", type="rate", mode="user_entry")
def schedule_eo_part_i_line_19_profit_percentage(context):
    val = fact(context, "partial_ownership_profit_percentage.entity_19", type="rate", label="Part I Line 19 Profit Percentage")
    if val is None:
        return no_value(evidence=[embedded("Profit")])
    return value(val, evidence=[embedded("Profit")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_117", type="rate", mode="user_entry")
def schedule_eo_part_i_line_19_loss_percentage(context):
    val = fact(context, "partial_ownership_loss_percentage.entity_19", type="rate", label="Part I Line 19 Loss Percentage")
    if val is None:
        return no_value(evidence=[embedded("Loss")])
    return value(val, evidence=[embedded("Loss")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_118", type="text", mode="user_entry")
def schedule_eo_part_i_line_20_entity_name(context):
    val = fact(context, "partial_ownership_entity_name.entity_20", type="text", label="Part I Line 20 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_119", type="text", mode="user_entry")
def schedule_eo_part_i_line_20_ca_sos_file_no(context):
    val = fact(context, "partial_ownership_ca_sos_file_number.entity_20", type="text", label="Part I Line 20 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_120", type="text", mode="user_entry")
def schedule_eo_part_i_line_20_fein(context):
    val = fact(context, "partial_ownership_fein.entity_20", type="text", label="Part I Line 20 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_121", type="boolean", mode="user_entry")
def schedule_eo_part_i_line_20_ca_source_income(context):
    val = fact(context, "partial_ownership_ca_source_income.entity_20", type="boolean", label="Part I Line 20 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part I, Line 20. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part I, Line 20. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_122", type="rate", mode="user_entry")
def schedule_eo_part_i_line_20_profit_percentage(context):
    val = fact(context, "partial_ownership_profit_percentage.entity_20", type="rate", label="Part I Line 20 Profit Percentage")
    if val is None:
        return no_value(evidence=[embedded("Profit")])
    return value(val, evidence=[embedded("Profit")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_123", type="rate", mode="user_entry")
def schedule_eo_part_i_line_20_loss_percentage(context):
    val = fact(context, "partial_ownership_loss_percentage.entity_20", type="rate", label="Part I Line 20 Loss Percentage")
    if val is None:
        return no_value(evidence=[embedded("Loss")])
    return value(val, evidence=[embedded("Loss")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_124", type="text", mode="user_entry")
def schedule_eo_part_i_line_21_entity_name(context):
    val = fact(context, "partial_ownership_entity_name.entity_21", type="text", label="Part I Line 21 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_125", type="text", mode="user_entry")
def schedule_eo_part_i_line_21_ca_sos_file_no(context):
    val = fact(context, "partial_ownership_ca_sos_file_number.entity_21", type="text", label="Part I Line 21 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_126", type="text", mode="user_entry")
def schedule_eo_part_i_line_21_fein(context):
    val = fact(context, "partial_ownership_fein.entity_21", type="text", label="Part I Line 21 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_127", type="boolean", mode="user_entry")
def schedule_eo_part_i_line_21_ca_source_income(context):
    val = fact(context, "partial_ownership_ca_source_income.entity_21", type="boolean", label="Part I Line 21 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part I, Line 21. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part I, Line 21. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_128", type="rate", mode="user_entry")
def schedule_eo_part_i_line_21_profit_percentage(context):
    val = fact(context, "partial_ownership_profit_percentage.entity_21", type="rate", label="Part I Line 21 Profit Percentage")
    if val is None:
        return no_value(evidence=[embedded("Profit")])
    return value(val, evidence=[embedded("Profit")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_129", type="rate", mode="user_entry")
def schedule_eo_part_i_line_21_loss_percentage(context):
    val = fact(context, "partial_ownership_loss_percentage.entity_21", type="rate", label="Part I Line 21 Loss Percentage")
    if val is None:
        return no_value(evidence=[embedded("Loss")])
    return value(val, evidence=[embedded("Loss")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_130", type="text", mode="user_entry")
def schedule_eo_part_i_line_22_entity_name(context):
    val = fact(context, "partial_ownership_entity_name.entity_22", type="text", label="Part I Line 22 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_131", type="text", mode="user_entry")
def schedule_eo_part_i_line_22_ca_sos_file_no(context):
    val = fact(context, "partial_ownership_ca_sos_file_number.entity_22", type="text", label="Part I Line 22 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_132", type="text", mode="user_entry")
def schedule_eo_part_i_line_22_fein(context):
    val = fact(context, "partial_ownership_fein.entity_22", type="text", label="Part I Line 22 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_133", type="boolean", mode="user_entry")
def schedule_eo_part_i_line_22_ca_source_income(context):
    val = fact(context, "partial_ownership_ca_source_income.entity_22", type="boolean", label="Part I Line 22 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part I, Line 22. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part I, Line 22. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_134", type="rate", mode="user_entry")
def schedule_eo_part_i_line_22_profit_percentage(context):
    val = fact(context, "partial_ownership_profit_percentage.entity_22", type="rate", label="Part I Line 22 Profit Percentage")
    if val is None:
        return no_value(evidence=[embedded("Profit")])
    return value(val, evidence=[embedded("Profit")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_135", type="rate", mode="user_entry")
def schedule_eo_part_i_line_22_loss_percentage(context):
    val = fact(context, "partial_ownership_loss_percentage.entity_22", type="rate", label="Part I Line 22 Loss Percentage")
    if val is None:
        return no_value(evidence=[embedded("Loss")])
    return value(val, evidence=[embedded("Loss")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_136", type="text", mode="user_entry")
def schedule_eo_part_i_line_23_entity_name(context):
    val = fact(context, "partial_ownership_entity_name.entity_23", type="text", label="Part I Line 23 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_137", type="text", mode="user_entry")
def schedule_eo_part_i_line_23_ca_sos_file_no(context):
    val = fact(context, "partial_ownership_ca_sos_file_number.entity_23", type="text", label="Part I Line 23 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_138", type="text", mode="user_entry")
def schedule_eo_part_i_line_23_fein(context):
    val = fact(context, "partial_ownership_fein.entity_23", type="text", label="Part I Line 23 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_139", type="boolean", mode="user_entry")
def schedule_eo_part_i_line_23_ca_source_income(context):
    val = fact(context, "partial_ownership_ca_source_income.entity_23", type="boolean", label="Part I Line 23 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part I, Line 23. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part I, Line 23. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_140", type="rate", mode="user_entry")
def schedule_eo_part_i_line_23_profit_percentage(context):
    val = fact(context, "partial_ownership_profit_percentage.entity_23", type="rate", label="Part I Line 23 Profit Percentage")
    if val is None:
        return no_value(evidence=[embedded("Profit")])
    return value(val, evidence=[embedded("Profit")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_141", type="rate", mode="user_entry")
def schedule_eo_part_i_line_23_loss_percentage(context):
    val = fact(context, "partial_ownership_loss_percentage.entity_23", type="rate", label="Part I Line 23 Loss Percentage")
    if val is None:
        return no_value(evidence=[embedded("Loss")])
    return value(val, evidence=[embedded("Loss")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_142", type="text", mode="user_entry")
def schedule_eo_part_i_line_24_entity_name(context):
    val = fact(context, "partial_ownership_entity_name.entity_24", type="text", label="Part I Line 24 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_143", type="text", mode="user_entry")
def schedule_eo_part_i_line_24_ca_sos_file_no(context):
    val = fact(context, "partial_ownership_ca_sos_file_number.entity_24", type="text", label="Part I Line 24 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_144", type="text", mode="user_entry")
def schedule_eo_part_i_line_24_fein(context):
    val = fact(context, "partial_ownership_fein.entity_24", type="text", label="Part I Line 24 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_145", type="boolean", mode="user_entry")
def schedule_eo_part_i_line_24_ca_source_income(context):
    val = fact(context, "partial_ownership_ca_source_income.entity_24", type="boolean", label="Part I Line 24 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part I, Line 24. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part I, Line 24. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_146", type="rate", mode="user_entry")
def schedule_eo_part_i_line_24_profit_percentage(context):
    val = fact(context, "partial_ownership_profit_percentage.entity_24", type="rate", label="Part I Line 24 Profit Percentage")
    if val is None:
        return no_value(evidence=[embedded("Profit")])
    return value(val, evidence=[embedded("Profit")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_147", type="rate", mode="user_entry")
def schedule_eo_part_i_line_24_loss_percentage(context):
    val = fact(context, "partial_ownership_loss_percentage.entity_24", type="rate", label="Part I Line 24 Loss Percentage")
    if val is None:
        return no_value(evidence=[embedded("Loss")])
    return value(val, evidence=[embedded("Loss")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_148", type="text", mode="user_entry")
def schedule_eo_part_i_line_25_entity_name(context):
    val = fact(context, "partial_ownership_entity_name.entity_25", type="text", label="Part I Line 25 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_149", type="text", mode="user_entry")
def schedule_eo_part_i_line_25_ca_sos_file_no(context):
    val = fact(context, "partial_ownership_ca_sos_file_number.entity_25", type="text", label="Part I Line 25 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_150", type="text", mode="user_entry")
def schedule_eo_part_i_line_25_fein(context):
    val = fact(context, "partial_ownership_fein.entity_25", type="text", label="Part I Line 25 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_151", type="boolean", mode="user_entry")
def schedule_eo_part_i_line_25_ca_source_income(context):
    val = fact(context, "partial_ownership_ca_source_income.entity_25", type="boolean", label="Part I Line 25 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part I, Line 25. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part I, Line 25. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_152", type="rate", mode="user_entry")
def schedule_eo_part_i_line_25_profit_percentage(context):
    val = fact(context, "partial_ownership_profit_percentage.entity_25", type="rate", label="Part I Line 25 Profit Percentage")
    if val is None:
        return no_value(evidence=[embedded("Profit")])
    return value(val, evidence=[embedded("Profit")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_153", type="rate", mode="user_entry")
def schedule_eo_part_i_line_25_loss_percentage(context):
    val = fact(context, "partial_ownership_loss_percentage.entity_25", type="rate", label="Part I Line 25 Loss Percentage")
    if val is None:
        return no_value(evidence=[embedded("Loss")])
    return value(val, evidence=[embedded("Loss")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_154", type="text", mode="user_entry")
def schedule_eo_part_i_line_26_entity_name(context):
    val = fact(context, "partial_ownership_entity_name.entity_26", type="text", label="Part I Line 26 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_155", type="text", mode="user_entry")
def schedule_eo_part_i_line_26_ca_sos_file_no(context):
    val = fact(context, "partial_ownership_ca_sos_file_number.entity_26", type="text", label="Part I Line 26 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_156", type="text", mode="user_entry")
def schedule_eo_part_i_line_26_fein(context):
    val = fact(context, "partial_ownership_fein.entity_26", type="text", label="Part I Line 26 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_157", type="boolean", mode="user_entry")
def schedule_eo_part_i_line_26_ca_source_income(context):
    val = fact(context, "partial_ownership_ca_source_income.entity_26", type="boolean", label="Part I Line 26 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part I, Line 26. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part I, Line 26. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_158", type="rate", mode="user_entry")
def schedule_eo_part_i_line_26_profit_percentage(context):
    val = fact(context, "partial_ownership_profit_percentage.entity_26", type="rate", label="Part I Line 26 Profit Percentage")
    if val is None:
        return no_value(evidence=[embedded("Profit")])
    return value(val, evidence=[embedded("Profit")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_159", type="rate", mode="user_entry")
def schedule_eo_part_i_line_26_loss_percentage(context):
    val = fact(context, "partial_ownership_loss_percentage.entity_26", type="rate", label="Part I Line 26 Loss Percentage")
    if val is None:
        return no_value(evidence=[embedded("Loss")])
    return value(val, evidence=[embedded("Loss")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_160", type="text", mode="user_entry")
def schedule_eo_part_i_line_27_entity_name(context):
    val = fact(context, "partial_ownership_entity_name.entity_27", type="text", label="Part I Line 27 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_161", type="text", mode="user_entry")
def schedule_eo_part_i_line_27_ca_sos_file_no(context):
    val = fact(context, "partial_ownership_ca_sos_file_number.entity_27", type="text", label="Part I Line 27 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_162", type="text", mode="user_entry")
def schedule_eo_part_i_line_27_fein(context):
    val = fact(context, "partial_ownership_fein.entity_27", type="text", label="Part I Line 27 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_163", type="boolean", mode="user_entry")
def schedule_eo_part_i_line_27_ca_source_income(context):
    val = fact(context, "partial_ownership_ca_source_income.entity_27", type="boolean", label="Part I Line 27 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part I, Line 27. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part I, Line 27. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_164", type="rate", mode="user_entry")
def schedule_eo_part_i_line_27_profit_percentage(context):
    val = fact(context, "partial_ownership_profit_percentage.entity_27", type="rate", label="Part I Line 27 Profit Percentage")
    if val is None:
        return no_value(evidence=[embedded("Profit")])
    return value(val, evidence=[embedded("Profit")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_165", type="rate", mode="user_entry")
def schedule_eo_part_i_line_27_loss_percentage(context):
    val = fact(context, "partial_ownership_loss_percentage.entity_27", type="rate", label="Part I Line 27 Loss Percentage")
    if val is None:
        return no_value(evidence=[embedded("Loss")])
    return value(val, evidence=[embedded("Loss")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_166", type="text", mode="user_entry")
def schedule_eo_part_ii_line_1_entity_name(context):
    val = fact(context, "full_ownership_entity_name.disregarded_entity_1", type="text", label="Part II Line 1 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_167", type="text", mode="user_entry")
def schedule_eo_part_ii_line_1_ca_sos_file_no(context):
    val = fact(context, "full_ownership_ca_sos_file_number.disregarded_entity_1", type="text", label="Part II Line 1 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_168", type="text", mode="user_entry")
def schedule_eo_part_ii_line_1_fein(context):
    val = fact(context, "full_ownership_fein.disregarded_entity_1", type="text", label="Part II Line 1 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_169", type="boolean", mode="user_entry")
def schedule_eo_part_ii_line_1_ca_source_income(context):
    val = fact(context, "full_ownership_ca_source_income.disregarded_entity_1", type="boolean", label="Part II Line 1 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part II, Line 1. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part II, Line 1. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_170", type="text", mode="user_entry")
def schedule_eo_part_ii_line_2_entity_name(context):
    val = fact(context, "full_ownership_entity_name.disregarded_entity_2", type="text", label="Part II Line 2 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_171", type="text", mode="user_entry")
def schedule_eo_part_ii_line_2_ca_sos_file_no(context):
    val = fact(context, "full_ownership_ca_sos_file_number.disregarded_entity_2", type="text", label="Part II Line 2 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_172", type="text", mode="user_entry")
def schedule_eo_part_ii_line_2_fein(context):
    val = fact(context, "full_ownership_fein.disregarded_entity_2", type="text", label="Part II Line 2 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_173", type="boolean", mode="user_entry")
def schedule_eo_part_ii_line_2_ca_source_income(context):
    val = fact(context, "full_ownership_ca_source_income.disregarded_entity_2", type="boolean", label="Part II Line 2 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part II, Line 2. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part II, Line 2. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_174", type="text", mode="user_entry")
def schedule_eo_part_ii_line_3_entity_name(context):
    val = fact(context, "full_ownership_entity_name.disregarded_entity_3", type="text", label="Part II Line 3 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_175", type="text", mode="user_entry")
def schedule_eo_part_ii_line_3_ca_sos_file_no(context):
    val = fact(context, "full_ownership_ca_sos_file_number.disregarded_entity_3", type="text", label="Part II Line 3 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_176", type="text", mode="user_entry")
def schedule_eo_part_ii_line_3_fein(context):
    val = fact(context, "full_ownership_fein.disregarded_entity_3", type="text", label="Part II Line 3 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_177", type="boolean", mode="user_entry")
def schedule_eo_part_ii_line_3_ca_source_income(context):
    val = fact(context, "full_ownership_ca_source_income.disregarded_entity_3", type="boolean", label="Part II Line 3 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part II, Line 3. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part II, Line 3. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_178", type="text", mode="user_entry")
def schedule_eo_part_ii_line_4_entity_name(context):
    val = fact(context, "full_ownership_entity_name.disregarded_entity_4", type="text", label="Part II Line 4 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_179", type="text", mode="user_entry")
def schedule_eo_part_ii_line_4_ca_sos_file_no(context):
    val = fact(context, "full_ownership_ca_sos_file_number.disregarded_entity_4", type="text", label="Part II Line 4 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_180", type="text", mode="user_entry")
def schedule_eo_part_ii_line_4_fein(context):
    val = fact(context, "full_ownership_fein.disregarded_entity_4", type="text", label="Part II Line 4 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_181", type="boolean", mode="user_entry")
def schedule_eo_part_ii_line_4_ca_source_income(context):
    val = fact(context, "full_ownership_ca_source_income.disregarded_entity_4", type="boolean", label="Part II Line 4 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part II, Line 4. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part II, Line 4. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_182", type="text", mode="user_entry")
def schedule_eo_part_ii_line_5_entity_name(context):
    val = fact(context, "full_ownership_entity_name.disregarded_entity_5", type="text", label="Part II Line 5 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_183", type="text", mode="user_entry")
def schedule_eo_part_ii_line_5_ca_sos_file_no(context):
    val = fact(context, "full_ownership_ca_sos_file_number.disregarded_entity_5", type="text", label="Part II Line 5 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_184", type="text", mode="user_entry")
def schedule_eo_part_ii_line_5_fein(context):
    val = fact(context, "full_ownership_fein.disregarded_entity_5", type="text", label="Part II Line 5 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_185", type="boolean", mode="user_entry")
def schedule_eo_part_ii_line_5_ca_source_income(context):
    val = fact(context, "full_ownership_ca_source_income.disregarded_entity_5", type="boolean", label="Part II Line 5 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part II, Line 5. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part II, Line 5. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_186", type="text", mode="user_entry")
def schedule_eo_part_ii_line_6_entity_name(context):
    val = fact(context, "full_ownership_entity_name.disregarded_entity_6", type="text", label="Part II Line 6 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_187", type="text", mode="user_entry")
def schedule_eo_part_ii_line_6_ca_sos_file_no(context):
    val = fact(context, "full_ownership_ca_sos_file_number.disregarded_entity_6", type="text", label="Part II Line 6 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_188", type="text", mode="user_entry")
def schedule_eo_part_ii_line_6_fein(context):
    val = fact(context, "full_ownership_fein.disregarded_entity_6", type="text", label="Part II Line 6 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_189", type="boolean", mode="user_entry")
def schedule_eo_part_ii_line_6_ca_source_income(context):
    val = fact(context, "full_ownership_ca_source_income.disregarded_entity_6", type="boolean", label="Part II Line 6 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part II, Line 6. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part II, Line 6. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_190", type="text", mode="user_entry")
def schedule_eo_part_ii_line_7_entity_name(context):
    val = fact(context, "full_ownership_entity_name.disregarded_entity_7", type="text", label="Part II Line 7 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_191", type="text", mode="user_entry")
def schedule_eo_part_ii_line_7_ca_sos_file_no(context):
    val = fact(context, "full_ownership_ca_sos_file_number.disregarded_entity_7", type="text", label="Part II Line 7 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_192", type="text", mode="user_entry")
def schedule_eo_part_ii_line_7_fein(context):
    val = fact(context, "full_ownership_fein.disregarded_entity_7", type="text", label="Part II Line 7 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_193", type="boolean", mode="user_entry")
def schedule_eo_part_ii_line_7_ca_source_income(context):
    val = fact(context, "full_ownership_ca_source_income.disregarded_entity_7", type="boolean", label="Part II Line 7 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part II, Line 7. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part II, Line 7. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_194", type="text", mode="user_entry")
def schedule_eo_part_ii_line_8_entity_name(context):
    val = fact(context, "full_ownership_entity_name.disregarded_entity_8", type="text", label="Part II Line 8 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_195", type="text", mode="user_entry")
def schedule_eo_part_ii_line_8_ca_sos_file_no(context):
    val = fact(context, "full_ownership_ca_sos_file_number.disregarded_entity_8", type="text", label="Part II Line 8 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_196", type="text", mode="user_entry")
def schedule_eo_part_ii_line_8_fein(context):
    val = fact(context, "full_ownership_fein.disregarded_entity_8", type="text", label="Part II Line 8 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_197", type="boolean", mode="user_entry")
def schedule_eo_part_ii_line_8_ca_source_income(context):
    val = fact(context, "full_ownership_ca_source_income.disregarded_entity_8", type="boolean", label="Part II Line 8 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part II, Line 8. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part II, Line 8. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_198", type="text", mode="user_entry")
def schedule_eo_part_ii_line_9_entity_name(context):
    val = fact(context, "full_ownership_entity_name.disregarded_entity_9", type="text", label="Part II Line 9 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_199", type="text", mode="user_entry")
def schedule_eo_part_ii_line_9_ca_sos_file_no(context):
    val = fact(context, "full_ownership_ca_sos_file_number.disregarded_entity_9", type="text", label="Part II Line 9 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_200", type="text", mode="user_entry")
def schedule_eo_part_ii_line_9_fein(context):
    val = fact(context, "full_ownership_fein.disregarded_entity_9", type="text", label="Part II Line 9 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_201", type="boolean", mode="user_entry")
def schedule_eo_part_ii_line_9_ca_source_income(context):
    val = fact(context, "full_ownership_ca_source_income.disregarded_entity_9", type="boolean", label="Part II Line 9 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part II, Line 9. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part II, Line 9. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_202", type="text", mode="user_entry")
def schedule_eo_part_ii_line_10_entity_name(context):
    val = fact(context, "full_ownership_entity_name.disregarded_entity_10", type="text", label="Part II Line 10 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_203", type="text", mode="user_entry")
def schedule_eo_part_ii_line_10_ca_sos_file_no(context):
    val = fact(context, "full_ownership_ca_sos_file_number.disregarded_entity_10", type="text", label="Part II Line 10 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_204", type="text", mode="user_entry")
def schedule_eo_part_ii_line_10_fein(context):
    val = fact(context, "full_ownership_fein.disregarded_entity_10", type="text", label="Part II Line 10 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_205", type="boolean", mode="user_entry")
def schedule_eo_part_ii_line_10_ca_source_income(context):
    val = fact(context, "full_ownership_ca_source_income.disregarded_entity_10", type="boolean", label="Part II Line 10 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part II, Line 10. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part II, Line 10. C A Source Income See instructions.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_206", type="text", mode="user_entry")
def schedule_eo_part_ii_line_11_entity_name(context):
    val = fact(context, "full_ownership_entity_name.disregarded_entity_11", type="text", label="Part II Line 11 Name of Entity")
    if val is None:
        return no_value(evidence=[embedded("Name of Entity")])
    return value(val, evidence=[embedded("Name of Entity")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_207", type="text", mode="user_entry")
def schedule_eo_part_ii_line_11_ca_sos_file_no(context):
    val = fact(context, "full_ownership_ca_sos_file_number.disregarded_entity_11", type="text", label="Part II Line 11 CA SOS file no.")
    if val is None:
        return no_value(evidence=[embedded("CA SOS file no.")])
    return value(val, evidence=[embedded("CA SOS file no.")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_208", type="text", mode="user_entry")
def schedule_eo_part_ii_line_11_fein(context):
    val = fact(context, "full_ownership_fein.disregarded_entity_11", type="text", label="Part II Line 11 FEIN")
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_eo.page_1.field_209", type="boolean", mode="user_entry")
def schedule_eo_part_ii_line_11_ca_source_income(context):
    val = fact(context, "full_ownership_ca_source_income.disregarded_entity_11", type="boolean", label="Part II Line 11 CA Source Income")
    if val is None:
        return no_value(evidence=[embedded("Part II, Line 11. C A Source Income See instructions.")])
    return value(val, evidence=[embedded("Part II, Line 11. C A Source Income See instructions.")])
