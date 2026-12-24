@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_1",
    type="text",
    mode="copied",
)
def schedule_faf_taxpayer_name(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name as shown on Massachusetts tax return",
    )
    return value(name, evidence=[embedded("Name as shown on Massachusetts tax return")])


@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_2",
    type="text",
    mode="copied",
)
def schedule_faf_taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security number(s)",
    )
    return value(ssn, evidence=[embedded("Social Security number(s)")])


@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_3",
    type="text",
    mode="user_entry",
)
def schedule_faf_business_address_street(context):
    street = fact(
        context,
        "business_address_street",
        type="text",
        label="Address (do not enter PO box)",
    )
    return value(street, evidence=[embedded("Address (do not enter PO box)")])


@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_4",
    type="text",
    mode="user_entry",
)
def schedule_faf_business_address_city(context):
    city = fact(
        context,
        "business_address_city",
        type="text",
        label="City/Town",
    )
    return value(city, evidence=[embedded("City/Town")])


@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_5",
    type="text",
    mode="user_entry",
)
def schedule_faf_business_address_state(context):
    state = fact(
        context,
        "business_address_state",
        type="text",
        label="State",
    )
    return value(state, evidence=[embedded("State")])

@field_rule(target='ma.source_documents.2025_schedule_faf.page_1.field_6', type='text', mode='user_entry')
def schedule_faf_business_address_zip(context):
    zip_code = fact(context, 'business_address_zip', type='text', label='Zip')
    return value(zip_code, evidence=[embedded('Zip')])

@field_rule(target='ma.source_documents.2025_schedule_faf.page_1.field_7', type='choice', mode='choice')
def schedule_faf_type_of_business_agricultural(context):
    selected = choice(context, 'type_of_business', label='Type of business', options={'agricultural_farming': 'Agricultural/farming', 'commercial_fishing': 'Commercial fishing'})
    evidence_list = [embedded('Type of business. (Fill in one oval only. Complete a separate schedule for each type of business.)'), embedded('●Agricultural/farming')]
    if selected == 'agricultural_farming':
        return value('agricultural_farming', evidence=[embedded('Type of business. (Fill in one oval only. Complete a separate schedule for each type of business.)'), embedded('●Agricultural/farming')])
    return no_value(evidence=[embedded('Type of business. (Fill in one oval only. Complete a separate schedule for each type of business.)'), embedded('●Agricultural/farming')])

@field_rule(target='ma.source_documents.2025_schedule_faf.page_1.field_8', type='choice', mode='choice')
def schedule_faf_type_of_business_commercial_fishing(context):
    selected = choice(context, 'type_of_business', label='Type of business', options={'agricultural_farming': 'Agricultural/farming', 'commercial_fishing': 'Commercial fishing'})
    evidence_list = [embedded('Type of business. (Fill in one oval only. Complete a separate schedule for each type of business.)'), embedded('●Commercial fishing')]
    if selected == 'commercial_fishing':
        return value('commercial_fishing', evidence=[embedded('Type of business. (Fill in one oval only. Complete a separate schedule for each type of business.)'), embedded('●Commercial fishing')])
    return no_value(evidence=[embedded('Type of business. (Fill in one oval only. Complete a separate schedule for each type of business.)'), embedded('●Commercial fishing')])

@field_rule(target='ma.source_documents.2025_schedule_faf.page_1.field_9', type='choice', mode='choice')
def schedule_faf_lessor_or_lessee_lessor(context):
    ev1 = embedded('If lessor or lessee, fill in applicable oval, skip Part 1 and complete Part 2. (If lessor, see instructions.)')
    ev2 = embedded('●Lessor')
    is_ll = fact(context, 'is_lessor_or_lessee', type='boolean', label='Are you a lessor or lessee of the qualifying property?')
    if is_ll is not True:
        return no_value(evidence=[ev1, ev2])
    selected = choice(context, 'lessor_or_lessee', label='Lessor or lessee', options={'lessor': 'Lessor', 'lessee': 'Lessee'})
    if selected == 'lessor':
        return value('lessor', evidence=[ev1, ev2])
    return no_value(evidence=[ev1, ev2])

@field_rule(target='ma.source_documents.2025_schedule_faf.page_1.field_10', type='choice', mode='choice')
def schedule_faf_lessor_or_lessee_lessee(context):
    ev1 = embedded('If lessor or lessee, fill in applicable oval, skip Part 1 and complete Part 2. (If lessor, see instructions.)')
    ev2 = embedded('●Lessee')
    is_ll = fact(context, 'is_lessor_or_lessee', type='boolean', label='Are you a lessor or lessee of the qualifying property?')
    if is_ll is not True:
        return no_value(evidence=[ev1, ev2])
    selected = choice(context, 'lessor_or_lessee', label='Lessor or lessee', options={'lessor': 'Lessor', 'lessee': 'Lessee'})
    if selected == 'lessee':
        return value('lessee', evidence=[ev1, ev2])
    return no_value(evidence=[ev1, ev2])

