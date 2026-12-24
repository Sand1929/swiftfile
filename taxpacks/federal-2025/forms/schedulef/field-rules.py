@field_rule(target="federal.source_documents.f1040sf.page_1.field_1", type="text", mode="user_entry")
def schedule_f_proprietor_name(context):
    name = fact(context, "proprietor_name", type="text", label="Name of proprietor")
    return value(name, evidence=[embedded("Name of proprietor")])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_2", type="text", mode="user_entry")
def schedule_f_proprietor_ssn(context):
    ssn = fact(context, "proprietor_ssn", type="text", label="Social security number (SSN)")
    return value(ssn, evidence=[embedded("Social security number (SSN)")])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_3", type="text", mode="user_entry")
def schedule_f_principal_crop_or_activity(context):
    activity = fact(context, "principal_crop_or_activity", type="text", label="A Principal crop or activity")
    return value(activity, evidence=[embedded("A Principal crop or activity")])

@field_rule(
    target="federal.source_documents.f1040sf.page_1.field_4",
    type="text",
    mode="calculated",
    provides="principal_agricultural_activity_code",
)
def schedule_f_principal_agricultural_activity_code(context):
    source = instruction(
        "federal.source_documents.i1040sf.section_0011",
        "Select the code that best describes the source of most of your income.",
    )
    activity_code = choice(
        context,
        "federal.schedulef.principal_agricultural_activity_code",
        label="Principal agricultural activity code",
        options={
            "111100": "111100 - Oilseed and grain farming",
            "111210": "111210 - Vegetable and melon farming",
            "111300": "111300 - Fruit and tree nut farming",
            "111400": "111400 - Greenhouse, nursery, and floriculture production",
            "111900": "111900 - Other crop farming",
            "112111": "112111 - Beef cattle ranching and farming",
            "112112": "112112 - Cattle feedlots",
            "112120": "112120 - Dairy cattle and milk production",
            "112210": "112210 - Hog and pig farming",
            "112300": "112300 - Poultry and egg production",
            "112400": "112400 - Sheep and goat farming",
            "112510": "112510 - Aquaculture",
            "112900": "112900 - Other animal production",
            "113000": "113000 - Forestry and logging (including forest nurseries and timber tracts)",
            "113110": "113110 - Timber tract operations",
            "113210": "113210 - Forest nurseries and gathering of forest products",
            "113310": "113310 - Logging",
        },
    )
    if activity_code is None:
        return no_value(evidence=[source])
    description = lookup(
        context,
        "federal.schedulef.principal_agricultural_activity_codes",
        keys=[activity_code],
        type="text",
        column="description",
    )
    if description is not None:
        return value(activity_code, evidence=[source])
    return no_value(evidence=[source])

@field_rule(target='federal.source_documents.f1040sf.page_1.field_5', type='choice', mode='choice')
def schedule_f_accounting_method_cash(context):
    method = choice(context, 'federal.schedulef.accounting_method', label='Accounting method', options={'cash': 'Cash', 'accrual': 'Accrual'})
    cite = [embedded('Cash'), instruction('federal.source_documents.i1040sf.section_0011', 'If you use the cash method, check the box for “Cash.”')]
    if method == 'cash':
        return value('cash', evidence=[embedded('Cash'), instruction('federal.source_documents.i1040sf.section_0011', 'If you use the cash method, check the box for “Cash.”')])
    return no_value(evidence=[embedded('Cash'), instruction('federal.source_documents.i1040sf.section_0011', 'If you use the cash method, check the box for “Cash.”')])

@field_rule(target='federal.source_documents.f1040sf.page_1.field_6', type='choice', mode='choice')
def schedule_f_accounting_method_accrual(context):
    method = choice(context, 'federal.schedulef.accounting_method', label='Accounting method', options={'cash': 'Cash', 'accrual': 'Accrual'})
    cite = [embedded('Accrual'), instruction('federal.source_documents.i1040sf.section_0011', 'If you use the accrual method, check the box for “Accrual.”')]
    if method == 'accrual':
        return value('accrual', evidence=[embedded('Accrual'), instruction('federal.source_documents.i1040sf.section_0011', 'If you use the accrual method, check the box for “Accrual.”')])
    return no_value(evidence=[embedded('Accrual'), instruction('federal.source_documents.i1040sf.section_0011', 'If you use the accrual method, check the box for “Accrual.”')])

@field_rule(target='federal.source_documents.f1040sf.page_1.field_7', type='text', mode='user_entry')
def schedule_f_employer_id_number(context):
    ein = fact(context, 'employer_id_number', type='text', label='D Employer ID number (EIN) (see instr.)')
    cite = [embedded('D Employer ID number (EIN) (see instr.)'), instruction('federal.source_documents.i1040sf.section_0011', 'Enter on line D the EIN that was issued to you on Form SS-4.')]
    if ein is None:
        return no_value(evidence=[embedded('D Employer ID number (EIN) (see instr.)'), instruction('federal.source_documents.i1040sf.section_0011', 'Enter on line D the EIN that was issued to you on Form SS-4.')])
    return value(ein, evidence=[embedded('D Employer ID number (EIN) (see instr.)'), instruction('federal.source_documents.i1040sf.section_0011', 'Enter on line D the EIN that was issued to you on Form SS-4.')])

@field_rule(target='federal.source_documents.f1040sf.page_1.field_8', type='choice', mode='choice')
def schedule_f_material_participation_yes(context):
    participation = choice(context, 'material_participation', label='Did you materially participate in the operation of this business during 2025?', options={'yes': 'Yes', 'no': 'No'})
    cite = [embedded('E Did you “materially participate” in the operation of this business during 2025? If “No,” see instructions for limit on passive losses'), instruction('federal.source_documents.i1040sf.section_0011', 'check the “Yes” box.')]
    if participation == 'yes':
        return value('yes', evidence=[embedded('E Did you “materially participate” in the operation of this business during 2025? If “No,” see instructions for limit on passive losses'), instruction('federal.source_documents.i1040sf.section_0011', 'check the “Yes” box.')])
    return no_value(evidence=[embedded('E Did you “materially participate” in the operation of this business during 2025? If “No,” see instructions for limit on passive losses'), instruction('federal.source_documents.i1040sf.section_0011', 'check the “Yes” box.')])

@field_rule(target='federal.source_documents.f1040sf.page_1.field_9', type='choice', mode='choice')
def schedule_f_material_participation_no(context):
    participation = choice(context, 'material_participation', label='Did you materially participate in the operation of this business during 2025?', options={'yes': 'Yes', 'no': 'No'})
    cite = [embedded('E Did you “materially participate” in the operation of this business during 2025? If “No,” see instructions for limit on passive losses'), instruction('federal.source_documents.i1040sf.section_0011', 'Check the “No” box if you didn’t materially participate.')]
    if participation == 'no':
        return value('no', evidence=[embedded('E Did you “materially participate” in the operation of this business during 2025? If “No,” see instructions for limit on passive losses'), instruction('federal.source_documents.i1040sf.section_0011', 'Check the “No” box if you didn’t materially participate.')])
    return no_value(evidence=[embedded('E Did you “materially participate” in the operation of this business during 2025? If “No,” see instructions for limit on passive losses'), instruction('federal.source_documents.i1040sf.section_0011', 'Check the “No” box if you didn’t materially participate.')])

@field_rule(target='federal.source_documents.f1040sf.page_1.field_10', type='choice', mode='choice')
def schedule_f_require_1099_filing_yes(context):
    filing = choice(context, 'require_1099_filing', label='Did you make any payments in 2025 that would require you to file Form(s) 1099?', options={'yes': 'Yes', 'no': 'No'})
    cite = [embedded('F Did you make any payments in 2025 that would require you to file Form(s) 1099? See instructions'), instruction('federal.source_documents.i1040sf.section_0011', 'If you made any payments in 2025 that would require you to file\nany Forms 1099, check the “Yes” box.')]
    if filing == 'yes':
        return value('yes', evidence=[embedded('F Did you make any payments in 2025 that would require you to file Form(s) 1099? See instructions'), instruction('federal.source_documents.i1040sf.section_0011', 'If you made any payments in 2025 that would require you to file\nany Forms 1099, check the “Yes” box.')])
    return no_value(evidence=[embedded('F Did you make any payments in 2025 that would require you to file Form(s) 1099? See instructions'), instruction('federal.source_documents.i1040sf.section_0011', 'If you made any payments in 2025 that would require you to file\nany Forms 1099, check the “Yes” box.')])

@field_rule(target='federal.source_documents.f1040sf.page_1.field_11', type='choice', mode='choice')
def schedule_f_require_1099_filing_no(context):
    filing = choice(context, 'require_1099_filing', label='Did you make any payments in 2025 that would require you to file Form(s) 1099?', options={'yes': 'Yes', 'no': 'No'})
    cite = [embedded('F Did you make any payments in 2025 that would require you to file Form(s) 1099? See instructions'), instruction('federal.source_documents.i1040sf.section_0011', 'Otherwise, check the “No”\nbox.')]
    if filing == 'no':
        return value('no', evidence=[embedded('F Did you make any payments in 2025 that would require you to file Form(s) 1099? See instructions'), instruction('federal.source_documents.i1040sf.section_0011', 'Otherwise, check the “No”\nbox.')])
    return no_value(evidence=[embedded('F Did you make any payments in 2025 that would require you to file Form(s) 1099? See instructions'), instruction('federal.source_documents.i1040sf.section_0011', 'Otherwise, check the “No”\nbox.')])

