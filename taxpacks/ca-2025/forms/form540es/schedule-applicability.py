@decision_rule(target="ca.form540es", kind="schedule")
def form540es_vouchers(context):
    epay_rule = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0002",
        "electronically once you make an estimate or extension payment exceeding $20,000",
    )
    epay_rule_return = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0002",
        "an original tax return with a total tax liability over $80,000.",
    )
    epay_subsequent = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0002",
        "must be remitted electronically.",
    )

    prior_payment_over = fact(
        context,
        "mandatory_epay_prior_payment_over_20000",
        type="boolean",
        label="Have you previously made a California estimated tax or extension payment exceeding $20,000? (The first triggering payment does not have to be made electronically.)",
    )
    prior_return_over = fact(
        context,
        "mandatory_epay_prior_return_over_80000",
        type="boolean",
        label="Have you previously filed an original California tax return with a total tax liability over $80,000?",
    )

    if prior_payment_over or prior_return_over:
        waiver = fact(
            context,
            "mandatory_epay_waiver_granted",
            type="boolean",
            label="Did the Franchise Tax Board grant you a waiver from the Mandatory e-Pay requirement?",
        )
        if not waiver:
            return outcome(
                "not_applicable",
                reason="Subject to Mandatory Electronic Payments; estimated payments must be made electronically, so Form 540-ES vouchers are not used.",
                evidence=[epay_rule, epay_rule_return, epay_subsequent],
            )

    check_cite = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0008",
        "Check or money order – There is a separate payment form for each due",
    )
    electronic_cite = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0008",
        "Do not mail Forms 540-ES to us.",
    )
    credit_card_cite = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0008",
        "Do not mail Forms 540-ES if you pay by credit card.",
    )
    purpose_cite = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0003",
        "Use Form 540-ES, Estimated Tax for Individuals, and the 2025 California Estimated",
    )
    worksheet_use_cite = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0008",
        "Use the California Estimated Tax Worksheet and your 2024 California income tax",
    )
    no_payment_cite = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0011",
        "have to make a payment at this time.",
    )

    by_check = election(
        context,
        "paying_by_check_or_money_order",
        label="Will you pay your 2025 California estimated tax by check or money order (using the Form 540-ES vouchers)?",
    )
    if not by_check:
        return outcome(
            "not_applicable",
            reason="Estimated tax will be paid electronically (Web Pay, EFW, or credit card); Form 540-ES vouchers are not mailed.",
            evidence=[electronic_cite, credit_card_cite, check_cite],
        )

    return_form_type = choice(
        context,
        "california_return_form_type",
        label="California tax return form",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_540_2ez": "Form 540 2EZ",
        },
    )
    if return_form_type is None:
        return outcome(
            "not_applicable",
            reason="No estimated tax payment is due because California return form type is not specified.",
            evidence=[no_payment_cite, purpose_cite, worksheet_use_cite],
        )

    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    if filing_status is None:
        return outcome(
            "not_applicable",
            reason="No estimated tax payment is due because filing status is not specified.",
            evidence=[no_payment_cite, purpose_cite, worksheet_use_cite],
        )

    is_nonresident_or_part_year = return_form_type == "form_540nr"
    is_mfs = filing_status == "married_filing_separately"

    nonresident_no_prior = fact(
        context,
        "form540es.nonresident_or_new_resident_no_2024_ca_tax",
        type="boolean",
        label="Nonresident or new California resident in 2025 with no 2024 California tax liability",
    )
    if nonresident_no_prior:
        return outcome(
            "not_applicable",
            reason="Nonresident or new resident in 2025 with no 2024 California tax liability does not need to make 2025 estimated tax payments.",
            evidence=[no_payment_cite, purpose_cite, worksheet_use_cite],
        )

    is_farmer_or_fisherman = fact(
        context,
        "is_farmer_or_fisherman",
        type="boolean",
        label="Qualifying farmer or fisherman",
    )
    if is_farmer_or_fisherman:
        file_by_march_2 = election(
            context,
            "form540es.farmer_fisherman_file_by_march_2_2026",
            label="File 2025 tax return and pay total tax due on or before March 2, 2026?",
        )
        if file_by_march_2:
            return outcome(
                "not_applicable",
                reason="Qualifying farmer or fisherman filing and paying by March 2, 2026 does not need to make estimated tax payments.",
                evidence=[no_payment_cite, purpose_cite, worksheet_use_cite],
            )

    if is_nonresident_or_part_year:
        line_1 = fact(
            context,
            "form540es.estimated_2025_total_agi",
            type="money",
            label="Estimated 2025 total AGI from all sources",
        )
    else:
        line_1 = fact(
            context,
            "form540es.estimated_2025_ca_agi",
            type="money",
            label="Estimated 2025 California AGI",
        )
    if line_1 is None:
        return outcome(
            "not_applicable",
            reason="No estimated 2025 AGI reported on the California Estimated Tax Worksheet.",
            evidence=[no_payment_cite, purpose_cite, worksheet_use_cite],
        )

    plan_to_itemize = election(
        context,
        "form540es.plan_to_itemize_deductions",
        label="Plan to itemize deductions for 2025?",
    )
    if plan_to_itemize:
        line_2c_raw = fact(
            context,
            "form540es.estimated_2025_itemized_deductions",
            type="money",
            label="Estimated 2025 itemized deductions",
        )
        line_2c = line_2c_raw if line_2c_raw is not None else dollars(0)
    else:
        if filing_status in ("single", "married_filing_separately"):
            line_2c = dollars(5540)
        else:
            line_2c = dollars(11080)

    line_3 = max(dollars(0), line_1 - line_2c)

    line_4_raw = fact(
        context,
        "form540es.estimated_tax_on_line_3",
        type="money",
        label="Tax on estimated taxable income (from 2024 Form 540/540NR tax table plus form FTB 3800 and form FTB 3803)",
    )
    line_4 = line_4_raw if line_4_raw is not None else dollars(0)

    exemption_raw = fact(
        context,
        "form540es.estimated_exemption_credits",
        type="money",
        label="Total exemption credits (from 2024 Form 540 or Form 540NR instructions)",
    )
    total_exemption_credits = exemption_raw if exemption_raw is not None else dollars(0)

    if is_nonresident_or_part_year:
        line_5a_raw = fact(
            context,
            "form540es.estimated_2025_ca_taxable_income",
            type="money",
            label="Estimated 2025 California taxable income (Schedule CA (540NR), Part IV, line 5)",
        )
        line_5a = line_5a_raw if line_5a_raw is not None else dollars(0)
        if line_3 > dollars(0):
            line_5b = round_rate(line_4 / line_3, 4)
            line_6b = min(1, round_rate(line_5a / line_3, 4))
        else:
            line_5b = 0
            line_6b = 0
        line_5c = line_5a * line_5b
        line_7 = total_exemption_credits * line_6b
        line_8 = max(dollars(0), line_5c - line_7)
        bhst_taxable_income = line_5a
    else:
        line_6b = 1
        line_8 = max(dollars(0), line_4 - total_exemption_credits)
        bhst_taxable_income = line_3

    line_9_raw = fact(context, "form540es.estimated_ftb_5870a_tax", type="money", label="Tax on accumulation distribution of trusts (form FTB 5870A)")
    line_9 = line_9_raw if line_9_raw is not None else dollars(0)
    line_10 = line_8 + line_9

    child_care_raw = fact(context, "form540es.estimated_child_and_dependent_care_credit", type="money", label="Child and dependent care expenses credit (2024 Form 540NR, line 50 for nonresidents/part-year)")
    child_care_credit = child_care_raw if child_care_raw is not None else dollars(0)
    other_11_raw = fact(context, "form540es.estimated_jchoh_dependent_parent_senior_hoh_credits", type="money", label="Credits for joint custody head of household, dependent parent, and senior head of household")
    other_11_credits = other_11_raw if other_11_raw is not None else dollars(0)
    if is_nonresident_or_part_year:
        line_11 = child_care_credit + other_11_credits * line_6b
    else:
        line_11 = child_care_credit + other_11_credits

    line_12 = max(dollars(0), line_10 - line_11)
    line_13_raw = fact(context, "form540es.estimated_other_credits", type="money", label="Other credits (from 2024 Form 540 or Form 540NR instructions)")
    line_13 = line_13_raw if line_13_raw is not None else dollars(0)
    line_14 = max(dollars(0), line_12 - line_13)

    line_15_raw = fact(context, "form540es.estimated_installment_interest", type="money", label="Interest on deferred tax from installment obligations (IRC Section 453 or 453A)")
    line_15 = line_15_raw if line_15_raw is not None else dollars(0)
    line_16_raw = fact(context, "form540es.estimated_alternative_minimum_tax", type="money", label="Estimated 2025 Alternative Minimum Tax (Schedule P (540 or 540NR))")
    line_16 = line_16_raw if line_16_raw is not None else dollars(0)
    line_17 = (bhst_taxable_income - dollars(1000000)) * 0.01 if bhst_taxable_income > dollars(1000000) else dollars(0)
    line_18 = max(dollars(0), line_14 + line_15 + line_16 + line_17)

    line_19a = line_18 * 0.6667 if is_farmer_or_fisherman else line_18 * 0.90

    if is_nonresident_or_part_year:
        ca_agi_raw = fact(context, "form540es.estimated_2025_ca_agi", type="money", label="Estimated 2025 California AGI")
        estimated_2025_ca_agi = ca_agi_raw if ca_agi_raw is not None else dollars(0)
    else:
        estimated_2025_ca_agi = line_1

    pay_100_percent = election(
        context,
        "form540es.elect_pay_100_percent_estimated_tax",
        label="Pay 100% of 2025 estimated tax instead of the required annual payment?",
    )
    if pay_100_percent:
        required_annual_payment = line_18
    else:
        high_agi_limit = dollars(500000) if is_mfs else dollars(1000000)
        if estimated_2025_ca_agi >= high_agi_limit:
            required_annual_payment = line_19a
        else:
            line_19b_raw = fact(context, "form540es.prior_year_2024_tax", type="money", label="2024 tax (2024 Form 540, lines 48, 61, and 62; or Form 540NR, lines 63, 71, and 72)")
            if line_19b_raw is None:
                required_annual_payment = line_19a
            elif is_farmer_or_fisherman:
                required_annual_payment = min(line_19a, line_19b_raw)
            else:
                line_19b = line_19b_raw
                line_19c_raw = fact(context, "form540es.prior_year_2024_ca_agi", type="money", label="2024 California AGI (2024 Form 540, line 17; or Form 540NR, line 32)")
                line_19c = line_19c_raw if line_19c_raw is not None else dollars(0)
                prior_agi_threshold = dollars(75000) if is_mfs else dollars(150000)
                if line_19c > prior_agi_threshold:
                    required_annual_payment = min(line_19a, line_19b * 1.10)
                else:
                    required_annual_payment = min(line_19a, line_19b)

    line_20_raw = fact(context, "form540es.estimated_2025_ca_withholding", type="money", label="California income tax withheld and estimated to be withheld during 2025")
    line_20 = line_20_raw if line_20_raw is not None else dollars(0)

    line_21 = required_annual_payment - line_20
    min_balance_threshold = dollars(250) if is_mfs else dollars(500)
    if line_21 < min_balance_threshold:
        return outcome(
            "not_applicable",
            reason="No estimated tax payment is due on any 2025 Form 540-ES voucher, so Form 540-ES should not be mailed.",
            evidence=[no_payment_cite, purpose_cite, worksheet_use_cite],
        )

    prior_overpayment_raw = fact(context, "form540es.prior_year_2024_overpayment_applied", type="money", label="2024 overpaid tax applied to 2025 estimated tax")
    prior_overpayment_applied = prior_overpayment_raw if prior_overpayment_raw is not None else dollars(0)
    net_balance = max(dollars(0), line_21 - prior_overpayment_applied)
    if net_balance <= dollars(0):
        return outcome(
            "not_applicable",
            reason="No estimated tax payment is due on any 2025 Form 540-ES voucher after applying the 2024 overpayment.",
            evidence=[no_payment_cite, purpose_cite, worksheet_use_cite],
        )

    elect_annualization = election(
        context,
        "form540es.elect_annualization_option",
        label="Use the Annualization Option for 2025 estimated tax payments?",
    )
    if elect_annualization:
        ann_1 = fact(context, "form540es.annualized_payment.voucher_1", type="money", label="1st installment annualized estimated tax payment (from 2024 form FTB 5805)")
        ann_2 = fact(context, "form540es.annualized_payment.voucher_2", type="money", label="2nd installment annualized estimated tax payment (from 2024 form FTB 5805)")
        ann_3 = fact(context, "form540es.annualized_payment.voucher_3", type="money", label="3rd installment annualized estimated tax payment (from 2024 form FTB 5805)")
        ann_4 = fact(context, "form540es.annualized_payment.voucher_4", type="money", label="4th installment annualized estimated tax payment (from 2024 form FTB 5805)")
        v1 = round_dollars(max(dollars(0), ann_1)) if ann_1 is not None else dollars(0)
        v2 = round_dollars(max(dollars(0), ann_2)) if ann_2 is not None else dollars(0)
        v3 = round_dollars(max(dollars(0), ann_3)) if ann_3 is not None else dollars(0)
        v4 = round_dollars(max(dollars(0), ann_4)) if ann_4 is not None else dollars(0)
        if not is_farmer_or_fisherman and v4 > dollars(0):
            file_by_jan_31 = election(
                context,
                "form540es.file_2025_return_by_jan_31_2026",
                label="Will you file your 2025 tax return and pay the entire balance due on or before January 31, 2026?",
            )
            if file_by_jan_31:
                v4 = dollars(0)
        total_voucher_payments = v1 + v2 + v3 + v4
    else:
        total_voucher_payments = round_dollars(net_balance)

    if total_voucher_payments > dollars(0):
        payment_line_cite = instruction(
            "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0008",
            "Complete the amount of payment line of the form by entering the amount",
        )
        return outcome(
            "required",
            reason="Estimated tax payments are due on one or more 2025 Form 540-ES vouchers and you are paying by check or money order without Mandatory e-Pay.",
            evidence=[purpose_cite, worksheet_use_cite, payment_line_cite, check_cite],
        )

    return outcome(
        "not_applicable",
        reason="No estimated tax payment is due on any 2025 Form 540-ES voucher, so Form 540-ES should not be mailed.",
        evidence=[no_payment_cite, purpose_cite, worksheet_use_cite],
    )