@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_11",
    type="text",
    mode="user_entry",
)
def schedule_faf_property_description_or_address(context):
    label_evidence = embedded("Description of property, or address if real property")
    description = fact(
        context,
        "property_description_or_address",
        type="text",
        label="Description of property, or address if real property",
    )
    if description is None:
        return no_value(evidence=[label_evidence])
    return value(description, evidence=[label_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_12",
    type="money",
    mode="user_entry",
)
def schedule_faf_part_1_qualifying_property_cost(context):
    lessor = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_9",
        type="choice",
    )
    lessee = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_10",
        type="choice",
    )
    skip_note = embedded(
        "If lessor or lessee, fill in applicable oval, skip Part 1 and complete Part 2. (If lessor, see instructions.)"
    )
    line_evidence = embedded(
        "1 Amount of qualifying property acquired, constructed or erected during 2025 (see instructions)"
    )
    if lessor == "lessor" or lessee == "lessee":
        return no_value(evidence=[skip_note])
    amount = fact(
        context,
        "part_1_qualifying_property_cost",
        type="money",
        label="Amount of qualifying property acquired, constructed or erected during 2025",
        description="Cost or other basis for federal income tax purposes of qualifying property located in Massachusetts, used solely in farming, agriculture, or fishing, and depreciable with a useful life of at least four years.",
    )
    if amount is None:
        return no_value(evidence=[line_evidence])
    return value(amount, evidence=[line_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_13",
    type="money",
    mode="calculated",
    provides="part_1_credit_available",
)
def schedule_faf_part_1_credit_available(context):
    lessor = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_9",
        type="choice",
    )
    lessee = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_10",
        type="choice",
    )
    skip_note = embedded(
        "If lessor or lessee, fill in applicable oval, skip Part 1 and complete Part 2. (If lessor, see instructions.)"
    )
    line_evidence = embedded(
        "2 Farming and fisheries credit available for 2025. Multiply line 1 by 0.03 (3%). Note: Be sure to complete Part 3"
    )
    if lessor == "lessor" or lessee == "lessee":
        return no_value(evidence=[skip_note])
    line_1 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_12",
        type="money",
    )
    if line_1 is None:
        return no_value(evidence=[line_evidence])
    return value(round_cents(line_1 * 0.03), evidence=[line_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_14",
    type="money",
    mode="user_entry",
)
def schedule_faf_part_2_adjusted_basis_qualifying_property(context):
    lessor = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_9",
        type="choice",
    )
    lessee = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_10",
        type="choice",
    )
    skip_note = embedded(
        "If lessor or lessee, fill in applicable oval, skip Part 1 and complete Part 2. (If lessor, see instructions.)"
    )
    lessor_rule = instruction(
        "ma.source_documents.2025_schedule_faf.section_0003",
        "Where the lessee\nis eligible for the credit, the lessor is generally not eligible, with the excep-\ntion of “equine-based businesses where care and boarding of horses is a\nfunction of the agricultural activity.”",
    )
    line_evidence = embedded(
        "1 Adjusted basis of qualifying property acquired, constructed or erected during 2025 (see instructions)"
    )
    if lessor != "lessor" and lessee != "lessee":
        return no_value(evidence=[skip_note])
    if lessor == "lessor":
        lessee_eligible = fact(
            context,
            "lessee_is_eligible_for_credit",
            type="boolean",
            label="Is the lessee eligible for the Farming and Fisheries Credit?",
            description="Where the lessee is eligible for the credit, the lessor is generally not eligible unless operating an equine-based business where care and boarding of horses is a function of the agricultural activity.",
        )
        if lessee_eligible:
            is_equine_boarding = fact(
                context,
                "lessor_operates_equine_boarding_business",
                type="boolean",
                label="Does the lessor operate an equine-based business where care and boarding of horses is a function of the agricultural activity?",
                description="Exception allowing a lessor to claim the Farming and Fisheries Credit when the lessee is eligible.",
            )
            if not is_equine_boarding:
                return no_value(evidence=[lessor_rule])
    adjusted_basis = fact(
        context,
        "part_2_adjusted_basis_qualifying_property",
        type="money",
        label="Adjusted basis of qualifying property acquired, constructed or erected during 2025",
        description="Lessor's adjusted basis in qualifying property for federal income tax purposes at the beginning of the lease term.",
    )
    if adjusted_basis is None:
        return no_value(evidence=[line_evidence])
    return value(adjusted_basis, evidence=[line_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_15",
    type="money",
    mode="calculated",
    provides="part_2_tentative_credit",
)
def schedule_faf_part_2_tentative_credit(context):
    line_evidence = embedded("2 Multiply line 1 by 0.03 (3%)")
    line_1 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_14",
        type="money",
    )
    if line_1 is None:
        return no_value(evidence=[line_evidence])
    return value(round_cents(line_1 * 0.03), evidence=[line_evidence])