@field_rule(target='federal.source_documents.f1040sf.page_1.field_12', type='choice', mode='choice')
def schedule_f_filed_or_will_file_1099_yes(context):
    req = choice(context, 'require_1099_filing', label='Did you make any payments in 2025 that would require you to file Form(s) 1099?', options={'yes': 'Yes', 'no': 'No'})
    cite = [embedded('G If “Yes,” did you or will you file required Form(s) 1099?')]
    if req != 'yes':
        return no_value(evidence=[embedded('G If “Yes,” did you or will you file required Form(s) 1099?')])
    filed = choice(context, 'filed_or_will_file_1099', label='If “Yes,” did you or will you file required Form(s) 1099?', options={'yes': 'Yes', 'no': 'No'})
    if filed == 'yes':
        return value('yes', evidence=[embedded('G If “Yes,” did you or will you file required Form(s) 1099?')])
    return no_value(evidence=[embedded('G If “Yes,” did you or will you file required Form(s) 1099?')])

@field_rule(target='federal.source_documents.f1040sf.page_1.field_13', type='choice', mode='choice')
def schedule_f_filed_or_will_file_1099_no(context):
    req = choice(context, 'require_1099_filing', label='Did you make any payments in 2025 that would require you to file Form(s) 1099?', options={'yes': 'Yes', 'no': 'No'})
    cite = [embedded('G If “Yes,” did you or will you file required Form(s) 1099?')]
    if req != 'yes':
        return no_value(evidence=[embedded('G If “Yes,” did you or will you file required Form(s) 1099?')])
    filed = choice(context, 'filed_or_will_file_1099', label='If “Yes,” did you or will you file required Form(s) 1099?', options={'yes': 'Yes', 'no': 'No'})
    if filed == 'no':
        return value('no', evidence=[embedded('G If “Yes,” did you or will you file required Form(s) 1099?')])
    return no_value(evidence=[embedded('G If “Yes,” did you or will you file required Form(s) 1099?')])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_14", type="money", mode="user_entry")
def schedule_f_sales_purchased_livestock_resale(context):
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "cash":
        return no_value(evidence=[embedded("Sales of purchased livestock and other resale items (see instructions)"), instruction("federal.source_documents.i1040sf.section_0012", "Part I. Farm Income—Cash Method")])
    amount = fact(context, "sales_purchased_livestock_resale_items", type="money", label="Sales of purchased livestock and other resale items", description="Amount received from sales of livestock and other items you bought for resale.")
    return value(amount, evidence=[embedded("Sales of purchased livestock and other resale items (see instructions)"), instruction("federal.source_documents.i1040sf.section_0012", "Part I. Farm Income—Cash Method")])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_15", type="money", mode="user_entry")
def schedule_f_cost_basis_purchased_livestock_resale(context):
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "cash":
        return no_value(evidence=[embedded("Cost or other basis of purchased livestock or other items reported on line 1a"), instruction("federal.source_documents.i1040sf.section_0012", "Part I. Farm Income—Cash Method")])
    amount = fact(context, "cost_basis_purchased_livestock_resale_items", type="money", label="Cost or other basis of purchased livestock or resale items", description="Cost or other basis of the purchased livestock or other items whose sales you reported on line 1a.")
    return value(amount, evidence=[embedded("Cost or other basis of purchased livestock or other items reported on line 1a"), instruction("federal.source_documents.i1040sf.section_0012", "Part I. Farm Income—Cash Method")])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_16", type="money", mode="calculated", provides="gross_profit_purchased_livestock_resale_items")
def schedule_f_gross_profit_purchased_livestock_resale(context):
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "cash":
        return no_value(evidence=[embedded("Subtract line 1b from line 1a ."), instruction("federal.source_documents.i1040sf.section_0012", "Part I. Farm Income—Cash Method")])
    raw_1a = field(context, "federal.source_documents.f1040sf.page_1.field_14", type="money")
    raw_1b = field(context, "federal.source_documents.f1040sf.page_1.field_15", type="money")
    if raw_1a is None and raw_1b is None:
        return no_value(evidence=[embedded("Subtract line 1b from line 1a .")])
    line_1a = field(context, "federal.source_documents.f1040sf.page_1.field_14", type="money", blank="zero")
    line_1b = field(context, "federal.source_documents.f1040sf.page_1.field_15", type="money", blank="zero")
    return value(line_1a - line_1b, evidence=[embedded("Subtract line 1b from line 1a ."), instruction("federal.source_documents.i1040sf.section_0012", "Part I. Farm Income—Cash Method")])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_17", type="money", mode="user_entry")
def schedule_f_sales_raised_livestock_produce(context):
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "cash":
        return no_value(evidence=[embedded("Sales of livestock, produce, grains, and other products you raised"), instruction("federal.source_documents.i1040sf.section_0012", "Part I. Farm Income—Cash Method")])
    amount = fact(context, "sales_raised_livestock_produce_grains_products", type="money", label="Sales of livestock, produce, grains, and other products you raised", description="Include rents based on crop shares or farm production if you materially participated in the management or operation of the farm.")
    return value(amount, evidence=[embedded("Sales of livestock, produce, grains, and other products you raised"), instruction("federal.source_documents.i1040sf.section_0012", "If you received rents based on crop shares or farm production and materially participated in the management or operation of a farm, report these rents as income on line 2.")])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_18", type="money", mode="user_entry")
def schedule_f_cooperative_distributions_total(context):
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "cash":
        return no_value(evidence=[embedded("Cooperative distributions (Form(s) 1099-PATR)"), instruction("federal.source_documents.i1040sf.section_0012", "Part I. Farm Income—Cash Method")])
    amount = fact(context, "cooperative_distributions_total", type="money", label="Total cooperative distributions (Form(s) 1099-PATR)", description="Total distributions from cooperatives, including patronage dividends, nonpatronage distributions, per-unit retain allocations, and redemptions.")
    return value(amount, evidence=[embedded("Cooperative distributions (Form(s) 1099-PATR)"), instruction("federal.source_documents.i1040sf.section_0012", "On line 3a, show your total distributions from cooperatives.")])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_19", type="money", mode="user_entry")
def schedule_f_cooperative_distributions_taxable(context):
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "cash":
        return no_value(evidence=[embedded("3b Taxable amount 3b"), instruction("federal.source_documents.i1040sf.section_0012", "Part I. Farm Income—Cash Method")])
    amount = fact(context, "cooperative_distributions_taxable", type="money", label="Taxable amount of cooperative distributions", description="Exclude patronage dividends from buying personal or family items, capital assets, or depreciable assets.")
    return value(amount, evidence=[embedded("3b Taxable amount 3b"), instruction("federal.source_documents.i1040sf.section_0012", "Don’t include as income on line 3b patronage dividends from buying personal or family items, capital assets, or depreciable assets.")])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_20", type="money", mode="user_entry")
def schedule_f_agricultural_program_payments_total(context):
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "cash":
        return no_value(evidence=[embedded("Agricultural program payments (see instructions)"), instruction("federal.source_documents.i1040sf.section_0012", "Part I. Farm Income—Cash Method")])
    amount = fact(context, "agricultural_program_payments_total", type="money", label="Total government agricultural program payments received", description="Usually reported on Form 1099-G or CCC-1099-G.")
    return value(amount, evidence=[embedded("Agricultural program payments (see instructions)"), instruction("federal.source_documents.i1040sf.section_0012", "Enter on line 4a the total of the government agricultural program payments that you received.")])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_21", type="money", mode="user_entry")
def schedule_f_agricultural_program_payments_taxable(context):
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "cash":
        return no_value(evidence=[embedded("4b Taxable amount 4b"), instruction("federal.source_documents.i1040sf.section_0012", "Part I. Farm Income—Cash Method")])
    amount = fact(context, "agricultural_program_payments_taxable", type="money", label="Taxable amount of agricultural program payments", description="Only the taxable amount; e.g., exclude CCC market gain if you elected to report CCC loan proceeds as income.")
    return value(amount, evidence=[embedded("4b Taxable amount 4b"), instruction("federal.source_documents.i1040sf.section_0012", "On line 4b, report only the taxable amount.")])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_22", type="money", mode="user_entry")
def schedule_f_ccc_loans_reported_under_election(context):
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "cash":
        return no_value(evidence=[embedded("Commodity Credit Corporation (CCC) loans reported under election"), instruction("federal.source_documents.i1040sf.section_0012", "Part I. Farm Income—Cash Method")])
    amount = fact(context, "ccc_loans_reported_under_election", type="money", label="CCC loan proceeds reported under election", description="If you elected (this year or a prior year) to report Commodity Credit Corporation loan proceeds as income, the loan proceeds you received in 2025.")
    return value(amount, evidence=[embedded("Commodity Credit Corporation (CCC) loans reported under election"), instruction("federal.source_documents.i1040sf.section_0012", "If you make this election (or made the election in a prior year), report loan proceeds you received in 2025 on line 5a.")])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_23", type="money", mode="user_entry")
