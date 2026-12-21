@decision_rule(target="federal.schedulec", kind="schedule")
def schedule_c_requirement(context):
    general = instruction(
        "federal.source_documents.i1040sc.section_0005",
        "Use Schedule C (Form 1040) to report income or (loss) from a business you operated or a profession you practiced as a sole proprietor.",
    )
    not_business = instruction(
        "federal.source_documents.i1040sc.section_0005",
        "For example, a sporadic activity, a not-for-profit activity, or a hobby does not qualify as a business.",
    )
    statutory_cite = instruction(
        "federal.source_documents.i1040sc.section_0022",
        "report your income and expenses related to that income on Schedule C",
    )
    farm_cite = instruction(
        "federal.source_documents.i1040sc.section_0006",
        "Schedule F (Form 1040) to report profit or (loss) from farming.",
    )

    is_statutory = fact(
        context,
        "statutory_employee",
        type="boolean",
        label="1 Check the box if this income was reported to you on Form W-2 and the \u201cStatutory employee\u201d box on that form was checked",
    )
    if is_statutory:
        return outcome(
            "required",
            reason="Statutory employee income and expenses are reported on Schedule C.",
            evidence=[statutory_cite],
        )

    has_business = fact(
        context,
        "operated_sole_proprietor_business",
        type="boolean",
        label="Did you operate a business or practice a profession as a sole proprietor (including a single-member LLC or qualified joint venture) for income or profit with continuity and regularity?",
    )
    if not has_business:
        return outcome(
            "not_applicable",
            reason="No sole-proprietor business or profession to report on Schedule C.",
            evidence=[general, not_business],
        )

    is_farming = fact(
        context,
        "schedulec_activity_is_farming",
        type="boolean",
        label="Is this particular business a farming activity (reported on Schedule F instead of Schedule C)?",
    )
    if is_farming:
        return outcome(
            "not_applicable",
            reason="This activity is farming, which is reported on Schedule F rather than Schedule C.",
            evidence=[farm_cite],
        )

    return outcome(
        "required",
        reason="You operated a nonfarm business or profession as a sole proprietor; report it on Schedule C even if you also file Schedule F for a separate farming activity.",
        evidence=[general, farm_cite],
    )