@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_16",
    type="whole_number",
    mode="user_entry",
)
def schedule_faf_part_2_days_leased_tax_year(context):
    lessor = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_9",
        type="choice",
    )
    lessee = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_10",
        type="choice",
    )
    skip_note = embedded(
        "If lessor or lessee, fill in applicable oval, skip Part 1 and complete Part 2. (If lessor, see instructions.)"
    )
    lessor_rule = instruction(
        "ma.source_documents.2025_schedule_faf.section_0003",
        "Where the lessee\nis eligible for the credit, the lessor is generally not eligible, with the excep-\ntion of “equine-based businesses where care and boarding of horses is a\nfunction of the agricultural activity.”",
    )
    line_evidence = embedded(
        "3 Number of days in the tax year during which the lessee leases the qualifying property."
    )
    if lessor != "lessor" and lessee != "lessee":
        return no_value(evidence=[skip_note])
    if lessor == "lessor":
        lessee_eligible = fact(
            context,
            "lessee_is_eligible_for_credit",
            type="boolean",
            label="Is the lessee eligible for the Farming and Fisheries Credit?",
            description="Where the lessee is eligible for the credit, the lessor is generally not eligible unless operating an equine-based business where care and boarding of horses is a function of the agricultural activity.",
        )
        if lessee_eligible:
            is_equine_boarding = fact(
                context,
                "lessor_operates_equine_boarding_business",
                type="boolean",
                label="Does the lessor operate an equine-based business where care and boarding of horses is a function of the agricultural activity?",
                description="Exception allowing a lessor to claim the Farming and Fisheries Credit when the lessee is eligible.",
            )
            if not is_equine_boarding:
                return no_value(evidence=[lessor_rule])
    days_leased = fact(
        context,
        "part_2_days_leased_tax_year",
        type="whole_number",
        label="Number of days in the tax year during which the lessee leases the qualifying property",
        description="Numerator of the lease fraction for Part 2 of Schedule FAF.",
    )
    if days_leased is None:
        return no_value(evidence=[line_evidence])
    return value(days_leased, evidence=[line_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_17",
    type="whole_number",
    mode="user_entry",
)
def schedule_faf_part_2_days_useful_life(context):
    lessor = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_9",
        type="choice",
    )
    lessee = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_10",
        type="choice",
    )
    skip_note = embedded(
        "If lessor or lessee, fill in applicable oval, skip Part 1 and complete Part 2. (If lessor, see instructions.)"
    )
    lessor_rule = instruction(
        "ma.source_documents.2025_schedule_faf.section_0003",
        "Where the lessee\nis eligible for the credit, the lessor is generally not eligible, with the excep-\ntion of “equine-based businesses where care and boarding of horses is a\nfunction of the agricultural activity.”",
    )
    line_evidence = embedded("4 Number of days in the useful life of property")
    if lessor != "lessor" and lessee != "lessee":
        return no_value(evidence=[skip_note])
    if lessor == "lessor":
        lessee_eligible = fact(
            context,
            "lessee_is_eligible_for_credit",
            type="boolean",
            label="Is the lessee eligible for the Farming and Fisheries Credit?",
            description="Where the lessee is eligible for the credit, the lessor is generally not eligible unless operating an equine-based business where care and boarding of horses is a function of the agricultural activity.",
        )
        if lessee_eligible:
            is_equine_boarding = fact(
                context,
                "lessor_operates_equine_boarding_business",
                type="boolean",
                label="Does the lessor operate an equine-based business where care and boarding of horses is a function of the agricultural activity?",
                description="Exception allowing a lessor to claim the Farming and Fisheries Credit when the lessee is eligible.",
            )
            if not is_equine_boarding:
                return no_value(evidence=[lessor_rule])
    days_useful_life = fact(
        context,
        "part_2_days_useful_life",
        type="whole_number",
        label="Number of days in the useful life of property",
        description="Denominator of the lease fraction for Part 2 of Schedule FAF.",
    )
    if days_useful_life is None:
        return no_value(evidence=[line_evidence])
    return value(days_useful_life, evidence=[line_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_18",
    type="rate",
    mode="calculated",
    provides="part_2_lease_ratio",
)
def schedule_faf_part_2_lease_ratio(context):
    line_evidence = embedded(
        "5 Divide line 3 by line 4. Be sure to carry out division to six places"
    )
    line_3 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_16",
        type="whole_number",
    )
    line_4 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_17",
        type="whole_number",
    )
    if line_3 is None or line_4 is None or line_4 <= 0:
        return no_value(evidence=[line_evidence])
    return value(min(max(0, line_3), line_4) / line_4, evidence=[line_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_19",
    type="money",
    mode="calculated",
    provides="part_2_credit_available",
)
def schedule_faf_part_2_credit_available(context):
    line_evidence = embedded(
        "6 Farming and fisheries credit available for 2025. Multiply line 2 by line 5. Note: Be sure to complete Part 3"
    )
    line_2 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_15",
        type="money",
    )
    line_5 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_18",
        type="rate",
    )
    if line_2 is None or line_5 is None:
        return no_value(evidence=[line_evidence])
    return value(round_cents(line_2 * line_5), evidence=[line_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_20",
    type="money",
    mode="calculated",
    provides="part_3_total_credit_available",
)
def schedule_faf_part_3_total_credit_available(context):
    line_evidence = embedded(
        "1 Total farming and fisheries credit available for this year. Add Part 1, line 2 and Part 2, line 6"
    )
    part_1_line_2 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_13",
        type="money",
        blank="zero",
    )
    part_2_line_6 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_19",
        type="money",
        blank="zero",
    )
    return value(part_1_line_2 + part_2_line_6, evidence=[line_evidence])

