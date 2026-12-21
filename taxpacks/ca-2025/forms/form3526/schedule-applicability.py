@decision_rule(target="ca.form3526", kind="schedule")
def form3526_investment_interest_expense_deduction(context):
    line1 = fact(context, "investment_interest_expense_paid_or_accrued", type="money", label="Investment interest expense paid or accrued in 2025. See instructions")
    line2 = fact(context, "disallowed_investment_interest_expense_prior_year", type="money", label="Disallowed investment interest expense from 2024 form FTB 3526, line 7. If zero or less, enter 0")
    line9_explicit = fact(context, "federal_investment_interest_expense_deduction", type="money", label="Enter the amount from federal Form 4952, line 8.")
    line9 = line9_explicit
    if line9 is None:
        line9 = fact(context, "investment_interest_federal", type="money", label="Investment interest (federal Schedule A, line 9)")
    if line9 is None:
        line9 = fact(context, "investment_interest_federal_amount", type="money", label="Investment interest (federal Schedule A, line 9)")

    no_deduction = instruction("ca.source_documents.2025_3526.section_0001", "Investment interest expense does not include")
    required_cite = instruction("ca.source_documents.2025_3526.section_0008", "between the deduction allowed by California")
    line8_gt_line9_cite = instruction("ca.source_documents.2025_3526.section_0008", "If line 8 is more than line 9, subtract")
    line9_gt_line8_cite = instruction("ca.source_documents.2025_3526.section_0008", "If line 9 is more than line 8, subtract line 8")
    royalty_cite = instruction("ca.source_documents.2025_3526.section_0008", "expense on line 8 is attributable to royalties,")
    at_risk_cite = instruction("ca.source_documents.2025_3526.section_0007", "on federal Form 6198, line 4. Reduce form")
    line4b_cite = instruction("ca.source_documents.2025_3526.section_0003", "Enter your net gain from the disposition of")
    exception_cite_a = instruction("ca.source_documents.2025_3526.section_0002", "business) from interest, dividends, annuities,")
    exception_cite_b = instruction("ca.source_documents.2025_3526.section_0006", "Investment expenses are your allowed")
    exception_cite_c = instruction("ca.source_documents.2025_3526.section_0005", "excluded from investment income. However,")
    line4e_bound_cite = instruction("ca.source_documents.2025_3526.section_0005", "amount on line 4c, but not more than the")

    if line1 is None:
        line1 = dollars(0)
    if line2 is None:
        line2 = dollars(0)
    else:
        line2 = max(line2, dollars(0))

    if line1 <= dollars(0) and line2 <= dollars(0):
        if line9_explicit is not None and line9_explicit > dollars(0):
            return outcome("required", reason="Federal Form 4952, line 8 (line 9) is greater than zero while California investment interest expense on lines 1 and 2 is zero, so Form FTB 3526 is required to compute line 8 ($0) and the line 10 subtraction adjustment for Schedule CA.", evidence=[line9_gt_line8_cite, required_cite])
        return outcome("not_applicable", reason="No investment interest expense on line 1 or line 2 and no positive federal investment interest expense deduction on line 9, so no investment interest deduction or adjustment applies.", evidence=[no_deduction])

    line3 = line1 + line2

    line4a = fact(context, "gross_investment_income", type="money", label="Gross income from property held for investment")
    if line4a is None:
        line4a = dollars(0)
    line4b = fact(context, "net_gain_from_disposition_of_investment_property", type="money", label="Net gain from the disposition of property held for investment. See instructions")
    line4c = fact(context, "net_capital_gain_from_disposition_of_investment_property", type="money", label="Net capital gain from the disposition of property held for investment. See instructions.")
    if line4b is None:
        line4b = dollars(0)
    if line4c is None:
        line4c = dollars(0)
    line4d = max(line4b - line4c, dollars(0))

    effective_line4e = dollars(0)
    if line4b > dollars(0) and line4c > dollars(0):
        line4e = fact(context, "elected_net_capital_gain_in_investment_income", type="money", label="Enter all or part of the amount on line 4c that you elect to include in investment income. Do not include more than the amount on line 4b. See instructions")
        if line4e is None:
            line4e = dollars(0)
        effective_line4e = max(min(line4e, line4b, line4c), dollars(0))

    line4f = line4a + line4d + effective_line4e

    line5 = fact(context, "investment_expenses", type="money", label="Investment expenses. See instructions")
    if line5 is None:
        line5 = dollars(0)

    line6 = max(line4f - line5, dollars(0))
    line7 = max(line3 - line6, dollars(0))
    smaller = max(min(line3, line6), dollars(0))
    if smaller > dollars(0):
        at_risk_raw = fact(
            context,
            "investment_interest_at_risk_activity_portion",
            type="money",
            label="Investment interest expense attributable to an at-risk activity (federal Form 6198, line 4)",
        )
        at_risk = dollars(0) if at_risk_raw is None else max(at_risk_raw, dollars(0))
        line8 = max(smaller - at_risk, dollars(0))
    else:
        line8 = dollars(0)

    claiming_deduction = election(context, "claiming_investment_interest_expense_deduction", label="Are you claiming an investment interest expense deduction on your California return (for example, as an itemized deduction or attributable to royalties)?")

    if not claiming_deduction:
        if line9 is not None and line9 > dollars(0):
            if line9 > line8:
                return outcome("required", reason="Federal Form 4952, line 8 (line 9) exceeds California allowable investment interest expense deduction on line 8, so Form FTB 3526 is required to compute the line 10 subtraction adjustment for Schedule CA even when no California deduction is claimed.", evidence=[line9_gt_line8_cite, required_cite])
        if line7 > dollars(0):
            return outcome("optional", reason="No investment interest expense deduction is claimed on the California return, but there is disallowed investment interest expense on line 7 that can be tracked for carryforward to 2026.", evidence=[required_cite, royalty_cite])
        return outcome("not_applicable", reason="No investment interest expense deduction is claimed on the California return and there is no disallowed investment interest expense carryforward on line 7.", evidence=[no_deduction, royalty_cite])

    if line2 > dollars(0):
        return outcome("required", reason="A prior-year disallowed investment interest expense carryforward is on line 2, so the form must be completed.", evidence=[required_cite])

    if line7 > dollars(0):
        return outcome("required", reason="Investment interest expense exceeds net investment income, creating a carryforward on line 7, so the form is required.", evidence=[required_cite])

    if line5 > dollars(0):
        return outcome("required", reason="Investment expenses on line 5 are greater than zero, so the filing exception does not apply and the form is required.", evidence=[exception_cite_b, required_cite])

    if line4d > dollars(0):
        return outcome("required", reason="Net gain from the disposition of investment property on line 4d is greater than zero, so the filing exception does not apply and the form is required.", evidence=[line4b_cite, required_cite])

    if effective_line4e > dollars(0):
        return outcome("required", reason="Net capital gain elected to be included in investment income on line 4e is greater than zero, so the filing exception does not apply and the form is required.", evidence=[exception_cite_c, line4e_bound_cite, required_cite])

    if line8 < line3:
        return outcome("required", reason="Allowable investment interest expense deduction on line 8 is less than total investment interest expense on line 3 (such as from a federal Form 6198 at-risk reduction), so the form is required.", evidence=[at_risk_cite, required_cite])

    if line9 is not None and line9 != line8:
        if line8 > line9:
            return outcome("required", reason="California investment interest expense deduction on line 8 exceeds the federal deduction on line 9, producing a non-zero line 10 addition adjustment, so the form is required.", evidence=[required_cite, line8_gt_line9_cite])
        return outcome("required", reason="Federal investment interest expense deduction on line 9 exceeds the California deduction on line 8, producing a non-zero line 10 subtraction adjustment, so the form is required.", evidence=[required_cite, line9_gt_line8_cite])

    only_interest_dividends = fact(context, "investment_income_only_interest_and_dividends", type="boolean", label="Is the investment income on line 4a only interest and dividends?")
    if only_interest_dividends == True:
        return outcome("optional", reason="Investment income is only interest and dividends, there are no investment expenses, no line 4d or effective line 4e amounts, no prior-year carryforward, no carryforward or at-risk reduction, and no California-versus-federal deduction difference; the form is not required.", evidence=[exception_cite_a, exception_cite_b, exception_cite_c])

    return outcome("required", reason="Investment income on line 4a includes amounts other than interest and dividends, so the filing exception does not apply and the form is required.", evidence=[exception_cite_a, required_cite])
