"""Sandboxed CA TY2025 intake rules: raw source documents + Federal outputs -> CA inputs."""


@intake_rule()
def compile_return(ctx, ret, federal):
    state_code = "CA"
    primary = ret["primary_filer"]
    spouse = ret["spouse"]
    address = ret["address"]
    filing_status = ret["filing_status"]
    profile_src = source("profile", primary["id"], "Taxpayer profile")

    if filing_status is not None:
        set_choice(ctx, "filing_status", filing_status)

    # Identity & demographics
    set_fact(ctx, "taxpayer_first_name", primary["first_name"], profile_src)
    if primary["middle_initial"]:
        set_fact(ctx, "taxpayer_middle_initial", primary["middle_initial"], profile_src)
    set_fact(ctx, "taxpayer_last_name", primary["last_name"], profile_src)
    if primary["suffix"]:
        set_fact(ctx, "taxpayer_suffix", primary["suffix"], profile_src)
    set_fact(ctx, "taxpayer_ssn", primary["tin_formatted"], profile_src)
    set_fact(ctx, "taxpayer_date_of_birth", primary["date_of_birth"], profile_src)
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

    if spouse is not None:
        spouse_src = source("profile", spouse["id"], "Spouse profile")
        set_fact(ctx, "spouse_first_name", spouse["first_name"], spouse_src)
        if spouse["middle_initial"]:
            set_fact(ctx, "spouse_middle_initial", spouse["middle_initial"], spouse_src)
        set_fact(ctx, "spouse_last_name", spouse["last_name"], spouse_src)
        if spouse["suffix"]:
            set_fact(ctx, "spouse_suffix", spouse["suffix"], spouse_src)
        set_fact(ctx, "spouse_ssn", spouse["tin_formatted"], spouse_src)
        set_fact(ctx, "spouse_date_of_birth", spouse["date_of_birth"], spouse_src)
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

    if address is not None:
        addr_src = source("profile", "address", "Home address")
        set_fact(ctx, "mailing_street", address["line1"], addr_src)
        if address["line2"]:
            set_fact(ctx, "mailing_apartment", address["line2"], addr_src)
        set_fact(ctx, "mailing_city", address["city"], addr_src)
        set_fact(ctx, "mailing_state", address["state"], addr_src)
        set_fact(ctx, "mailing_zip", address["postal_code"], addr_src)
        set_fact(ctx, "is_principal_residence_same_as_mailing_address", True, addr_src)

    # Dependents
    set_fact(ctx, "dependents_count", len(ret["dependents"]))
    for idx, dep in enumerate(ret["dependents"], 1):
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
                "dependent_days_in_state." + suffix,
                round(dep["months_lived_with_taxpayer"] * 365 / 12),
                dep_src,
            )

    # Residency status
    res_status = "full_year"
    for r in ret["state_residencies"]:
        if r["state"].upper() == state_code:
            res_status = r["status"]
            break
    is_full_year = res_status == "full_year"
    res_choice = (
        "resident"
        if is_full_year
        else ("part_year_resident" if res_status == "part_year" else "nonresident")
    )
    set_fact(ctx, "state_full_year_resident", is_full_year, profile_src)
    set_choice(ctx, "state_residency_status", res_choice)
    set_fact(ctx, "is_amended_return", False)
    set_choice(ctx, "california_filing_form", "form_540_or_540nr")
    set_fact(ctx, "is_ca_filing_status_different_from_federal", False)

    # Bridge Federal computed semantic values into CA
    fed_sem = federal.get("semantic_values") or {}
    fed_form_id = federal.get("active_return_form_id") or "federal.form1040"
    fed_agi = fed_sem.get("adjusted_gross_income")
    if fed_agi is not None:
        fed_src = source("federal_return", fed_form_id, "Federal Form 1040 Adjusted Gross Income", fed_agi)
        set_fact(ctx, "federal_adjusted_gross_income", fed_agi, fed_src)
        set_fact(ctx, "federal_agi_is_loss", fed_agi < dollars(0))
        set_fact(ctx, "state_gross_income", fed_agi, fed_src)

    # W-2 federal wages (used e.g. for dependent standard deduction) + CA state boxes
    has_fed_wages = False
    for w2 in ret["w2s"]:
        emp = w2["employer_name"]
        w1 = w2["box1_wages"]
        if w1 != dollars(0):
            has_fed_wages = True
            add_money(
                ctx, "wages_salaries_tips", w1, source("w2", w2["id"], "W-2 (" + emp + ") Box 1 Wages", w1)
            )
        st_rows = [row for row in w2["state_rows"] if row["state"].upper() == state_code]
        if st_rows:
            for row in st_rows:
                add_money(
                    ctx,
                    "state_wages",
                    row["box16_state_wages"],
                    source("w2", w2["id"], "W-2 (" + emp + ") Box 16 " + state_code + " Wages", row["box16_state_wages"]),
                )
                add_money(
                    ctx,
                    "state_income_tax_withheld",
                    row["box17_state_income_tax"],
                    source(
                        "w2",
                        w2["id"],
                        "W-2 (" + emp + ") Box 17 " + state_code + " Tax Withheld",
                        row["box17_state_income_tax"],
                    ),
                )
        elif is_full_year and w1 != dollars(0):
            add_money(
                ctx,
                "state_wages",
                w1,
                source("w2", w2["id"], "W-2 (" + emp + ") Box 1 Wages (" + state_code + " resident default)", w1),
            )
        for b14 in w2["box14_items"]:
            norm_lbl = b14["label"].upper().replace(" ", "")
            if norm_lbl in ("CASDI", "SDI", "VPDI", "CA-SDI"):
                add_money(
                    ctx,
                    "state_sdi_withheld",
                    b14["amount"],
                    source("w2", w2["id"], "W-2 (" + emp + ") Box 14 " + b14["label"], b14["amount"]),
                )
    if not has_fed_wages:
        set_fact(ctx, "wages_salaries_tips", dollars(0))

    # 1099 state withholding + CA conformity adjustments
    for f_int in ret["form1099_ints"]:
        taxable_int = f_int["box1_interest_income"] + f_int["box3_us_savings_bonds_interest"]
        add_money(
            ctx,
            "taxable_interest",
            taxable_int,
            source("1099_int", f_int["id"], "1099-INT (" + f_int["payer_name"] + ") Taxable interest", taxable_int),
        )
        if f_int["box3_us_savings_bonds_interest"] > dollars(0):
            add_money(
                ctx,
                "taxable_interest_subtractions",
                f_int["box3_us_savings_bonds_interest"],
                source(
                    "1099_int",
                    f_int["id"],
                    "1099-INT (" + f_int["payer_name"] + ") Box 3 U.S. Treasury interest (CA subtraction)",
                    f_int["box3_us_savings_bonds_interest"],
                ),
            )
        for srow in f_int["state_rows"]:
            if srow["state"].upper() == state_code:
                add_money(
                    ctx,
                    "state_income_tax_withheld",
                    srow["state_tax_withheld"],
                    source("1099_int", f_int["id"], "1099-INT (" + f_int["payer_name"] + ") " + state_code + " Tax Withheld", srow["state_tax_withheld"]),
                )

    for f_div in ret["form1099_divs"]:
        add_money(
            ctx,
            "ordinary_dividends",
            f_div["box1a_ordinary_dividends"],
            source("1099_div", f_div["id"], "1099-DIV (" + f_div["payer_name"] + ") Ordinary dividends", f_div["box1a_ordinary_dividends"]),
        )
        add_money(
            ctx,
            "qualified_dividends",
            f_div["box1b_qualified_dividends"],
            source("1099_div", f_div["id"], "1099-DIV (" + f_div["payer_name"] + ") Qualified dividends", f_div["box1b_qualified_dividends"]),
        )
        for srow in f_div["state_rows"]:
            if srow["state"].upper() == state_code:
                add_money(
                    ctx,
                    "state_income_tax_withheld",
                    srow["state_tax_withheld"],
                    source("1099_div", f_div["id"], "1099-DIV (" + f_div["payer_name"] + ") " + state_code + " Tax Withheld", srow["state_tax_withheld"]),
                )

    for f_g in ret["form1099_gs"]:
        add_money(
            ctx,
            "unemployment_compensation",
            f_g["box1_unemployment_compensation"],
            source("1099_g", f_g["id"], "1099-G (" + f_g["payer_name"] + ") Box 1 Unemployment", f_g["box1_unemployment_compensation"]),
        )
        for srow in f_g["state_rows"]:
            if srow["state"].upper() == state_code:
                add_money(
                    ctx,
                    "state_income_tax_withheld",
                    srow["state_tax_withheld"],
                    source("1099_g", f_g["id"], "1099-G (" + f_g["payer_name"] + ") " + state_code + " Tax Withheld", srow["state_tax_withheld"]),
                )

    for doc_key, doc_label in (("form1099_necs", "1099-NEC"), ("form1099_rs", "1099-R")):
        for doc in ret[doc_key]:
            for srow in doc["state_rows"]:
                if srow["state"].upper() == state_code:
                    add_money(
                        ctx,
                        "state_income_tax_withheld",
                        srow["state_tax_withheld"],
                        source(doc_key, doc["id"], doc_label + " (" + doc["payer_name"] + ") " + state_code + " Tax Withheld", srow["state_tax_withheld"]),
                    )

    # Mark curated UI-owned & self-prepared inputs as handled
    mark_handled(
        ctx,
        "mailing_street",
        "mailing_apartment",
        "mailing_city",
        "mailing_state",
        "mailing_zip",
        "taxpayer_middle_initial",
        "taxpayer_suffix",
        "spouse_middle_initial",
        "spouse_suffix",
        "spouse_first_name",
        "spouse_last_name",
        "spouse_full_name",
        "spouse_ssn",
        "spouse_date_of_birth",
        "spouse_is_blind",
        "spouse_can_be_claimed_as_dependent",
        "wages_salaries_tips",
        "state_wages",
        "state_income_tax_withheld",
        "state_sdi_withheld",
        "preparer.name",
        "preparer.ptin",
        "preparer.firm_name",
        "preparer.firm_fein",
        "preparer.firm_address",
        "preparer.phone_number",
    )
    if address is not None:
        mark_handled(
            ctx,
            "foreign_address.country",
            "foreign_address.province_state_county",
            "foreign_address.postal_code",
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
            "dependent_days_in_state." + suffix,
        )