def schedule_f_ccc_loans_forfeited_total(context):
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "cash":
        return no_value(evidence=[embedded("CCC loans forfeited"), instruction("federal.source_documents.i1040sf.section_0012", "Part I. Farm Income—Cash Method")])
    amount = fact(context, "ccc_loans_forfeited_total", type="money", label="Total CCC loans forfeited", description="Full amount of CCC loans forfeited, even if you reported the loan proceeds as income. May be reported on Form 1099-A.")
    return value(amount, evidence=[embedded("CCC loans forfeited"), instruction("federal.source_documents.i1040sf.section_0012", "Include the full amount forfeited on line 5b, even if you reported the loan proceeds as income.")])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_24", type="money", mode="user_entry")
def schedule_f_ccc_loans_forfeited_taxable(context):
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "cash":
        return no_value(evidence=[embedded("5c Taxable amount 5c"), instruction("federal.source_documents.i1040sf.section_0012", "Part I. Farm Income—Cash Method")])
    amount = fact(context, "ccc_loans_forfeited_taxable", type="money", label="Taxable amount of forfeited CCC loans", description="If you didn't elect to report CCC loan proceeds as income, the forfeited amount. If you did elect, generally none unless the amount forfeited differs from your basis in the commodity.")
    return value(amount, evidence=[embedded("5c Taxable amount 5c"), instruction("federal.source_documents.i1040sf.section_0012", "If you didn’t elect to report the loan proceeds as income, also include the forfeited amount on line 5c.")])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_25", type="money", mode="user_entry")
def schedule_f_crop_insurance_proceeds_received(context):
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "cash":
        return no_value(evidence=[embedded("Amount received in 2025"), instruction("federal.source_documents.i1040sf.section_0012", "Part I. Farm Income—Cash Method")])
    amount = fact(context, "crop_insurance_proceeds_received", type="money", label="Crop insurance proceeds and federal crop disaster payments received in 2025", description="Total crop insurance proceeds (including federal crop disaster payments) received in 2025, even if you elect to include them in income for 2026.")
    return value(amount, evidence=[embedded("Amount received in 2025"), instruction("federal.source_documents.i1040sf.section_0012", "Enter on line 6a the total crop insurance proceeds you\nreceived in 2025, even if you elect to include them in income for\n2026.")])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_26", type="money", mode="user_entry")
def schedule_f_crop_insurance_proceeds_taxable(context):
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "cash":
        return no_value(evidence=[embedded("6b Taxable amount 6b"), instruction("federal.source_documents.i1040sf.section_0012", "Part I. Farm Income—Cash Method")])
    amount = fact(context, "crop_insurance_proceeds_taxable", type="money", label="Taxable amount of crop insurance proceeds received in 2025", description="Taxable amount of the proceeds received in 2025; do not include proceeds you elect to include in income for 2026.")
    return value(amount, evidence=[embedded("6b Taxable amount 6b"), instruction("federal.source_documents.i1040sf.section_0012", "Enter on line 6b the taxable amount of the proceeds you\nreceived in 2025. Don’t include proceeds you elect to include in\nincome for 2026.")])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_27", type="boolean", mode="user_entry")
def schedule_f_election_to_defer_crop_insurance(context):
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "cash":
        return no_value(evidence=[embedded("If election to defer to 2026 is attached, check here"), instruction("federal.source_documents.i1040sf.section_0012", "Part I. Farm Income—Cash Method")])
    elected = fact(context, "election_to_defer_crop_insurance_proceeds_attached", type="boolean", label="Are you electing to defer 2025 crop insurance proceeds to 2026 (statement attached)?", description="Available if 2025 was the year of damage; you must attach a statement and defer all such proceeds from a single trade or business.")
    return value(elected, evidence=[embedded("If election to defer to 2026 is attached, check here"), instruction("federal.source_documents.i1040sf.section_0012", "To make this election, check the box on line 6c\nand attach a statement to your return.")])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_28", type="money", mode="user_entry")
def schedule_f_crop_insurance_deferred_from_prior_year(context):
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "cash":
        return no_value(evidence=[embedded("Amount deferred from 2024"), instruction("federal.source_documents.i1040sf.section_0012", "Part I. Farm Income—Cash Method")])
    amount = fact(context, "crop_insurance_proceeds_deferred_from_prior_year", type="money", label="Crop insurance proceeds received in 2024 and deferred to 2025", description="Amount, if any, of crop insurance proceeds you received in 2024 and elected to include in income for 2025.")
    return value(amount, evidence=[embedded("Amount deferred from 2024"), instruction("federal.source_documents.i1040sf.section_0012", "Enter on line 6d the amount, if any, of crop insurance\nproceeds you received in 2024 and elected to include in income\nfor 2025.")])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_29", type="money", mode="user_entry")
def schedule_f_custom_hire_income(context):
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "cash":
        return no_value(evidence=[embedded("Custom hire (machine work) income"), instruction("federal.source_documents.i1040sf.section_0012", "Part I. Farm Income—Cash Method")])
    amount = fact(context, "custom_hire_machine_work_income", type="money", label="Custom hire (machine work) income", description="Income from custom farming or machine work, including amounts reported on Form 1099-MISC for custom farming work.")
    return value(amount, evidence=[embedded("Custom hire (machine work) income"), instruction("federal.source_documents.i1040sf.section_0012", "For example, if you receive a Form 1099-MISC for\ncustom farming work, include this amount on line 7.")])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_30", type="money", mode="user_entry")
def schedule_f_other_income_line_8(context):
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "cash":
        return no_value(evidence=[embedded("Other income, including federal and state gasoline or fuel tax credit or refund (see instructions) ."), instruction("federal.source_documents.i1040sf.section_0012", "Part I. Farm Income—Cash Method")])
    amount = fact(context, "other_income", type="money", label="Other farm income", description="Farm income not otherwise reportable on lines 1 through 7, such as bartering income, canceled debt, state gasoline or fuel tax refunds, and hedging gains or losses.")
    return value(amount, evidence=[embedded("Other income, including federal and state gasoline or fuel tax credit or refund (see instructions) ."), instruction("federal.source_documents.i1040sf.section_0012", "Enter on line 8 income not otherwise reportable on lines 1 through 7.")])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_31", type="money", mode="calculated", provides="gross_farm_income")
def schedule_f_gross_farm_income_line_9(context):
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    add_cite = embedded("Gross income. Add amounts in the right column (lines 1c, 2, 3b, 4b, 5a, 5c, 6b, 6d, 7, and 8). If you use the")
    accrual_cite = embedded("accrual method, enter the amount from Part III, line 50. See instructions .")
    if method == "accrual":
        line_50 = field(context, "federal.source_documents.f1040sf.page_2.field_18", type="money")
        if line_50 is None:
            return no_value(evidence=[accrual_cite])
        return value(line_50, evidence=[add_cite, accrual_cite])
    if method != "cash":
        return no_value(evidence=[add_cite])
    line_1c = field(context, "federal.source_documents.f1040sf.page_1.field_16", type="money", blank="zero")
    line_2 = field(context, "federal.source_documents.f1040sf.page_1.field_17", type="money", blank="zero")
    line_3b = field(context, "federal.source_documents.f1040sf.page_1.field_19", type="money", blank="zero")
    line_4b = field(context, "federal.source_documents.f1040sf.page_1.field_21", type="money", blank="zero")
    line_5a = field(context, "federal.source_documents.f1040sf.page_1.field_22", type="money", blank="zero")
    line_5c = field(context, "federal.source_documents.f1040sf.page_1.field_24", type="money", blank="zero")
    line_6b = field(context, "federal.source_documents.f1040sf.page_1.field_26", type="money", blank="zero")
    line_6d = field(context, "federal.source_documents.f1040sf.page_1.field_28", type="money", blank="zero")
    line_7 = field(context, "federal.source_documents.f1040sf.page_1.field_29", type="money", blank="zero")
    line_8 = field(context, "federal.source_documents.f1040sf.page_1.field_30", type="money", blank="zero")
    total = sum([line_1c, line_2, line_3b, line_4b, line_5a, line_5c, line_6b, line_6d, line_7, line_8])
    return value(total, evidence=[add_cite])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_32", type="money", mode="user_entry")
def schedule_f_car_and_truck_expenses_line_10(context):
    amount = fact(context, "car_and_truck_expenses", type="money", label="Car and truck expenses", description="Actual business expenses of operating your car or truck, or the standard mileage amount plus business parking fees and tolls.")
    return value(amount, evidence=[embedded("instructions). Also attach Form 4562"), instruction("federal.source_documents.i1040sf.section_0014", "You can deduct the actual expenses of operating your car or\ntruck or take the standard mileage rate.")])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_33", type="money", mode="user_entry")
def schedule_f_chemicals_expense_line_11(context):
    amount = fact(context, "chemicals_expense", type="money", label="Farm chemicals expense")
    return value(amount, evidence=[embedded("11 Chemicals 11")])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_34", type="money", mode="user_entry")
