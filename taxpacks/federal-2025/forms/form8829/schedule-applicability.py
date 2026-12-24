@decision_rule(target="federal.form8829", kind="schedule")
def form8829_schedule_requirement(context):
    has_home_office = election(
        context,
        "has_schedule_c_home_office_expenses",
        label="Do you have expenses for business use of your home allocable to Schedule C?",
    )
    if not has_home_office:
        return outcome(
            "not_applicable",
            reason="Taxpayer does not have expenses for business use of home on Schedule C.",
            evidence=[
                instruction(
                    "federal.source_documents.i8829.section_0004",
                    "Use Form 8829 to figure the allowable expenses for business use of your home on Schedule C (Form 1040) and any carryover to 2026 of amounts not deductible in 2025.",
                )
            ],
        )

    is_employee = fact(
        context,
        "is_employee_home_office_expenses",
        type="boolean",
        label="Are the expenses for business use of your home as an employee?",
    )
    if is_employee:
        return outcome(
            "not_applicable",
            reason="Expenses for business use of home as an employee cannot be deducted on personal return.",
            evidence=[
                instruction(
                    "federal.source_documents.i8829.section_0004",
                    "You have expenses for business use of your home as an employee.",
                )
            ],
        )

    is_partner_or_sched_f = fact(
        context,
        "is_partner_or_schedule_f_home_office_expenses",
        type="boolean",
        label="Are you claiming actual expenses for business use of your home as a partner or on Schedule F?",
    )
    if is_partner_or_sched_f:
        return outcome(
            "not_applicable",
            reason="Expenses for business use of home as a partner or on Schedule F are not reported on Form 8829.",
            evidence=[
                instruction(
                    "federal.source_documents.i8829.section_0004",
                    "You are claiming actual expenses for business use of your home as a partner or you are claiming these expenses on Schedule F (Form 1040).",
                )
            ],
        )

    allocable_to_inventory = fact(
        context,
        "all_home_office_expenses_allocable_to_inventory",
        type="boolean",
        label="Are all of the expenses for business use of your home properly allocable to inventory costs?",
    )
    if allocable_to_inventory:
        return outcome(
            "not_applicable",
            reason="Expenses allocable to inventory costs are reported in Schedule C, Part III, not Form 8829.",
            evidence=[
                instruction(
                    "federal.source_documents.i8829.section_0004",
                    "All of the expenses for business use of your home are properly allocable to inventory costs.",
                )
            ],
        )

    uses_simplified = election(
        context,
        "elect_simplified_method_for_home_office",
        label="Have you elected to use the simplified method for your home for 2025?",
    )
    if uses_simplified:
        other_home_actual = fact(
            context,
            "has_other_home_using_actual_expenses_form_8829",
            type="boolean",
            label="Did you also use another home for business during 2025 for which you are claiming actual expenses on Form 8829?",
        )
        if not other_home_actual:
            return outcome(
                "not_applicable",
                reason="Taxpayer elected to use the simplified method for business use of home for 2025.",
                evidence=[
                    instruction(
                        "federal.source_documents.i8829.section_0004",
                        "You have elected to use the simplified method for your home for 2025.",
                    )
                ],
            )

    return outcome(
        "required",
        reason="Taxpayer is claiming actual expenses for business use of home on Schedule C and must file Form 8829.",
        evidence=[
            instruction(
                "federal.source_documents.i8829.section_0004",
                "Use Form 8829 to figure the allowable expenses for business use of your home on Schedule C (Form 1040) and any carryover to 2026 of amounts not deductible in 2025.",
            )
        ],
    )
