@decision_rule(target="federal.form8959", kind="schedule")
def form_8959_additional_medicare_tax(context):
    who_must_file = instruction("federal.source_documents.i8959.section_0007", "You must file Form 8959 if one or more of the following")
    w2_box5_quote = instruction("federal.source_documents.i8959.section_0007", "(box 5) are greater than $200,000.")
    w2_box14_quote = instruction("federal.source_documents.i8959.section_0007", "(box 14) is greater than $200,000.")
    combined_quote = instruction("federal.source_documents.i8959.section_0007", "Medicare wages and tips and self-employment income, if")
    se_quote = instruction("federal.source_documents.i8959.section_0007", "Your self-employment income includes amounts from")
    rrta_total_quote = instruction("federal.source_documents.i8959.section_0007", "Your total RRTA compensation and tips (Form W-2,")
    withheld_quote = instruction("federal.source_documents.i8959.section_0007", "had Additional Medicare Tax withheld")

    single_w2_medicare = fact(
        context,
        "any_single_w2_box_5_medicare_wages_over_200000",
        type="boolean",
        label="Do Medicare wages and tips on any single Form W-2 (box 5) exceed $200,000?",
    )
    if single_w2_medicare:
        return outcome(
            "required",
            reason="Medicare wages and tips on a single Form W-2 exceed $200,000.",
            evidence=[who_must_file, w2_box5_quote],
        )

    single_w2_rrta = fact(
        context,
        "any_single_w2_box_14_rrta_compensation_over_200000",
        type="boolean",
        label="Does RRTA compensation on any single Form W-2 (box 14) exceed $200,000?",
    )
    if single_w2_rrta:
        return outcome(
            "required",
            reason="RRTA compensation on a single Form W-2 exceeds $200,000.",
            evidence=[who_must_file, w2_box14_quote],
        )

    withholding_rrta = fact(
        context,
        "additional_medicare_tax_withholding_on_rrta",
        type="money",
        label="Additional Medicare Tax withholding on RRTA compensation",
    )
    if withholding_rrta is not None and withholding_rrta > dollars(0):
        return outcome(
            "required",
            reason="Additional Medicare Tax was withheld; Form 8959 is needed to claim it.",
            evidence=[withheld_quote],
        )

    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        },
    )
    if status == "married_filing_jointly":
        threshold = dollars(250000)
    elif status == "married_filing_separately":
        threshold = dollars(125000)
    else:
        threshold = dollars(200000)

    # Read upstream canonical facts (never Form 8959's own outputs)
    medicare_wages_amt = fact(
        context,
        "medicare_wages_and_tips_w2",
        type="money",
        label="Medicare wages and tips from Form W-2, box 5",
    ) or dollars(0)
    tips_4137 = fact(
        context,
        "unreported_tips_form_4137",
        type="money",
        label="Unreported tips from Form 4137, line 6",
    ) or dollars(0)
    wages_8919 = fact(
        context,
        "wages_from_form_8919_line_6",
        type="money",
        label="Wages from Form 8919, line 6",
    ) or dollars(0)

    se_income = semantic_value(context, "total_self_employment_and_church_earnings", type="money")
    se_amt = se_income if (se_income is not None and se_income > dollars(0)) else dollars(0)
    if medicare_wages_amt + tips_4137 + wages_8919 + se_amt > threshold:
        return outcome(
            "required",
            reason="Medicare wages plus self-employment income exceed the filing-status threshold.",
            evidence=[who_must_file, combined_quote, se_quote],
        )

    rrta = fact(
        context,
        "rrta_compensation_and_tips",
        type="money",
        label="Railroad retirement (RRTA) compensation and tips from Form(s) W-2, box 14 (see instructions)",
    )
    if rrta is not None and rrta > threshold:
        return outcome(
            "required",
            reason="Total RRTA compensation exceeds the filing-status threshold.",
            evidence=[who_must_file, rrta_total_quote],
        )

    return outcome(
        "not_applicable",
        reason="None of the Form 8959 filing conditions apply.",
        evidence=[who_must_file, w2_box5_quote, w2_box14_quote, combined_quote, rrta_total_quote],
    )
