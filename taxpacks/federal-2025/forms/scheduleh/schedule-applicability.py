@decision_rule(target="federal.scheduleh", kind="schedule")
def schedule_h(context):
    cite_who = instruction(
        "federal.source_documents.i1040sh.section_0006",
        "You must file Schedule H if you answer “Yes” to any of the questions on lines A, B, and C of Schedule H.",
    )
    fiscal_begin = fact(context, "fiscal_tax_year_begin_month_day", type="text", label="Fiscal tax year beginning month and day (leave blank for calendar-year filers)")
    if fiscal_begin is None or fiscal_begin == "":
        had_2025_emp = fact(
            context,
            "had_household_employees_in_2025",
            type="boolean",
            label="Did you have any household employees in 2025?",
        )
        if had_2025_emp is False:
            return outcome("not_applicable", reason="Calendar-year filer had no household employees in 2025.", evidence=[cite_who])

    reported_elsewhere = fact(
        context,
        "household_taxes_reported_on_941_943_944_or_agent",
        type="boolean",
        label="Are your household employee taxes reported on Form 941, 943, or 944, or by a section 3504 agent or government agency?",
    )
    if reported_elsewhere:
        return outcome("not_applicable", reason="Household employee taxes are reported on Form 941/943/944 or by a section 3504 agent/government agency.", evidence=[cite_who])

    paid_cash_wages_threshold = choice(
        context,
        "paid_household_employee_cash_wages_threshold",
        label="Did you pay any one household employee cash wages of $2,800 or more in 2025?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if paid_cash_wages_threshold == "yes":
        return outcome("required", reason="You answered Yes to Line A on Schedule H.", evidence=[cite_who])

    withheld_federal_tax = choice(
        context,
        "withheld_federal_income_tax_household_employee",
        label="Did you withhold federal income tax during 2025 for any household employee?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if withheld_federal_tax == "yes":
        return outcome("required", reason="You answered Yes to Line B on Schedule H.", evidence=[cite_who])

    paid_quarterly_wages = choice(
        context,
        "paid_household_employee_quarterly_wages_1000_or_more",
        label="Did you pay total cash wages of $1,000 or more in any calendar quarter of 2024 or 2025 to all household employees?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if paid_quarterly_wages == "yes":
        return outcome("required", reason="You answered Yes to Line C on Schedule H.", evidence=[cite_who])

    return outcome("not_applicable", reason="You answered No to questions A, B, and C on Schedule H.", evidence=[cite_who])
