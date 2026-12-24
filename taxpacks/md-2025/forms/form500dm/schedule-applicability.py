@decision_rule(target="md.form500dm", kind="schedule")
def form500dm_schedule(context):
    line1_c1 = fact(context, "depreciation_deductions_fed_as_filed", type="money", label="1. Depreciation Deductions - Column 1 Federal Return as Filed")
    line1_c2 = fact(context, "depreciation_deductions_fed_without_decoupled", type="money", label="1. Depreciation Deductions - Column 2 Federal Return without Decoupled Provisions")
    has_line1 = (dollars(0) if line1_c1 is None else line1_c1) != (dollars(0) if line1_c2 is None else line1_c2)

    line2_c1 = fact(context, "nol_deductions_fed_as_filed", type="money", label="2. NOL Deductions - Column 1 Federal Return as Filed")
    line2_c2 = fact(context, "nol_deductions_fed_without_decoupled", type="money", label="2. NOL Deductions - Column 2 Federal Return without Decoupled Provisions")
    has_line2 = (dollars(0) if line2_c1 is None else line2_c1) != (dollars(0) if line2_c2 is None else line2_c2)

    line3_c1 = fact(context, "original_issue_discounts_fed_as_filed", type="money", label="3. Original Issue Discounts - Column 1 Federal Return as Filed")
    line3_c2 = fact(context, "original_issue_discounts_fed_without_decoupled", type="money", label="3. Original Issue Discounts - Column 2 Federal Return without Decoupled Provisions")
    has_line3 = (dollars(0) if line3_c1 is None else line3_c1) != (dollars(0) if line3_c2 is None else line3_c2)

    line4_c1 = fact(context, "discharge_of_business_indebtedness_fed_as_filed", type="money", label="4. Discharge of Business Indebtedness - Column 1 Federal Return as Filed")
    line4_c2 = fact(context, "discharge_of_business_indebtedness_fed_without_decoupled", type="money", label="4. Discharge of Business Indebtedness - Column 2 Federal Return without Decoupled Provisions")
    has_line4 = (dollars(0) if line4_c1 is None else line4_c1) != (dollars(0) if line4_c2 is None else line4_c2)

    line5_c1 = fact(context, "expensing_domestic_re_fed_as_filed", type="money", label="5. Expensing Domestic R&E - Column 1 Federal Return as Filed")
    line5_c2 = fact(context, "expensing_domestic_re_fed_without_decoupled", type="money", label="5. Expensing Domestic R&E - Column 2 Federal Return without Decoupled Provisions")
    has_line5 = (dollars(0) if line5_c1 is None else line5_c1) != (dollars(0) if line5_c2 is None else line5_c2)

    line6_c1 = fact(context, "business_ati_calculation_fed_as_filed", type="money", label="6. Business ATI Calculation - Column 1 Federal Return as Filed")
    line6_c2 = fact(context, "business_ati_calculation_fed_without_decoupled", type="money", label="6. Business ATI Calculation - Column 2 Federal Return without Decoupled Provisions")
    has_line6 = (dollars(0) if line6_c1 is None else line6_c1) != (dollars(0) if line6_c2 is None else line6_c2)

    line7_c1 = fact(context, "irc_168n_depreciation_fed_as_filed", type="money", label="7. IRC 168(n) Depreciation - Column 1 Federal Return as Filed")
    line7_c2 = fact(context, "irc_168n_depreciation_fed_without_decoupled", type="money", label="7. IRC 168(n) Depreciation - Column 2 Federal Return without Decoupled Provisions")
    has_line7 = (dollars(0) if line7_c1 is None else line7_c1) != (dollars(0) if line7_c2 is None else line7_c2)

    other_changes = fact(context, "other_changes_difference", type="money", label="8. Other Changes (See instructions.)")
    has_line8 = (other_changes is not None) and (other_changes != dollars(0))

    pte_decoupling = fact(context, "decoupling_from_pte", type="money", label="9. Decoupling from PTE. (See instructions.).")
    has_line9 = (pte_decoupling is not None) and (pte_decoupling != dollars(0))

    has_decoupling = (
        has_line1
        or has_line2
        or has_line3
        or has_line4
        or has_line5
        or has_line6
        or has_line7
        or has_line8
        or has_line9
    )

    if has_decoupling:
        return outcome(
            "required",
            reason="Form 500DM is required to calculate and report decoupling modifications from federal tax provisions.",
            evidence=[
                instruction(
                    "md.source_documents.2025_form_500dm.section_0003",
                    "Maryland has decoupled from certain federal provisions, as listed\nat the top of Form 500DM, by enacting addition and subtraction\nmodifications which eliminate the effect of the changes on Maryland\nand local taxes. This form is used to determine the amount of the\nrequired modification.",
                ),
                instruction(
                    "md.source_documents.2025_form_500dm.section_0003",
                    "Note: Attach the completed Form 500DM to your return.",
                ),
            ],
        )

    return outcome(
        "not_applicable",
        reason="No decoupling modifications apply.",
        evidence=[
            instruction(
                "md.source_documents.2025_form_500dm.section_0003",
                "Maryland has decoupled from certain federal provisions, as listed\nat the top of Form 500DM, by enacting addition and subtraction\nmodifications which eliminate the effect of the changes on Maryland\nand local taxes. This form is used to determine the amount of the\nrequired modification.",
            ),
        ],
    )
