@decision_rule(target="ma.schedule4surtax", kind="schedule")
def schedule_4_surtax(context):
    surtax_note = instruction("ma.source_documents.2025_form_1_instructions.section_0001", "For residents that are subject to the 4% surtax and")
    line_1 = semantic_value(context, "return.total_5_percent_income_after_exemptions", type="money")
    if line_1 is None:
        line_1 = semantic_value(context, "income_after_exemptions_5_percent", type="money", blank="zero")
    line_2 = semantic_value(context, "adjusted_gross_interest_dividends_and_capital_gains_after_exemptions", type="money", blank="zero")
    line_3 = semantic_value(context, "taxable_long_term_capital_gains_amount", type="money", blank="zero")
    combined = max(dollars(0), line_1) + max(dollars(0), line_2) + max(dollars(0), line_3)
    if combined > dollars(1083150):
        return outcome("required", reason="Combined taxable income exceeds the $1,083,150 surtax threshold, so the 4% surtax applies.", evidence=[surtax_note])
    return outcome("not_applicable", reason="Combined taxable income is at or below the $1,083,150 surtax threshold, so the surtax does not apply.", evidence=[surtax_note])
