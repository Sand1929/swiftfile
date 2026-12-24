@field_rule(
    target="ma.source_documents.2025_schedule_y.page_1.field_1",
    type="text",
    mode="user_entry",
)
def schedule_y_primary_first_name(context):
    first_name = fact(
        context,
        "primary_first_name",
        type="text",
        label="First name",
    )
    return value(first_name, evidence=[embedded("FIRST NAME")])


@field_rule(
    target="ma.source_documents.2025_schedule_y.page_1.field_2",
    type="text",
    mode="user_entry",
)
def schedule_y_primary_middle_initial(context):
    middle_initial = fact(
        context,
        "primary_middle_initial",
        type="text",
        label="Middle initial",
    )
    return value(middle_initial, evidence=[embedded("M.I.")])


@field_rule(
    target="ma.source_documents.2025_schedule_y.page_1.field_3",
    type="text",
    mode="user_entry",
)
def schedule_y_primary_last_name(context):
    last_name = fact(
        context,
        "primary_last_name",
        type="text",
        label="Last name",
    )
    return value(last_name, evidence=[embedded("LAST NAME")])


@field_rule(
    target="ma.source_documents.2025_schedule_y.page_1.field_4",
    type="text",
    mode="user_entry",
)
def schedule_y_primary_ssn(context):
    ssn = fact(
        context,
        "primary_ssn",
        type="text",
        label="Social Security number",
    )
    return value(ssn, evidence=[embedded("SOCIAL SECURITY NUMBER")])


@field_rule(
    target="ma.source_documents.2025_schedule_y.page_1.field_5",
    type="money",
    mode="calculated",
    provides="penalty_early_savings_withdrawal_deduction",
)
def schedule_y_line_2_penalty_early_savings_withdrawal(context):
    form_label = embedded(
        "Line 2. Penalty on early savings withdrawal (from U.S. return). (Nonresidents and part-year residents,this deduction must be related to income reported on Form 1-NR/PY)."
    )
    _is_fy_res = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    nrpy_personal_exemption = (
        None
        if (
            _is_fy_res is True
            or (
                _is_fy_res is None
                and semantic_value(context, "return.exemptions.personal", type="money") is not None
            )
        )
        else semantic_value(
            context,
            "total_5_percent_income",
            type="money",
        )
    )
    if nrpy_personal_exemption is not None:
        nrpy_note = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0002",
            "Note: Some of the deductions reported on Schedule\nY may be limited because of your nonresidency or\npart-year residency status. For more information\nsee Nonresident Deduction and Exemption Ratio\nand Schedule R/NR instructions.",
        )
        line_2_instruction = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0002",
            "This\ndeduction is the same as the amount allowable on\nU.S. Form 1040, Schedule 1, line 18. Enter this\namount in line 2 of Schedule Y.",
        )
        residency = choice(
            context,
            "residency_status",
            label="Residency status",
            options={
                "nonresident": "Nonresident",
                "part_year_resident": "Part-year resident",
                "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
                "nonresident_composite_return": "Nonresident composite return",
            },
        )
        if residency == "nonresident_composite_return":
            return no_value(evidence=[form_label])
        if residency == "both_nonresident_and_part_year_resident":
            rnr_penalty = semantic_value(
                context,
                "penalty_early_savings_withdrawal_total",
                type="money",
            )
            if rnr_penalty is None:
                return no_value(evidence=[form_label, nrpy_note, line_2_instruction])
            return value(rnr_penalty, evidence=[form_label, nrpy_note, line_2_instruction])
    else:
        line_2_instruction = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0003",
            "U.S. Form 1040, Schedule 1, line 18.\nEnter this amount in line 2 of Schedule Y.",
        )

    penalty = fact(
        context,
        "penalty_early_savings_withdrawal_from_us_form_1040_schedule_1",
        type="money",
        label="Penalty on early savings withdrawal from U.S. Form 1040, Schedule 1, line 18",
        description="Penalty on early savings withdrawal allowable on U.S. Form 1040, Schedule 1, line 18, related to savings interest reported on your Massachusetts return or a prior-year Massachusetts return.",
    )
    if penalty is None:
        return no_value(evidence=[form_label, line_2_instruction])
    return value(penalty, evidence=[form_label, line_2_instruction])

@field_rule(
    target="ma.source_documents.2025_schedule_y.page_1.field_6",
    type="money",
    mode="calculated",
    provides="deductible_alimony_paid",
)
def schedule_y_line_3_deductible_alimony_paid(context):
    form_label = embedded(
        "Line 3. Amount of deductible alimony paid (from U.S. return; see instructions). Part-year residents, enter the amount paid while a Massachusetts resident; nonresidents, multiply alimony paid by line 14g of Form 1-NR/PY."
    )
    _is_fy_res = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    nrpy_personal_exemption = (
        None
        if (
            _is_fy_res is True
            or (
                _is_fy_res is None
                and semantic_value(context, "return.exemptions.personal", type="money") is not None
            )
        )
        else semantic_value(
            context,
            "total_5_percent_income",
            type="money",
        )
    )
    if nrpy_personal_exemption is not None:
        nrpy_note = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0002",
            "Note: Some of the deductions reported on Schedule\nY may be limited because of your nonresidency or\npart-year residency status. For more information\nsee Nonresident Deduction and Exemption Ratio\nand Schedule R/NR instructions.",
        )
        residency = choice(
            context,
            "residency_status",
            label="Residency status",
            options={
                "nonresident": "Nonresident",
                "part_year_resident": "Part-year resident",
                "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
                "nonresident_composite_return": "Nonresident composite return",
            },
        )
        if residency == "nonresident_composite_return":
            return no_value(evidence=[form_label])
        if residency == "both_nonresident_and_part_year_resident":
            rnr_alimony = semantic_value(
                context,
                "deductible_alimony_paid_total_adjusted",
                type="money",
            )
            if rnr_alimony is None:
                return no_value(evidence=[form_label, nrpy_note])
            return value(rnr_alimony, evidence=[form_label, nrpy_note])
        if residency == "part_year_resident":
            part_year_instruction = instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0002",
                "Part-year residents, enter in Schedule Y, line 3\nthe total deductible alimony and separate main\u00ad\ntenance paid to your former spouse as reported\non U.S. Form 1040, Schedule 1, line 19a, reduced\nby the amount paid while you were a nonresident.",
            )
            total_alimony = fact(
                context,
                "deductible_alimony_paid_from_us_form_1040_schedule_1",
                type="money",
                label="Deductible alimony paid from U.S. Form 1040, Schedule 1, line 19a",
                description="Total deductible alimony and separate maintenance paid to your former spouse as reported on U.S. Form 1040, Schedule 1, line 19a.",
            )
            if total_alimony is None:
                return no_value(evidence=[form_label, nrpy_note, part_year_instruction])
            nonresident_alimony = fact(
                context,
                "alimony_paid_while_nonresident",
                type="money",
                label="Deductible alimony paid while a nonresident",
                description="Portion of deductible alimony and separate maintenance from U.S. Form 1040, Schedule 1, line 19a paid while you were a nonresident of Massachusetts.",
            )
            if nonresident_alimony is None:
                nonresident_alimony = dollars(0)
            return value(
                max(dollars(0), total_alimony - nonresident_alimony),
                evidence=[form_label, nrpy_note, part_year_instruction],
            )
        if residency in ("nonresident",):
            nonresident_instruction = instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0002",
                "Nonres idents, multiply the amount of alimony\nand separate maintenance paid on your U.S. Form\n1040, Schedule 1, line 19a, by Form 1-NR/PY,\nline 14g to determine the amount you may claim\nagainst Massachusetts income.",
            )
            total_alimony = fact(
                context,
                "deductible_alimony_paid_from_us_form_1040_schedule_1",
                type="money",
                label="Deductible alimony paid from U.S. Form 1040, Schedule 1, line 19a",
                description="Total deductible alimony and separate maintenance paid to your former spouse as reported on U.S. Form 1040, Schedule 1, line 19a.",
            )
            if total_alimony is None:
                return no_value(evidence=[form_label, nrpy_note, nonresident_instruction])
            ratio = semantic_value(
                context,
                "nonresident_deduction_and_exemption_ratio",
                type="rate",
            )
            if ratio is None:
                return no_value(evidence=[form_label, nrpy_note, nonresident_instruction])
            return value(
                round_dollars(total_alimony * ratio),
                evidence=[form_label, nrpy_note, nonresident_instruction],
            )
        return no_value(evidence=[form_label, nrpy_note])

    form_1_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0003",
        "Enter in Schedule Y, line 3 the total deductible ali\u00ad\nmony paid to your former spouse as reported on\nU.S. Form 1040, Schedule 1, line 19a.",
    )
    total_alimony = fact(
        context,
        "deductible_alimony_paid_from_us_form_1040_schedule_1",
        type="money",
        label="Deductible alimony paid from U.S. Form 1040, Schedule 1, line 19a",
        description="Total deductible alimony and separate maintenance paid to your former spouse as reported on U.S. Form 1040, Schedule 1, line 19a.",
    )
    if total_alimony is None:
        return no_value(evidence=[form_label, form_1_instruction])
    return value(total_alimony, evidence=[form_label, form_1_instruction])


@field_rule(
    target="ma.source_documents.2025_schedule_y.page_1.field_7",
    type="money",
    mode="calculated",
    provides="firefighter_police_officer_excludible_income",
)
def schedule_y_line_4a_firefighter_police_excludible_income(context):
    form_label = embedded(
        "Line 4a. Income received by a firefighter or police officer excludible under MGL ch 41, § 111F included in Form 1, line 3 or Form 1-NR/PY, line 5."
    )
    _is_fy_res = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    nrpy_personal_exemption = (
        None
        if (
            _is_fy_res is True
            or (
                _is_fy_res is None
                and semantic_value(context, "return.exemptions.personal", type="money") is not None
            )
        )
        else semantic_value(
            context,
            "total_5_percent_income",
            type="money",
        )
    )
    if nrpy_personal_exemption is not None:
        nrpy_note = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0002",
            "Note: Some of the deductions reported on Schedule\nY may be limited because of your nonresidency or\npart-year residency status. For more information\nsee Nonresident Deduction and Exemption Ratio\nand Schedule R/NR instructions.",
        )
        line_4a_instruction = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0002",
            "Enter any excludible amount of income received\nwhile you were a firefighter or police officer inca\u00ad\npacitated in the line of duty in line 4a of Schedule Y\nthat was included in Form 1-NR/PY, line 5.",
        )
        residency = choice(
            context,
            "residency_status",
            label="Residency status",
            options={
                "nonresident": "Nonresident",
                "part_year_resident": "Part-year resident",
                "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
                "nonresident_composite_return": "Nonresident composite return",
            },
        )
        if residency == "nonresident_composite_return":
            return no_value(evidence=[form_label])
        if residency == "both_nonresident_and_part_year_resident":
            rnr_income = semantic_value(
                context,
                "incapacitated_firefighter_police_income_total",
                type="money",
            )
            if rnr_income is None:
                return no_value(evidence=[form_label, nrpy_note, line_4a_instruction])
            return value(rnr_income, evidence=[form_label, nrpy_note, line_4a_instruction])
    else:
        line_4a_instruction = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0003",
            "Enter any excludible amount of income received\nwhile you were a firefighter or police officer inca\u00ad\npacitated in the line of duty in line 4a of Schedule\nY that was included in Form 1, line 3.",
        )

    excludible_income = fact(
        context,
        "firefighter_police_officer_excludible_income_from_form_w2",
        type="money",
        label="Excludible firefighter or police officer income from Form W-2",
        description="Excludible amount of income received while a firefighter or police officer incapacitated in the line of duty under MGL ch 41, § 111F, reported on Form W-2 and included in Form 1, line 3 or Form 1-NR/PY, line 5.",
    )
    if excludible_income is None:
        return no_value(evidence=[form_label, line_4a_instruction])
    return value(excludible_income, evidence=[form_label, line_4a_instruction])


