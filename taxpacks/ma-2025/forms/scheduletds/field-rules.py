@field_rule(target="ma.source_documents.2025_schedule_tds.page_1.field_1", type="text", mode="user_entry")
def schedule_tds_taxpayer_name(context):
    taxpayer = fact(context, "taxpayer_name", type="text", label="Name of taxpayer")
    return value(taxpayer, evidence=[embedded("Name of taxpayer")])

@field_rule(target="ma.source_documents.2025_schedule_tds.page_1.field_2", type="text", mode="user_entry")
def schedule_tds_taxpayer_id(context):
    tin = fact(context, "taxpayer_id", type="text", label="Federal Identification or Social Security number")
    return value(tin, evidence=[embedded("Federal Identification or Social Security number")])

@field_rule(target="ma.source_documents.2025_schedule_tds.page_1.field_3", type="date", mode="user_entry")
def schedule_tds_tax_period_begin_date(context):
    begin_date = fact(context, "tax_period_begin_date", type="date", label="For tax year beginning")
    return value(begin_date, evidence=[embedded("For tax year beginning")])

@field_rule(target="ma.source_documents.2025_schedule_tds.page_1.field_4", type="date", mode="user_entry")
def schedule_tds_tax_period_end_date(context):
    end_date = fact(context, "tax_period_end_date", type="date", label="Ending")
    return value(end_date, evidence=[embedded("Ending")])

@field_rule(target="ma.source_documents.2025_schedule_tds.page_1.field_5", type="text", mode="user_entry")
def schedule_tds_disclosed_return_type(context):
    return_type = fact(context, "disclosed_return_type", type="text", label="Type of tax return filed")
    return value(return_type, evidence=[embedded("Type of tax return filed")])

@field_rule(target="ma.source_documents.2025_schedule_tds.page_1.field_6", type="text", mode="user_entry")
def schedule_tds_disclosed_schedule(context):
    sched = fact(context, "disclosed_schedule", type="text", label="Schedule")
    return value(sched, evidence=[embedded("Schedule")])

@field_rule(target="ma.source_documents.2025_schedule_tds.page_1.field_7", type="text", mode="user_entry")
def schedule_tds_disclosed_line_number(context):
    line_num = fact(context, "disclosed_line_number", type="text", label="Line number")
    return value(line_num, evidence=[embedded("Line number")])

@field_rule(target="ma.source_documents.2025_schedule_tds.page_1.field_8", type="text", mode="user_entry")
def schedule_tds_statement_number(context):
    stmt_num = fact(context, "statement_number", type="text", label="Statement number")
    return value(stmt_num, evidence=[embedded("Statement number")])

@field_rule(target="ma.source_documents.2025_schedule_tds.page_1.field_9", type="text", mode="user_entry")
def schedule_tds_disclosure_statement(context):
    statement = fact(context, "disclosure_statement", type="text", label="Taxpayer Disclosure Statement")
    return value(statement, evidence=[embedded("Taxpayer Disclosure Statement")])
