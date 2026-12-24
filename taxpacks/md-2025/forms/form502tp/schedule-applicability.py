@decision_rule(target="md.form502tp", kind="schedule")
def form_502tp_requirement(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )

    if status == "married_filing_jointly":
        threshold = dollars(20000)
        limit_cite = instruction(
            "md.source_documents.2025_form_502tp.section_0001",
            "Who must file: File this form if the total tax preference items (line 2) is more than $10,000 ($20,000 for a joint return).",
        )
    else:
        threshold = dollars(10000)
        limit_cite = instruction(
            "md.source_documents.2025_form_502tp.section_0001",
            "Who must file: File this form if the total tax preference items (line 2) is more than $10,000 ($20,000 for a joint return).",
        )

    depletion = fact(context, "depletion", type="money", label="a. Depletion")
    depreciation_pre_1987 = fact(context, "depreciation_pre_1987", type="money", label="b. Depreciation (pre-1987 Rules)")
    intangible_drilling_costs = fact(context, "intangible_drilling_costs", type="money", label="c. Intangible drilling costs")
    exclusion_gains = fact(context, "exclusion_gains_sale_small_business_stock", type="money", label="d. Exclusion for gains on sale of certain small business stock")

    total_pref = dollars(0)
    if depletion is not None:
        total_pref = total_pref + depletion
    if depreciation_pre_1987 is not None:
        total_pref = total_pref + depreciation_pre_1987
    if intangible_drilling_costs is not None:
        total_pref = total_pref + intangible_drilling_costs
    if exclusion_gains is not None:
        total_pref = total_pref + exclusion_gains

    if total_pref > threshold:
        return outcome(
            "required",
            reason="Total tax preference items exceed the statutory threshold.",
            evidence=[limit_cite],
        )

    return outcome(
        "not_applicable",
        reason="Total tax preference items do not exceed the statutory threshold.",
        evidence=[limit_cite],
    )
