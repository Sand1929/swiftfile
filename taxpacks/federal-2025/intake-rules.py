"""Sandboxed Federal TY2025 intake rules: raw source documents -> TaxPack inputs."""


@intake_rule()
def compile_return(ctx, ret, federal):
    tax_year = ret["tax_year"]
    primary = ret["primary_filer"]
    spouse = ret["spouse"]
    address = ret["address"]
    filing_status = ret["filing_status"]
    profile_src = source("profile", primary["id"], "Taxpayer profile")

    if filing_status is not None:
        set_choice(ctx, "filing_status", filing_status)

    first_and_mid = (
        primary["first_name"] + " " + primary["middle_initial"]
        if primary["middle_initial"]
        else primary["first_name"]
    )
    set_fact(ctx, "taxpayer_first_name", primary["first_name"], profile_src)
    set_fact(ctx, "taxpayer_first_name_and_middle_initial", first_and_mid, profile_src)
    if primary["middle_initial"]:
        set_fact(ctx, "taxpayer_middle_initial", primary["middle_initial"], profile_src)
    set_fact(ctx, "taxpayer_last_name", primary["last_name"], profile_src)
    if primary["suffix"]:
        set_fact(ctx, "taxpayer_suffix", primary["suffix"], profile_src)
    set_fact(ctx, "taxpayer_name", first_and_mid + " " + primary["last_name"], profile_src)
    set_fact(ctx, "taxpayer_ssn", primary["tin_formatted"], profile_src)
    set_fact(
        ctx,
        "taxpayer_valid_ssn",
        primary["tin_type"] == "ssn" and len(primary["tin_normalized"]) == 9,
        profile_src,
    )
    set_fact(ctx, "taxpayer_date_of_birth", primary["date_of_birth"], profile_src)
    set_fact(
        ctx,
        "taxpayer_age_65_or_older",
        primary["date_of_birth"] <= date(tax_year - 64, 1, 1),
        profile_src,
    )
    set_fact(ctx, "taxpayer_is_blind", primary["is_blind"], profile_src)
    set_fact(
        ctx,
        "taxpayer_can_be_claimed_as_dependent",
        primary["can_be_claimed_as_dependent"],
        profile_src,
    )
    set_choice(
        ctx,
        "taxpayer_can_be_claimed_as_dependent",
        "yes" if primary["can_be_claimed_as_dependent"] else "no",
    )
    if primary["occupation"]:
        set_fact(ctx, "taxpayer_occupation", primary["occupation"], profile_src)

    if spouse is not None:
        spouse_src = source("profile", spouse["id"], "Spouse profile")
        sp_first_mid = (
            spouse["first_name"] + " " + spouse["middle_initial"]
            if spouse["middle_initial"]
            else spouse["first_name"]
        )
        set_fact(ctx, "spouse_first_name", spouse["first_name"], spouse_src)
        set_fact(ctx, "spouse_first_name_and_middle_initial", sp_first_mid, spouse_src)
        if spouse["middle_initial"]:
            set_fact(ctx, "spouse_middle_initial", spouse["middle_initial"], spouse_src)
        set_fact(ctx, "spouse_last_name", spouse["last_name"], spouse_src)
        if spouse["suffix"]:
            set_fact(ctx, "spouse_suffix", spouse["suffix"], spouse_src)
        set_fact(ctx, "spouse_full_name", sp_first_mid + " " + spouse["last_name"], spouse_src)
        set_fact(ctx, "spouse_ssn", spouse["tin_formatted"], spouse_src)
        set_fact(
            ctx,
            "spouse_valid_ssn",
            spouse["tin_type"] == "ssn" and len(spouse["tin_normalized"]) == 9,
            spouse_src,
        )
        set_fact(ctx, "spouse_date_of_birth", spouse["date_of_birth"], spouse_src)
        set_fact(
            ctx,
            "spouse_age_65_or_older",
            spouse["date_of_birth"] <= date(tax_year - 64, 1, 1),
            spouse_src,
        )
        set_fact(ctx, "spouse_is_blind", spouse["is_blind"], spouse_src)
        set_fact(
            ctx,
            "spouse_can_be_claimed_as_dependent",
            spouse["can_be_claimed_as_dependent"],
            spouse_src,
        )
        set_choice(
            ctx,
            "spouse_can_be_claimed_as_dependent",
            "yes" if spouse["can_be_claimed_as_dependent"] else "no",
        )
        if spouse["occupation"]:
            set_fact(ctx, "spouse_occupation", spouse["occupation"], spouse_src)

    if address is not None:
        addr_src = source("profile", "address", "Home address")
        set_fact(ctx, "mailing_street", address["line1"], addr_src)
        if address["line2"]:
            set_fact(ctx, "mailing_apartment", address["line2"], addr_src)
        set_fact(ctx, "mailing_city", address["city"], addr_src)
        set_fact(ctx, "mailing_state", address["state"], addr_src)
        set_fact(ctx, "mailing_zip", address["postal_code"], addr_src)

    # Dependents & TY2025 Child Tax Credit (< 17 at year-end with valid SSN) / ODC
    qualifying_children = 0
    other_dependents = 0
    ctc_cutoff = date(tax_year - 17, 12, 31)
    for idx, dep in enumerate(ret["dependents"], 1):
        has_ssn = dep["tin_formatted"] is not None and dep["tin_type"] == "ssn"
        is_ctc = dep["date_of_birth"] > ctc_cutoff and has_ssn
        if is_ctc:
            qualifying_children = qualifying_children + 1
        else:
            other_dependents = other_dependents + 1

        if idx <= 4:
            dep_src = source(
                "dependent", dep["id"], "Dependent " + dep["first_name"] + " " + dep["last_name"]
            )
            suffix = "dependent_" + str(idx)
            set_fact(ctx, "dependent_first_name." + suffix, dep["first_name"], dep_src)
            set_fact(ctx, "dependent_last_name." + suffix, dep["last_name"], dep_src)
            if dep["tin_formatted"]:
                set_fact(ctx, "dependent_ssn." + suffix, dep["tin_formatted"], dep_src)
            set_fact(ctx, "dependent_relationship." + suffix, dep["relationship"], dep_src)
            set_fact(ctx, "dependent_date_of_birth." + suffix, dep["date_of_birth"], dep_src)
            set_fact(
                ctx,
                "dependent_lived_with_taxpayer_more_than_half_year_indicator." + suffix,
                dep["months_lived_with_taxpayer"] > 6,
                dep_src,
            )
            set_fact(
                ctx, "dependent_full_time_student_indicator." + suffix, dep["is_student"], dep_src
            )
            set_fact(
                ctx,
                "dependent_permanently_and_totally_disabled_indicator." + suffix,
                dep["is_disabled"],
                dep_src,
            )
            set_choice(
                ctx,
                "dependent_credit." + suffix,
                "child_tax_credit" if is_ctc else "credit_for_other_dependents",
            )

    set_fact(ctx, "dependents_count", len(ret["dependents"]))
    set_fact(ctx, "more_than_four_dependents_indicator", len(ret["dependents"]) > 4)
    set_fact(ctx, "qualifying_children_under_17_count", qualifying_children)
    set_fact(ctx, "other_dependents_count", other_dependents)

    # W-2s (Federal boxes + $200,000 single W-2 Medicare trigger + Box 12 W HSA)
    gross_income = dollars(0)
    any_medicare_over_200k = False
    has_wages = False
    for w2 in ret["w2s"]:
        emp = w2["employer_name"]
        w1 = w2["box1_wages"]
        if w1 != dollars(0):
            has_wages = True
            gross_income = gross_income + w1
            add_money(
                ctx, "wages_salaries_tips", w1, source("w2", w2["id"], "W-2 (" + emp + ") Box 1 Wages", w1)
            )
        add_money(
            ctx,
            "federal_income_tax_withheld_w2",
            w2["box2_federal_income_tax_withheld"],
            source(
                "w2",
                w2["id"],
                "W-2 (" + emp + ") Box 2 Federal tax withheld",
                w2["box2_federal_income_tax_withheld"],
            ),
        )
        med_wages = w2["box5_medicare_wages"] if w2["box5_medicare_wages"] != dollars(0) else w1
        if med_wages > dollars(200000):
            any_medicare_over_200k = True
        add_money(
            ctx,
            "medicare_wages_and_tips_w2",
            med_wages,
            source("w2", w2["id"], "W-2 (" + emp + ") Box 5 Medicare wages", med_wages),
        )
        add_money(
            ctx,
            "medicare_tax_withheld_w2",
            w2["box6_medicare_tax_withheld"],
            source(
                "w2",
                w2["id"],
                "W-2 (" + emp + ") Box 6 Medicare tax withheld",
                w2["box6_medicare_tax_withheld"],
            ),
        )
        add_money(
            ctx,
            "dependent_care_benefits_w2",
            w2["box10_dependent_care_benefits"],
            source(
                "w2",
                w2["id"],
                "W-2 (" + emp + ") Box 10 Dependent care benefits",
                w2["box10_dependent_care_benefits"],
            ),
        )
        for b12 in w2["box12_items"]:
            if b12["code"].upper() == "W":
                add_money(
                    ctx,
                    "hsa_employer_contributions",
                    b12["amount"],
                    source("w2", w2["id"], "W-2 (" + emp + ") Box 12 Code W (Employer HSA)", b12["amount"]),
                )

    if not has_wages:
        set_fact(ctx, "wages_salaries_tips", dollars(0))
    set_fact(ctx, "any_single_w2_box_5_medicare_wages_over_200000", any_medicare_over_200k)

    # 1099-INT + Schedule B interest payer rows
    for idx, f_int in enumerate(ret["form1099_ints"], 1):
        taxable_int = f_int["box1_interest_income"] + f_int["box3_us_savings_bonds_interest"]
        gross_income = gross_income + taxable_int
        int_src = source(
            "1099_int", f_int["id"], "1099-INT (" + f_int["payer_name"] + ") Taxable interest", taxable_int
        )
        add_money(ctx, "taxable_interest", taxable_int, int_src)
        if idx <= 14:
            set_fact(ctx, "interest_payer_name.payer_" + str(idx), f_int["payer_name"], int_src)
            set_fact(ctx, "interest_amount.payer_" + str(idx), taxable_int, int_src)
        add_money(
            ctx,
            "tax_exempt_interest",
            f_int["box8_tax_exempt_interest"],
            source(
                "1099_int",
                f_int["id"],
                "1099-INT (" + f_int["payer_name"] + ") Box 8 Tax-exempt interest",
                f_int["box8_tax_exempt_interest"],
            ),
        )
        add_money(
            ctx,
            "federal_income_tax_withheld_1099",
            f_int["box4_federal_income_tax_withheld"],
            source(
                "1099_int",
                f_int["id"],
                "1099-INT (" + f_int["payer_name"] + ") Box 4 Federal tax withheld",
                f_int["box4_federal_income_tax_withheld"],
            ),
        )

    # 1099-DIV + Schedule B dividend payer rows
    for idx, f_div in enumerate(ret["form1099_divs"], 1):
        ord_div = f_div["box1a_ordinary_dividends"]
        gross_income = gross_income + ord_div
        div_src = source(
            "1099_div", f_div["id"], "1099-DIV (" + f_div["payer_name"] + ") Box 1a Ordinary dividends", ord_div
        )
        add_money(ctx, "ordinary_dividends", ord_div, div_src)
        if idx <= 15:
            set_fact(ctx, "dividend_payer_name.occurrence_" + str(idx), f_div["payer_name"], div_src)
            set_fact(ctx, "dividend_amount.occurrence_" + str(idx), ord_div, div_src)
        add_money(
            ctx,
            "qualified_dividends",
            f_div["box1b_qualified_dividends"],
            source(
                "1099_div",
                f_div["id"],
                "1099-DIV (" + f_div["payer_name"] + ") Box 1b Qualified dividends",
                f_div["box1b_qualified_dividends"],
            ),
        )
        add_money(
            ctx,
            "capital_gain_distributions",
            f_div["box2a_capital_gain_distributions"],
            source(
                "1099_div",
                f_div["id"],
                "1099-DIV (" + f_div["payer_name"] + ") Box 2a Capital gain distributions",
                f_div["box2a_capital_gain_distributions"],
            ),
        )
        add_money(
            ctx,
            "tax_exempt_interest",
            f_div["box12_exempt_interest_dividends"],
            source(
                "1099_div",
                f_div["id"],
                "1099-DIV (" + f_div["payer_name"] + ") Box 12 Exempt-interest dividends",
                f_div["box12_exempt_interest_dividends"],
            ),
        )
        add_money(
            ctx,
            "federal_income_tax_withheld_1099",
            f_div["box4_federal_income_tax_withheld"],
            source(
                "1099_div",
                f_div["id"],
                "1099-DIV (" + f_div["payer_name"] + ") Box 4 Federal tax withheld",
                f_div["box4_federal_income_tax_withheld"],
            ),
        )

    # 1099-G Unemployment
    for f_g in ret["form1099_gs"]:
        gross_income = gross_income + f_g["box1_unemployment_compensation"]
        add_money(
            ctx,
            "unemployment_compensation",
            f_g["box1_unemployment_compensation"],
            source(
                "1099_g",
                f_g["id"],
                "1099-G (" + f_g["payer_name"] + ") Box 1 Unemployment compensation",
                f_g["box1_unemployment_compensation"],
            ),
        )
        add_money(
            ctx,
            "federal_income_tax_withheld_1099",
            f_g["box4_federal_income_tax_withheld"],
            source(
                "1099_g",
                f_g["id"],
                "1099-G (" + f_g["payer_name"] + ") Box 4 Federal tax withheld",
                f_g["box4_federal_income_tax_withheld"],
            ),
        )

    # 1099-NEC Self-Employment -> Schedule C
    for f_nec in ret["form1099_necs"]:
        nec_amt = f_nec["box1_nonemployee_compensation"]
        if nec_amt > dollars(0):
            gross_income = gross_income + nec_amt
            set_fact(ctx, "operated_sole_proprietor_business", True)
            add_money(
                ctx,
                "gross_receipts_or_sales",
                nec_amt,
                source(
                    "1099_nec",
                    f_nec["id"],
                    "1099-NEC (" + f_nec["payer_name"] + ") Box 1 Nonemployee compensation",
                    nec_amt,
                ),
            )
        add_money(
            ctx,
            "federal_income_tax_withheld_1099",
            f_nec["box4_federal_income_tax_withheld"],
            source(
                "1099_nec",
                f_nec["id"],
                "1099-NEC (" + f_nec["payer_name"] + ") Box 4 Federal tax withheld",
                f_nec["box4_federal_income_tax_withheld"],
            ),
        )

    # 1099-R IRA & Pension Distributions
    for f_r in ret["form1099_rs"]:
        gross_income = gross_income + f_r["box2a_taxable_amount"]
        add_money(
            ctx,
            "federal_income_tax_withheld_1099",
            f_r["box4_federal_income_tax_withheld"],
            source(
                "1099_r",
                f_r["id"],
                "1099-R (" + f_r["payer_name"] + ") Box 4 Federal tax withheld",
                f_r["box4_federal_income_tax_withheld"],
            ),
        )
        if f_r["ira_sep_simple"]:
            add_money(
                ctx,
                "ira_distributions",
                f_r["box1_gross_distribution"],
                source(
                    "1099_r",
                    f_r["id"],
                    "1099-R (" + f_r["payer_name"] + ") Box 1 IRA distribution",
                    f_r["box1_gross_distribution"],
                ),
            )
            add_money(
                ctx,
                "ira_distributions_taxable_not_figured_on_form_8606",
                f_r["box2a_taxable_amount"],
                source(
                    "1099_r",
                    f_r["id"],
                    "1099-R (" + f_r["payer_name"] + ") Box 2a Taxable IRA distribution",
                    f_r["box2a_taxable_amount"],
                ),
            )
        else:
            add_money(
                ctx,
                "pensions_and_annuities",
                f_r["box1_gross_distribution"],
                source(
                    "1099_r",
                    f_r["id"],
                    "1099-R (" + f_r["payer_name"] + ") Box 1 Pension/annuity",
                    f_r["box1_gross_distribution"],
                ),
            )
            set_choice(ctx, "pension_taxable_amount_method", "fully_taxable_or_other")

    # 1099-B Capital Gains & Losses -> Schedule D / Form 8949
    for f_b in ret["form1099_bs"]:
        add_money(
            ctx,
            "federal_income_tax_withheld_1099",
            f_b["federal_income_tax_withheld"],
            source(
                "1099_b",
                f_b["id"],
                "1099-B (" + f_b["broker_name"] + ") Federal tax withheld",
                f_b["federal_income_tax_withheld"],
            ),
        )
        for lot in f_b["lots"]:
            gain = lot["proceeds"] - lot["cost_basis"] + lot["adjustment_amount"]
            lot_src = source("1099_b", f_b["id"], "1099-B (" + f_b["broker_name"] + ") " + lot["description"], gain)
            has_adj = lot["adjustment_amount"] != dollars(0) or bool(lot["adjustment_code"])
            if lot["term"] == "short":
                if lot["basis_reported_to_irs"] and not has_adj:
                    add_money(ctx, "short_term_totals_basis_reported_proceeds", lot["proceeds"], lot_src)
                    add_money(ctx, "short_term_totals_basis_reported_cost_basis", lot["cost_basis"], lot_src)
                elif lot["basis_reported_to_irs"]:
                    add_money(ctx, "form8949_box_a_or_g_proceeds", lot["proceeds"], lot_src)
                    add_money(ctx, "form8949_box_a_or_g_cost_basis", lot["cost_basis"], lot_src)
                else:
                    add_money(ctx, "form8949_box_b_or_h_proceeds", lot["proceeds"], lot_src)
                    add_money(ctx, "form8949_box_b_or_h_cost_basis", lot["cost_basis"], lot_src)
            else:
                if lot["basis_reported_to_irs"] and not has_adj:
                    add_money(ctx, "long_term_totals_basis_reported_proceeds", lot["proceeds"], lot_src)
                    add_money(ctx, "long_term_totals_basis_reported_cost_basis", lot["cost_basis"], lot_src)
                elif lot["basis_reported_to_irs"]:
                    add_money(ctx, "form8949_box_d_or_j_proceeds", lot["proceeds"], lot_src)
                    add_money(ctx, "form8949_box_d_or_j_cost_basis", lot["cost_basis"], lot_src)
                else:
                    add_money(ctx, "form8949_box_e_or_k_proceeds", lot["proceeds"], lot_src)
                    add_money(ctx, "form8949_box_e_or_k_cost_basis", lot["cost_basis"], lot_src)

    set_fact(ctx, "gross_income", gross_income)

    # Mark curated UI-owned and self-prepared inputs as handled
    mark_handled(
        ctx,
        "mailing_street",
        "mailing_apartment",
        "mailing_city",
        "mailing_state",
        "mailing_zip",
        "taxpayer_middle_initial",
        "taxpayer_suffix",
        "taxpayer_occupation",
        "spouse_first_name",
        "spouse_first_name_and_middle_initial",
        "spouse_middle_initial",
        "spouse_last_name",
        "spouse_suffix",
        "spouse_full_name",
        "spouse_ssn",
        "spouse_date_of_birth",
        "spouse_age_65_or_older",
        "spouse_is_blind",
        "spouse_can_be_claimed_as_dependent",
        "spouse_occupation",
        "wages_salaries_tips",
        "federal_income_tax_withheld_w2",
        "federal_income_tax_withheld_1099",
        "medicare_wages_and_tips_w2",
        "medicare_tax_withheld_w2",
        "dependent_care_benefits_w2",
        "taxable_interest",
        "tax_exempt_interest",
        "ordinary_dividends",
        "qualified_dividends",
        "paid_preparer_name",
        "paid_preparer_ptin",
        "paid_preparer_self_employed_indicator",
        "paid_preparer_firm_name",
        "paid_preparer_firm_ein",
        "paid_preparer_firm_address",
        "paid_preparer_phone_number",
    )
    if address is not None:
        mark_handled(
            ctx,
            "taxpayer_home_address_foreign_country_name",
            "taxpayer_home_address_foreign_province_state_county",
            "taxpayer_home_address_foreign_postal_code",
        )
    if filing_status in ("single", "married_filing_jointly"):
        mark_handled(
            ctx,
            "lived_with_spouse_at_end_of_year",
            "mfs_or_hoh_lived_apart_from_spouse_indicator",
            "spouse_itemizes_on_separate_return_indicator",
            "qualifying_child_name_not_dependent",
            "social_security_mfs_lived_apart_entire_year_indicator",
        )
    for dep_idx in range(1, 5):
        suffix = "dependent_" + str(dep_idx)
        mark_handled(
            ctx,
            "dependent_first_name." + suffix,
            "dependent_last_name." + suffix,
            "dependent_ssn." + suffix,
            "dependent_relationship." + suffix,
            "dependent_date_of_birth." + suffix,
            "dependent_lived_with_taxpayer_more_than_half_year_indicator." + suffix,
            "dependent_lived_in_us_more_than_half_year_indicator." + suffix,
            "dependent_full_time_student_indicator." + suffix,
            "dependent_permanently_and_totally_disabled_indicator." + suffix,
            "dependent_credit." + suffix,
        )
