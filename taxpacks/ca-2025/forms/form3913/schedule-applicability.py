@decision_rule(target="ca.form3913", kind="schedule")
def form3913_moving_expense_deduction(context):
    purpose = instruction("ca.source_documents.2025_3913_instructions.section_0004", "Use form FTB 3913 to figure your moving expense deduction for a move")
    reimbursements_rule = instruction("ca.source_documents.2025_3913_instructions.section_0003", "You can deduct the expenses that are more than your reimbursements in")
    retiree_survivor_rule = instruction("ca.source_documents.2025_3913_instructions.section_0008", "If you are a retiree or survivor who moved to a home in the United States")

    qualifying_move = fact(
        context,
        "moving_expense.qualifying_move_expenses_or_reimbursements_2025",
        type="boolean",
        label="In 2025, did you pay or incur moving expenses or receive moving reimbursements for a move (in 2025 or an earlier year) related to starting work at a new principal workplace, a military permanent change of station, or a move to a home in the United States or its territories as a qualifying retiree or survivor who lived outside the United States?",
    )
    if not qualifying_move:
        return outcome(
            "not_applicable",
            reason="No qualifying moving expenses paid or incurred or moving reimbursements received in 2025 for a new principal workplace, military permanent change of station, or qualifying retiree or survivor move.",
            evidence=[purpose, reimbursements_rule, retiree_survivor_rule],
        )

    moved_earlier_year = fact(
        context,
        "moving_expense.moved_in_earlier_year",
        type="boolean",
        label="Did your move occur in a year earlier than 2025?",
    )
    if moved_earlier_year:
        only_storage_fees = fact(
            context,
            "moving_expense.claiming_only_storage_fees_during_absence_from_us",
            type="boolean",
            label="Are you claiming only storage fees incurred during your absence from the United States?",
        )
        if only_storage_fees:
            storage_reimbursements_in_w2 = fact(
                context,
                "moving_expense.storage_fee_reimbursements_included_in_w2_box_1",
                type="boolean",
                label="Is any amount your employer or the government paid for those storage fees included in box 1 of your federal Form W-2 (answer Yes if no employer or government payment was made for the storage fees)?",
            )
            if storage_reimbursements_in_w2:
                storage_fees_rule = instruction("ca.source_documents.2025_3913_instructions.section_0011", "Do not file form FTB 3913 if all of the following apply:")
                storage_fees_earlier = instruction("ca.source_documents.2025_3913_instructions.section_0011", "You moved in an earlier year,")
                storage_fees_only = instruction("ca.source_documents.2025_3913_instructions.section_0011", "You are claiming only storage fees during your absence from the")
                storage_fees_w2 = instruction("ca.source_documents.2025_3913_instructions.section_0011", "included in box 1 of your federal Form W-2 (wages).")
                return outcome(
                    "not_applicable",
                    reason="Do not file form FTB 3913 when you moved in an earlier year, are claiming only storage fees during an absence from the United States, and any employer or government payment for those storage fees is included in box 1 of federal Form W-2.",
                    evidence=[storage_fees_rule, storage_fees_earlier, storage_fees_only, storage_fees_w2],
                )

    is_military = choice(context, "taxpayer.is_military_member", label="Before you begin: Are you a military member?", options={"no": "No", "yes": "Yes"})
    is_military_pcs = False
    if is_military == "yes":
        is_military_pcs = fact(
            context,
            "moving_expense.military_permanent_change_of_station",
            type="boolean",
            label="Was the move due to a permanent change of station under a military order while on active duty?",
        )

    is_retiree_or_survivor = False
    if not is_military_pcs:
        is_retiree_or_survivor = fact(
            context,
            "moving_expense.qualifying_retiree_or_survivor_outside_us",
            type="boolean",
            label="Are you moving to a home in the United States or its territories either (a) when permanently retiring with both your old principal workplace and old home outside the United States, or (b) as the spouse or dependent of a decedent whose principal workplace at death was outside the United States, starting the move within 6 months after death from a former home outside the United States where you lived with the decedent?",
        )

    if not is_retiree_or_survivor:
        new_workplace_outside_us = fact(
            context,
            "moving_expense.new_workplace_outside_us",
            type="boolean",
            label="Is your new principal workplace (or military permanent post of duty) outside the United States or its territories?",
        )
        if new_workplace_outside_us:
            is_us_citizen_or_resident_alien = fact(
                context,
                "taxpayer.is_us_citizen_or_resident_alien",
                type="boolean",
                label="Are you a U.S. citizen or resident alien?",
            )
            if not is_us_citizen_or_resident_alien:
                foreign_workplace_rule = instruction("ca.source_documents.2025_3913_instructions.section_0004", "new workplace is outside the United States or its territories, you must be")
                citizen_or_resident_rule = instruction("ca.source_documents.2025_3913_instructions.section_0004", "a U.S. citizen or resident alien to deduct your expenses.")
                return outcome(
                    "not_applicable",
                    reason="For a move to a new workplace outside the United States or its territories, you must be a U.S. citizen or resident alien to deduct your moving expenses.",
                    evidence=[purpose, foreign_workplace_rule, citizen_or_resident_rule],
                )

    if is_military_pcs:
        military_rule = instruction("ca.source_documents.2025_3913_instructions.section_0007", "If you are in the Armed Forces, you do not have to meet the distance and")
        return outcome(
            "required",
            reason="Military member moving due to a permanent change of station; distance and time tests do not apply.",
            evidence=[purpose, military_rule],
        )

    distance_rule = instruction("ca.source_documents.2025_3913_instructions.section_0005", "Your new principal workplace must be at least 50 miles farther from")
    distance_fail = instruction("ca.source_documents.2025_3913_instructions.section_0006", "No. You do not meet this test. You cannot deduct your")
    meets_distance = fact(
        context,
        "moving_expense.meets_distance_test",
        type="boolean",
        label="Is your new principal workplace (or, for a qualifying retiree or survivor under General Information C, your new home in the United States or its territories) at least 50 miles farther from your old home than your old workplace was (or at least 50 miles from your old home if you had no old workplace)?",
    )
    if not meets_distance:
        return outcome(
            "not_applicable",
            reason="The distance test is not met, so moving expenses cannot be deducted.",
            evidence=[distance_rule, distance_fail],
        )

    if is_retiree_or_survivor:
        retiree_distance_only = instruction("ca.source_documents.2025_3913_instructions.section_0008", "You are subject only to the distance test.")
        return outcome(
            "required",
            reason="Qualifying retiree or survivor moving from outside the United States to a home in the United States or its territories meets the distance test; the time test does not apply.",
            evidence=[purpose, retiree_survivor_rule, retiree_distance_only, distance_rule],
        )

    time_rule = instruction("ca.source_documents.2025_3913_instructions.section_0007", "If you are an employee, you must work full time in the general area of")
    meets_time = fact(
        context,
        "moving_expense.meets_time_test",
        type="boolean",
        label="Do you meet (or expect to meet) the time test for full-time work in the general area of your new workplace?",
    )
    if meets_time:
        return outcome(
            "required",
            reason="Both the distance test and the time test are met.",
            evidence=[purpose, distance_rule, time_rule],
        )

    exception_rule = instruction("ca.source_documents.2025_3913_instructions.section_0007", "You do not have to meet the time test if any of the following apply:")
    time_exception = fact(
        context,
        "moving_expense.time_test_exception_applies",
        type="boolean",
        label="Does an exception to the time test apply (job ended due to disability, transferred for employer's benefit, laid off or discharged other than for willful misconduct, or filing for a decedent)?",
    )
    if time_exception:
        return outcome(
            "required",
            reason="The distance test is met and an exception to the time test applies.",
            evidence=[purpose, distance_rule, exception_rule],
        )

    return outcome(
        "not_applicable",
        reason="The time test is not met and no exception applies.",
        evidence=[time_rule, exception_rule],
    )