@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_21",
    type="money",
    mode="user_entry",
)
def schedule_faf_part_3_unused_credit_prior_years(context):
    line_evidence = embedded(
        "2 Unused credit from prior years (from 2024 Schedule FAF, line 7, column c; see instructions)"
    )
    unused_prior = fact(
        context,
        "part_3_unused_credit_prior_years",
        type="money",
        label="Unused credit from prior years (from 2024 Schedule FAF, line 7, col. c)",
        description="Unused Massachusetts Farming and Fisheries Credit carried over from 2024 Schedule FAF, line 7, column c.",
    )
    if unused_prior is None:
        return no_value(evidence=[line_evidence])
    return value(unused_prior, evidence=[line_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_22",
    type="money",
    mode="calculated",
    provides="part_3_credit_available_this_year",
)
def schedule_faf_part_3_credit_available_this_year(context):
    line_evidence = embedded(
        "3 Massachusetts farming and fisheries credit available this year. Add lines 1 and 2"
    )
    line_1 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_20",
        type="money",
        blank="zero",
    )
    line_2 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_21",
        type="money",
        blank="zero",
    )
    return value(line_1 + line_2, evidence=[line_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_23",
    type="money",
    mode="calculated",
    provides="part_3_tax_less_credits",
)
def schedule_faf_part_3_tax_less_credits(context):
    line_evidence = embedded(
        "4 Total tax from return (from Form 1, line 28; Form 1-NR/PY, line 32; or Form 2, line 41) less limited income credit, and/or credit for taxes due to other jurisdictions, and/or certain other credits, if any. Not less than 0 (see instructions)"
    )
    form_1_tax = semantic_value(context, "return.total_tax", type="money")
    form_1nrpy_tax = semantic_value(context, "total_tax", type="money")
    if form_1_tax is not None:
        tax = form_1_tax
        lic = semantic_value(
            context,
            "return.limited_income_credit",
            type="money",
            blank="zero",
        )
        ojc = semantic_value(
            context,
            "return.taxes_paid_to_other_jurisdictions_credit",
            type="money",
            blank="zero",
        )
    elif form_1nrpy_tax is not None:
        tax = form_1nrpy_tax
        lic = semantic_value(
            context,
            "limited_income_credit",
            type="money",
            blank="zero",
        )
        ojc = semantic_value(
            context,
            "return.taxes_paid_to_other_jurisdictions_credit",
            type="money",
            blank="zero",
        )
    else:
        form_2_tax = fact(
            context,
            "form_2_total_tax",
            type="money",
            label="Total tax from Massachusetts Form 2, line 41",
            description="Total tax from Massachusetts Form 2 (Fiduciary Income Tax Return), line 41.",
        )
        if form_2_tax is None:
            return no_value(evidence=[line_evidence])
        tax = form_2_tax
        lic = dollars(0)
        form_2_ojc = fact(
            context,
            "form_2_taxes_paid_to_other_jurisdictions_credit",
            type="money",
            label="Credit for taxes due to other jurisdictions from Massachusetts Form 2",
            description="Credit for income taxes due to other jurisdictions from Massachusetts Form 2, if any.",
        )
        ojc = dollars(0) if form_2_ojc is None else form_2_ojc
    other_credits_fact = fact(
        context,
        "other_credits_applied_before_farming_and_fisheries_credit",
        type="money",
        label="Certain other nonrefundable credits applied before the Farming and Fisheries Credit",
        description="Amount of any certain other nonrefundable credits applied against Massachusetts tax before the Farming and Fisheries Credit.",
    )
    other_credits = dollars(0) if other_credits_fact is None else other_credits_fact
    result = max(dollars(0), tax - lic - ojc - other_credits)
    return value(result, evidence=[line_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_24",
    type="money",
    mode="calculated",
    provides="part_3_credit_allowable",
)
def schedule_faf_part_3_credit_allowable(context):
    line_evidence = embedded(
        "5 Massachusetts farming and fisheries credit allowable this year (smaller of lines 3 or 4). Enter here and on Schedule CMS."
    )
    line_3 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_22",
        type="money",
    )
    line_4 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_23",
        type="money",
    )
    if line_3 is None or line_4 is None:
        return no_value(evidence=[line_evidence])
    return value(min(line_3, line_4), evidence=[line_evidence])

