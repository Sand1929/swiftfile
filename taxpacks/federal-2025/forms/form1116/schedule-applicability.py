@decision_rule(target="federal.form1116", kind="schedule")
def form1116_requirement(context):
    row_a = (
        (fact(context, "foreign_tax_withheld_dividends_us_dollars.country_a", type="money", label="(q) Dividends") or dollars(0))
        + (fact(context, "foreign_tax_withheld_rents_royalties_us_dollars.country_a", type="money", label="(r) Rents and royalties") or dollars(0))
        + (fact(context, "foreign_tax_withheld_interest_us_dollars.country_a", type="money", label="(s) Interest") or dollars(0))
        + (fact(context, "other_foreign_taxes_paid_or_accrued_us_dollars.country_a", type="money", label="(t) Other foreign taxes paid or accrued") or dollars(0))
    )
    row_b = (
        (fact(context, "foreign_tax_withheld_dividends_us_dollars.country_b", type="money", label="(q) Dividends") or dollars(0))
        + (fact(context, "foreign_tax_withheld_rents_royalties_us_dollars.country_b", type="money", label="(r) Rents and royalties") or dollars(0))
        + (fact(context, "foreign_tax_withheld_interest_us_dollars.country_b", type="money", label="(s) Interest") or dollars(0))
        + (fact(context, "other_foreign_taxes_paid_or_accrued_us_dollars.country_b", type="money", label="(t) Other foreign taxes paid or accrued") or dollars(0))
    )
    row_c = (
        (fact(context, "foreign_tax_withheld_dividends_us_dollars.occurrence_3", type="money", label="(q) Dividends") or dollars(0))
        + (fact(context, "foreign_tax_withheld_rents_royalties_us_dollars.occurrence_3", type="money", label="(r) Rents and royalties") or dollars(0))
        + (fact(context, "foreign_tax_withheld_interest_us_dollars.occurrence_3", type="money", label="(s) Interest") or dollars(0))
        + (fact(context, "other_foreign_taxes_paid_or_accrued_us_dollars.occurrence_3", type="money", label="(t) Other foreign taxes paid or accrued") or dollars(0))
    )
    payee_stmt_taxes = (
        record(
            context,
            "total_foreign_taxes_paid_on_payee_statements",
            type="money",
            label="Total foreign taxes paid",
        )
        or dollars(0)
    )
    line8_total = max(row_a + row_b + row_c, payee_stmt_taxes)
    carryover = (
        fact(
            context,
            "foreign_tax_carryover_and_carryback",
            type="money",
            label="Enter the sum of any carryover of foreign taxes (from Schedule B, line 3, column (xiv)) plus any carrybacks to the current tax year.",
        )
        or dollars(0)
    )

    who_files = instruction("federal.source_documents.i1116.section_0008", "Who should file. File Form 1116 to claim the foreign tax")
    paid_taxes = instruction("federal.source_documents.i1116.section_0008", "You paid or accrued certain foreign taxes to a foreign")

    if line8_total <= dollars(0) and carryover <= dollars(0):
        return outcome("not_applicable", reason="No current-year foreign taxes in columns (q)-(t) or line 8, and no line 10 carryover or carryback.", evidence=[paid_taxes])

    if carryover > dollars(0):
        carry_rule = instruction("federal.source_documents.i1116.section_0007", "You can’t carry over to or from any other year any foreign")
        return outcome("required", reason="A line 10 foreign tax carryover or carryback exists, so the election to skip Form 1116 cannot apply.", evidence=[who_files, carry_rule])

    category = choice(context, "income_category", label="Section 951A category income", options={
        "foreign_branch": "Foreign branch category income",
        "general_category": "General category income",
        "lump_sum_distributions": "Lump-sum distributions",
        "passive_category": "Passive category income",
        "resourced_by_treaty": "Certain income re-sourced by treaty",
        "section_901j": "Section 901(j) income",
        "section_951a": "Section 951A category income",
    })
    passive_rule = instruction("federal.source_documents.i1116.section_0007", "All of your foreign source gross income was “passive")

    if category != "passive_category":
        return outcome("required", reason="Income category is not passive category income, so the election to claim the credit without Form 1116 is unavailable.", evidence=[who_files, passive_rule])

    on_payee_statements = fact(context, "foreign_income_and_taxes_reported_on_qualified_payee_statements", type="boolean", label="Were all of your foreign income and the foreign taxes paid on it reported to you on qualified payee statements (Form 1099-DIV, 1099-INT, Schedule K-1, Schedule K-3, or similar substitute statements)?")
    payee_rule = instruction("federal.source_documents.i1116.section_0007", "All the income and any foreign taxes paid on it were")

    if not on_payee_statements:
        return outcome("required", reason="Not all foreign income and taxes were reported on qualified payee statements.", evidence=[who_files, payee_rule])

    other_reqs = fact(
        context,
        "foreign_tax_credit_exception_other_requirements_met",
        type="boolean",
        label="Do you meet the other Form 1116 exception requirements?",
    )
    if other_reqs is False:
        return outcome("required", reason="Other Form 1116 exception requirements (holding period, no Form 4563/PR exclusion, non-section 901(j) country) are not met.", evidence=[who_files, payee_rule])

    status = choice(context, "filing_status", label="Filing Status: Single", options={
        "head_of_household": "Head of household",
        "married_filing_jointly": "Married filing jointly",
        "married_filing_separately": "Married filing separately",
        "qualifying_surviving_spouse": "Qualifying surviving spouse",
        "single": "Single",
    })

    if status == "married_filing_jointly":
        limit_cite = instruction("federal.source_documents.i1116.section_0007", "($600 if married filing a joint return)")
        limit = dollars(600)
    else:
        limit_cite = instruction("federal.source_documents.i1116.section_0007", "Your total creditable foreign taxes aren’t more than $300")
        limit = dollars(300)

    if line8_total <= limit:
        return outcome("optional", reason="Passive category income reported on qualified payee statements with creditable foreign taxes within the election limit and no carryover; Form 1116 may be skipped by election.", evidence=[passive_rule, payee_rule, limit_cite])

    return outcome("required", reason="Current-year creditable foreign taxes exceed the election limit.", evidence=[who_files, limit_cite])