def schedule_f_conservation_expenses_line_12(context):
    amount = fact(context, "conservation_expenses", type="money", label="Deductible soil and water conservation expenses", description="Expenses consistent with an approved conservation or recovery plan; the deduction is limited to a percentage of your gross income from farming (excess carries forward).")
    ev = [embedded("12 Conservation expenses (see instructions) 12"), instruction("federal.source_documents.i1040sf.section_0015", "Deductible conservation expenses are generally those that are\npaid to conserve soil and water for land used in farming, to\nprevent erosion of land used for farming, or for endangered\nspecies recovery.")]
    if amount is None:
        return no_value(evidence=ev)
    gross_farm_income = field(context, "federal.source_documents.f1040sf.page_1.field_31", type="money")
    if gross_farm_income is not None:
        cap = round_cents(max(dollars(0), gross_farm_income) * 0.25)
        amount = min(max(dollars(0), amount), cap)
    return value(amount, evidence=ev)

@field_rule(target='federal.source_documents.f1040sf.page_1.field_35', type='money', mode='user_entry')
def schedule_f_custom_hire_machine_work_expense(context):
    expense = fact(context, 'custom_hire_machine_work_expense', type='money', label='13 Custom hire (machine work)')
    cite = [embedded('13 Custom hire (machine work)'), instruction('federal.source_documents.i1040sf.section_0016', 'Enter amounts paid for custom hire or machine work (the\nmachine operator furnished the equipment).')]
    if expense is None:
        return no_value(evidence=[embedded('13 Custom hire (machine work)'), instruction('federal.source_documents.i1040sf.section_0016', 'Enter amounts paid for custom hire or machine work (the\nmachine operator furnished the equipment).')])
    return value(expense, evidence=[embedded('13 Custom hire (machine work)'), instruction('federal.source_documents.i1040sf.section_0016', 'Enter amounts paid for custom hire or machine work (the\nmachine operator furnished the equipment).')])

@field_rule(target='federal.source_documents.f1040sf.page_1.field_36', type='money', mode='user_entry')
def schedule_f_depreciation_and_section_179_expense(context):
    expense = fact(context, 'depreciation_and_section_179_expense', type='money', label='14 Depreciation and section 179 expense (see instructions)')
    cite = [embedded('Depreciation and section 179 expense'), instruction('federal.source_documents.i1040sf.section_0017', 'You can deduct depreciation of buildings, improvements, cars\nand trucks, machinery, and other farm equipment of a permanent\nnature.')]
    if expense is None:
        return no_value(evidence=[embedded('Depreciation and section 179 expense'), instruction('federal.source_documents.i1040sf.section_0017', 'You can deduct depreciation of buildings, improvements, cars\nand trucks, machinery, and other farm equipment of a permanent\nnature.')])
    return value(expense, evidence=[embedded('Depreciation and section 179 expense'), instruction('federal.source_documents.i1040sf.section_0017', 'You can deduct depreciation of buildings, improvements, cars\nand trucks, machinery, and other farm equipment of a permanent\nnature.')])

@field_rule(target='federal.source_documents.f1040sf.page_1.field_37', type='money', mode='user_entry')
def schedule_f_employee_benefit_programs_expense(context):
    expense = fact(context, 'employee_benefit_programs_expense', type='money', label='15 Employee benefit programs other than on line 23')
    cite = [embedded('Employee benefit programs other than'), instruction('federal.source_documents.i1040sf.section_0018', 'Deduct contributions to employee benefit programs that aren’t\nan incidental part of a pension or profit-sharing plan included on\nline 23.')]
    if expense is None:
        return no_value(evidence=[embedded('Employee benefit programs other than'), instruction('federal.source_documents.i1040sf.section_0018', 'Deduct contributions to employee benefit programs that aren’t\nan incidental part of a pension or profit-sharing plan included on\nline 23.')])
    return value(expense, evidence=[embedded('Employee benefit programs other than'), instruction('federal.source_documents.i1040sf.section_0018', 'Deduct contributions to employee benefit programs that aren’t\nan incidental part of a pension or profit-sharing plan included on\nline 23.')])

@field_rule(target='federal.source_documents.f1040sf.page_1.field_38', type='money', mode='user_entry')
def schedule_f_feed_expense(context):
    expense = fact(context, 'feed_expense', type='money', label='16 Feed')
    cite = [embedded('16 Feed'), instruction('federal.source_documents.i1040sf.section_0019', 'If you use the cash method, you can’t deduct when paid the cost\nof feed your livestock will consume in a later year unless all of\nthe following apply.')]
    if expense is None:
        return no_value(evidence=[embedded('16 Feed'), instruction('federal.source_documents.i1040sf.section_0019', 'If you use the cash method, you can’t deduct when paid the cost\nof feed your livestock will consume in a later year unless all of\nthe following apply.')])
    return value(expense, evidence=[embedded('16 Feed'), instruction('federal.source_documents.i1040sf.section_0019', 'If you use the cash method, you can’t deduct when paid the cost\nof feed your livestock will consume in a later year unless all of\nthe following apply.')])

@field_rule(target='federal.source_documents.f1040sf.page_1.field_39', type='money', mode='user_entry')
def schedule_f_fertilizers_and_lime_expense(context):
    expense = fact(context, 'fertilizers_and_lime_expense', type='money', label='17 Fertilizers and lime')
    cite = [embedded('17 Fertilizers and lime')]
    if expense is None:
        return no_value(evidence=[embedded('17 Fertilizers and lime')])
    return value(expense, evidence=[embedded('17 Fertilizers and lime')])

@field_rule(target='federal.source_documents.f1040sf.page_1.field_40', type='money', mode='user_entry')
def schedule_f_freight_and_trucking_expense(context):
    expense = fact(context, 'freight_and_trucking_expense', type='money', label='18 Freight and trucking')
    cite = [embedded('18 Freight and trucking'), instruction('federal.source_documents.i1040sf.section_0020', 'Don’t include the cost of transportation incurred in purchasing\nlivestock held for resale as freight paid.')]
    if expense is None:
        return no_value(evidence=[embedded('18 Freight and trucking'), instruction('federal.source_documents.i1040sf.section_0020', 'Don’t include the cost of transportation incurred in purchasing\nlivestock held for resale as freight paid.')])
    return value(expense, evidence=[embedded('18 Freight and trucking'), instruction('federal.source_documents.i1040sf.section_0020', 'Don’t include the cost of transportation incurred in purchasing\nlivestock held for resale as freight paid.')])

@field_rule(target='federal.source_documents.f1040sf.page_1.field_41', type='money', mode='user_entry')
def schedule_f_gasoline_fuel_and_oil_expense(context):
    expense = fact(context, 'gasoline_fuel_and_oil_expense', type='money', label='19 Gasoline, fuel, and oil')
    cite = [embedded('19 Gasoline, fuel, and oil')]
    if expense is None:
        return no_value(evidence=[embedded('19 Gasoline, fuel, and oil')])
    return value(expense, evidence=[embedded('19 Gasoline, fuel, and oil')])

@field_rule(target='federal.source_documents.f1040sf.page_1.field_42', type='money', mode='user_entry')
def schedule_f_insurance_other_than_health_expense(context):
    expense = fact(context, 'insurance_other_than_health_expense', type='money', label='20 Insurance (other than health)')
    cite = [embedded('20 Insurance (other than health)'), instruction('federal.source_documents.i1040sf.section_0021', 'Deduct on this line premiums paid for farm business insurance.')]
    if expense is None:
        return no_value(evidence=[embedded('20 Insurance (other than health)'), instruction('federal.source_documents.i1040sf.section_0021', 'Deduct on this line premiums paid for farm business insurance.')])
    return value(expense, evidence=[embedded('20 Insurance (other than health)'), instruction('federal.source_documents.i1040sf.section_0021', 'Deduct on this line premiums paid for farm business insurance.')])

@field_rule(target='federal.source_documents.f1040sf.page_1.field_43', type='money', mode='user_entry')
def schedule_f_interest_mortgage_expense(context):
    expense = fact(context, 'interest_mortgage_expense', type='money', label='21 Interest (see instructions): a Mortgage (paid to banks, etc.)')
    cite = [embedded('a Mortgage (paid to banks, etc.)'), instruction('federal.source_documents.i1040sf.section_0022', 'enter on line 21a the\ninterest you paid for 2025 to banks or other financial institutions\nfor which you received a Form 1098 (or similar statement).')]
    if expense is None:
        return no_value(evidence=[embedded('a Mortgage (paid to banks, etc.)'), instruction('federal.source_documents.i1040sf.section_0022', 'enter on line 21a the\ninterest you paid for 2025 to banks or other financial institutions\nfor which you received a Form 1098 (or similar statement).')])
    return value(expense, evidence=[embedded('a Mortgage (paid to banks, etc.)'), instruction('federal.source_documents.i1040sf.section_0022', 'enter on line 21a the\ninterest you paid for 2025 to banks or other financial institutions\nfor which you received a Form 1098 (or similar statement).')])