@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_25",
    type="money",
    mode="user_entry",
)
def schedule_faf_carryover_credit_available_2023(context):
    carryover_instruction = instruction(
        "ma.source_documents.2025_schedule_faf.section_0005",
        "If your farming and fisheries credit is greater than the amount you owe\nin personal income tax for the year, the balance of unused credit may be\ncarried over into the next tax year. You may carry over an unused portion\nof the original credit, as reduced from year to year, for up to three subse-\nquent tax years.",
    )
    line_evidence = embedded("2023 (2024 Sch. FAF, line 6, col. c)")
    line_2 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_21",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_22",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_24",
        type="money",
        blank="zero",
    )
    if not (line_3 > line_5 or line_2 > dollars(0)):
        return no_value(evidence=[carryover_instruction, line_evidence])
    if line_2 <= dollars(0):
        return no_value(evidence=[carryover_instruction, line_evidence])
    amount = fact(
        context,
        "carryover_credit_available_prior_year_2",
        type="money",
        label="2023 unused credits from prior years (2024 Sch. FAF, line 6, col. c)",
        description="Unused 2023 Massachusetts Farming and Fisheries Credit carried over from 2024 Schedule FAF, line 6, column c.",
    )
    if amount is None:
        return no_value(evidence=[line_evidence])
    return value(amount, evidence=[line_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_26",
    type="money",
    mode="calculated",
    provides="carryover_credit_used_prior_year_2",
)
def schedule_faf_carryover_credit_used_2023(context):
    col_b_evidence = embedded("b. Portion used")
    carryover_instruction = instruction(
        "ma.source_documents.2025_schedule_faf.section_0005",
        "If your farming and fisheries credit is greater than the amount you owe\nin personal income tax for the year, the balance of unused credit may be\ncarried over into the next tax year. You may carry over an unused portion\nof the original credit, as reduced from year to year, for up to three subse-\nquent tax years.",
    )
    line_2 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_21",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_22",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_24",
        type="money",
        blank="zero",
    )
    if not (line_3 > line_5 or line_2 > dollars(0)):
        return no_value(evidence=[carryover_instruction, col_b_evidence])
    col_a_2023 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_25",
        type="money",
        blank="zero",
    )
    col_a_2024 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_28",
        type="money",
        blank="zero",
    )
    carryover_2022 = max(dollars(0), line_2 - col_a_2023 - col_a_2024)
    remaining_after_2022 = max(dollars(0), line_5 - carryover_2022)
    used_2023 = min(col_a_2023, remaining_after_2022)
    return value(used_2023, evidence=[col_b_evidence, carryover_instruction])


