@field_rule(target="md.source_documents.2025_form_502tp.page_1.field_1", type="text", mode="user_entry")
def page_1_taxpayer_first_name(context):
    first_name = fact(context, "taxpayer_first_name", type="text", label="Your First Name")
    if first_name is None:
        return no_value(evidence=[embedded("First Name")])
    return value(first_name, evidence=[embedded("First Name")])

@field_rule(target="md.source_documents.2025_form_502tp.page_1.field_2", type="text", mode="user_entry")
def page_1_taxpayer_middle_initial(context):
    mi = fact(context, "taxpayer_middle_initial", type="text", label="MI")
    if mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="md.source_documents.2025_form_502tp.page_1.field_3", type="text", mode="user_entry")
def page_1_taxpayer_last_name(context):
    last_name = fact(context, "taxpayer_last_name", type="text", label="Your Last Name")
    if last_name is None:
        return no_value(evidence=[embedded("Last Name")])
    return value(last_name, evidence=[embedded("Last Name")])

@field_rule(target="md.source_documents.2025_form_502tp.page_1.field_4", type="text", mode="user_entry")
def page_1_taxpayer_ssn(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Taxpayer Identification Number")
    if ssn is None:
        return no_value(evidence=[embedded("Social Security Number")])
    return value(ssn, evidence=[embedded("Social Security Number")])

@field_rule(target="md.source_documents.2025_form_502tp.page_1.field_5", type="text", mode="user_entry")
def page_1_spouse_first_name(context):
    spouse_first = fact(context, "spouse_first_name", type="text", label="Spouse's First Name")
    if spouse_first is None:
        return no_value(evidence=[embedded("Spouse's First Name")])
    return value(spouse_first, evidence=[embedded("Spouse's First Name")])

@field_rule(target="md.source_documents.2025_form_502tp.page_1.field_6", type="text", mode="user_entry")
def page_1_spouse_middle_initial(context):
    mi = fact(context, "spouse_middle_initial", type="text", label="MI")
    if mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="md.source_documents.2025_form_502tp.page_1.field_7", type="text", mode="user_entry")
def page_1_spouse_last_name(context):
    last_name = fact(context, "spouse_last_name", type="text", label="Spouse's Last Name")
    if last_name is None:
        return no_value(evidence=[embedded("Last Name")])
    return value(last_name, evidence=[embedded("Last Name")])

@field_rule(target="md.source_documents.2025_form_502tp.page_1.field_8", type="text", mode="user_entry")
def page_1_spouse_ssn(context):
    ssn = fact(context, "spouse_ssn", type="text", label="Spouse's Social Security Number")
    if ssn is None:
        return no_value(evidence=[embedded("Social Security Number")])
    return value(ssn, evidence=[embedded("Social Security Number")])

@field_rule(target="md.source_documents.2025_form_502tp.page_1.field_9", type="money", mode="user_entry")
def page_1_depletion(context):
    val = fact(context, "depletion", type="money", label="Depletion")
    if val is None:
        return no_value(evidence=[embedded("a. Depletion")])
    return value(val, evidence=[embedded("a. Depletion")])

@field_rule(target="md.source_documents.2025_form_502tp.page_1.field_10", type="money", mode="user_entry")
def page_1_depreciation_pre_1987(context):
    val = fact(context, "depreciation_pre_1987", type="money", label="Depreciation (pre-1987 Rules)")
    if val is None:
        return no_value(evidence=[embedded("b. Depreciation (pre-1987 Rules)")])
    return value(val, evidence=[embedded("b. Depreciation (pre-1987 Rules)")])

@field_rule(target="md.source_documents.2025_form_502tp.page_1.field_11", type="money", mode="user_entry")
def page_1_intangible_drilling_costs(context):
    val = fact(context, "intangible_drilling_costs", type="money", label="Intangible drilling costs")
    if val is None:
        return no_value(evidence=[embedded("c. Intangible drilling costs")])
    return value(val, evidence=[embedded("c. Intangible drilling costs")])

@field_rule(target="md.source_documents.2025_form_502tp.page_1.field_12", type="money", mode="user_entry")
def page_1_exclusion_gains_sale_small_business_stock(context):
    val = fact(
        context,
        "exclusion_gains_sale_small_business_stock",
        type="money",
        label="Exclusion for gains on sale of certain small business stock",
    )
    if val is None:
        return no_value(evidence=[embedded("d. Exclusion for gains on sale of certain small business stock")])
    return value(val, evidence=[embedded("d. Exclusion for gains on sale of certain small business stock")])

@field_rule(
    target="md.source_documents.2025_form_502tp.page_1.field_13",
    type="money",
    mode="calculated",
    provides="total_tax_preference_items",
)
def page_1_total_tax_preference_items(context):
    line_1a = field(context, "md.source_documents.2025_form_502tp.page_1.field_9", type="money", blank="zero")
    line_1b = field(context, "md.source_documents.2025_form_502tp.page_1.field_10", type="money", blank="zero")
    line_1c = field(context, "md.source_documents.2025_form_502tp.page_1.field_11", type="money", blank="zero")
    line_1d = field(context, "md.source_documents.2025_form_502tp.page_1.field_12", type="money", blank="zero")
    total = line_1a + line_1b + line_1c + line_1d
    return value(total, evidence=[embedded("2. Total tax preference items (Add lines 1a through 1d.)")])

@field_rule(
    target="md.source_documents.2025_form_502tp.page_1.field_14",
    type="money",
    mode="calculated",
    provides="tax_preference_exclusion",
)
def page_1_tax_preference_exclusion(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "dependent_taxpayer": "Dependent taxpayer",
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        },
    )
    ev = embedded("3. Exclusion. Enter $10,000 ($20,000 for a joint return.)")
    if status == "married_filing_jointly":
        return value(dollars(20000), evidence=[ev])
    return value(dollars(10000), evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_502tp.page_1.field_15",
    type="money",
    mode="calculated",
    provides="tax_preference_items_less_exclusion",
)
def page_1_tax_preference_items_less_exclusion(context):
    line_2 = field(context, "md.source_documents.2025_form_502tp.page_1.field_13", type="money", blank="zero")
    line_3 = field(context, "md.source_documents.2025_form_502tp.page_1.field_14", type="money", blank="zero")
    ev = embedded("4. Subtract line 3 from line 2 (If less than zero (0) enter zero (0).)")
    diff = line_2 - line_3
    if diff < dollars(0):
        return value(dollars(0), evidence=[ev])
    return value(diff, evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_502tp.page_1.field_16",
    type="money",
    mode="calculated",
    provides="taxable_tax_preference_items",
)
def page_1_taxable_tax_preference_items(context):
    line_4 = field(context, "md.source_documents.2025_form_502tp.page_1.field_15", type="money", blank="zero")
    ev = embedded("5. Taxable tax preference items. Multiply line 4 by 50% (.50). Enter this amount on line 5")
    result = round_dollars(line_4 * 0.50)
    return value(result, evidence=[ev])