@field_rule(target='federal.source_documents.f1040sf.page_1.field_44', type='money', mode='user_entry')
def schedule_f_interest_other_expense(context):
    expense = fact(context, 'interest_other_expense', type='money', label='21 Interest (see instructions): b Other')
    cite = [embedded('b Other'), instruction('federal.source_documents.i1040sf.section_0022', 'If you\ndidn’t receive a Form 1098, enter the interest on line 21b.')]
    if expense is None:
        return no_value(evidence=[embedded('b Other'), instruction('federal.source_documents.i1040sf.section_0022', 'If you\ndidn’t receive a Form 1098, enter the interest on line 21b.')])
    return value(expense, evidence=[embedded('b Other'), instruction('federal.source_documents.i1040sf.section_0022', 'If you\ndidn’t receive a Form 1098, enter the interest on line 21b.')])

@field_rule(target='federal.source_documents.f1040sf.page_1.field_45', type='money', mode='user_entry')
def schedule_f_labor_hired_expense(context):
    expense = fact(context, 'labor_hired_expense', type='money', label='22 Labor hired (less employment credits)')
    cite = [embedded('Labor hired (less employment credits)'), instruction('federal.source_documents.i1040sf.section_0023', 'Enter the amounts you paid for farm labor.')]
    if expense is None:
        return no_value(evidence=[embedded('Labor hired (less employment credits)'), instruction('federal.source_documents.i1040sf.section_0023', 'Enter the amounts you paid for farm labor.')])
    return value(expense, evidence=[embedded('Labor hired (less employment credits)'), instruction('federal.source_documents.i1040sf.section_0023', 'Enter the amounts you paid for farm labor.')])

@field_rule(target='federal.source_documents.f1040sf.page_1.field_46', type='money', mode='user_entry')
def schedule_f_pension_and_profit_sharing_plans_expense(context):
    expense = fact(context, 'pension_and_profit_sharing_plans_expense', type='money', label='23 Pension and profit-sharing plans')
    cite = [embedded('Pension and profit-sharing plans'), instruction('federal.source_documents.i1040sf.section_0024', 'Enter your deduction for contributions to employee pension,\nprofit-sharing, or annuity plans.')]
    if expense is None:
        return no_value(evidence=[embedded('Pension and profit-sharing plans'), instruction('federal.source_documents.i1040sf.section_0024', 'Enter your deduction for contributions to employee pension,\nprofit-sharing, or annuity plans.')])
    return value(expense, evidence=[embedded('Pension and profit-sharing plans'), instruction('federal.source_documents.i1040sf.section_0024', 'Enter your deduction for contributions to employee pension,\nprofit-sharing, or annuity plans.')])

@field_rule(target='federal.source_documents.f1040sf.page_1.field_47', type='money', mode='user_entry')
def schedule_f_rent_or_lease_vehicles_machinery_equipment_expense(context):
    expense = fact(context, 'rent_or_lease_vehicles_machinery_equipment_expense', type='money', label='24 Rent or lease (see instructions): a Vehicles, machinery, equipment')
    cite = [embedded('Vehicles, machinery, equipment'), instruction('federal.source_documents.i1040sf.section_0025', 'If you rented or leased vehicles, machinery, or equipment, enter\non line 24a the business portion of your rental cost.')]
    if expense is None:
        return no_value(evidence=[embedded('Vehicles, machinery, equipment'), instruction('federal.source_documents.i1040sf.section_0025', 'If you rented or leased vehicles, machinery, or equipment, enter\non line 24a the business portion of your rental cost.')])
    return value(expense, evidence=[embedded('Vehicles, machinery, equipment'), instruction('federal.source_documents.i1040sf.section_0025', 'If you rented or leased vehicles, machinery, or equipment, enter\non line 24a the business portion of your rental cost.')])

@field_rule(target='federal.source_documents.f1040sf.page_1.field_48', type='money', mode='user_entry')
def schedule_f_rent_or_lease_other_expense(context):
    expense = fact(context, 'rent_or_lease_other_expense', type='money', label='24 Rent or lease (see instructions): b Other (land, animals, etc.)')
    cite = [embedded('Other (land, animals, etc.)'), instruction('federal.source_documents.i1040sf.section_0025', 'Enter on line 24b amounts paid to rent or lease other property\nsuch as pasture or farmland.')]
    if expense is None:
        return no_value(evidence=[embedded('Other (land, animals, etc.)'), instruction('federal.source_documents.i1040sf.section_0025', 'Enter on line 24b amounts paid to rent or lease other property\nsuch as pasture or farmland.')])
    return value(expense, evidence=[embedded('Other (land, animals, etc.)'), instruction('federal.source_documents.i1040sf.section_0025', 'Enter on line 24b amounts paid to rent or lease other property\nsuch as pasture or farmland.')])

@field_rule(target='federal.source_documents.f1040sf.page_1.field_49', type='money', mode='user_entry')
def schedule_f_repairs_and_maintenance_expense(context):
    expense = fact(context, 'repairs_and_maintenance_expense', type='money', label='25 Repairs and maintenance')
    cite = [embedded('Repairs and maintenance'), instruction('federal.source_documents.i1040sf.section_0026', 'Enter amounts you paid for repairs and maintenance of farm\nbuildings, machinery, and equipment that are not payments for\nimprovements to the property.')]
    if expense is None:
        return no_value(evidence=[embedded('Repairs and maintenance'), instruction('federal.source_documents.i1040sf.section_0026', 'Enter amounts you paid for repairs and maintenance of farm\nbuildings, machinery, and equipment that are not payments for\nimprovements to the property.')])
    return value(expense, evidence=[embedded('Repairs and maintenance'), instruction('federal.source_documents.i1040sf.section_0026', 'Enter amounts you paid for repairs and maintenance of farm\nbuildings, machinery, and equipment that are not payments for\nimprovements to the property.')])

@field_rule(target='federal.source_documents.f1040sf.page_1.field_50', type='money', mode='user_entry')
def schedule_f_seeds_and_plants_expense(context):
    expense = fact(context, 'seeds_and_plants_expense', type='money', label='26 Seeds and plants')
    cite = [embedded('Seeds and plants')]
    if expense is None:
        return no_value(evidence=[embedded('Seeds and plants')])
    return value(expense, evidence=[embedded('Seeds and plants')])

@field_rule(target='federal.source_documents.f1040sf.page_1.field_51', type='money', mode='user_entry')
def schedule_f_storage_and_warehousing_expense(context):
    expense = fact(context, 'storage_and_warehousing_expense', type='money', label='27 Storage and warehousing')
    cite = [embedded('Storage and warehousing')]
    if expense is None:
        return no_value(evidence=[embedded('Storage and warehousing')])
    return value(expense, evidence=[embedded('Storage and warehousing')])

@field_rule(target='federal.source_documents.f1040sf.page_1.field_52', type='money', mode='user_entry')
def schedule_f_supplies_expense(context):
    expense = fact(context, 'supplies_expense', type='money', label='28 Supplies')
    cite = [embedded('Supplies')]
    if expense is None:
        return no_value(evidence=[embedded('Supplies')])
    return value(expense, evidence=[embedded('Supplies')])

@field_rule(target='federal.source_documents.f1040sf.page_1.field_53', type='money', mode='user_entry')
def schedule_f_taxes_expense(context):
    expense = fact(context, 'taxes_expense', type='money', label='29 Taxes')
    cite = [embedded('Taxes'), instruction('federal.source_documents.i1040sf.section_0027', 'You can deduct the following taxes on this line.')]
    if expense is None:
        return no_value(evidence=[embedded('Taxes'), instruction('federal.source_documents.i1040sf.section_0027', 'You can deduct the following taxes on this line.')])
    return value(expense, evidence=[embedded('Taxes'), instruction('federal.source_documents.i1040sf.section_0027', 'You can deduct the following taxes on this line.')])

@field_rule(target='federal.source_documents.f1040sf.page_1.field_54', type='money', mode='user_entry')
def schedule_f_utilities_expense(context):
    expense = fact(context, 'utilities_expense', type='money', label='30 Utilities')
    cite = [embedded('Utilities'), instruction('federal.source_documents.i1040sf.section_0028', 'Enter amounts you paid for gas, electricity, water, and other\nutilities for business use on the farm.')]
    if expense is None:
        return no_value(evidence=[embedded('Utilities'), instruction('federal.source_documents.i1040sf.section_0028', 'Enter amounts you paid for gas, electricity, water, and other\nutilities for business use on the farm.')])
    return value(expense, evidence=[embedded('Utilities'), instruction('federal.source_documents.i1040sf.section_0028', 'Enter amounts you paid for gas, electricity, water, and other\nutilities for business use on the farm.')])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_55", type="money", mode="user_entry")
def schedule_f_veterinary_breeding_and_medicine_expense(context):
    expense = fact(context, "veterinary_breeding_and_medicine_expense", type="money", label="31 Veterinary, breeding, and medicine")
    cite = embedded("Veterinary, breeding, and medicine")
    if expense is None:
        return no_value(evidence=[cite])
    return value(expense, evidence=[cite])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_56", type="text", mode="user_entry")