@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_27",
    type="money",
    mode="calculated",
    provides="carryover_credit_remaining_prior_year_2",
)
def schedule_faf_carryover_credit_remaining_2023(context):
    carryover_instruction = instruction(
        "ma.source_documents.2025_schedule_faf.section_0005",
        "If your farming and fisheries credit is greater than the amount you owe\nin personal income tax for the year, the balance of unused credit may be\ncarried over into the next tax year. You may carry over an unused portion\nof the original credit, as reduced from year to year, for up to three subse-\nquent tax years.",
    )
    col_c_evidence = embedded("c. Unused credit\tavailable")
    subtract_evidence = embedded("Subtract col.\tb from col. a")
    line_2 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_21",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_22",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_24",
        type="money",
        blank="zero",
    )
    if not (line_3 > line_5 or line_2 > dollars(0)):
        return no_value(evidence=[carryover_instruction, col_c_evidence])
    col_a_2023 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_25",
        type="money",
        blank="zero",
    )
    col_b_2023 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_26",
        type="money",
        blank="zero",
    )
    remaining_2023 = max(dollars(0), col_a_2023 - col_b_2023)
    return value(remaining_2023, evidence=[col_c_evidence, subtract_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_28",
    type="money",
    mode="user_entry",
)
def schedule_faf_carryover_credit_available_2024(context):
    carryover_instruction = instruction(
        "ma.source_documents.2025_schedule_faf.section_0005",
        "If your farming and fisheries credit is greater than the amount you owe\nin personal income tax for the year, the balance of unused credit may be\ncarried over into the next tax year. You may carry over an unused portion\nof the original credit, as reduced from year to year, for up to three subse-\nquent tax years.",
    )
    line_evidence = embedded("2024 (2024 Sch. FAF, line 6, col. c)")
    line_2 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_21",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_22",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_24",
        type="money",
        blank="zero",
    )
    if not (line_3 > line_5 or line_2 > dollars(0)):
        return no_value(evidence=[carryover_instruction, line_evidence])
    if line_2 <= dollars(0):
        return no_value(evidence=[carryover_instruction, line_evidence])
    amount = fact(
        context,
        "carryover_credit_available_prior_year_1",
        type="money",
        label="2024 unused credits from prior years (2024 Sch. FAF, line 6, col. c)",
        description="Unused 2024 Massachusetts Farming and Fisheries Credit carried over from 2024 Schedule FAF, line 6, column c.",
    )
    if amount is None:
        return no_value(evidence=[line_evidence])
    return value(amount, evidence=[line_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_29",
    type="money",
    mode="calculated",
    provides="carryover_credit_used_prior_year_1",
)
def schedule_faf_carryover_credit_used_2024(context):
    col_b_evidence = embedded("b. Portion used")
    carryover_instruction = instruction(
        "ma.source_documents.2025_schedule_faf.section_0005",
        "If your farming and fisheries credit is greater than the amount you owe\nin personal income tax for the year, the balance of unused credit may be\ncarried over into the next tax year. You may carry over an unused portion\nof the original credit, as reduced from year to year, for up to three subse-\nquent tax years.",
    )
    line_2 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_21",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_22",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_24",
        type="money",
        blank="zero",
    )
    if not (line_3 > line_5 or line_2 > dollars(0)):
        return no_value(evidence=[carryover_instruction, col_b_evidence])
    col_a_2023 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_25",
        type="money",
        blank="zero",
    )
    col_b_2023 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_26",
        type="money",
        blank="zero",
    )
    col_a_2024 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_28",
        type="money",
        blank="zero",
    )
    carryover_2022 = max(dollars(0), line_2 - col_a_2023 - col_a_2024)
    remaining_after_2022 = max(dollars(0), line_5 - carryover_2022)
    used_2024 = min(col_a_2024, max(dollars(0), remaining_after_2022 - col_b_2023))
    return value(used_2024, evidence=[col_b_evidence, carryover_instruction])


@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_30",
    type="money",
    mode="calculated",
    provides="carryover_credit_remaining_prior_year_1",
)
def schedule_faf_carryover_credit_remaining_2024(context):
    carryover_instruction = instruction(
        "ma.source_documents.2025_schedule_faf.section_0005",
        "If your farming and fisheries credit is greater than the amount you owe\nin personal income tax for the year, the balance of unused credit may be\ncarried over into the next tax year. You may carry over an unused portion\nof the original credit, as reduced from year to year, for up to three subse-\nquent tax years.",
    )
    col_c_evidence = embedded("c. Unused credit\tavailable")
    subtract_evidence = embedded("Subtract col.\tb from col. a")
    line_2 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_21",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_22",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_24",
        type="money",
        blank="zero",
    )
    if not (line_3 > line_5 or line_2 > dollars(0)):
        return no_value(evidence=[carryover_instruction, col_c_evidence])
    col_a_2024 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_28",
        type="money",
        blank="zero",
    )
    col_b_2024 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_29",
        type="money",
        blank="zero",
    )
    remaining_2024 = max(dollars(0), col_a_2024 - col_b_2024)
    return value(remaining_2024, evidence=[col_c_evidence, subtract_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_31",
    type="money",
    mode="copied",
)
def schedule_faf_carryover_credit_available_2025(context):
    carryover_instruction = instruction(
        "ma.source_documents.2025_schedule_faf.section_0005",
        "If your farming and fisheries credit is greater than the amount you owe\nin personal income tax for the year, the balance of unused credit may be\ncarried over into the next tax year. You may carry over an unused portion\nof the original credit, as reduced from year to year, for up to three subse-\nquent tax years.",
    )
    line_evidence = embedded("2025 (2025 Sch. FAF, Part 3, line 1)")
    line_2 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_21",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_22",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_24",
        type="money",
        blank="zero",
    )
    if not (line_3 > line_5 or line_2 > dollars(0)):
        return no_value(evidence=[carryover_instruction, line_evidence])
    current_year_credit = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_20",
        type="money",
    )
    if current_year_credit is None:
        return no_value(evidence=[line_evidence])
    return value(current_year_credit, evidence=[line_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_32",
    type="money",
    mode="calculated",
    provides="carryover_credit_used_current_year",
)
def schedule_faf_carryover_credit_used_2025(context):
    col_b_evidence = embedded("b. Portion used")
    carryover_instruction = instruction(
        "ma.source_documents.2025_schedule_faf.section_0005",
        "If your farming and fisheries credit is greater than the amount you owe\nin personal income tax for the year, the balance of unused credit may be\ncarried over into the next tax year. You may carry over an unused portion\nof the original credit, as reduced from year to year, for up to three subse-\nquent tax years.",
    )
    line_2 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_21",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_22",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_24",
        type="money",
        blank="zero",
    )
    if not (line_3 > line_5 or line_2 > dollars(0)):
        return no_value(evidence=[carryover_instruction, col_b_evidence])
    col_a_2023 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_25",
        type="money",
        blank="zero",
    )
    col_b_2023 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_26",
        type="money",
        blank="zero",
    )
    col_a_2024 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_28",
        type="money",
        blank="zero",
    )
    col_b_2024 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_29",
        type="money",
        blank="zero",
    )
    col_a_2025 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_31",
        type="money",
        blank="zero",
    )
    carryover_2022 = max(dollars(0), line_2 - col_a_2023 - col_a_2024)
    remaining_after_2022 = max(dollars(0), line_5 - carryover_2022)
    used_2025 = min(
        col_a_2025,
        max(dollars(0), remaining_after_2022 - col_b_2023 - col_b_2024),
    )
    return value(used_2025, evidence=[col_b_evidence, carryover_instruction])