@field_rule(
    target="ma.source_documents.2025_schedule_y.page_1.field_8",
    type="money",
    mode="calculated",
    provides="income_exempt_under_us_tax_treaty",
)
def schedule_y_line_4b_income_exempt_under_us_tax_treaty(context):
    form_label = embedded(
        "Line 4b. Income exempt under U.S. tax treaty included in Form 1, line 3 or Form 1-NR/PY, line 5."
    )
    _is_fy_res = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    nrpy_personal_exemption = (
        None
        if (
            _is_fy_res is True
            or (
                _is_fy_res is None
                and semantic_value(context, "return.exemptions.personal", type="money") is not None
            )
        )
        else semantic_value(
            context,
            "total_5_percent_income",
            type="money",
        )
    )
    if nrpy_personal_exemption is not None:
        nrpy_note = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0002",
            "Note: Some of the deductions reported on Schedule\nY may be limited because of your nonresidency or\npart-year residency status. For more information\nsee Nonresident Deduction and Exemption Ratio\nand Schedule R/NR instructions.",
        )
        line_4b_instruction = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0002",
            "If you were a qualifying student or a taxpayer with\nincome exempt under a U.S. tax treaty, enter any\n\nexcludible amount of income received that was ex-\nempt under a U.S. tax treaty in line 4b of Schedule\nY that was included in Form 1-NR/PY, line 5.",
        )
        residency = choice(
            context,
            "residency_status",
            label="Residency status",
            options={
                "nonresident": "Nonresident",
                "part_year_resident": "Part-year resident",
                "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
                "nonresident_composite_return": "Nonresident composite return",
            },
        )
        if residency == "nonresident_composite_return":
            return no_value(evidence=[form_label])
        if residency == "both_nonresident_and_part_year_resident":
            rnr_treaty_income = semantic_value(
                context,
                "exempt_under_tax_treaty_total",
                type="money",
            )
            if rnr_treaty_income is None:
                return no_value(evidence=[form_label, nrpy_note, line_4b_instruction])
            return value(rnr_treaty_income, evidence=[form_label, nrpy_note, line_4b_instruction])
    else:
        line_4b_instruction = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0003",
            "If you were a qualifying student or a taxpayer with\nincome exempt under a United States tax treaty,\nenter any excludible amount of income received\nthat was exempt under such tax treaty in line 4b\nof Schedule Y that was included in Form 1, line 3,\nand fill in the appropriate oval.",
        )

    treaty_income = fact(
        context,
        "income_exempt_under_us_tax_treaty_from_form_w2_or_1042_s",
        type="money",
        label="Income exempt under U.S. tax treaty from Form W-2 or Form 1042-S",
        description="Excludible amount of income received by a qualifying student or taxpayer that is exempt under a U.S. tax treaty, reported on Form W-2 or Form 1042-S and included in Form 1, line 3 or Form 1-NR/PY, line 5.",
    )
    if treaty_income is None:
        return no_value(evidence=[form_label, line_4b_instruction])
    return value(treaty_income, evidence=[form_label, line_4b_instruction])

@field_rule(
    target="ma.source_documents.2025_schedule_y.page_1.field_9",
    type="money",
    mode="calculated",
    provides="moving_expenses_armed_forces_deduction",
)
def schedule_y_line_5_moving_expenses_armed_forces(context):
    form_label = embedded(
        "Line 5. Moving expenses for members of the Armed Forces (from U.S. return; see instructions)."
    )
    _is_fy_res = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    nrpy_personal_exemption = (
        None
        if (
            _is_fy_res is True
            or (
                _is_fy_res is None
                and semantic_value(context, "return.exemptions.personal", type="money") is not None
            )
        )
        else semantic_value(
            context,
            "total_5_percent_income",
            type="money",
        )
    )
    if nrpy_personal_exemption is not None:
        nrpy_note = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0002",
            "Note: Some of the deductions reported on Schedule\nY may be limited because of your nonresidency or\npart-year residency status. For more information\nsee Nonresident Deduction and Exemption Ratio\nand Schedule R/NR instructions.",
        )
        nrpy_line_5_instruction = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0002",
            "For tax years 2018 through 2026, for qualifying\nmembers of the Armed Forces, enter in Sched\u00ad\nule Y, line 5 the amount of deductible moving ex\u00ad\npenses as reported on U.S. Form 1040, Schedule\n1, line 14, as adjusted to reflect only those de\u00ad\nductible moving expenses that relate to moving\nto or from Massachusetts.",
        )
        residency = choice(
            context,
            "residency_status",
            label="Residency status",
            options={
                "nonresident": "Nonresident",
                "part_year_resident": "Part-year resident",
                "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
                "nonresident_composite_return": "Nonresident composite return",
            },
        )
        if residency == "nonresident_composite_return":
            return no_value(evidence=[form_label])
        if residency == "both_nonresident_and_part_year_resident":
            rnr_moving_expenses = semantic_value(
                context,
                "moving_expenses_armed_forces_total",
                type="money",
            )
            if rnr_moving_expenses is None:
                return no_value(
                    evidence=[form_label, nrpy_note, nrpy_line_5_instruction]
                )
            return value(
                rnr_moving_expenses,
                evidence=[form_label, nrpy_note, nrpy_line_5_instruction],
            )
        if residency in (
            "part_year_resident",
            "nonresident",
        ):
            ws_line_1 = instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "1. Transportation and storage of household\ngoods and personal effects\nin 2025 . . . . . . . .",
            )
            ws_line_2 = instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "2. Travel (including lodging) from\nyour old home to your new home\nDo not include cost of\nmeals . . . . . . . . .",
            )
            ws_line_3 = instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "3. Add lines 1 and 2 . . .",
            )
            ws_line_4 = instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "4. Enter the total amount the government\npaid you for the expenses listed on lines 1\nand 2 that is not included in box 16 of your\nForm W-2 (wages) This amount should be\nshown in box 12 of your\nForm W-2 with code P . .",
            )
            ws_line_5 = instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0003",
                "5. If line 4 is more than line 3, you are not\nentitled to this deduction If line 4 is less\nthan line 3, subtract line 4 from line 3 and\nenter the result here and on\nSchedule Y, line 5 . . . .",
            )
            line_1 = fact(
                context,
                "moving_expenses_armed_forces_transportation_and_storage",
                type="money",
                label="Transportation and storage of household goods and personal effects in 2025",
                description="Qualified Armed Forces moving expenses for transportation and storage of household goods and personal effects in 2025 related to moving to or from Massachusetts due to a permanent change of station.",
            )
            line_2 = fact(
                context,
                "moving_expenses_armed_forces_travel_and_lodging",
                type="money",
                label="Travel (including lodging) from old home to new home (excluding meals)",
                description="Qualified Armed Forces moving expenses for travel (including lodging, excluding meals) from your old home to your new home in 2025 related to moving to or from Massachusetts due to a permanent change of station.",
            )
            if line_1 is None and line_2 is None:
                return no_value(
                    evidence=[
                        form_label,
                        nrpy_note,
                        nrpy_line_5_instruction,
                        ws_line_1,
                        ws_line_2,
                    ]
                )
            line_1_amount = dollars(0) if line_1 is None else line_1
            line_2_amount = dollars(0) if line_2 is None else line_2
            line_3 = line_1_amount + line_2_amount
            line_4 = fact(
                context,
                "moving_expenses_armed_forces_government_payments",
                type="money",
                label="Government payments for moving expenses (Form W-2, box 12, code P)",
                description="Total amount the government paid you for the moving expenses listed on lines 1 and 2 that is not included in box 16 of your Form W-2 (wages), shown in box 12 of your Form W-2 with code P.",
            )
            line_4_amount = dollars(0) if line_4 is None else line_4
            deduction = max(dollars(0), line_3 - line_4_amount)
            return value(
                deduction,
                evidence=[
                    form_label,
                    nrpy_note,
                    nrpy_line_5_instruction,
                    ws_line_1,
                    ws_line_2,
                    ws_line_3,
                    ws_line_4,
                    ws_line_5,
                ],
            )
        return no_value(evidence=[form_label, nrpy_note, nrpy_line_5_instruction])

    form_1_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0003",
        "For tax years 2018 through 2026, for qualifying\nmembers of the Armed Forces, enter in Sched\u00ad\nule Y, line 5 the amount of moving expenses as\nreported on U.S. Form 1040, Schedule 1, line 14.",
    )
    moving_expenses = fact(
        context,
        "moving_expenses_armed_forces_from_us_form_1040_schedule_1",
        type="money",
        label="Moving expenses for members of the Armed Forces from U.S. Form 1040, Schedule 1, line 14",
        description="Amount of moving expenses for qualifying members of the Armed Forces as reported on U.S. Form 1040, Schedule 1, line 14.",
    )
    if moving_expenses is None:
        return no_value(evidence=[form_label, form_1_instruction])
    return value(moving_expenses, evidence=[form_label, form_1_instruction])

@field_rule(
    target="ma.source_documents.2025_schedule_y.page_1.field_10",
    type="money",
    mode="calculated",
    provides="medical_savings_account_deduction",
)
def schedule_y_line_6_medical_savings_account(context):
    form_label = embedded("Line 6. Medical savings account deduction.")
    _is_fy_res = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    nrpy_personal_exemption = (
        None
        if (
            _is_fy_res is True
            or (
                _is_fy_res is None
                and semantic_value(context, "return.exemptions.personal", type="money") is not None
            )
        )
        else semantic_value(
            context,
            "total_5_percent_income",
            type="money",
        )
    )
    if nrpy_personal_exemption is not None:
        nrpy_note = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0002",
            "Note: Some of the deductions reported on Schedule\nY may be limited because of your nonresidency or\npart-year residency status. For more information\nsee Nonresident Deduction and Exemption Ratio\nand Schedule R/NR instructions.",
        )
        residency = choice(
            context,
            "residency_status",
            label="Residency status",
            options={
                "nonresident": "Nonresident",
                "part_year_resident": "Part-year resident",
                "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
                "nonresident_composite_return": "Nonresident composite return",
            },
        )
        if residency == "nonresident_composite_return":
            return no_value(evidence=[form_label])
        if residency == "both_nonresident_and_part_year_resident":
            rnr_msa = semantic_value(
                context,
                "medical_savings_account_total_adjusted",
                type="money",
            )
            if rnr_msa is None:
                return no_value(evidence=[form_label, nrpy_note])
            return value(rnr_msa, evidence=[form_label, nrpy_note])
        if residency == "part_year_resident":
            part_year_instruction = instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Part-year residents. Multiply the amount of Med\u00ad\nical Savings Ac count included in U.S. Form 1040,\nSchedule 1, line 23, \u201cMSA,\u201d by line 3 and enter the\nresult in Schedule Y, line 6.",
            )
            msa_amount = fact(
                context,
                "medical_savings_account_from_us_form_1040_schedule_1",
                type="money",
                label="Medical Savings Account deduction from U.S. Form 1040, Schedule 1, line 23 (MSA)",
                description="Amount of the Medical Savings Account deduction included in U.S. Form 1040, Schedule 1, line 23 ('MSA').",
            )
            if msa_amount is None:
                return no_value(
                    evidence=[form_label, nrpy_note, part_year_instruction]
                )
            ratio = semantic_value(
                context,
                "part_year_residency_ratio",
                type="rate",
            )
            if ratio is None:
                return no_value(
                    evidence=[form_label, nrpy_note, part_year_instruction]
                )
            return value(
                round_dollars(msa_amount * ratio),
                evidence=[form_label, nrpy_note, part_year_instruction],
            )
        if residency in ("nonresident",):
            nonresident_instruction = instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Nonresidents. Multiply the amount of Medical\nSavings Account included in U.S. Form 1040,\nSchedule 1, line 23, \u201cMSA,\u201d by line 14g and enter\nthe result in Schedule Y, line 6.",
            )
            msa_amount = fact(
                context,
                "medical_savings_account_from_us_form_1040_schedule_1",
                type="money",
                label="Medical Savings Account deduction from U.S. Form 1040, Schedule 1, line 23 (MSA)",
                description="Amount of the Medical Savings Account deduction included in U.S. Form 1040, Schedule 1, line 23 ('MSA').",
            )
            if msa_amount is None:
                return no_value(
                    evidence=[form_label, nrpy_note, nonresident_instruction]
                )
            ratio = semantic_value(
                context,
                "nonresident_deduction_and_exemption_ratio",
                type="rate",
            )
            if ratio is None:
                return no_value(
                    evidence=[form_label, nrpy_note, nonresident_instruction]
                )
            return value(
                round_dollars(msa_amount * ratio),
                evidence=[form_label, nrpy_note, nonresident_instruction],
            )
        return no_value(evidence=[form_label, nrpy_note])

    form_1_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0003",
        "Enter in Schedule Y, line 6 the amount of the Med\u00ad\nical Savings Account deduction included in U.S.\nForm 1040, Schedule 1, line 23, \u201cMSA.\u201d",
    )
    msa_amount = fact(
        context,
        "medical_savings_account_from_us_form_1040_schedule_1",
        type="money",
        label="Medical Savings Account deduction from U.S. Form 1040, Schedule 1, line 23 (MSA)",
        description="Amount of the Medical Savings Account deduction included in U.S. Form 1040, Schedule 1, line 23 ('MSA').",
    )
    if msa_amount is None:
        return no_value(evidence=[form_label, form_1_instruction])
    return value(msa_amount, evidence=[form_label, form_1_instruction])


