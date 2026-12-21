@decision_rule(target="ca.form3885a", kind="schedule")
def form3885a_decision(context):
    is_form_2106_depreciation = fact(
        context,
        "depreciation_from_federal_form_2106",
        type="boolean",
        label="Is this activity depreciation expense from federal Form 2106, Employee Business Expenses?",
    )

    if is_form_2106_depreciation:
        return outcome(
            "not_applicable",
            reason="Do not use form FTB 3885A to report depreciation expense from federal Form 2106, Employee Business Expenses. Instead, see the instructions for Schedule CA (540), Part II, line 19 or Schedule CA (540NR), Part III, line 19.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_3885a_instructions.section_0004",
                    "Do not use form FTB 3885A to report depreciation expense from federal Form 2106, Employee Business Expenses. Instead, see the instructions for Schedule CA (540), Part II, line 19 or Schedule CA (540NR), Part III, line 19.",
                ),
            ],
        )

    elects_179 = election(
        context,
        "section_179_election_2025",
        label="Elect to expense IRC Section 179 property placed in service in 2025?",
    )
    sec179_elected = dollars(0)
    if elects_179:
        raw_elected = fact(
            context,
            "section_179_total_elected_cost",
            type="money",
            label="Total elected cost of Section 179 property",
        )
        if raw_elected is not None:
            sec179_elected = raw_elected
    sec179_carryover = fact(
        context,
        "section_179_carryover_from_2024",
        type="money",
        label="Section 179 disallowed deduction carried over from 2024",
    )
    if sec179_carryover is None:
        sec179_carryover = dollars(0)

    if sec179_elected > dollars(0) or sec179_carryover > dollars(0):
        placed_in_service = fact(
            context,
            "section_179_total_cost_placed_in_service",
            type="money",
            label="Total cost of Section 179 property placed in service",
        )
        if placed_in_service is None:
            placed_in_service = dollars(0)
        fs_179_dec = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            },
        )
        max_179 = dollars(12500) if fs_179_dec == "married_filing_separately" else dollars(25000)
        dollar_limit = max(max_179 - max(placed_in_service - dollars(200000), dollars(0)), dollars(0))
        tentative_179 = min(dollar_limit, sec179_elected)
        business_inc = fact(
            context,
            "section_179_business_income",
            type="money",
            label="Business income for the Section 179 limitation",
        )
        if business_inc is None:
            business_inc = dollars(0)
        income_cap = min(max(business_inc, dollars(0)), dollar_limit)
        line_2 = min(tentative_179 + sec179_carryover, income_cap)
    else:
        line_2 = dollars(0)

    p1_desc = fact(context, "property_description.property_1", type="text", label="(a) Description of property placed in service")
    p1_basis = fact(context, "california_basis.property_1", type="money", label="(c) Cost or other basis")
    dep_1 = None
    if p1_desc is not None or p1_basis is not None:
        dep_1 = record(context, "depreciation_deduction.property_1", type="money", label="(f) California depreciation deduction for property 1")
    p2_desc = fact(context, "property_description.property_2", type="text", label="(a) Description of property placed in service")
    p2_basis = fact(context, "california_basis.property_2", type="money", label="(c) Cost or other basis")
    dep_2 = None
    if p2_desc is not None or p2_basis is not None:
        dep_2 = record(context, "depreciation_deduction.property_2", type="money", label="(f) California depreciation deduction for property 2")
    p3_desc = fact(context, "property_description.property_3", type="text", label="(a) Description of property placed in service")
    p3_basis = fact(context, "california_basis.property_3", type="money", label="(c) Cost or other basis")
    dep_3 = None
    if p3_desc is not None or p3_basis is not None:
        dep_3 = record(context, "depreciation_deduction.property_3", type="money", label="(f) California depreciation deduction for property 3")
    p4_desc = fact(context, "property_description.property_4", type="text", label="(a) Description of property placed in service")
    p4_basis = fact(context, "california_basis.property_4", type="money", label="(c) Cost or other basis")
    dep_4 = None
    if p4_desc is not None or p4_basis is not None:
        dep_4 = record(context, "depreciation_deduction.property_4", type="money", label="(f) California depreciation deduction for property 4")
    line_4 = (
        (dep_1 if dep_1 is not None else dollars(0))
        + (dep_2 if dep_2 is not None else dollars(0))
        + (dep_3 if dep_3 is not None else dollars(0))
        + (dep_4 if dep_4 is not None else dollars(0))
    )
    prior_dep = fact(context, "depreciation_prior_year_assets", type="money", label="California depreciation for assets placed in service prior to 2025.")
    line_5 = prior_dep if prior_dep is not None else dollars(0)
    ca_depreciation = line_2 + line_4 + line_5

    fed_depreciation = fact(
        context,
        "total_federal_depreciation",
        type="money",
        label="Total federal depreciation from this activity. Enter depreciation from federal Form 4562, line 22",
    )
    if fed_depreciation is None:
        fed_depreciation = dollars(0)

    a1_desc = fact(context, "cost_description.amortization_1", type="text", label="(a) Description of cost")
    a1_basis = fact(context, "california_amortization_basis.amortization_1", type="money", label="(c) Cost or other basis")
    amort_1 = None
    if a1_desc is not None or a1_basis is not None:
        amort_1 = record(context, "amortization_amount.asset_1", type="money", label="(f) California amortization deduction for asset 1")
    a2_desc = fact(context, "cost_description.amortization_2", type="text", label="(a) Description of cost")
    a2_basis = fact(context, "california_amortization_basis.amortization_2", type="money", label="(c) Cost or other basis")
    amort_2 = None
    if a2_desc is not None or a2_basis is not None:
        amort_2 = record(context, "amortization_amount.asset_2", type="money", label="(f) California amortization deduction for asset 2")
    a3_desc = fact(context, "cost_description.amortization_3", type="text", label="(a) Description of cost")
    a3_basis = fact(context, "california_amortization_basis.amortization_3", type="money", label="(c) Cost or other basis")
    amort_3 = None
    if a3_desc is not None or a3_basis is not None:
        amort_3 = record(context, "amortization_amount.asset_3", type="money", label="(f) California amortization deduction for asset 3")
    a4_desc = fact(context, "cost_description.amortization_4", type="text", label="(a) Description of cost")
    a4_basis = fact(context, "california_amortization_basis.amortization_4", type="money", label="(c) Cost or other basis")
    amort_4 = None
    if a4_desc is not None or a4_basis is not None:
        amort_4 = record(context, "amortization_amount.asset_4", type="money", label="(f) California amortization deduction for asset 4")
    line_10 = (
        (amort_1 if amort_1 is not None else dollars(0))
        + (amort_2 if amort_2 is not None else dollars(0))
        + (amort_3 if amort_3 is not None else dollars(0))
        + (amort_4 if amort_4 is not None else dollars(0))
    )
    prior_amort = fact(context, "amortization_prior_year_costs", type="money", label="California amortization of costs that began before 2025.")
    line_11 = prior_amort if prior_amort is not None else dollars(0)
    ca_amortization = line_10 + line_11

    fed_amortization = fact(
        context,
        "total_federal_amortization",
        type="money",
        label="Total federal amortization from this activity. Enter amortization from federal Form 4562, line 44.",
    )
    if fed_amortization is None:
        fed_amortization = dollars(0)

    has_difference = (ca_depreciation != fed_depreciation) or (ca_amortization != fed_amortization)

    if not has_difference:
        return outcome(
            "not_applicable",
            reason="There is no difference between the amount of depreciation and amortization allowed as a deduction using California law and the amount allowed using federal law.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_3885a_instructions.section_0003",
                    "Use form FTB 3885A, Depreciation and Amortization Adjustments, only if there is a diﬀerence between the amount of depreciation and amortization allowed as a deduction using California law and the amount allowed using federal law.",
                ),
            ],
        )

    return outcome(
        "required",
        reason="Form FTB 3885A must be prepared and filed for each business or activity that has a difference between California and federal depreciation or amortization.",
        evidence=[
            instruction(
                "ca.source_documents.2025_3885a_instructions.section_0005",
                "Prepare and file a separate form FTB 3885A for each business or activity on your tax return that has a difference between California and federal depreciation or amortization.",
            ),
        ],
    )
