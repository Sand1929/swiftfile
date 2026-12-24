@decision_rule(target="ny.formit398", kind="schedule")
def formit398_filing_decision(context):
    if fact(
        context,
        "only_covered_property_institutional_investor",
        type="boolean",
        label="Is the depreciation solely for covered residential properties owned by an institutional real estate investor?",
    ):
        return outcome(
            "not_applicable",
            reason="Form IT-398 cannot be used to report depreciation amounts on covered properties owned by institutional real estate investors.",
            evidence=[
                instruction(
                    "ny.source_documents.it398_2025_fill_in.section_0002",
                    "Do not use Form IT-398 to report depreciation amounts on any covered\nproperties.",
                )
            ],
        )

    if fact(
        context,
        "depreciation_solely_from_passthrough",
        type="boolean",
        label="Are your New York depreciation adjustments solely from your share as a partner, beneficiary, or S corporation shareholder?",
    ):
        return outcome(
            "not_applicable",
            reason="Form IT-398 is completed only by the partnership or entity, not by each individual partner, beneficiary, or shareholder.",
            evidence=[
                instruction(
                    "ny.source_documents.it398_2025_fill_in.section_0001",
                    "Form IT‑398 should be completed only by the\npartnership, and not by each individual partner. This treatment is the same\nfor a beneficiary of an estate or trust that is on a fiscal-year basis.",
                )
            ],
        )

    claimed_special_depreciation = fact(
        context,
        "claimed_federal_special_depreciation",
        type="boolean",
        label="Did you claim accelerated cost recovery system (ACRS) depreciation on your federal return for property placed in service beginning after May 31, 2003 (except resurgence zone or New York liberty zone property)?",
    )
    disposed_of_qualifying_property = fact(
        context,
        "disposed_of_168k_property",
        type="boolean",
        label="Did you dispose of IRC § 168(k) property placed in service inside or outside NYS after May 31, 2003 (except resurgence zone or New York liberty zone property)?",
    )

    if claimed_special_depreciation or disposed_of_qualifying_property:
        return outcome(
            "required",
            reason="Form IT-398 is required to compute New York State depreciation adjustments for IRC § 168(k) property.",
            evidence=[
                instruction(
                    "ny.source_documents.it398_2025_fill_in.section_0001",
                    "If you claimed accelerated cost recovery system (ACRS) depreciation on\nyour federal return for property placed in service beginning after May 31,\n2003 [except for resurgence zone property and New York liberty zone\nproperty described in IRC § 1400L(b)(2)], complete Part 1.",
                ),
                instruction(
                    "ny.source_documents.it398_2025_fill_in.section_0001",
                    "Use this form to compute your NYS adjustments for NYS depreciation\nand federal depreciation deductions.",
                ),
                instruction(
                    "ny.source_documents.it398_2025_fill_in.section_0005",
                    "If you dispose of IRC § 168(k) property [except for resurgence\nzone property and New York liberty zone property described in IRC\n§ 1400L(b)(2)] that you placed in service inside or outside NYS after\nMay 31, 2003, you must adjust your NYS income by the difference\nbetween the total NYS depreciation deduction and the total federal\ndepreciation deduction claimed on that property.",
                ),
            ],
        )

    return outcome(
        "not_applicable",
        reason="Taxpayer did not claim federal special depreciation on qualifying property placed in service after May 31, 2003, and did not dispose of such property.",
        evidence=[
            instruction(
                "ny.source_documents.it398_2025_fill_in.section_0001",
                "If you claimed accelerated cost recovery system (ACRS) depreciation on\nyour federal return for property placed in service beginning after May 31,\n2003 [except for resurgence zone property and New York liberty zone\nproperty described in IRC § 1400L(b)(2)], complete Part 1.",
            ),
            instruction(
                "ny.source_documents.it398_2025_fill_in.section_0005",
                "If you dispose of IRC § 168(k) property [except for resurgence\nzone property and New York liberty zone property described in IRC\n§ 1400L(b)(2)] that you placed in service inside or outside NYS after\nMay 31, 2003, you must adjust your NYS income by the difference\nbetween the total NYS depreciation deduction and the total federal\ndepreciation deduction claimed on that property.",
            ),
        ],
    )