@field_rule(
    target="ma.source_documents.2025_schedule_y.page_1.field_11",
    type="money",
    mode="calculated",
    provides="self_employed_health_insurance_deduction",
)
def schedule_y_line_7_self_employed_health_insurance(context):
    form_label = embedded(
        "Line 7. Self-employed health insurance deduction (see instructions)."
    )
    _is_fy_res = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    nrpy_personal_exemption = (
        None
        if (
            _is_fy_res is True
            or (
                _is_fy_res is None
                and semantic_value(context, "return.exemptions.personal", type="money") is not None
            )
        )
        else semantic_value(
            context,
            "total_5_percent_income",
            type="money",
        )
    )
    if nrpy_personal_exemption is not None:
        nrpy_note = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0002",
            "Note: Some of the deductions reported on Schedule\nY may be limited because of your nonresidency or\npart-year residency status. For more information\nsee Nonresident Deduction and Exemption Ratio\nand Schedule R/NR instructions.",
        )
        line_7_instruction = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
            "Enter in Schedule Y, line 7 the amount from U.S.\nForm 1040, Schedule 1, line 17 that is related to\nMassachusetts self-employment.",
        )
        residency = choice(
            context,
            "residency_status",
            label="Residency status",
            options={
                "nonresident": "Nonresident",
                "part_year_resident": "Part-year resident",
                "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
                "nonresident_composite_return": "Nonresident composite return",
            },
        )
        if residency == "nonresident_composite_return":
            return no_value(evidence=[form_label])
        if residency == "both_nonresident_and_part_year_resident":
            rnr_sehi = semantic_value(
                context,
                "self_employed_health_insurance_total",
                type="money",
            )
            if rnr_sehi is None:
                return no_value(evidence=[form_label, nrpy_note, line_7_instruction])
            return value(rnr_sehi, evidence=[form_label, nrpy_note, line_7_instruction])
    else:
        line_7_instruction = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0003",
            "Enter in Schedule Y, line 7 the amount from U.S.\nForm 1040, Schedule 1, line 17.",
        )

    sehi = fact(
        context,
        "self_employed_health_insurance_from_us_form_1040_schedule_1",
        type="money",
        label="Self-employed health insurance deduction from U.S. Form 1040, Schedule 1, line 17",
        description="Self-employed health insurance deduction from U.S. Form 1040, Schedule 1, line 17 (for Form 1-NR/PY filers, the portion related to Massachusetts self-employment; do not add back any federal credit for health insurance costs).",
    )
    if sehi is None:
        return no_value(evidence=[form_label, line_7_instruction])
    return value(sehi, evidence=[form_label, line_7_instruction])


@field_rule(
    target="ma.source_documents.2025_schedule_y.page_1.field_12",
    type="money",
    mode="calculated",
    provides="health_savings_accounts_deduction",
)
def schedule_y_line_8_health_savings_accounts(context):
    form_label = embedded("Line 8. Health savings accounts deduction.")
    _is_fy_res = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    nrpy_personal_exemption = (
        None
        if (
            _is_fy_res is True
            or (
                _is_fy_res is None
                and semantic_value(context, "return.exemptions.personal", type="money") is not None
            )
        )
        else semantic_value(
            context,
            "total_5_percent_income",
            type="money",
        )
    )
    if nrpy_personal_exemption is not None:
        nrpy_note = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0002",
            "Note: Some of the deductions reported on Schedule\nY may be limited because of your nonresidency or\npart-year residency status. For more information\nsee Nonresident Deduction and Exemption Ratio\nand Schedule R/NR instructions.",
        )
        residency = choice(
            context,
            "residency_status",
            label="Residency status",
            options={
                "nonresident": "Nonresident",
                "part_year_resident": "Part-year resident",
                "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
                "nonresident_composite_return": "Nonresident composite return",
            },
        )
        if residency == "nonresident_composite_return":
            return no_value(evidence=[form_label])
        if residency == "both_nonresident_and_part_year_resident":
            rnr_hsa = semantic_value(
                context,
                "health_savings_accounts_total_adjusted",
                type="money",
            )
            if rnr_hsa is None:
                return no_value(evidence=[form_label, nrpy_note])
            return value(rnr_hsa, evidence=[form_label, nrpy_note])
        if residency == "part_year_resident":
            part_year_instruction = instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Part-year residents. Multiply the amount from\nU.S. Form 1040, Schedule 1, line 13 by line 3 and\nenter the result in Schedule Y, line 8.",
            )
            hsa_amount = fact(
                context,
                "health_savings_accounts_from_us_form_1040_schedule_1",
                type="money",
                label="Health savings accounts deduction from U.S. Form 1040, Schedule 1, line 13",
                description="Amount of the Health Savings Accounts deduction reported on U.S. Form 1040, Schedule 1, line 13.",
            )
            if hsa_amount is None:
                return no_value(
                    evidence=[form_label, nrpy_note, part_year_instruction]
                )
            ratio = semantic_value(
                context,
                "part_year_residency_ratio",
                type="rate",
            )
            if ratio is None:
                return no_value(
                    evidence=[form_label, nrpy_note, part_year_instruction]
                )
            return value(
                round_dollars(hsa_amount * ratio),
                evidence=[form_label, nrpy_note, part_year_instruction],
            )
        if residency in ("nonresident",):
            nonresident_instruction = instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Nonresidents. Multiply the amount from U.S.\nForm 1040, Schedule 1, line 13 by line 14g and\nenter the result in Schedule Y, line 8.",
            )
            hsa_amount = fact(
                context,
                "health_savings_accounts_from_us_form_1040_schedule_1",
                type="money",
                label="Health savings accounts deduction from U.S. Form 1040, Schedule 1, line 13",
                description="Amount of the Health Savings Accounts deduction reported on U.S. Form 1040, Schedule 1, line 13.",
            )
            if hsa_amount is None:
                return no_value(
                    evidence=[form_label, nrpy_note, nonresident_instruction]
                )
            ratio = semantic_value(
                context,
                "nonresident_deduction_and_exemption_ratio",
                type="rate",
            )
            if ratio is None:
                return no_value(
                    evidence=[form_label, nrpy_note, nonresident_instruction]
                )
            return value(
                round_dollars(hsa_amount * ratio),
                evidence=[form_label, nrpy_note, nonresident_instruction],
            )
        return no_value(evidence=[form_label, nrpy_note])

    form_1_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0003",
        "Enter in Schedule Y, line 8 the amount from U.S.\nForm 1040, Schedule 1, line 13.",
    )
    hsa_amount = fact(
        context,
        "health_savings_accounts_from_us_form_1040_schedule_1",
        type="money",
        label="Health savings accounts deduction from U.S. Form 1040, Schedule 1, line 13",
        description="Amount of the Health Savings Accounts deduction reported on U.S. Form 1040, Schedule 1, line 13.",
    )
    if hsa_amount is None:
        return no_value(evidence=[form_label, form_1_instruction])
    return value(hsa_amount, evidence=[form_label, form_1_instruction])