@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_33",
    type="money",
    mode="calculated",
    provides="carryover_credit_remaining_current_year",
)
def schedule_faf_carryover_credit_remaining_2025(context):
    carryover_instruction = instruction(
        "ma.source_documents.2025_schedule_faf.section_0005",
        "If your farming and fisheries credit is greater than the amount you owe\nin personal income tax for the year, the balance of unused credit may be\ncarried over into the next tax year. You may carry over an unused portion\nof the original credit, as reduced from year to year, for up to three subse-\nquent tax years.",
    )
    col_c_evidence = embedded("c. Unused credit")
    subtract_evidence = embedded("Subtract col.")
    from_col_a_evidence = embedded("b from col. a")
    line_2 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_21",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_22",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_24",
        type="money",
        blank="zero",
    )
    if not (line_3 > line_5 or line_2 > dollars(0)):
        return no_value(evidence=[carryover_instruction, col_c_evidence])
    col_a_2025 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_31",
        type="money",
        blank="zero",
    )
    col_b_2025 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_32",
        type="money",
        blank="zero",
    )
    remaining_2025 = max(dollars(0), col_a_2025 - col_b_2025)
    return value(
        remaining_2025,
        evidence=[col_c_evidence, subtract_evidence, from_col_a_evidence],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_34",
    type="money",
    mode="calculated",
    provides="carryover_credit_available_total",
)
def schedule_faf_carryover_credit_available_total(context):
    totals_evidence = embedded("7 Totals")
    col_a_evidence = embedded("a. Unused credits from prior years")
    col_a_cont_evidence = embedded("and current year credit")
    line_2 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_21",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_22",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_24",
        type="money",
        blank="zero",
    )
    if not (line_3 > line_5 or line_2 > dollars(0)):
        return no_value(evidence=[totals_evidence, col_a_evidence, col_a_cont_evidence])
    col_a_2023 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_25",
        type="money",
        blank="zero",
    )
    col_a_2024 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_28",
        type="money",
        blank="zero",
    )
    col_a_2025 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_31",
        type="money",
        blank="zero",
    )
    total_available = col_a_2023 + col_a_2024 + col_a_2025
    return value(
        total_available,
        evidence=[totals_evidence, col_a_evidence, col_a_cont_evidence],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_35",
    type="money",
    mode="calculated",
    provides="carryover_credit_used_total",
)
def schedule_faf_carryover_credit_used_total(context):
    totals_evidence = embedded("7 Totals")
    col_b_evidence = embedded("b. Portion used")
    col_b_cont_evidence = embedded("this year")
    line_2 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_21",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_22",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_24",
        type="money",
        blank="zero",
    )
    if not (line_3 > line_5 or line_2 > dollars(0)):
        return no_value(evidence=[totals_evidence, col_b_evidence, col_b_cont_evidence])
    col_b_2023 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_26",
        type="money",
        blank="zero",
    )
    col_b_2024 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_29",
        type="money",
        blank="zero",
    )
    col_b_2025 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_32",
        type="money",
        blank="zero",
    )
    total_used = col_b_2023 + col_b_2024 + col_b_2025
    return value(
        total_used,
        evidence=[totals_evidence, col_b_evidence, col_b_cont_evidence],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_faf.page_1.field_36",
    type="money",
    mode="calculated",
    provides="carryover_credit_remaining_total",
)
def schedule_faf_carryover_credit_remaining_total(context):
    totals_evidence = embedded("7 Totals")
    col_c_evidence = embedded("c. Unused credit")
    available_evidence = embedded("available")
    subtract_evidence = embedded("Subtract col.")
    from_col_a_evidence = embedded("b from col. a")
    line_2 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_21",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_22",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_24",
        type="money",
        blank="zero",
    )
    if not (line_3 > line_5 or line_2 > dollars(0)):
        return no_value(
            evidence=[
                totals_evidence,
                col_c_evidence,
                available_evidence,
                subtract_evidence,
                from_col_a_evidence,
            ]
        )
    col_c_2023 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_27",
        type="money",
        blank="zero",
    )
    col_c_2024 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_30",
        type="money",
        blank="zero",
    )
    col_c_2025 = field(
        context,
        "ma.source_documents.2025_schedule_faf.page_1.field_33",
        type="money",
        blank="zero",
    )
    total_remaining = col_c_2023 + col_c_2024 + col_c_2025
    return value(
        total_remaining,
        evidence=[
            totals_evidence,
            col_c_evidence,
            available_evidence,
            subtract_evidence,
            from_col_a_evidence,
        ],
    )


