@decision_rule(target="ny.formit204ll", kind="schedule")
def form_it204_ll_requirement(context):
    no_ny_source_evidence = instruction(
        "ny.source_documents.it204lli_2025.section_0001",
        "a partnership, LLC, or LLP with no income, gain, loss, or\n"
        "deduction from New York sources regardless of whether or\n"
        "not you are formed under the laws of New York State or are\n"
        "dormant; or",
    )

    has_ny_source = choice(
        context,
        "has_ny_source_income",
        label="1 Did this entity have any income, gain, loss, or deduction derived from New York sources during the 2025 tax year? (see instructions) Yes",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )

    if has_ny_source != "yes":
        return outcome(
            "not_applicable",
            reason="The entity had no income, gain, loss, or deduction from New York sources.",
            evidence=[no_ny_source_evidence],
        )

    entity = choice(
        context,
        "entity_type",
        label="Regular partnership",
        options={
            "llc_or_llp": "LLC or LLP",
            "regular_partnership": "Regular partnership",
        },
    )

    if entity == "llc_or_llp":
        is_disregarded = fact(
            context,
            "is_disregarded_entity",
            type="boolean",
            label="Is the LLC a disregarded entity for federal income tax purposes?",
        )
        if is_disregarded:
            return outcome(
                "required",
                reason="An LLC that is a disregarded entity for federal income tax purposes with New York source income must file Form IT-204-LL.",
                evidence=[
                    instruction(
                        "ny.source_documents.it204lli_2025.section_0001",
                        "limited liability company (LLC) that is a disregarded entity for\nfederal income tax purposes that has income, gain, loss, or\ndeduction from New York State sources; or",
                    ),
                ],
            )
        return outcome(
            "required",
            reason="An LLC or LLP with income, gain, loss, or deduction from New York State sources that is required to file a partnership return must file Form IT-204-LL.",
            evidence=[
                instruction(
                    "ny.source_documents.it204lli_2025.section_0001",
                    "domestic or foreign LLC (including a limited liability investment\ncompany [LLIC] or a limited liability trust company [LLTC]),\nor limited liability partnership (LLP) that is required to file a\nNew York State partnership return and that has income, gain,\nloss, or deduction from New York State sources; or",
                ),
            ],
        )

    reg_partnership_threshold = instruction(
        "ny.source_documents.it204lli_2025.section_0014",
        "If the amount entered on line 4 is less than\n$1,000,000, or the partnership had no New York source gross\nincome, no NYS filing fee is due. Do not file this form.",
    )

    if entity != "regular_partnership":
        return outcome(
            "not_applicable",
            reason="Entity type has not been identified as an LLC, LLP, or regular partnership required to file Form IT-204-LL.",
            evidence=[reg_partnership_threshold],
        )

    ws_1 = fact(
        context,
        "ny_source_gross_income_worksheet_line_1_b",
        type="money",
        label="New York source gross income from federal Form 1065, line 1c (worksheet line 1, column B)",
    )
    ws_2 = fact(
        context,
        "ny_source_gross_income_worksheet_line_2_b",
        type="money",
        label="New York source gross income from federal Form 1065, Schedule K, line 5 (worksheet line 2, column B)",
    )
    ws_3 = fact(
        context,
        "ny_source_gross_income_worksheet_line_3_b",
        type="money",
        label="New York source gross income from federal Form 1065, Schedule K, line 6a (worksheet line 3, column B)",
    )
    ws_4 = fact(
        context,
        "ny_source_gross_income_worksheet_line_4_b",
        type="money",
        label="New York source gross income from federal Form 1065, Schedule K, line 7 (worksheet line 4, column B)",
    )
    ws_5 = fact(
        context,
        "ny_source_gross_income_worksheet_line_5_b",
        type="money",
        label="New York source income (not losses) included on federal Form 1065, Schedule K, line 11 (worksheet line 5, column B)",
    )
    ws_6 = fact(
        context,
        "ny_source_gross_income_worksheet_line_6_b",
        type="money",
        label="New York source gains (not losses) from federal Form 8949 and Form 1065, Schedule D (worksheet line 6, column B)",
    )
    ws_7 = fact(
        context,
        "ny_source_gross_income_worksheet_line_7_b",
        type="money",
        label="New York source gains (not losses) from federal Form 4797 (worksheet line 7, column B)",
    )
    ws_8 = fact(
        context,
        "ny_source_gross_income_worksheet_line_8_b",
        type="money",
        label="New York source gross income from federal Form 8825, line 18a (worksheet line 8, column B)",
    )
    ws_9 = fact(
        context,
        "ny_source_gross_income_worksheet_line_9_b",
        type="money",
        label="New York source income (not loss) from federal Schedule F (Form 1040), line 9 (worksheet line 9, column B)",
    )
    ws_10 = fact(
        context,
        "ny_source_gross_income_worksheet_line_10_b",
        type="money",
        label="New York source gross income from federal Schedule F (Form 1040), line 1b (worksheet line 10, column B)",
    )
    ws_11 = fact(
        context,
        "ny_source_gross_income_worksheet_line_11_b",
        type="money",
        label="New York source income (not losses) included on federal Form 1065, Schedule K, line 3a, not included above (worksheet line 11, column B)",
    )
    ws_12 = fact(
        context,
        "ny_source_gross_income_worksheet_line_12_b",
        type="money",
        label="New York source income (not losses) included on federal Form 1065, line 4, from estates and trusts not included above (worksheet line 12, column B)",
    )
    ws_13 = fact(
        context,
        "ny_source_gross_income_worksheet_line_13_b",
        type="money",
        label="New York source income (not losses) included on federal Form 1065, line 7, not included above (worksheet line 13, column B)",
    )
    ws_14 = fact(
        context,
        "ny_source_gross_income_worksheet_line_14_b",
        type="money",
        label="New York source gross income from lower tiered partnerships (worksheet line 14, column B)",
    )

    ny_gross_income = (
        (ws_1 if ws_1 is not None else dollars(0))
        + (ws_2 if ws_2 is not None else dollars(0))
        + (ws_3 if ws_3 is not None else dollars(0))
        + (ws_4 if ws_4 is not None else dollars(0))
        + (ws_5 if ws_5 is not None else dollars(0))
        + (ws_6 if ws_6 is not None else dollars(0))
        + (ws_7 if ws_7 is not None else dollars(0))
        + (ws_8 if ws_8 is not None else dollars(0))
        + (ws_9 if ws_9 is not None else dollars(0))
        + (ws_10 if ws_10 is not None else dollars(0))
        + (ws_11 if ws_11 is not None else dollars(0))
        + (ws_12 if ws_12 is not None else dollars(0))
        + (ws_13 if ws_13 is not None else dollars(0))
        + (ws_14 if ws_14 is not None else dollars(0))
    )

    if ny_gross_income >= dollars(1000000):
        return outcome(
            "required",
            reason="A regular partnership with New York source gross income of at least $1,000,000 for the preceding tax year must file Form IT-204-LL.",
            evidence=[
                instruction(
                    "ny.source_documents.it204lli_2025.section_0001",
                    "regular partnership (those that are not an LLC or LLP) that is\nrequired to file a New York partnership return that has income,\ngain, loss, or deduction from New York State sources, and\nhad New York source gross income for the preceding tax year\nof at least $1 million.",
                ),
                reg_partnership_threshold,
            ],
        )

    return outcome(
        "not_applicable",
        reason="A regular partnership with New York source gross income of less than $1,000,000 is not required to file Form IT-204-LL.",
        evidence=[
            reg_partnership_threshold,
        ],
    )