@field_rule(
    target="ma.source_documents.2025_schedule_y.page_1.field_13",
    type="money",
    mode="calculated",
    provides="certain_qualified_deductions_from_us_form_1040",
)
def schedule_y_line_9a_certain_qualified_deductions(context):
    form_label = embedded(
        "Line 9a. Certain qualified deductions from U.S. Form 1040 (see instructions)."
    )
    _is_fy_res = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    nrpy_personal_exemption = (
        None
        if (
            _is_fy_res is True
            or (
                _is_fy_res is None
                and semantic_value(context, "return.exemptions.personal", type="money") is not None
            )
        )
        else semantic_value(
            context,
            "total_5_percent_income",
            type="money",
        )
    )
    if nrpy_personal_exemption is not None:
        nrpy_instruction = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
            "9a Certain qualified deductions from U.S. Form\n1040. Enter the sum of the amounts reported on\nU.S. Form 1040, Schedule 1, line 11 (Educator ex\u00ad\npenses), line 24a (Jury duty pay), line 24b (Deduct\u00ad\nible expenses related to income reported on line 8l\nfrom the rental of personal property engaged in for\nprofit) but only to the extent it relates to income re\u00ad\nported on Massachusetts Schedule X, line 4, line\n24c (nontaxable value of Olympic and Paralympic\nmedals and the amount of United States Olympic\nCommittee (USOC) prize money), line 24d (Re\u00ad\nforestation amortization and expenses), line 24e\n(Repayment of supplemental unemployment ben\u00ad\nefits under the Trade Act of 1974), line 24g (Con\u00ad\ntributions by certain chaplains to \u00a7 403(b) plans),\nline 24h (Attorney fees and court costs for action\ninvolving certain unlawful discrimination claims),\nline 24i (Attorney fees in connection with federal\ntax whistleblower actions that result in awards\nfrom the IRS), and line 24z (Other adjustments),\nbut only to the extent deductible in Massachusetts.",
        )
        residency = choice(
            context,
            "residency_status",
            label="Residency status",
            options={
                "nonresident": "Nonresident",
                "part_year_resident": "Part-year resident",
                "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
                "nonresident_composite_return": "Nonresident composite return",
            },
        )
        if residency == "nonresident_composite_return":
            return no_value(evidence=[form_label])
        if residency == "both_nonresident_and_part_year_resident":
            rnr_other = semantic_value(
                context,
                "jury_duty_and_other_deductions_total",
                type="money",
            )
            rnr_udc = semantic_value(
                context,
                "unlawful_discrimination_claims_total_adjusted",
                type="money",
            )
            if rnr_other is None and rnr_udc is None:
                return no_value(evidence=[form_label, nrpy_instruction])
            rnr_other_amount = dollars(0) if rnr_other is None else rnr_other
            rnr_udc_amount = dollars(0) if rnr_udc is None else rnr_udc
            return value(
                rnr_other_amount + rnr_udc_amount,
                evidence=[form_label, nrpy_instruction],
            )
        if residency == "nonresident":
            other_deductions = fact(
                context,
                "us_schedule_1_other_line_9a_qualified_deductions",
                type="money",
                label="Other qualifying deductions from U.S. Form 1040, Schedule 1 (lines 11, 24a, 24b, 24c, 24d, 24e, 24g, 24i, and 24z)",
                description="Sum of Massachusetts-deductible amounts reported on U.S. Form 1040, Schedule 1, lines 11 (educator expenses), 24a (jury duty pay), 24b (personal property rental expenses related to Massachusetts Schedule X, line 4), 24c (Olympic/Paralympic medals and USOC prize money), 24d (reforestation amortization), 24e (repayment of supplemental unemployment benefits under the Trade Act of 1974), 24g (chaplain 403(b) contributions), 24i (IRS whistleblower attorney fees), and 24z (other Massachusetts-deductible adjustments), excluding line 24h.",
            )
            udc_fees = fact(
                context,
                "us_schedule_1_line_24h_unlawful_discrimination_fees",
                type="money",
                label="Attorney fees and court costs for unlawful discrimination claims from U.S. Form 1040, Schedule 1, line 24h",
                description="Attorney fees and court costs for actions involving certain unlawful discrimination claims reported on U.S. Form 1040, Schedule 1, line 24h (for nonresidents, directly related to Massachusetts income).",
            )
            medicaid_waiver = fact(
                context,
                "us_schedule_1_line_8s_medicaid_waiver_payments",
                type="money",
                label="Medicaid waiver payments (U.S. Form 1040, Schedule 1, line 8s)",
                description="Medicaid waiver payments reported on U.S. Form 1040, Schedule 1, line 8s to the extent included in Form 1, line 3 or Form 1-NR/PY, line 5.",
            )
            if other_deductions is None and udc_fees is None and medicaid_waiver is None:
                return no_value(evidence=[form_label, nrpy_instruction])
            other_amount = dollars(0) if other_deductions is None else other_deductions
            medicaid_amount = dollars(0) if medicaid_waiver is None else max(dollars(0), medicaid_waiver)
            if udc_fees is None:
                udc_amount = dollars(0)
            else:
                ratio = semantic_value(
                    context,
                    "nonresident_deduction_and_exemption_ratio",
                    type="rate",
                )
                if ratio is None:
                    return no_value(evidence=[form_label, nrpy_instruction])
                udc_amount = round_dollars(udc_fees * ratio)
            return value(
                other_amount + udc_amount + medicaid_amount,
                evidence=[form_label, nrpy_instruction],
            )
        if residency == "part_year_resident":
            other_deductions = fact(
                context,
                "us_schedule_1_other_line_9a_qualified_deductions",
                type="money",
                label="Other qualifying deductions from U.S. Form 1040, Schedule 1 (lines 11, 24a, 24b, 24c, 24d, 24e, 24g, 24i, and 24z)",
                description="Sum of Massachusetts-deductible amounts reported on U.S. Form 1040, Schedule 1, lines 11 (educator expenses), 24a (jury duty pay), 24b (personal property rental expenses related to Massachusetts Schedule X, line 4), 24c (Olympic/Paralympic medals and USOC prize money), 24d (reforestation amortization), 24e (repayment of supplemental unemployment benefits under the Trade Act of 1974), 24g (chaplain 403(b) contributions), 24i (IRS whistleblower attorney fees), and 24z (other Massachusetts-deductible adjustments), excluding line 24h.",
            )
            udc_fees = fact(
                context,
                "us_schedule_1_line_24h_unlawful_discrimination_fees",
                type="money",
                label="Attorney fees and court costs for unlawful discrimination claims from U.S. Form 1040, Schedule 1, line 24h",
                description="Attorney fees and court costs for actions involving certain unlawful discrimination claims reported on U.S. Form 1040, Schedule 1, line 24h (for nonresidents, directly related to Massachusetts income).",
            )
            medicaid_waiver = fact(
                context,
                "us_schedule_1_line_8s_medicaid_waiver_payments",
                type="money",
                label="Medicaid waiver payments (U.S. Form 1040, Schedule 1, line 8s)",
                description="Medicaid waiver payments reported on U.S. Form 1040, Schedule 1, line 8s to the extent included in Form 1, line 3 or Form 1-NR/PY, line 5.",
            )
            if other_deductions is None and udc_fees is None and medicaid_waiver is None:
                return no_value(evidence=[form_label, nrpy_instruction])
            other_amount = dollars(0) if other_deductions is None else other_deductions
            udc_amount = dollars(0) if udc_fees is None else udc_fees
            medicaid_amount = dollars(0) if medicaid_waiver is None else max(dollars(0), medicaid_waiver)
            return value(
                other_amount + udc_amount + medicaid_amount,
                evidence=[form_label, nrpy_instruction],
            )
        return no_value(evidence=[form_label, nrpy_instruction])

    form_1_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0003",
        "9a Certain qualified deductions from U.S. Form\n1040. Enter the sum of the amounts reported on\nU.S. Form 1040, Schedule 1, line 11 (Educator ex\u00ad\npenses), line 24a (Jury duty pay), line 24b (Deduct\u00ad\nible expenses related to income reported on line 8l\nfrom the rental of personal property engaged in for\nprofit) but only to the extent it relates to income re\u00ad\nported on Massachusetts Schedule X, line 4, line\n24c (nontaxable value of Olympic and Paralympic\nmedals and the amount of United States Olympic\nCommittee (USOC) prize money), line 24d (Re\u00ad\nforestation amortization and expenses), line 24e\n(Repayment of supplemental unemployment ben\u00ad\nefits under the Trade Act of 1974), line 24g (Con\u00ad\ntributions by certain chaplains to \u00a7 403(b) plans),\nline 24h (Attorney fees and court costs for action\ninvolving certain unlawful discrimination claims),\nline 24i (Attorney fees and court costs you paid in\nconnection with an award from the IRS for infor\u00ad\nmation you provided that helped the IRS detect tax\nlaw violations), and line 24z (Other adjustments),\nbut only to the extent deductible in Massachusetts.",
    )
    other_deductions = fact(
        context,
        "us_schedule_1_other_line_9a_qualified_deductions",
        type="money",
        label="Other qualifying deductions from U.S. Form 1040, Schedule 1 (lines 11, 24a, 24b, 24c, 24d, 24e, 24g, 24i, and 24z)",
        description="Sum of Massachusetts-deductible amounts reported on U.S. Form 1040, Schedule 1, lines 11 (educator expenses), 24a (jury duty pay), 24b (personal property rental expenses related to Massachusetts Schedule X, line 4), 24c (Olympic/Paralympic medals and USOC prize money), 24d (reforestation amortization), 24e (repayment of supplemental unemployment benefits under the Trade Act of 1974), 24g (chaplain 403(b) contributions), 24i (IRS whistleblower attorney fees), and 24z (other Massachusetts-deductible adjustments), excluding line 24h.",
    )
    udc_fees = fact(
        context,
        "us_schedule_1_line_24h_unlawful_discrimination_fees",
        type="money",
        label="Attorney fees and court costs for unlawful discrimination claims from U.S. Form 1040, Schedule 1, line 24h",
        description="Attorney fees and court costs for actions involving certain unlawful discrimination claims reported on U.S. Form 1040, Schedule 1, line 24h (for nonresidents, directly related to Massachusetts income).",
    )
    medicaid_waiver = fact(
        context,
        "us_schedule_1_line_8s_medicaid_waiver_payments",
        type="money",
        label="Medicaid waiver payments (U.S. Form 1040, Schedule 1, line 8s)",
        description="Medicaid waiver payments reported on U.S. Form 1040, Schedule 1, line 8s to the extent included in Form 1, line 3 or Form 1-NR/PY, line 5.",
    )
    if other_deductions is None and udc_fees is None and medicaid_waiver is None:
        return no_value(evidence=[form_label, form_1_instruction])
    other_amount = dollars(0) if other_deductions is None else other_deductions
    udc_amount = dollars(0) if udc_fees is None else udc_fees
    medicaid_amount = dollars(0) if medicaid_waiver is None else max(dollars(0), medicaid_waiver)
    return value(
        other_amount + udc_amount + medicaid_amount,
        evidence=[form_label, form_1_instruction],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_y.page_1.field_14",
    type="money",
    mode="calculated",
    provides="certain_business_expenses_from_us_form_1040",
)
def schedule_y_line_9b_certain_business_expenses(context):
    form_label = embedded(
        "Line 9b. Certain business expenses from U.S. Form 1040 (see instructions)."
    )
    _is_fy_res = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    nrpy_personal_exemption = (
        None
        if (
            _is_fy_res is True
            or (
                _is_fy_res is None
                and semantic_value(context, "return.exemptions.personal", type="money") is not None
            )
        )
        else semantic_value(
            context,
            "total_5_percent_income",
            type="money",
        )
    )
    is_nrpy = nrpy_personal_exemption is not None
    if is_nrpy:
        joint_return_note = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
            "Note: No deduction is allowed to a taxpayer who\nfiles a joint federal income tax return unless a MA\njoint return is also filed. MGL, ch 62, \u00a7 2(d)(2).",
        )
        line_9b_instruction = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
            "Enter the sum of 1) the amount from U.S Form\n1040, Schedule 1, line 12; and 2) certain impair\u00ad\nment-related work expenses included on U.S.\nForm 1040, Schedule A, line 16.",
        )
        ma_filing_status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )
    else:
        joint_return_note = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0003",
            "Note: No deduction is allowed to a taxpayer who\nfiles a joint federal income tax return unless a MA\njoint return is also filed. MGL, ch 62, \u00a7 2(d)(2).",
        )
        line_9b_instruction = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0003",
            "Enter the sum of 1) the amount from U.S Form\n1040, Schedule 1, line 12; and 2) certain impair\u00ad\nment-related work expenses included on U.S.\nForm 1040, Schedule A, line 16.",
        )
        ma_filing_status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )

    if ma_filing_status is not None and ma_filing_status != "married_filing_jointly":
        filed_joint_federal = fact(
            context,
            "filed_joint_federal_return",
            type="boolean",
            label="Filed a joint federal income tax return",
            description="Whether you filed a joint federal income tax return (U.S. Form 1040) for 2025.",
        )
        if filed_joint_federal is True:
            return value(dollars(0), evidence=[form_label, joint_return_note])

    if is_nrpy:
        residency = choice(
            context,
            "residency_status",
            label="Residency status",
            options={
                "nonresident": "Nonresident",
                "part_year_resident": "Part-year resident",
                "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
                "nonresident_composite_return": "Nonresident composite return",
            },
        )
        if residency == "nonresident_composite_return":
            return no_value(evidence=[form_label])
        if residency == "both_nonresident_and_part_year_resident":
            rnr_expenses = semantic_value(
                context,
                "qualified_performing_arts_expenses_total",
                type="money",
            )
            if rnr_expenses is None:
                return no_value(evidence=[form_label, line_9b_instruction])
            return value(rnr_expenses, evidence=[form_label, line_9b_instruction])

    sched_1_line_12 = fact(
        context,
        "business_expenses_us_schedule_1_line_12",
        type="money",
        label="Certain business expenses from U.S. Form 1040, Schedule 1, line 12",
        description="Amount from U.S. Form 1040, Schedule 1, line 12 (certain business expenses of National Guard and Reserve members, performing artists, and fee-basis government officials).",
    )
    impairment_expenses = fact(
        context,
        "impairment_related_work_expenses_us_schedule_a_line_16",
        type="money",
        label="Qualifying impairment-related work expenses from U.S. Form 1040, Schedule A, line 16",
        description="Qualifying impairment-related work expenses of persons with disabilities included on U.S. Form 1040, Schedule A, line 16 (for employees who are not outside salespersons, limited to expenses of travel, meals, and lodging while away from home, or transportation expenses).",
    )
    if sched_1_line_12 is None and impairment_expenses is None:
        return no_value(evidence=[form_label, line_9b_instruction])
    sched_1_amount = dollars(0) if sched_1_line_12 is None else sched_1_line_12
    impairment_amount = dollars(0) if impairment_expenses is None else impairment_expenses
    return value(
        sched_1_amount + impairment_amount,
        evidence=[form_label, line_9b_instruction],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_y.page_1.field_15",
    type="money",
    mode="calculated",
    provides="charitable_contributions_deduction",
)
def schedule_y_line_9c_charitable_contributions_deduction(context):
    form_label = embedded(
        "Line 9c. Charitable contributions deduction (see instructions)."
    )
    _is_fy_res = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    nrpy_personal_exemption = (
        None
        if (
            _is_fy_res is True
            or (
                _is_fy_res is None
                and semantic_value(context, "return.exemptions.personal", type="money") is not None
            )
        )
        else semantic_value(
            context,
            "total_5_percent_income",
            type="money",
        )
    )
    if nrpy_personal_exemption is not None:
        nrpy_general_instruction = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
            "9c Charitable Contribution Deduction. Mas\u00ad\nsachusetts allows a charitable deduction in an\namount equal to the federal charitable deduc\u00ad\ntion, except that the state deduction does not in\u00ad\nclude any amounts for contributions of household\ngoods or used clothing.",
        )
        residency = choice(
            context,
            "residency_status",
            label="Residency status",
            options={
                "nonresident": "Nonresident",
                "part_year_resident": "Part-year resident",
                "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
                "nonresident_composite_return": "Nonresident composite return",
            },
        )
        if residency == "nonresident_composite_return":
            return no_value(evidence=[form_label])
        if residency == "both_nonresident_and_part_year_resident":
            rnr_charitable = semantic_value(
                context,
                "charitable_contributions_deduction_total",
                type="money",
            )
            if rnr_charitable is None:
                return no_value(evidence=[form_label, nrpy_general_instruction])
            return value(rnr_charitable, evidence=[form_label, nrpy_general_instruction])
        if residency == "part_year_resident":
            part_year_instruction = instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Part-year residents. Multiply the amount entered\non U.S. Form 1040, Schedule A, line 14, exclud\u00ad\ning the value of household goods or used cloth\u00ad\ning, by the amount on Form 1-NR/PY, line 3, and\n\nenter the result in Schedule Y, line 9c. If you did not\nitemize deductions on your U.S. re turn, multiply\nthe amount you would have entered on U.S. Form\n1040, Schedule A, line 14 (excluding the value\nof household goods or used clothing) if you had\nitemized by the amount on Form 1-NR/PY, line 3,\nand enter the result in Schedule Y, line 9c.",
            )
            charitable_contributions = fact(
                context,
                "qualifying_charitable_contributions_us_schedule_a_line_14",
                type="money",
                label="Qualifying charitable contributions from U.S. Form 1040, Schedule A, line 14",
                description="Amount entered on U.S. Form 1040, Schedule A, line 14 (or the amount you would have entered if you had itemized on your U.S. return), excluding the value of household goods or used clothing.",
            )
            if charitable_contributions is None:
                return no_value(evidence=[form_label, part_year_instruction])
            ratio = semantic_value(
                context,
                "part_year_residency_ratio",
                type="rate",
            )
            if ratio is None:
                return no_value(evidence=[form_label, part_year_instruction])
            return value(
                round_dollars(charitable_contributions * ratio),
                evidence=[form_label, part_year_instruction],
            )
        if residency in ("nonresident",):
            nonresident_instruction = instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
                "Nonresidents. Multiply the amount entered on\nU.S. Form 1040, Schedule A, line 14, excluding\nthe value of household goods or used clothing,\nby the amount on Form 1-NR/PY, line 14g, and\nenter the result in Schedule Y, line 9c. If you did\nnot itemize deductions on your U.S. re turn, mul\u00ad\ntiply the amount you would have entered on U.S.\nForm 1040, Schedule A, line 14 (excluding the\nvalue of household goods or used clothing) if you\nhad itemized by the amount on Form 1-NR/PY, line\n14g, and enter the result in Schedule Y, line 9c.",
            )
            charitable_contributions = fact(
                context,
                "qualifying_charitable_contributions_us_schedule_a_line_14",
                type="money",
                label="Qualifying charitable contributions from U.S. Form 1040, Schedule A, line 14",
                description="Amount entered on U.S. Form 1040, Schedule A, line 14 (or the amount you would have entered if you had itemized on your U.S. return), excluding the value of household goods or used clothing.",
            )
            if charitable_contributions is None:
                return no_value(evidence=[form_label, nonresident_instruction])
            ratio = semantic_value(
                context,
                "nonresident_deduction_and_exemption_ratio",
                type="rate",
            )
            if ratio is None:
                return no_value(evidence=[form_label, nonresident_instruction])
            return value(
                round_dollars(charitable_contributions * ratio),
                evidence=[form_label, nonresident_instruction],
            )
        return no_value(evidence=[form_label, nrpy_general_instruction])

    form_1_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0003",
        "On line 9c, enter the amount entered on U.S. Form\n1040, Schedule A, line 14, excluding the value of\nhousehold goods or used clothing.\n\nIf you did not itemize deductions on your U.S. re-\nturn, enter on line 9c the amount you would have\nentered on U.S. Form 1040, Schedule A, line 14\n(excluding the value of household goods or used\nclothing) if you had itemized.",
    )
    charitable_contributions = fact(
        context,
        "qualifying_charitable_contributions_us_schedule_a_line_14",
        type="money",
        label="Qualifying charitable contributions from U.S. Form 1040, Schedule A, line 14",
        description="Amount entered on U.S. Form 1040, Schedule A, line 14 (or the amount you would have entered if you had itemized on your U.S. return), excluding the value of household goods or used clothing.",
    )
    if charitable_contributions is None:
        return no_value(evidence=[form_label, form_1_instruction])
    return value(
        charitable_contributions,
        evidence=[form_label, form_1_instruction],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_y.page_1.field_16",
    type="money",
    mode="calculated",
    provides="student_loan_interest_deduction",
)
def schedule_y_line_10_student_loan_interest_deduction(context):
    form_label = embedded(
        "Line 10. Student loan interest deduction (only if not claiming the same expenses in line 12)."
    )
    _is_fy_res = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    nrpy_personal_exemption = (
        None
        if (
            _is_fy_res is True
            or (
                _is_fy_res is None
                and semantic_value(context, "return.exemptions.personal", type="money") is not None
            )
        )
        else semantic_value(
            context,
            "total_5_percent_income",
            type="money",
        )
    )
    if nrpy_personal_exemption is not None:
        nrpy_instruction = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
            "Nonresidents. Multiply the amount from U.S.\nForm 1040, Schedule 1, line 21 (not to exceed\n$2,500) by line 14g and enter the result in Sched\u00ad\nule Y, line 10.\n\nPart-year residents. Multiply the amount from\nU.S. Form 1040, Schedule 1, line 21 (not to ex\u00ad\nceed $2,500) by line 3 and enter the result in\nSchedule Y, line 10. This deduction is only allowed\nif not claiming the same expenses in line 12 of\nSchedule Y, Undergraduate Student Loan Interest\nDeduction.",
        )
        residency = choice(
            context,
            "residency_status",
            label="Residency status",
            options={
                "nonresident": "Nonresident",
                "part_year_resident": "Part-year resident",
                "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
                "nonresident_composite_return": "Nonresident composite return",
            },
        )
        if residency == "nonresident_composite_return":
            return no_value(evidence=[form_label])
        if residency == "both_nonresident_and_part_year_resident":
            rnr_sli = semantic_value(
                context,
                "student_loan_interest_total_adjusted",
                type="money",
            )
            if rnr_sli is None:
                return no_value(evidence=[form_label, nrpy_instruction])
            return value(rnr_sli, evidence=[form_label, nrpy_instruction])
        if residency == "part_year_resident":
            student_loan_interest = fact(
                context,
                "student_loan_interest_from_us_form_1040_schedule_1",
                type="money",
                label="Student loan interest deduction from U.S. Form 1040, Schedule 1, line 21",
                description="Amount of student loan interest deduction from U.S. Form 1040, Schedule 1, line 21 (only if not claiming the same expenses in Schedule Y, line 12, Undergraduate Student Loan Interest Deduction).",
            )
            if student_loan_interest is None:
                return no_value(evidence=[form_label, nrpy_instruction])
            ratio = semantic_value(
                context,
                "part_year_residency_ratio",
                type="rate",
            )
            if ratio is None:
                return no_value(evidence=[form_label, nrpy_instruction])
            capped_interest = max(dollars(0), min(student_loan_interest, dollars(2500)))
            return value(
                round_dollars(capped_interest * ratio),
                evidence=[form_label, nrpy_instruction],
            )
        if residency in ("nonresident",):
            student_loan_interest = fact(
                context,
                "student_loan_interest_from_us_form_1040_schedule_1",
                type="money",
                label="Student loan interest deduction from U.S. Form 1040, Schedule 1, line 21",
                description="Amount of student loan interest deduction from U.S. Form 1040, Schedule 1, line 21 (only if not claiming the same expenses in Schedule Y, line 12, Undergraduate Student Loan Interest Deduction).",
            )
            if student_loan_interest is None:
                return no_value(evidence=[form_label, nrpy_instruction])
            ratio = semantic_value(
                context,
                "nonresident_deduction_and_exemption_ratio",
                type="rate",
            )
            if ratio is None:
                return no_value(evidence=[form_label, nrpy_instruction])
            capped_interest = max(dollars(0), min(student_loan_interest, dollars(2500)))
            return value(
                round_dollars(capped_interest * ratio),
                evidence=[form_label, nrpy_instruction],
            )
        return no_value(evidence=[form_label, nrpy_instruction])

    form_1_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0003",
        "Enter the amount from U.S. Form 1040, Schedule\n1, line 21, not to exceed $2,500. This deduction\nis only allowed if not claiming the same expenses\nin line 12 of Schedule Y, Undergraduate Student\nLoan Interest Deduction.",
    )
    student_loan_interest = fact(
        context,
        "student_loan_interest_from_us_form_1040_schedule_1",
        type="money",
        label="Student loan interest deduction from U.S. Form 1040, Schedule 1, line 21",
        description="Amount of student loan interest deduction from U.S. Form 1040, Schedule 1, line 21 (only if not claiming the same expenses in Schedule Y, line 12, Undergraduate Student Loan Interest Deduction).",
    )
    if student_loan_interest is None:
        return no_value(evidence=[form_label, form_1_instruction])
    capped_interest = max(dollars(0), min(student_loan_interest, dollars(2500)))
    return value(
        capped_interest,
        evidence=[form_label, form_1_instruction],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_y.page_1.field_17",
    type="money",
    mode="calculated",
    provides="college_tuition_deduction",
)
def schedule_y_line_11_college_tuition_deduction(context):
    form_label = embedded(
        "Line 11. College Tuition Deduction (full-year residents only; from worksheet)."
    )
    full_year_only_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0003",
        "Complete the\nMassachusetts AGI Worksheet and the Schedule\nY, line 11 worksheet to see if you may qualify for\nthis deduction. This deduction is only available to\n\nfull year residents.",
    )
    _is_fy_res = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    nrpy_personal_exemption = (
        None
        if (
            _is_fy_res is True
            or (
                _is_fy_res is None
                and semantic_value(context, "return.exemptions.personal", type="money") is not None
            )
        )
        else semantic_value(
            context,
            "total_5_percent_income",
            type="money",
        )
    )
    form1_personal_exemption = semantic_value(
        context,
        "return.exemptions.personal",
        type="money",
    )
    if nrpy_personal_exemption is not None or form1_personal_exemption is None:
        return no_value(evidence=[form_label, full_year_only_instruction])

    ws_line_1 = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0004",
        "1. Enter total tuition payments paid by you,\nfor yourself or a dependent, to a\nqualifying two- or four-year\ncollege in 2025 . . . . . . .",
    )
    ws_line_2 = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0004",
        "2. Enter amount of scholarships,\ngrants or financial aid received in\n2025 for amounts shown\nin line 1 . . . . . . . . . .",
    )
    ws_line_3 = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0004",
        "3. Enter amount of reimbursements or refunds\nreceived in 2025 of amounts shown in line 1\nreported by an insurer (from\nU .S Form 1098-T, box 10) . .",
    )
    ws_line_4 = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0004",
        "4. Subtract lines 2 and 3 from line 1\nIf 0 or less, you do not\nqualify for this deduction . . .",
    )
    ws_line_5 = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0004",
        "5. Enter amount from line 7 of\nthe Massachusetts AGI\nWorksheet . . . . . . . . .",
    )
    ws_line_6 = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0004",
        "6. Multiply line 5 by .25 . . .",
    )
    ws_line_7 = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0004",
        "7. If line 4 is smaller than line 6, you are not eligible\nfor this deduction Enter 0 If line 4 is larger than\nline 6, subtract line 6 from line 4 and enter\nthe result here and on\nSchedule Y, line 11 . . . . .",
    )

    tuition_payments = fact(
        context,
        "college_tuition_payments",
        type="money",
        label="Qualified 2025 college tuition payments",
        description="Total qualified undergraduate tuition payments paid by you, for yourself or a dependent, to a qualifying two- or four-year college in 2025.",
    )
    if tuition_payments is None:
        return no_value(evidence=[form_label, full_year_only_instruction, ws_line_1])

    scholarships_grants_aid = fact(
        context,
        "college_tuition_scholarships_grants_aid",
        type="money",
        label="Scholarships, grants, or financial aid received in 2025",
        description="Amount of scholarships, grants, or financial aid received in 2025 for the qualified undergraduate tuition payments reported on line 1 of the Schedule Y, Line 11 Worksheet.",
    )
    insurer_reimbursements = fact(
        context,
        "college_tuition_insurer_reimbursements",
        type="money",
        label="Insurer reimbursements or refunds of tuition (Form 1098-T, box 10)",
        description="Amount of reimbursements or refunds received in 2025 of qualified tuition payments reported by an insurer on U.S. Form 1098-T, box 10.",
    )
    scholarships_amount = (
        dollars(0) if scholarships_grants_aid is None else scholarships_grants_aid
    )
    reimbursements_amount = (
        dollars(0) if insurer_reimbursements is None else insurer_reimbursements
    )

    net_tuition = tuition_payments - scholarships_amount - reimbursements_amount
    if net_tuition <= dollars(0):
        return value(
            dollars(0),
            evidence=[form_label, ws_line_1, ws_line_2, ws_line_3, ws_line_4],
        )

    total_5_pct_income = semantic_value(
        context,
        "return.total_5_percent_income",
        type="money",
        blank="zero",
    )
    total_5_pct_is_loss = semantic_value(
        context,
        "return.total_5_percent_income_is_loss",
        type="boolean",
    )
    sched_e_abandoned = semantic_value(
        context,
        "abandoned_building_renovation_deduction",
        type="money",
        blank="zero",
    )
    sched_c_net = semantic_value(context, "net_profit_or_loss", type="money")
    sched_c_abandoned = dollars(0)
    if sched_c_net is not None and sched_c_net != dollars(0):
        sched_c_abandoned_in = fact(
            context,
            "schedule_c_abandoned_building_renovation_deduction",
            type="money",
            label="Schedule C, line 30 Abandoned Building Renovation Deduction",
            description="Abandoned Building Renovation Deduction claimed on Schedule C, line 30.",
        )
        if sched_c_abandoned_in is not None:
            sched_c_abandoned = abs(sched_c_abandoned_in)
    line_10_signed = (
        -abs(total_5_pct_income)
        if total_5_pct_is_loss is True
        else total_5_pct_income
    )
    ws_1 = max(dollars(0), line_10_signed + abs(sched_e_abandoned) + sched_c_abandoned)

    line_2 = field(
        context,
        "ma.source_documents.2025_schedule_y.page_1.field_5",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "ma.source_documents.2025_schedule_y.page_1.field_6",
        type="money",
        blank="zero",
    )
    line_4a = field(
        context,
        "ma.source_documents.2025_schedule_y.page_1.field_7",
        type="money",
        blank="zero",
    )
    line_4b = field(
        context,
        "ma.source_documents.2025_schedule_y.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ma.source_documents.2025_schedule_y.page_1.field_9",
        type="money",
        blank="zero",
    )
    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_y.page_1.field_10",
        type="money",
        blank="zero",
    )
    line_7 = field(
        context,
        "ma.source_documents.2025_schedule_y.page_1.field_11",
        type="money",
        blank="zero",
    )
    line_8 = field(
        context,
        "ma.source_documents.2025_schedule_y.page_1.field_12",
        type="money",
        blank="zero",
    )
    line_9a = field(
        context,
        "ma.source_documents.2025_schedule_y.page_1.field_13",
        type="money",
        blank="zero",
    )
    line_9b = field(
        context,
        "ma.source_documents.2025_schedule_y.page_1.field_14",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "ma.source_documents.2025_schedule_y.page_1.field_16",
        type="money",
        blank="zero",
    )
    ws_2 = sum(
        [
            line_2,
            line_3,
            line_4a,
            line_4b,
            line_5,
            line_6,
            line_7,
            line_8,
            line_9a,
            line_9b,
            line_10,
        ]
    )
    ws_3 = max(dollars(0), ws_1 - ws_2)

    ws_5 = max(
        dollars(0),
        semantic_value(
            context,
            "adjusted_gross_interest_dividends_and_certain_capital_gains",
            type="money",
            blank="zero",
        ),
    )

    is_filing_schedule_d_is = fact(
        context,
        "return.is_filing_schedule_d_is",
        type="boolean",
        label="Filing Schedule D-IS, Installment Sales",
        description="Whether you are filing Schedule D-IS, Installment Sales, with Form 1.",
    )
    sched_d_is_part_1 = semantic_value(
        context,
        "subtotal_subtract_line_21_from_line_20",
        type="money",
    )
    sched_d_is_part_2_a = semantic_value(
        context,
        "subtotal_subtract_line_6_from_line_5_col_a",
        type="money",
    )
    sched_d_is_part_2_b = semantic_value(
        context,
        "subtotal_subtract_line_6_from_line_5_col_b",
        type="money",
    )
    sched_d_is_part_2_c = semantic_value(
        context,
        "subtotal_subtract_line_6_from_line_5_col_c",
        type="money",
    )
    sched_d_is_part_2_d = semantic_value(
        context,
        "subtotal_subtract_line_6_from_line_5_col_d",
        type="money",
    )
    sched_d_is_part_2_e = semantic_value(
        context,
        "subtotal_subtract_line_6_from_line_5_col_e",
        type="money",
    )
    sched_d_is_part_2_f = semantic_value(
        context,
        "subtotal_subtract_line_6_from_line_5_col_f",
        type="money",
    )
    has_sched_d_is_values = (
        sched_d_is_part_1 is not None
        or sched_d_is_part_2_a is not None
        or sched_d_is_part_2_b is not None
        or sched_d_is_part_2_c is not None
        or sched_d_is_part_2_d is not None
        or sched_d_is_part_2_e is not None
        or sched_d_is_part_2_f is not None
    )
    if is_filing_schedule_d_is is True or has_sched_d_is_values:
        ws_6 = max(
            dollars(0),
            sum(
                [
                    dollars(0) if sched_d_is_part_1 is None else sched_d_is_part_1,
                    dollars(0) if sched_d_is_part_2_a is None else sched_d_is_part_2_a,
                    dollars(0) if sched_d_is_part_2_b is None else sched_d_is_part_2_b,
                    dollars(0) if sched_d_is_part_2_c is None else sched_d_is_part_2_c,
                    dollars(0) if sched_d_is_part_2_d is None else sched_d_is_part_2_d,
                    dollars(0) if sched_d_is_part_2_e is None else sched_d_is_part_2_e,
                    dollars(0) if sched_d_is_part_2_f is None else sched_d_is_part_2_f,
                ]
            ),
        )
    else:
        ws_6 = max(
            dollars(0),
            semantic_value(
                context,
                "capital_gains_subtotal_line_19_amount",
                type="money",
                blank="zero",
            ),
        )

    ma_agi = ws_3 + ws_5 + ws_6
    threshold = ma_agi * 0.25
    if net_tuition <= threshold:
        return value(
            dollars(0),
            evidence=[
                form_label,
                full_year_only_instruction,
                ws_line_1,
                ws_line_2,
                ws_line_3,
                ws_line_4,
                ws_line_5,
                ws_line_6,
                ws_line_7,
            ],
        )
    return value(
        net_tuition - threshold,
        evidence=[
            form_label,
            full_year_only_instruction,
            ws_line_1,
            ws_line_2,
            ws_line_3,
            ws_line_4,
            ws_line_5,
            ws_line_6,
            ws_line_7,
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_y.page_1.field_18",
    type="money",
    mode="calculated",
    provides="undergraduate_student_loan_interest_deduction",
)
def schedule_y_line_12_undergraduate_student_loan_interest_deduction(context):
    form_label = embedded(
        "Line 12. Undergraduate student loan interest deduction (only if not claiming the same expenses in line 10; see instructions)."
    )
    _is_fy_res = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    nrpy_personal_exemption = (
        None
        if (
            _is_fy_res is True
            or (
                _is_fy_res is None
                and semantic_value(context, "return.exemptions.personal", type="money") is not None
            )
        )
        else semantic_value(
            context,
            "total_5_percent_income",
            type="money",
        )
    )
    if nrpy_personal_exemption is not None:
        nrpy_instruction = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
            "Nonresidents. Multiply the amount of such inter\u00ad\nest paid by Form 1-NR/PY, line 14g and enter the\nresult in Schedule Y, line 12.\n\nPart-year residents. Multiply the amount of such\ninterest paid by Form 1-NR/PY, line 3 and enter the\nresult in Schedule Y, line 12.",
        )
        residency = choice(
            context,
            "residency_status",
            label="Residency status",
            options={
                "nonresident": "Nonresident",
                "part_year_resident": "Part-year resident",
                "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
                "nonresident_composite_return": "Nonresident composite return",
            },
        )
        if residency == "nonresident_composite_return":
            return no_value(evidence=[form_label])
        if residency == "both_nonresident_and_part_year_resident":
            rnr_interest = semantic_value(
                context,
                "undergraduate_student_loan_interest_total_adjusted",
                type="money",
            )
            if rnr_interest is None:
                return no_value(evidence=[form_label, nrpy_instruction])
            return value(rnr_interest, evidence=[form_label, nrpy_instruction])
        if residency == "part_year_resident":
            interest_paid = record(
                context,
                "undergraduate_student_loan_interest_paid",
                type="money",
                label="Qualified undergraduate student loan interest paid, from your loan payment records",
                description="Total interest paid in 2025 on a qualified undergraduate student loan from your loan payment records or lender statements (only if not claiming the same expenses in Schedule Y, line 10, Student Loan Interest Deduction).",
            )
            if interest_paid is None:
                return no_value(evidence=[form_label, nrpy_instruction])
            ratio = semantic_value(
                context,
                "part_year_residency_ratio",
                type="rate",
            )
            if ratio is None:
                return no_value(evidence=[form_label, nrpy_instruction])
            return value(
                round_dollars(interest_paid * ratio),
                evidence=[form_label, nrpy_instruction],
            )
        if residency in ("nonresident",):
            interest_paid = record(
                context,
                "undergraduate_student_loan_interest_paid",
                type="money",
                label="Qualified undergraduate student loan interest paid, from your loan payment records",
                description="Total interest paid in 2025 on a qualified undergraduate student loan from your loan payment records or lender statements (only if not claiming the same expenses in Schedule Y, line 10, Student Loan Interest Deduction).",
            )
            if interest_paid is None:
                return no_value(evidence=[form_label, nrpy_instruction])
            ratio = semantic_value(
                context,
                "nonresident_deduction_and_exemption_ratio",
                type="rate",
            )
            if ratio is None:
                return no_value(evidence=[form_label, nrpy_instruction])
            return value(
                round_dollars(interest_paid * ratio),
                evidence=[form_label, nrpy_instruction],
            )
        return no_value(evidence=[form_label, nrpy_instruction])

    form_1_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0005",
        "Enter the amount of such interest paid in Sched\u00ad\nule Y, line 12. This deduction is only allowed if not\nclaiming the same expenses in line 10 of Schedule\nY, Student Loan Interest Deduction.",
    )
    interest_paid = record(
        context,
        "undergraduate_student_loan_interest_paid",
        type="money",
        label="Qualified undergraduate student loan interest paid, from your loan payment records",
        description="Total interest paid in 2025 on a qualified undergraduate student loan from your loan payment records or lender statements (only if not claiming the same expenses in Schedule Y, line 10, Student Loan Interest Deduction).",
    )
    if interest_paid is None:
        return no_value(evidence=[form_label, form_1_instruction])
    return value(interest_paid, evidence=[form_label, form_1_instruction])