@row_rule(collection="ma.schedulecms.section_1_rows")
def schedule_faf_cms_section_1_rows(context):
    ev = embedded(
        "5 Massachusetts farming and fisheries credit allowable this year (smaller of lines 3 or 4). Enter here and on Schedule CMS."
    )
    avail_2025 = field(
        context, "ma.source_documents.2025_schedule_faf.page_1.field_20", type="money", blank="zero"
    )
    prior_total = field(
        context, "ma.source_documents.2025_schedule_faf.page_1.field_21", type="money", blank="zero"
    )
    allowable = field(
        context, "ma.source_documents.2025_schedule_faf.page_1.field_24", type="money", blank="zero"
    )
    avail_2023 = field(
        context, "ma.source_documents.2025_schedule_faf.page_1.field_25", type="money", blank="zero"
    )
    avail_2024 = field(
        context, "ma.source_documents.2025_schedule_faf.page_1.field_28", type="money", blank="zero"
    )
    avail_2022 = max(dollars(0), prior_total - avail_2023 - avail_2024)
    rem = max(dollars(0), allowable)
    if avail_2022 > dollars(0):
        used_2022 = min(avail_2022, rem)
        rem = max(dollars(0), rem - used_2022)
        emit_row(
            context,
            "ma.schedulecms.section_1_rows",
            values={
                "credit_type": text("FRMFSH"),
                "is_non_expiring": boolean(False),
                "period_end_date": date("2022-12-31"),
                "certificate_number": None,
                "available": avail_2022,
                "taken": used_2022,
                "shared": dollars(0),
            },
            evidence=[ev],
        )
    if avail_2023 > dollars(0):
        used_2023 = min(avail_2023, rem)
        rem = max(dollars(0), rem - used_2023)
        emit_row(
            context,
            "ma.schedulecms.section_1_rows",
            values={
                "credit_type": text("FRMFSH"),
                "is_non_expiring": boolean(False),
                "period_end_date": date("2023-12-31"),
                "certificate_number": None,
                "available": avail_2023,
                "taken": used_2023,
                "shared": dollars(0),
            },
            evidence=[ev],
        )
    if avail_2024 > dollars(0):
        used_2024 = min(avail_2024, rem)
        rem = max(dollars(0), rem - used_2024)
        emit_row(
            context,
            "ma.schedulecms.section_1_rows",
            values={
                "credit_type": text("FRMFSH"),
                "is_non_expiring": boolean(False),
                "period_end_date": date("2024-12-31"),
                "certificate_number": None,
                "available": avail_2024,
                "taken": used_2024,
                "shared": dollars(0),
            },
            evidence=[ev],
        )
    if avail_2025 > dollars(0):
        used_2025 = min(avail_2025, rem)
        emit_row(
            context,
            "ma.schedulecms.section_1_rows",
            values={
                "credit_type": text("FRMFSH"),
                "is_non_expiring": boolean(False),
                "period_end_date": date("2025-12-31"),
                "certificate_number": None,
                "available": avail_2025,
                "taken": used_2025,
                "shared": dollars(0),
            },
            evidence=[ev],
        )
