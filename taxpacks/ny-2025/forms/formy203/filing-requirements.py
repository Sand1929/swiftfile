@decision_rule(target="ny.formy203", kind="filing")
def form_y203_filing_requirement(context):
    has_yonkers_earnings = fact(
        context,
        "has_yonkers_nonresident_earnings",
        type="boolean",
        label="Did you earn wages or carry on a trade or business (including through a partnership) in Yonkers while a nonresident?",
    )

    if not has_yonkers_earnings:
        return outcome(
            "not_required",
            reason="You are not required to file Form Y-203 because you did not earn wages or carry on a trade or business in Yonkers while a nonresident.",
            evidence=[
                instruction(
                    "ny.source_documents.y203i_2025.section_0001",
                    "You must file Form Y-203, Yonkers Nonresident Earnings Tax Return,\nif you file or are required to file a New York State return, and you are\na nonresident of Yonkers who earns wages or carries on a trade or\nbusiness there, or are a member of a partnership that carries on a trade\nor business there.",
                ),
                instruction(
                    "ny.source_documents.y203i_2025.section_0013",
                    "You are not required to file Form Y-203 for the period that you were\na nonresident of Yonkers if you had no wages or net earnings from\nself-employment from Yonkers sources during this period.",
                ),
            ],
        )

    files_nys_return = fact(
        context,
        "files_or_required_to_file_nys_return",
        type="boolean",
        label="Do you file or are you required to file a New York State income tax return?",
    )

    if files_nys_return:
        return outcome(
            "must_file",
            reason="You must file Form Y-203 because you file or are required to file a New York State return and you earned wages or carried on a trade or business in Yonkers while a nonresident.",
            evidence=[
                instruction(
                    "ny.source_documents.y203i_2025.section_0001",
                    "You must file Form Y-203, Yonkers Nonresident Earnings Tax Return,\nif you file or are required to file a New York State return, and you are\na nonresident of Yonkers who earns wages or carries on a trade or\nbusiness there, or are a member of a partnership that carries on a trade\nor business there.",
                ),
            ],
        )

    part_year = choice(
        context,
        "yonkers_resident_part_year",
        label="A Were you a Yonkers resident for any part of the taxable year? (mark an X in the appropriate box) Yes",
        options={"no": "No", "yes": "Yes"},
    )

    if part_year == "yes":
        return outcome(
            "must_file",
            reason="You must file Form Y-203 because you were not a Yonkers nonresident for the entire year and had Yonkers earnings while a nonresident.",
            evidence=[
                instruction(
                    "ny.source_documents.y203i_2025.section_0001",
                    "You do not have to file a Yonkers nonresident earnings tax return if you\nmeet all of these conditions:",
                ),
                instruction(
                    "ny.source_documents.y203i_2025.section_0001",
                    "you were a Yonkers nonresident for the entire year; and",
                ),
            ],
        )

    reporting_self_employment = choice(
        context,
        "yonkers_reporting_self_employment_income",
        label="C Are you reporting income from self-employment (on line 2 below)? Yes",
        options={"no": "No", "yes": "Yes"},
    )

    if reporting_self_employment == "yes":
        return outcome(
            "must_file",
            reason="You must file Form Y-203 because your Yonkers income did not consist only of wages.",
            evidence=[
                instruction(
                    "ny.source_documents.y203i_2025.section_0001",
                    "You do not have to file a Yonkers nonresident earnings tax return if you\nmeet all of these conditions:",
                ),
                instruction(
                    "ny.source_documents.y203i_2025.section_0001",
                    "your income from Yonkers sources consisted only of wages; and",
                ),
            ],
        )

    wage_citation = instruction(
        "ny.source_documents.y203i_2025.section_0001",
        "Yonkers nonresident earnings tax was not more than $3,000; or you\nreceived wages from only one employer and the correct amount of\nYonkers nonresident earnings tax was withheld.",
    )

    gross_wages = fact(
        context,
        "gross_wages_and_other_employee_compensation",
        type="money",
        label="1 Gross wages and other employee compensation (see instructions; if claiming an allocation, include amount from line 22)",
    )

    if gross_wages is not None and gross_wages <= dollars(3000):
        return outcome(
            "not_required",
            reason="You do not have to file Form Y-203 because you do not have to file a NYS return, were a Yonkers nonresident all year, had only wage income, and total Yonkers wages were not more than $3,000.",
            evidence=[
                instruction(
                    "ny.source_documents.y203i_2025.section_0001",
                    "You do not have to file a Yonkers nonresident earnings tax return if you\nmeet all of these conditions:",
                ),
                instruction(
                    "ny.source_documents.y203i_2025.section_0001",
                    "you do not have to file a New York State income tax return; and",
                ),
                instruction(
                    "ny.source_documents.y203i_2025.section_0001",
                    "you were a Yonkers nonresident for the entire year; and",
                ),
                instruction(
                    "ny.source_documents.y203i_2025.section_0001",
                    "your income from Yonkers sources consisted only of wages; and",
                ),
                wage_citation,
            ],
        )

    single_employer_withheld = fact(
        context,
        "single_employer_and_tax_withheld",
        type="boolean",
        label="Did you receive wages from only one employer and was the correct amount of Yonkers nonresident earnings tax withheld?",
    )

    if single_employer_withheld:
        return outcome(
            "not_required",
            reason="You do not have to file Form Y-203 because you do not have to file a NYS return, were a Yonkers nonresident all year, had only wage income, and received wages from only one employer with the correct tax withheld.",
            evidence=[
                instruction(
                    "ny.source_documents.y203i_2025.section_0001",
                    "You do not have to file a Yonkers nonresident earnings tax return if you\nmeet all of these conditions:",
                ),
                instruction(
                    "ny.source_documents.y203i_2025.section_0001",
                    "you do not have to file a New York State income tax return; and",
                ),
                instruction(
                    "ny.source_documents.y203i_2025.section_0001",
                    "you were a Yonkers nonresident for the entire year; and",
                ),
                instruction(
                    "ny.source_documents.y203i_2025.section_0001",
                    "your income from Yonkers sources consisted only of wages; and",
                ),
                wage_citation,
            ],
        )

    return outcome(
        "must_file",
        reason="You must file Form Y-203 because your Yonkers wages exceeded $3,000 and you did not have correct tax withheld from a single employer.",
        evidence=[wage_citation],
    )