@field_rule(
    target="ma.source_documents.2025_schedule_y.page_1.field_19",
    type="money",
    mode="calculated",
    provides="deductible_qualified_contributory_pension_income_other_state",
)
def schedule_y_line_13_qualified_contributory_pension_income_other_state(context):
    form_label = embedded(
        "Line 13. Deductible amount of qualified contributory pension income from another state or political subdivision included in Form 1, line 4 or Form 1-NR/PY, line 6 (see instructions)."
    )
    _is_fy_res = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    nrpy_personal_exemption = (
        None
        if (
            _is_fy_res is True
            or (
                _is_fy_res is None
                and semantic_value(context, "return.exemptions.personal", type="money") is not None
            )
        )
        else semantic_value(
            context,
            "total_5_percent_income",
            type="money",
        )
    )
    if nrpy_personal_exemption is not None:
        line_13_instruction = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
            "Enter any deductible amount\nof such income in line 13 of Schedule Y that was\nincluded in Form 1-NR/PY, line 6.",
        )
        residency = choice(
            context,
            "residency_status",
            label="Residency status",
            options={
                "nonresident": "Nonresident",
                "part_year_resident": "Part-year resident",
                "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
                "nonresident_composite_return": "Nonresident composite return",
            },
        )
        if residency == "nonresident_composite_return":
            return no_value(evidence=[form_label])
        if residency == "both_nonresident_and_part_year_resident":
            rnr_pension = semantic_value(
                context,
                "qualified_contributory_pension_income_total",
                type="money",
            )
            if rnr_pension is None:
                return no_value(evidence=[form_label, line_13_instruction])
            return value(rnr_pension, evidence=[form_label, line_13_instruction])
    else:
        line_13_instruction = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0005",
            "Enter any deductible amount of such in\u00ad\ncome in line 13 of Schedule Y that was included\nin Form 1, line 4.",
        )

    pension_income = fact(
        context,
        "qualified_contributory_pension_income_other_state_from_form_1099_r",
        type="money",
        label="Qualified contributory pension income from another state (from Form 1099-R)",
        description="Deductible amount of qualified contributory pension income received from another state or political subdivision that does not tax such Massachusetts pensions (from Form 1099-R, per TIR 95-9), included in Form 1, line 4 or Form 1-NR/PY, line 6.",
    )
    if pension_income is None:
        return no_value(evidence=[form_label, line_13_instruction])
    return value(pension_income, evidence=[form_label, line_13_instruction])