def schedule_f_other_expense_description_a(context):
    desc = fact(context, "other_expense_description.other_expense_a", type="text", label="32 Other expenses (specify): a")
    cite = embedded("Other expenses (specify):")
    if desc is None:
        return no_value(evidence=[cite])
    return value(desc, evidence=[cite])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_57", type="money", mode="user_entry")
def schedule_f_other_expense_amount_a(context):
    amount = fact(context, "other_expense_amount.other_expense_a", type="money", label="32a")
    cite = embedded("32a")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_58", type="text", mode="user_entry")
def schedule_f_other_expense_description_b(context):
    desc = fact(context, "other_expense_description.other_expense_b", type="text", label="32 Other expenses (specify): b")
    cite = embedded("Other expenses (specify):")
    if desc is None:
        return no_value(evidence=[cite])
    return value(desc, evidence=[cite])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_59", type="money", mode="user_entry")
def schedule_f_other_expense_amount_b(context):
    amount = fact(context, "other_expense_amount.other_expense_b", type="money", label="32b")
    cite = embedded("32b")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_60", type="text", mode="user_entry")
def schedule_f_other_expense_description_c(context):
    desc = fact(context, "other_expense_description.occurrence_3", type="text", label="32 Other expenses (specify): c")
    cite = embedded("Other expenses (specify):")
    if desc is None:
        return no_value(evidence=[cite])
    return value(desc, evidence=[cite])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_61", type="money", mode="user_entry")
def schedule_f_other_expense_amount_c(context):
    amount = fact(context, "other_expense_amount.occurrence_3", type="money", label="32c")
    cite = embedded("32c")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_62", type="text", mode="user_entry")
def schedule_f_other_expense_description_d(context):
    desc = fact(context, "other_expense_description.occurrence_4", type="text", label="32 Other expenses (specify): d")
    cite = embedded("Other expenses (specify):")
    if desc is None:
        return no_value(evidence=[cite])
    return value(desc, evidence=[cite])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_63", type="money", mode="user_entry")
def schedule_f_other_expense_amount_d(context):
    amount = fact(context, "other_expense_amount.occurrence_4", type="money", label="32d")
    cite = embedded("32d")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_64", type="text", mode="user_entry")
def schedule_f_other_expense_description_e(context):
    desc = fact(context, "other_expense_description.occurrence_5", type="text", label="32 Other expenses (specify): e")
    cite = embedded("Other expenses (specify):")
    if desc is None:
        return no_value(evidence=[cite])
    return value(desc, evidence=[cite])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_65", type="money", mode="user_entry")
def schedule_f_other_expense_amount_e(context):
    amount = fact(context, "other_expense_amount.occurrence_5", type="money", label="32e")
    cite = embedded("32e")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_66", type="text", mode="user_entry")
def schedule_f_other_expense_description_f(context):
    desc = fact(context, "other_expense_description.occurrence_6", type="text", label="32 Other expenses (specify): f")
    cite = embedded("Other expenses (specify):")
    if desc is None:
        return no_value(evidence=[cite])
    return value(desc, evidence=[cite])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_67", type="money", mode="user_entry")
def schedule_f_other_expense_amount_f(context):
    amount = fact(context, "other_expense_amount.occurrence_6", type="money", label="32f")
    cite = embedded("32f")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_68", type="money", mode="calculated", provides="total_expenses")
def schedule_f_total_expenses_line_33(context):
    form_cite = embedded("Total expenses. Add lines 10 through 32f. If line 32f is negative, see instructions")
    neg_cite = instruction("federal.source_documents.i1040sf.section_0030", "If line 32f is a negative amount, subtract it from the total of lines")
    line_10 = field(context, "federal.source_documents.f1040sf.page_1.field_32", type="money", blank="zero")
    line_11 = field(context, "federal.source_documents.f1040sf.page_1.field_33", type="money", blank="zero")
    line_12 = field(context, "federal.source_documents.f1040sf.page_1.field_34", type="money", blank="zero")
    line_13 = field(context, "federal.source_documents.f1040sf.page_1.field_35", type="money", blank="zero")
    line_14 = field(context, "federal.source_documents.f1040sf.page_1.field_36", type="money", blank="zero")
    line_15 = field(context, "federal.source_documents.f1040sf.page_1.field_37", type="money", blank="zero")
    line_16 = field(context, "federal.source_documents.f1040sf.page_1.field_38", type="money", blank="zero")
    line_17 = field(context, "federal.source_documents.f1040sf.page_1.field_39", type="money", blank="zero")
    line_18 = field(context, "federal.source_documents.f1040sf.page_1.field_40", type="money", blank="zero")
    line_19 = field(context, "federal.source_documents.f1040sf.page_1.field_41", type="money", blank="zero")
    line_20 = field(context, "federal.source_documents.f1040sf.page_1.field_42", type="money", blank="zero")
    line_21a = field(context, "federal.source_documents.f1040sf.page_1.field_43", type="money", blank="zero")
    line_21b = field(context, "federal.source_documents.f1040sf.page_1.field_44", type="money", blank="zero")
    line_22 = field(context, "federal.source_documents.f1040sf.page_1.field_45", type="money", blank="zero")
    line_23 = field(context, "federal.source_documents.f1040sf.page_1.field_46", type="money", blank="zero")
    line_24a = field(context, "federal.source_documents.f1040sf.page_1.field_47", type="money", blank="zero")
    line_24b = field(context, "federal.source_documents.f1040sf.page_1.field_48", type="money", blank="zero")
    line_25 = field(context, "federal.source_documents.f1040sf.page_1.field_49", type="money", blank="zero")
    line_26 = field(context, "federal.source_documents.f1040sf.page_1.field_50", type="money", blank="zero")
    line_27 = field(context, "federal.source_documents.f1040sf.page_1.field_51", type="money", blank="zero")
    line_28 = field(context, "federal.source_documents.f1040sf.page_1.field_52", type="money", blank="zero")
    line_29 = field(context, "federal.source_documents.f1040sf.page_1.field_53", type="money", blank="zero")
    line_30 = field(context, "federal.source_documents.f1040sf.page_1.field_54", type="money", blank="zero")
    line_31 = field(context, "federal.source_documents.f1040sf.page_1.field_55", type="money", blank="zero")
    line_32a = field(context, "federal.source_documents.f1040sf.page_1.field_57", type="money", blank="zero")
    line_32b = field(context, "federal.source_documents.f1040sf.page_1.field_59", type="money", blank="zero")
    line_32c = field(context, "federal.source_documents.f1040sf.page_1.field_61", type="money", blank="zero")
    line_32d = field(context, "federal.source_documents.f1040sf.page_1.field_63", type="money", blank="zero")
    line_32e = field(context, "federal.source_documents.f1040sf.page_1.field_65", type="money", blank="zero")
    line_32f = field(context, "federal.source_documents.f1040sf.page_1.field_67", type="money", blank="zero")
    total = sum([line_10, line_11, line_12, line_13, line_14, line_15, line_16, line_17, line_18, line_19, line_20, line_21a, line_21b, line_22, line_23, line_24a, line_24b, line_25, line_26, line_27, line_28, line_29, line_30, line_31, line_32a, line_32b, line_32c, line_32d, line_32e, line_32f])
    return value(total, evidence=[form_cite, neg_cite])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_69", type="money", mode="calculated", provides="net_farm_profit_or_loss")
def schedule_f_net_farm_profit_or_loss_line_34(context):
    form_cite = embedded("Net farm profit or (loss). Subtract line 33 from line 9")
    inst_cite = instruction("federal.source_documents.i1040sf.section_0031", "subtract line 33 from line 9.")
    raw_9 = field(context, "federal.source_documents.f1040sf.page_1.field_31", type="money")
    raw_33 = field(context, "federal.source_documents.f1040sf.page_1.field_68", type="money")
    if raw_9 is None and raw_33 is None:
        return no_value(evidence=[form_cite])
    line_9 = raw_9 if raw_9 is not None else dollars(0)
    line_33 = raw_33 if raw_33 is not None else dollars(0)
    tentative = line_9 - line_33
    if tentative < dollars(0):
        mat_part = choice(
            context,
            "material_participation",
            label="Did you materially participate in the operation of this business during 2025?",
            options={"no": "No", "yes": "Yes"},
        )
        not_at_risk = field(context, "federal.source_documents.f1040sf.page_1.field_71", type="choice")
        if not_at_risk != "some_not_at_risk" and mat_part == "yes":
            return value(tentative, evidence=[form_cite, inst_cite])
        allowable = tentative
        if not_at_risk == "some_not_at_risk":
            f6198 = fact(
                context,
                "schedule_f_allowable_loss_form_6198",
                type="money",
                label="Allowable farming loss after Form 6198 at-risk limitation (enter as negative or 0)",
            )
            if f6198 is not None:
                allowable = max(tentative, min(dollars(0), -abs(f6198)))
        if mat_part == "no" and allowable < dollars(0):
            pal = fact(
                context,
                "schedule_f_allowable_passive_loss_form_8582",
                type="money",
                label="Allowable passive farming loss for this activity after Form 8582 limitation (enter as negative or 0)",
            )
            if pal is not None:
                allowable = max(allowable, min(dollars(0), -abs(pal)))
        return value(allowable, evidence=[form_cite, inst_cite])
    if tentative > dollars(0):
        has_prior_pal = fact(
            context,
            "schedule_f_has_prior_year_unallowed_pal",
            type="boolean",
            label="Do you have prior-year unallowed passive activity losses for this farming activity allowed this year on Form 8582?",
        )
        if has_prior_pal:
            prior_pal = fact(
                context,
                "schedule_f_allowed_prior_year_pal_amount",
                type="money",
                label="Prior-year unallowed passive activity loss allowed this year for this farming activity (Form 8582)",
            ) or dollars(0)
            return value(tentative - abs(prior_pal), evidence=[form_cite, inst_cite])
    return value(tentative, evidence=[form_cite, inst_cite])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_70", type="choice", mode="choice")
def schedule_f_investment_all_at_risk(context):
    form_cite = embedded("All investment is at risk.")
    inst_cite = instruction("federal.source_documents.i1040sf.section_0033", "check box 36a.")
    raw_9 = field(context, "federal.source_documents.f1040sf.page_1.field_31", type="money")
    raw_33 = field(context, "federal.source_documents.f1040sf.page_1.field_68", type="money")
    if raw_9 is None and raw_33 is None:
        return no_value(evidence=[form_cite, inst_cite])
    l9 = raw_9 if raw_9 is not None else dollars(0)
    l33 = raw_33 if raw_33 is not None else dollars(0)
    if l9 >= l33:
        return no_value(evidence=[form_cite, inst_cite])
    risk = choice(context, "investment_at_risk", label="Is all of your investment in this farming activity at risk?", options={"all_at_risk": "All investment is at risk", "some_not_at_risk": "Some investment is not at risk"})
    if risk == "all_at_risk":
        return value("all_at_risk", evidence=[form_cite, inst_cite])
    return no_value(evidence=[form_cite, inst_cite])

@field_rule(target="federal.source_documents.f1040sf.page_1.field_71", type="choice", mode="choice")
def schedule_f_investment_some_not_at_risk(context):
    form_cite = embedded("Some investment is not at risk.")
    inst_cite = instruction("federal.source_documents.i1040sf.section_0033", "Check box 36b if you have amounts invested in this activity for")
    raw_9 = field(context, "federal.source_documents.f1040sf.page_1.field_31", type="money")
    raw_33 = field(context, "federal.source_documents.f1040sf.page_1.field_68", type="money")
    if raw_9 is None and raw_33 is None:
        return no_value(evidence=[form_cite, inst_cite])
    l9 = raw_9 if raw_9 is not None else dollars(0)
    l33 = raw_33 if raw_33 is not None else dollars(0)
    if l9 >= l33:
        return no_value(evidence=[form_cite, inst_cite])
    risk = choice(context, "investment_at_risk", label="Is all of your investment in this farming activity at risk?", options={"all_at_risk": "All investment is at risk", "some_not_at_risk": "Some investment is not at risk"})
    if risk == "some_not_at_risk":
        return value("some_not_at_risk", evidence=[form_cite, inst_cite])
    return no_value(evidence=[form_cite, inst_cite])

@field_rule(target="federal.source_documents.f1040sf.page_2.field_1", type="money", mode="user_entry")
def schedule_f_accrual_sales_livestock_produce_line_37(context):
    cite = embedded("Sales of livestock, produce, grains, and other products (see instructions)")
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "accrual":
        return no_value(evidence=[cite])
    amount = fact(context, "accrual_sales_livestock_produce_grains_products", type="money", label="Sales of livestock, produce, grains, and other products (accrual method)", description="Accrual-method sales of livestock, produce, grains, and other farm products for the year.")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(target="federal.source_documents.f1040sf.page_2.field_2", type="money", mode="user_entry")
def schedule_f_accrual_cooperative_distributions_total_line_38a(context):
    cite = embedded("Cooperative distributions (Form(s) 1099-PATR)")
    inst = instruction("federal.source_documents.i1040sf.section_0035", "See the instructions for lines 3a through 5c, earlier.")
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "accrual":
        return no_value(evidence=[cite, inst])
    amount = fact(context, "accrual_cooperative_distributions_total", type="money", label="Total cooperative distributions (Form(s) 1099-PATR), accrual method", description="Total distributions from cooperatives, including patronage dividends, nonpatronage distributions, per-unit retain allocations, and redemptions.")
    if amount is None:
        return no_value(evidence=[cite, inst])
    return value(amount, evidence=[cite, inst, instruction("federal.source_documents.i1040sf.section_0012", "On line 3a, show your total distributions from cooperatives.")])

@field_rule(target="federal.source_documents.f1040sf.page_2.field_3", type="money", mode="user_entry")
def schedule_f_accrual_cooperative_distributions_taxable_line_38b(context):
    cite = embedded("38b Taxable amount 38b")
    inst = instruction("federal.source_documents.i1040sf.section_0035", "See the instructions for lines 3a through 5c, earlier.")
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "accrual":
        return no_value(evidence=[cite, inst])
    amount = fact(context, "accrual_cooperative_distributions_taxable", type="money", label="Taxable amount of cooperative distributions, accrual method", description="Exclude patronage dividends from buying personal or family items, capital assets, or depreciable assets.")
    if amount is None:
        return no_value(evidence=[cite, inst])
    return value(amount, evidence=[cite, inst, instruction("federal.source_documents.i1040sf.section_0012", "Don’t include as income on line 3b patronage dividends from buying personal or family items, capital assets, or depreciable assets.")])

@field_rule(target="federal.source_documents.f1040sf.page_2.field_4", type="money", mode="user_entry")
def schedule_f_accrual_agricultural_program_payments_total_line_39a(context):
    cite = embedded("Agricultural program payments")
    inst = instruction("federal.source_documents.i1040sf.section_0035", "See the instructions for lines 3a through 5c, earlier.")
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "accrual":
        return no_value(evidence=[cite, inst])
    amount = fact(context, "accrual_agricultural_program_payments_total", type="money", label="Total government agricultural program payments, accrual method", description="Usually reported on Form 1099-G or CCC-1099-G.")
    if amount is None:
        return no_value(evidence=[cite, inst])
    return value(amount, evidence=[cite, inst, instruction("federal.source_documents.i1040sf.section_0012", "Enter on line 4a the total of the government agricultural program payments that you received.")])

@field_rule(target="federal.source_documents.f1040sf.page_2.field_5", type="money", mode="user_entry")
def schedule_f_accrual_agricultural_program_payments_taxable_line_39b(context):
    cite = embedded("39b Taxable amount 39b")
    inst = instruction("federal.source_documents.i1040sf.section_0035", "See the instructions for lines 3a through 5c, earlier.")
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "accrual":
        return no_value(evidence=[cite, inst])
    amount = fact(context, "accrual_agricultural_program_payments_taxable", type="money", label="Taxable amount of agricultural program payments, accrual method", description="Only the taxable amount; e.g., exclude CCC market gain if you elected to report CCC loan proceeds as income.")
    if amount is None:
        return no_value(evidence=[cite, inst])
    return value(amount, evidence=[cite, inst, instruction("federal.source_documents.i1040sf.section_0012", "On line 4b, report only the taxable amount.")])

@field_rule(target="federal.source_documents.f1040sf.page_2.field_6", type="money", mode="user_entry")
def schedule_f_accrual_ccc_loans_reported_under_election_line_40a(context):
    cite = embedded("CCC loans reported under election")
    inst = instruction("federal.source_documents.i1040sf.section_0035", "See the instructions for lines 3a through 5c, earlier.")
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "accrual":
        return no_value(evidence=[cite, inst])
    amount = fact(context, "accrual_ccc_loans_reported_under_election", type="money", label="CCC loan proceeds reported under election (accrual method)", description="If you elected (this year or a prior year) to report Commodity Credit Corporation loan proceeds as income, the loan proceeds you received in 2025.")
    if amount is None:
        return no_value(evidence=[cite, inst])
    return value(amount, evidence=[cite, inst, instruction("federal.source_documents.i1040sf.section_0012", "If you make this election\n(or made the election in a prior year), report loan proceeds you\nreceived in 2025 on line 5a.")])

@field_rule(target="federal.source_documents.f1040sf.page_2.field_7", type="money", mode="user_entry")
def schedule_f_accrual_ccc_loans_forfeited_total_line_40b(context):
    cite = embedded("CCC loans forfeited")
    inst = instruction("federal.source_documents.i1040sf.section_0035", "See the instructions for lines 3a through 5c, earlier.")
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "accrual":
        return no_value(evidence=[cite, inst])
    amount = fact(context, "accrual_ccc_loans_forfeited_total", type="money", label="Total CCC loans forfeited (accrual method)", description="Full amount of CCC loans forfeited, even if you reported the loan proceeds as income. May be reported on Form 1099-A.")
    if amount is None:
        return no_value(evidence=[cite, inst])
    return value(amount, evidence=[cite, inst, instruction("federal.source_documents.i1040sf.section_0012", "Include the full amount forfeited on\nline 5b, even if you reported the loan proceeds as income.")])