@field_rule(
    target="ma.source_documents.2025_schedule_y.page_1.field_20",
    type="money",
    mode="calculated",
    provides="claim_of_right_deduction",
)
def schedule_y_line_14_claim_of_right_deduction(context):
    form_label = embedded("Line 14. Claim of right deduction.")
    _is_fy_res = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    nrpy_personal_exemption = (
        None
        if (
            _is_fy_res is True
            or (
                _is_fy_res is None
                and semantic_value(context, "return.exemptions.personal", type="money") is not None
            )
        )
        else semantic_value(
            context,
            "total_5_percent_income",
            type="money",
        )
    )
    if nrpy_personal_exemption is not None:
        line_14_instruction = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
            "If you are entitled to claim this deduction, enter the\namount claimed in Schedule Y, line 14.",
        )
        residency = choice(
            context,
            "residency_status",
            label="Residency status",
            options={
                "nonresident": "Nonresident",
                "part_year_resident": "Part-year resident",
                "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
                "nonresident_composite_return": "Nonresident composite return",
            },
        )
        if residency == "nonresident_composite_return":
            return no_value(evidence=[form_label])
        if residency == "both_nonresident_and_part_year_resident":
            rnr_claim = semantic_value(
                context,
                "claim_of_right_deduction_total",
                type="money",
            )
            if rnr_claim is None:
                return no_value(evidence=[form_label, line_14_instruction])
            return value(rnr_claim, evidence=[form_label, line_14_instruction])
    else:
        line_14_instruction = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0005",
            "If you are entitled to claim this deduction, enter the\namount claimed in Schedule Y, line 14.",
        )

    claim_of_right_repayment = record(
        context,
        "claim_of_right_repayment_paid",
        type="money",
        label="Claim of right income repaid in 2025, from your repayment records",
        description="Amount of income on which you paid Massachusetts personal income tax in a prior year under a claim of right that you repaid in 2025, from your repayment records, provided the repayment is not otherwise deductible under MGL ch 62 (see TIR 06-4).",
    )
    if claim_of_right_repayment is None:
        return no_value(evidence=[form_label, line_14_instruction])
    return value(claim_of_right_repayment, evidence=[form_label, line_14_instruction])