@field_rule(target="federal.source_documents.f1040sf.page_2.field_8", type="money", mode="user_entry")
def schedule_f_accrual_ccc_loans_forfeited_taxable_line_40c(context):
    cite = embedded("40c Taxable amount 40c")
    inst = instruction("federal.source_documents.i1040sf.section_0035", "See the instructions for lines 3a through 5c, earlier.")
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "accrual":
        return no_value(evidence=[cite, inst])
    amount = fact(context, "accrual_ccc_loans_forfeited_taxable", type="money", label="Taxable amount of forfeited CCC loans (accrual method)", description="If you didn't elect to report CCC loan proceeds as income, the forfeited amount. If you did elect, generally none unless the amount forfeited differs from your basis in the commodity.")
    if amount is None:
        return no_value(evidence=[cite, inst])
    return value(amount, evidence=[cite, inst, instruction("federal.source_documents.i1040sf.section_0012", "If you didn’t elect to report the loan proceeds as income, also\ninclude the forfeited amount on line 5c.")])

@field_rule(target="federal.source_documents.f1040sf.page_2.field_9", type="money", mode="user_entry")
def schedule_f_accrual_crop_insurance_proceeds_line_41(context):
    cite = embedded("Crop insurance proceeds")
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "accrual":
        return no_value(evidence=[cite])
    amount = fact(context, "accrual_crop_insurance_proceeds", type="money", label="Crop insurance proceeds (accrual method)", description="Crop insurance proceeds, including federal crop disaster payments, included in income for the year under the accrual method.")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(target="federal.source_documents.f1040sf.page_2.field_10", type="money", mode="user_entry")
def schedule_f_accrual_custom_hire_income_line_42(context):
    cite = embedded("Custom hire (machine work) income")
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "accrual":
        return no_value(evidence=[cite])
    amount = fact(context, "accrual_custom_hire_machine_work_income", type="money", label="Custom hire (machine work) income (accrual method)", description="Income from custom farming or machine work for the year under the accrual method.")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(target="federal.source_documents.f1040sf.page_2.field_11", type="money", mode="user_entry")
def schedule_f_accrual_other_income_line_43(context):
    cite = embedded("Other income (see instructions)")
    inst = instruction("federal.source_documents.i1040sf.section_0036", "See Line 8, earlier.")
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "accrual":
        return no_value(evidence=[cite, inst])
    amount = fact(context, "accrual_other_income", type="money", label="Other farm income (accrual method)", description="Farm income not otherwise reportable on lines 37 through 42, such as bartering income, canceled debt, state gasoline or fuel tax refunds, and hedging gains or losses.")
    if amount is None:
        return no_value(evidence=[cite, inst])
    return value(amount, evidence=[cite, inst, instruction("federal.source_documents.i1040sf.section_0012", "Enter on line 8 income not otherwise reportable on lines 1")])

@field_rule(target="federal.source_documents.f1040sf.page_2.field_12", type="money", mode="calculated", provides="accrual_income_subtotal")
def schedule_f_accrual_income_subtotal_line_44(context):
    cite = embedded("Add amounts in the right column for lines 37 through 43 (lines 37, 38b, 39b, 40a, 40c, 41, 42, and 43)")
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "accrual":
        return no_value(evidence=[cite])
    line_37 = field(context, "federal.source_documents.f1040sf.page_2.field_1", type="money", blank="zero")
    line_38b = field(context, "federal.source_documents.f1040sf.page_2.field_3", type="money", blank="zero")
    line_39b = field(context, "federal.source_documents.f1040sf.page_2.field_5", type="money", blank="zero")
    line_40a = field(context, "federal.source_documents.f1040sf.page_2.field_6", type="money", blank="zero")
    line_40c = field(context, "federal.source_documents.f1040sf.page_2.field_8", type="money", blank="zero")
    line_41 = field(context, "federal.source_documents.f1040sf.page_2.field_9", type="money", blank="zero")
    line_42 = field(context, "federal.source_documents.f1040sf.page_2.field_10", type="money", blank="zero")
    line_43 = field(context, "federal.source_documents.f1040sf.page_2.field_11", type="money", blank="zero")
    total = sum([line_37, line_38b, line_39b, line_40a, line_40c, line_41, line_42, line_43])
    return value(total, evidence=[cite])

@field_rule(target="federal.source_documents.f1040sf.page_2.field_13", type="money", mode="user_entry")
def schedule_f_accrual_beginning_inventory_line_45(context):
    cite = embedded("Inventory of livestock, produce, grains, and other products at beginning of the year. Do")
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "accrual":
        return no_value(evidence=[cite])
    amount = fact(context, "accrual_beginning_inventory", type="money", label="Inventory of livestock, produce, grains, and other products at beginning of year", description="Do not include sales reported on Form 4797.")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite, embedded("not include sales reported on Form 4797")])

@field_rule(target="federal.source_documents.f1040sf.page_2.field_14", type="money", mode="user_entry")
def schedule_f_accrual_cost_purchased_line_46(context):
    cite = embedded("Cost of livestock, produce, grains, and other products purchased during the year")
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "accrual":
        return no_value(evidence=[cite])
    amount = fact(context, "accrual_cost_purchased_livestock_produce_during_year", type="money", label="Cost of livestock, produce, grains, and other products purchased during the year")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(target="federal.source_documents.f1040sf.page_2.field_15", type="money", mode="calculated", provides="accrual_cost_of_goods_available_for_sale")
def schedule_f_accrual_goods_available_line_47(context):
    cite = embedded("Add lines 45 and 46")
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "accrual":
        return no_value(evidence=[cite])
    line_45 = field(context, "federal.source_documents.f1040sf.page_2.field_13", type="money", blank="zero")
    line_46 = field(context, "federal.source_documents.f1040sf.page_2.field_14", type="money", blank="zero")
    return value(line_45 + line_46, evidence=[cite])

@field_rule(target="federal.source_documents.f1040sf.page_2.field_16", type="money", mode="user_entry")
def schedule_f_accrual_ending_inventory_line_48(context):
    cite = embedded("Inventory of livestock, produce, grains, and other products at end of year")
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "accrual":
        return no_value(evidence=[cite])
    amount = fact(context, "accrual_ending_inventory", type="money", label="Inventory of livestock, produce, grains, and other products at end of year", description="Value of your ending inventory of livestock, produce, grains, and other products under the accrual method.")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])

@field_rule(target="federal.source_documents.f1040sf.page_2.field_17", type="money", mode="calculated", provides="accrual_cost_of_goods_sold")
def schedule_f_accrual_cost_of_goods_sold_line_49(context):
    cite = embedded("Cost of livestock, produce, grains, and other products sold. Subtract line 48 from line 47*")
    foot = embedded("subtract line 47 from line 48. Enter the result on line 49. Add lines 44 and 49. Enter the total on line 50 and on Part I, line 9.")
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "accrual":
        return no_value(evidence=[cite])
    line_47 = field(context, "federal.source_documents.f1040sf.page_2.field_15", type="money", blank="zero")
    line_48 = field(context, "federal.source_documents.f1040sf.page_2.field_16", type="money", blank="zero")
    if line_48 > line_47:
        uses_ulp_or_fp = fact(
            context,
            "uses_unit_livestock_or_farm_price_inventory_method",
            type="boolean",
            label="Do you use the unit-livestock-price method or the farm-price method of valuing inventory?",
        )
        if uses_ulp_or_fp:
            return value(line_48 - line_47, evidence=[cite, foot])
    return value(line_47 - line_48, evidence=[cite])

@field_rule(target="federal.source_documents.f1040sf.page_2.field_18", type="money", mode="calculated", provides="accrual_gross_income")
def schedule_f_accrual_gross_income_line_50(context):
    cite = embedded("Gross income. Subtract line 49 from line 44. Enter the result here and on Part I, line 9")
    foot = embedded("subtract line 47 from line 48. Enter the result on line 49. Add lines 44 and 49. Enter the total on line 50 and on Part I, line 9.")
    method = choice(context, "federal.schedulef.accounting_method", label="Accounting method", options={"cash": "Cash", "accrual": "Accrual"})
    if method != "accrual":
        return no_value(evidence=[cite])
    line_44 = field(context, "federal.source_documents.f1040sf.page_2.field_12", type="money", blank="zero")
    line_47 = field(context, "federal.source_documents.f1040sf.page_2.field_15", type="money", blank="zero")
    line_48 = field(context, "federal.source_documents.f1040sf.page_2.field_16", type="money", blank="zero")
    line_49 = field(context, "federal.source_documents.f1040sf.page_2.field_17", type="money", blank="zero")
    if line_48 > line_47:
        uses_ulp_or_fp = fact(
            context,
            "uses_unit_livestock_or_farm_price_inventory_method",
            type="boolean",
            label="Do you use the unit-livestock-price method or the farm-price method of valuing inventory?",
        )
        if uses_ulp_or_fp:
            return value(line_44 + line_49, evidence=[cite, foot])
    return value(line_44 - line_49, evidence=[cite])