@field_rule(
    target="ma.source_documents.2025_schedule_y.page_1.field_21",
    type="money",
    mode="calculated",
    provides="commuter_deduction",
)
def schedule_y_line_15_commuter_deduction(context):
    form_label = embedded("Line 15. Commuter deduction (from worksheet).")
    _is_fy_res = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    nrpy_personal_exemption = (
        None
        if (
            _is_fy_res is True
            or (
                _is_fy_res is None
                and semantic_value(context, "return.exemptions.personal", type="money") is not None
            )
        )
        else semantic_value(
            context,
            "total_5_percent_income",
            type="money",
        )
    )
    is_nrpy = nrpy_personal_exemption is not None

    if is_nrpy:
        joint_rule = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0004",
            "In the case of a single person or a married person\nfiling a separate return or as head of household,\nthis deduction applies only to the portion of such\nexpended amount that exceeds $150, and the total\namount deducted cannot exceed $750. In the case\nof a married couple filing a joint return, this deduc\u00ad\ntion applies only to the portion of such amount ex\u00ad\npended by each individual that exceeds $150, and\nthe total amount deducted cannot exceed $750 for\neach individual. Also, one spouse cannot transfer\nhis or her excess deduction to the other spouse;\nseparate worksheets must be completed to calcu\u00ad\nlate the deduction.",
        )
        ws_line_1 = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0005",
            "1. Enter amount paid in 2025\nfor tolls through an E-ZPass\naccount . . . . . . . .",
        )
        ws_line_2 = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0005",
            "2. Enter amount paid in 2025 for\ncommuting costs (Do not include\namounts reimbursed or\notherwise deductible) . . .",
        )
        ws_line_3 = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0005",
            "3. Add lines 1 and 2 If $150 or less, you do\nnot qualify for this deduction Omit remainder\nof this worksheet Otherwise,\ncomplete lines 4 through 6 .",
        )
        ws_line_4 = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0005",
            "4. Enter $150 . . . . . .",
        )
        ws_line_5 = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0005",
            "5. Subtract line 4 from line 3",
        )
        ws_line_6 = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0005",
            "6. Enter the lesser of line 5\nor $750 . . . . . . . .",
        )
        ws_line_7 = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0005",
            "7. Nonresidents, multiply line 6 by Form\n1-NR/PY, line 14g Enter the result here and in\nline 15 on Schedule Y Part-year residents,\nmultiply line 6 by Form 1-NR/PY, line 3 Enter\nthe result here and in line 15\non Schedule Y . . . . . .",
        )
        residency = choice(
            context,
            "residency_status",
            label="Residency status",
            options={
                "nonresident": "Nonresident",
                "part_year_resident": "Part-year resident",
                "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
                "nonresident_composite_return": "Nonresident composite return",
            },
        )
        if residency == "nonresident_composite_return":
            return no_value(evidence=[form_label])
        if residency == "both_nonresident_and_part_year_resident":
            rnr_commuter = semantic_value(
                context,
                "commuter_deduction_total_adjusted",
                type="money",
            )
            if rnr_commuter is None:
                return no_value(evidence=[form_label, ws_line_7])
            return value(rnr_commuter, evidence=[form_label, ws_line_7])
        if residency not in (
            "part_year_resident",
            "nonresident",
        ):
            return no_value(evidence=[form_label, ws_line_7])
        ma_filing_status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )
    else:
        joint_rule = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0005",
            "In the case of a single person or a married person\nfiling a separate return or as head of household,\nthis deduction applies only to the portion of such\nexpended amount that exceeds $150, and the total\namount deducted cannot exceed $750. In the case\nof a married couple filing a joint return, this deduc\u00ad\ntion applies only to the portion of such amount ex\u00ad\npended by each individual that exceeds $150, and\nthe total amount deducted cannot exceed $750 for\neach individual. Also, one spouse cannot transfer\nhis or her excess deduction to the other spouse;\nseparate worksheets must be completed to calcu\u00ad\nlate the deduction.",
        )
        ws_line_1 = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0006",
            "1. Enter amount paid in 2025 for\ntolls through an E-Z Pass\naccount . . . . . . . . . .",
        )
        ws_line_2 = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0006",
            "2. Enter amount paid in 2025 for\ncommuting costs (Do not include\namounts reimbursed\nor otherwise deductible) . . .",
        )
        ws_line_3 = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0006",
            "3. Add lines 1 and 2 If $150 or less,\nyou do not qualify for this deduction\nOmit remainder of this worksheet\nOtherwise, complete\nlines 4 through 6 . . . . . .",
        )
        ws_line_4 = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0006",
            "4. Enter $150 . . . . . . .",
        )
        ws_line_5 = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0006",
            "5. Subtract line 4 from\nline 3 . . . . . . . . . . .",
        )
        ws_line_6 = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0006",
            "6. Enter the lesser of line 5\nor $750 here and on\nSchedule Y, line 15 . . . . .",
        )
        ma_filing_status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )

    tp_tolls = fact(
        context,
        "taxpayer.commuter.ez_pass_tolls_paid",
        type="money",
        label="Taxpayer's 2025 E-ZPass tolls paid",
        description="Amount paid by you in 2025 for tolls through an E-ZPass account (do not include amounts reimbursed or otherwise deductible).",
    )
    tp_commuting_costs = fact(
        context,
        "taxpayer.commuter.other_qualified_commuting_costs_paid",
        type="money",
        label="Taxpayer's 2025 qualified commuting costs paid",
        description="Amount paid by you in 2025 for qualified commuting costs such as MBTA fares, RTA fares, bikeshare memberships, bike purchases (including e-bikes), bike improvements/repair/storage, and qualifying non-MBTA public commuter boat fares, including MBTA passes purchased for a claimed dependent who does not claim the deduction (do not include amounts reimbursed or otherwise deductible).",
    )
    tp_has_entry = tp_tolls is not None or tp_commuting_costs is not None
    tp_total = (dollars(0) if tp_tolls is None else tp_tolls) + (
        dollars(0) if tp_commuting_costs is None else tp_commuting_costs
    )
    tp_ded = min(dollars(750), max(dollars(0), tp_total - dollars(150)))

    if ma_filing_status == "married_filing_jointly":
        sp_tolls = fact(
            context,
            "spouse.commuter.ez_pass_tolls_paid",
            type="money",
            label="Spouse's 2025 E-ZPass tolls paid",
            description="Amount paid by your spouse in 2025 for tolls through an E-ZPass account (do not include amounts reimbursed or otherwise deductible).",
        )
        sp_commuting_costs = fact(
            context,
            "spouse.commuter.other_qualified_commuting_costs_paid",
            type="money",
            label="Spouse's 2025 qualified commuting costs paid",
            description="Amount paid by your spouse in 2025 for qualified commuting costs such as MBTA fares, RTA fares, bikeshare memberships, bike purchases (including e-bikes), bike improvements/repair/storage, and qualifying non-MBTA public commuter boat fares, including MBTA passes purchased for a claimed dependent who does not claim the deduction (do not include amounts reimbursed or otherwise deductible).",
        )
        sp_has_entry = sp_tolls is not None or sp_commuting_costs is not None
        if not tp_has_entry and not sp_has_entry:
            return no_value(evidence=[form_label, ws_line_1, ws_line_2])
        sp_total = (dollars(0) if sp_tolls is None else sp_tolls) + (
            dollars(0) if sp_commuting_costs is None else sp_commuting_costs
        )
        sp_ded = min(dollars(750), max(dollars(0), sp_total - dollars(150)))
        base = tp_ded + sp_ded
    else:
        if not tp_has_entry:
            return no_value(evidence=[form_label, ws_line_1, ws_line_2])
        base = tp_ded

    if is_nrpy:
        if residency == "part_year_resident":
            ratio = semantic_value(
                context,
                "part_year_residency_ratio",
                type="rate",
            )
        else:
            ratio = semantic_value(
                context,
                "nonresident_deduction_and_exemption_ratio",
                type="rate",
            )
        if ratio is None:
            return no_value(
                evidence=[
                    form_label,
                    joint_rule,
                    ws_line_1,
                    ws_line_2,
                    ws_line_3,
                    ws_line_4,
                    ws_line_5,
                    ws_line_6,
                    ws_line_7,
                ]
            )
        return value(
            round_dollars(base * ratio),
            evidence=[
                form_label,
                joint_rule,
                ws_line_1,
                ws_line_2,
                ws_line_3,
                ws_line_4,
                ws_line_5,
                ws_line_6,
                ws_line_7,
            ],
        )

    return value(
        base,
        evidence=[
            form_label,
            joint_rule,
            ws_line_1,
            ws_line_2,
            ws_line_3,
            ws_line_4,
            ws_line_5,
            ws_line_6,
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_y.page_1.field_22",
    type="money",
    mode="calculated",
    provides="human_organ_donation_deduction",
)
def schedule_y_line_16_human_organ_donation_deduction(context):
    form_label = embedded(
        "Line 16. Human organ donation deduction (full-year residents only; see instructions)."
    )
    eligibility_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "An individual who is a nonresident of Massachu\u00ad\nsetts for all or part of the taxable year is not eli\u00ad\ngible to claim this deduction. If you are entitled\nto claim this deduction, enter the amount claimed\nin Schedule Y, line 16.",
    )
    expenses_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "\u2022 Travel expenses;\n\n\u2022 Lodging expenses; and\n\n\u2022 Lost wages not to exceed $10,000.",
    )
    _is_fy_res = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    nrpy_personal_exemption = (
        None
        if (
            _is_fy_res is True
            or (
                _is_fy_res is None
                and semantic_value(context, "return.exemptions.personal", type="money") is not None
            )
        )
        else semantic_value(
            context,
            "total_5_percent_income",
            type="money",
        )
    )
    form1_personal_exemption = semantic_value(
        context,
        "return.exemptions.personal",
        type="money",
    )
    if nrpy_personal_exemption is not None or form1_personal_exemption is None:
        return no_value(evidence=[form_label, eligibility_instruction])

    travel_expenses = fact(
        context,
        "human_organ_donation_travel_expenses",
        type="money",
        label="Human organ donation travel expenses",
        description="Travel expenses incurred in 2025 related to donating a qualifying human organ (bone marrow, liver, pancreas, kidney, intestine, or lung) for human organ transplantation.",
    )
    lodging_expenses = fact(
        context,
        "human_organ_donation_lodging_expenses",
        type="money",
        label="Human organ donation lodging expenses",
        description="Lodging expenses incurred in 2025 related to donating a qualifying human organ for human organ transplantation.",
    )
    lost_wages = fact(
        context,
        "human_organ_donation_lost_wages",
        type="money",
        label="Human organ donation lost wages",
        description="Lost wages incurred in 2025 related to donating a qualifying human organ for human organ transplantation (capped at $10,000).",
    )
    if (
        travel_expenses is None
        and lodging_expenses is None
        and lost_wages is None
    ):
        return no_value(
            evidence=[form_label, expenses_instruction, eligibility_instruction]
        )

    travel_amount = (
        dollars(0) if travel_expenses is None else max(dollars(0), travel_expenses)
    )
    lodging_amount = (
        dollars(0)
        if lodging_expenses is None
        else max(dollars(0), lodging_expenses)
    )
    capped_lost_wages = (
        dollars(0)
        if lost_wages is None
        else min(max(dollars(0), lost_wages), dollars(10000))
    )
    return value(
        travel_amount + lodging_amount + capped_lost_wages,
        evidence=[form_label, expenses_instruction, eligibility_instruction],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_y.page_1.field_23",
    type="money",
    mode="calculated",
    provides="certain_gambling_losses_deduction",
)
def schedule_y_line_17_certain_gambling_losses_deduction(context):
    form_label = embedded(
        "Line 17. Certain gambling losses (see instructions)."
    )
    _is_fy_res = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    nrpy_personal_exemption = (
        None
        if (
            _is_fy_res is True
            or (
                _is_fy_res is None
                and semantic_value(context, "return.exemptions.personal", type="money") is not None
            )
        )
        else semantic_value(
            context,
            "total_5_percent_income",
            type="money",
        )
    )
    if nrpy_personal_exemption is not None:
        nrpy_note = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0002",
            "Note: Some of the deductions reported on Schedule\nY may be limited because of your nonresidency or\npart-year residency status. For more information\nsee Nonresident Deduction and Exemption Ratio\nand Schedule R/NR instructions.",
        )
        limit_instruction = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0006",
            "A taxpayer may claim a deduction for qualifying\nsports wagering and gambling losses incurred in\nthe calendar year from the above Massachusetts\nsources only if the taxpayer had sports wagering\nor gambling winnings in the same calendar year\nfrom any such Massachusetts source. The de\u00ad\nduction allowed for such losses may not exceed\nthe amount of such winnings included in gross\nincome for the calendar year.",
        )
        completion_instruction = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0006",
            "If you are entitled to claim this deduction, enter the\nqualified amount in Schedule Y, line 17.",
        )
        residency = choice(
            context,
            "residency_status",
            label="Residency status",
            options={
                "nonresident": "Nonresident",
                "part_year_resident": "Part-year resident",
                "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
                "nonresident_composite_return": "Nonresident composite return",
            },
        )
        if residency == "nonresident_composite_return":
            return no_value(evidence=[form_label])
        if residency == "both_nonresident_and_part_year_resident":
            rnr_losses = semantic_value(
                context,
                "certain_gambling_losses_deduction_total",
                type="money",
            )
            if rnr_losses is None:
                return no_value(
                    evidence=[
                        form_label,
                        nrpy_note,
                        limit_instruction,
                        completion_instruction,
                    ]
                )
            return value(
                rnr_losses,
                evidence=[
                    form_label,
                    nrpy_note,
                    limit_instruction,
                    completion_instruction,
                ],
            )
    else:
        limit_instruction = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0007",
            "A taxpayer may claim a deduction for qualifying\nsports wagering and gambling losses incurred in\nthe calendar year from the above Massachusetts\nsources only if the taxpayer had sports wagering\nor gambling winnings in the same calendar year\nfrom any such Massachusetts source. The de\u00ad\nduction allowed for such losses may not exceed\nthe amount of such winnings included in gross\nincome for the calendar year.",
        )
        completion_instruction = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0007",
            "If you are entitled to claim this deduction, enter\nthe qualified amount in Schedule Y, line 17.",
        )

    qualifying_losses = fact(
        context,
        "qualifying_ma_gambling_and_sports_wagering_losses",
        type="money",
        label="Qualifying Massachusetts gambling and sports wagering losses",
        description="Total 2025 wagering losses incurred at Massachusetts gaming establishments licensed under MGL ch 23K, racing meeting or simulcasting licensees, and Massachusetts sports wagering operators licensed under MGL ch 23N (do not include Massachusetts State Lottery losses or out-of-state losses).",
    )
    if qualifying_losses is None:
        return no_value(
            evidence=[form_label, limit_instruction, completion_instruction]
        )

    qualifying_winnings = fact(
        context,
        "qualifying_ma_gambling_and_sports_wagering_winnings",
        type="money",
        label="Qualifying Massachusetts gambling and sports wagering winnings included in gross income",
        description="Total 2025 gambling and sports wagering winnings included in Massachusetts gross income from Massachusetts gaming establishments licensed under MGL ch 23K, racing meeting or simulcasting licensees, and Massachusetts sports wagering operators licensed under MGL ch 23N.",
    )
    if qualifying_winnings is None or qualifying_winnings <= dollars(0):
        return value(
            dollars(0),
            evidence=[form_label, limit_instruction, completion_instruction],
        )

    deductible_losses = max(
        dollars(0),
        min(qualifying_losses, qualifying_winnings),
    )
    return value(
        deductible_losses,
        evidence=[form_label, limit_instruction, completion_instruction],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_y.page_1.field_24",
    type="money",
    mode="calculated",
    provides="prepaid_tuition_or_college_savings_program_deduction",
)
def schedule_y_line_18a_prepaid_tuition_or_college_savings_program_deduction(context):
    form_label = embedded(
        "Line 18a. Prepaid tuition or college savings program deduction (see instructions)."
    )
    _is_fy_res = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    nrpy_personal_exemption = (
        None
        if (
            _is_fy_res is True
            or (
                _is_fy_res is None
                and semantic_value(context, "return.exemptions.personal", type="money") is not None
            )
        )
        else semantic_value(
            context,
            "total_5_percent_income",
            type="money",
        )
    )
    is_nrpy = nrpy_personal_exemption is not None

    if is_nrpy:
        nrpy_note = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0002",
            "Note: Some of the deductions reported on Schedule\nY may be limited because of your nonresidency or\npart-year residency status. For more information\nsee Nonresident Deduction and Exemption Ratio\nand Schedule R/NR instructions.",
        )
        cap_instruction = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0006",
            "The deduction is capped\nat $1,000 for a single person, married filing sepa\u00ad\nrate, or head of household and $2,000 for a mar\u00ad\nried couple filing a joint return.",
        )
        proration_instruction = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0006",
            "Nonresidents. Multiply the allowable amount, not\nto exceed the capped amount based on filing sta\u00ad\ntus, by Form 1-NR/PY, line 14g and enter the result\nin Schedule Y, line 18a.\n\nPart-year residents. Multiply the allowable amount,\nnot to exceed the capped amount based on filing\nstatus, by Form 1-NR/PY, line 3 and enter the re\u00ad\nsult in Schedule Y, line 18a.",
        )
        residency = choice(
            context,
            "residency_status",
            label="Residency status",
            options={
                "nonresident": "Nonresident",
                "part_year_resident": "Part-year resident",
                "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
                "nonresident_composite_return": "Nonresident composite return",
            },
        )
        if residency == "nonresident_composite_return":
            return no_value(evidence=[form_label])
        if residency == "both_nonresident_and_part_year_resident":
            rnr_deduction = semantic_value(
                context,
                "prepaid_tuition_college_savings_total_adjusted",
                type="money",
            )
            if rnr_deduction is None:
                return no_value(
                    evidence=[
                        form_label,
                        nrpy_note,
                        cap_instruction,
                        proration_instruction,
                    ]
                )
            return value(
                rnr_deduction,
                evidence=[
                    form_label,
                    nrpy_note,
                    cap_instruction,
                    proration_instruction,
                ],
            )
        if residency not in (
            "part_year_resident",
            "nonresident",
        ):
            return no_value(
                evidence=[form_label, nrpy_note, cap_instruction, proration_instruction]
            )
        ma_filing_status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )
    else:
        cap_instruction = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0007",
            "The deduction is capped\nat $1,000 for a single person, married filing sepa\u00ad\nrate, or head of household and $2,000 for a mar\u00ad\nried couple filing a joint return.",
        )
        completion_instruction = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0007",
            "Enter the allowable amount on Schedule Y, Line\n18a.",
        )
        ma_filing_status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )

    contributions = fact(
        context,
        "massachusetts_prepaid_tuition_or_529_contributions",
        type="money",
        label="Qualifying Massachusetts prepaid tuition or 529 college savings program contributions",
        description="Purchases of or contributions made in 2025 to an account in a prepaid tuition program or 529 college savings program established by the Commonwealth of Massachusetts.",
    )
    if contributions is None:
        if is_nrpy:
            return no_value(
                evidence=[form_label, cap_instruction, proration_instruction]
            )
        return no_value(
            evidence=[form_label, cap_instruction, completion_instruction]
        )

    cap = (
        dollars(2000)
        if ma_filing_status == "married_filing_jointly"
        else dollars(1000)
    )
    capped_amount = max(dollars(0), min(contributions, cap))

    if is_nrpy:
        if residency == "part_year_resident":
            ratio = semantic_value(
                context,
                "part_year_residency_ratio",
                type="rate",
            )
        else:
            ratio = semantic_value(
                context,
                "nonresident_deduction_and_exemption_ratio",
                type="rate",
            )
        if ratio is None:
            return no_value(
                evidence=[form_label, cap_instruction, proration_instruction]
            )
        return value(
            round_dollars(capped_amount * ratio),
            evidence=[form_label, cap_instruction, proration_instruction],
        )

    return value(
        capped_amount,
        evidence=[form_label, cap_instruction, completion_instruction],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_y.page_1.field_25",
    type="money",
    mode="calculated",
    provides="student_loan_repayment_assistance_deduction",
)
def schedule_y_line_18b_student_loan_repayment_assistance_deduction(context):
    form_label = embedded(
        "Line 18b. Student loan repayment assistance deduction (see instructions)."
    )
    _is_fy_res = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    nrpy_personal_exemption = (
        None
        if (
            _is_fy_res is True
            or (
                _is_fy_res is None
                and semantic_value(context, "return.exemptions.personal", type="money") is not None
            )
        )
        else semantic_value(
            context,
            "total_5_percent_income",
            type="money",
        )
    )
    is_nrpy = nrpy_personal_exemption is not None

    if is_nrpy:
        nrpy_note = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0002",
            "Note: Some of the deductions reported on Schedule\nY may be limited because of your nonresidency or\npart-year residency status. For more information\nsee Nonresident Deduction and Exemption Ratio\nand Schedule R/NR instructions.",
        )
        line_18b_instruction = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0006",
            "Employer-provided student loan repayment as\u00ad\nsistance is the employer\u2019s payment of an employ\u00ad\nee\u2019s principal or interest on a qualified education\nloan, as defined in IRC \u00a7 221. Employees enter\non line 18b the amount of such employer-pro\u00ad\nvided student loan repayment assistance that ex\u00ad\nceeds $5,250.",
        )
        residency = choice(
            context,
            "residency_status",
            label="Residency status",
            options={
                "nonresident": "Nonresident",
                "part_year_resident": "Part-year resident",
                "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
                "nonresident_composite_return": "Nonresident composite return",
            },
        )
        if residency == "nonresident_composite_return":
            return no_value(evidence=[form_label])
        if residency == "both_nonresident_and_part_year_resident":
            rnr_deduction = semantic_value(
                context,
                "student_loan_repayment_assistance_total_adjusted",
                type="money",
            )
            if rnr_deduction is None:
                return no_value(
                    evidence=[form_label, nrpy_note, line_18b_instruction]
                )
            return value(
                rnr_deduction,
                evidence=[form_label, nrpy_note, line_18b_instruction],
            )
        if residency not in (
            "part_year_resident",
            "nonresident",
        ):
            return no_value(
                evidence=[form_label, nrpy_note, line_18b_instruction]
            )
        ma_filing_status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )
    else:
        line_18b_instruction = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0007",
            "Employer-provided student loan repayment as\u00ad\nsistance is the employer\u2019s payment of an employ\u00ad\nee\u2019s principal or interest on a qualified education\nloan, as defined in IRC \u00a7 221. Employees enter\non line 18b the amount of such employer-pro\u00ad\nvided student loan repayment assistance that ex\u00ad\nceeds $5,250.",
        )
        ma_filing_status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )

    taxpayer_assistance = fact(
        context,
        "employer_student_loan_repayment_assistance_irc_221",
        type="money",
        label="Employer-provided student loan repayment assistance under IRC \u00a7 221",
        description="Total 2025 employer-provided student loan repayment assistance received by you for principal or interest on a qualified education loan under IRC \u00a7 221.",
    )
    if ma_filing_status == "married_filing_jointly":
        spouse_assistance = fact(
            context,
            "spouse_employer_student_loan_repayment_assistance_irc_221",
            type="money",
            label="Spouse's employer-provided student loan repayment assistance under IRC \u00a7 221",
            description="Total 2025 employer-provided student loan repayment assistance received by your spouse for principal or interest on a qualified education loan under IRC \u00a7 221.",
        )
        if taxpayer_assistance is None and spouse_assistance is None:
            return no_value(evidence=[form_label, line_18b_instruction])
        tp_allowable = (
            dollars(0)
            if taxpayer_assistance is None
            else max(dollars(0), taxpayer_assistance - dollars(5250))
        )
        sp_allowable = (
            dollars(0)
            if spouse_assistance is None
            else max(dollars(0), spouse_assistance - dollars(5250))
        )
        allowable = tp_allowable + sp_allowable
    else:
        if taxpayer_assistance is None:
            return no_value(evidence=[form_label, line_18b_instruction])
        allowable = max(dollars(0), taxpayer_assistance - dollars(5250))

    if is_nrpy:
        if residency == "part_year_resident":
            ratio = semantic_value(
                context,
                "part_year_residency_ratio",
                type="rate",
            )
        else:
            ratio = semantic_value(
                context,
                "nonresident_deduction_and_exemption_ratio",
                type="rate",
            )
        if ratio is None:
            return no_value(
                evidence=[form_label, nrpy_note, line_18b_instruction]
            )
        return value(
            round_dollars(allowable * ratio),
            evidence=[form_label, nrpy_note, line_18b_instruction],
        )

    return value(allowable, evidence=[form_label, line_18b_instruction])


@field_rule(
    target="ma.source_documents.2025_schedule_y.page_1.field_26",
    type="money",
    mode="calculated",
    provides="total_other_deductions",
)
def schedule_y_line_19_total_other_deductions(context):
    form_label = embedded(
        "Line 19. Total other deductions. Add lines 1 through 18. Enter here and on Form 1, line 15 or Form 1-NR/PY, line 19."
    )
    nrpy_total_5_pct = semantic_value(
        context,
        "total_5_percent_income",
        type="money",
    )
    is_nrpy = nrpy_total_5_pct is not None
    if is_nrpy:
        residency = choice(
            context,
            "residency_status",
            label="Residency status",
            options={
                "nonresident": "Nonresident",
                "part_year_resident": "Part-year resident",
                "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
                "nonresident_composite_return": "Nonresident composite return",
            },
        )
        if residency == "nonresident_composite_return":
            return value(dollars(0), evidence=[form_label])

    line_2 = field(
        context,
        "ma.source_documents.2025_schedule_y.page_1.field_5",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "ma.source_documents.2025_schedule_y.page_1.field_6",
        type="money",
        blank="zero",
    )
    line_4a = field(
        context,
        "ma.source_documents.2025_schedule_y.page_1.field_7",
        type="money",
        blank="zero",
    )
    line_4b = field(
        context,
        "ma.source_documents.2025_schedule_y.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ma.source_documents.2025_schedule_y.page_1.field_9",
        type="money",
        blank="zero",
    )
    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_y.page_1.field_10",
        type="money",
        blank="zero",
    )
    line_7 = field(
        context,
        "ma.source_documents.2025_schedule_y.page_1.field_11",
        type="money",
        blank="zero",
    )
    line_8 = field(
        context,
        "ma.source_documents.2025_schedule_y.page_1.field_12",
        type="money",
        blank="zero",
    )
    line_9a = field(
        context,
        "ma.source_documents.2025_schedule_y.page_1.field_13",
        type="money",
        blank="zero",
    )
    line_9b = field(
        context,
        "ma.source_documents.2025_schedule_y.page_1.field_14",
        type="money",
        blank="zero",
    )
    line_9c = field(
        context,
        "ma.source_documents.2025_schedule_y.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "ma.source_documents.2025_schedule_y.page_1.field_16",
        type="money",
        blank="zero",
    )
    if is_nrpy:
        line_11 = dollars(0)
    else:
        line_11 = field(
            context,
            "ma.source_documents.2025_schedule_y.page_1.field_17",
            type="money",
            blank="zero",
        )
    line_12 = field(
        context,
        "ma.source_documents.2025_schedule_y.page_1.field_18",
        type="money",
        blank="zero",
    )
    line_13 = field(
        context,
        "ma.source_documents.2025_schedule_y.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_14 = field(
        context,
        "ma.source_documents.2025_schedule_y.page_1.field_20",
        type="money",
        blank="zero",
    )
    line_15 = field(
        context,
        "ma.source_documents.2025_schedule_y.page_1.field_21",
        type="money",
        blank="zero",
    )
    if is_nrpy:
        line_16 = dollars(0)
    else:
        line_16 = field(
            context,
            "ma.source_documents.2025_schedule_y.page_1.field_22",
            type="money",
            blank="zero",
        )
    line_17 = field(
        context,
        "ma.source_documents.2025_schedule_y.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_18a = field(
        context,
        "ma.source_documents.2025_schedule_y.page_1.field_24",
        type="money",
        blank="zero",
    )
    line_18b = field(
        context,
        "ma.source_documents.2025_schedule_y.page_1.field_25",
        type="money",
        blank="zero",
    )

    total = sum(
        [
            line_2,
            line_3,
            line_4a,
            line_4b,
            line_5,
            line_6,
            line_7,
            line_8,
            line_9a,
            line_9b,
            line_9c,
            line_10,
            line_11,
            line_12,
            line_13,
            line_14,
            line_15,
            line_16,
            line_17,
            line_18a,
            line_18b,
        ]
    )
    if is_nrpy:
        line_11_full_year = embedded(
            "Line 11. College Tuition Deduction (full-year residents only; from worksheet)."
        )
        line_16_full_year = embedded(
            "Line 16. Human organ donation deduction (full-year residents only; see instructions)."
        )
        return value(
            total,
            evidence=[form_label, line_11_full_year, line_16_full_year],
        )
    return value(total, evidence=[form_label])
