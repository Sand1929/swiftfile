@field_rule(target="ca.source_documents.2025_3805e.page_1.field_1", type="text", mode="copied")
def taxpayer_name_copied(context):
    ev = embedded("Name(s) as shown on tax return")
    name_540 = semantic_value(context, "taxpayer.name", type="text")
    if name_540 is not None and name_540 != "":
        return value(name_540, evidence=[ev])
    name_540nr = semantic_value(context, "ca.form540nr.taxpayer.name", type="text")
    if name_540nr is not None and name_540nr != "":
        return value(name_540nr, evidence=[ev])
    if (
        semantic_value(context, "total_assets_end_of_year", type="money") is not None
        or semantic_value(context, "net_gross_receipts", type="money") is not None
    ):
        llc_name = fact(context, "llc_name", type="text", label="Limited liability company name")
        if llc_name is None or llc_name == "":
            return no_value(evidence=[ev])
        return value(llc_name, evidence=[ev])
    val = fact(context, "taxpayer_name", type="text", label="Name(s) as shown on tax return")
    if val is None or val == "":
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])

@field_rule(target="ca.source_documents.2025_3805e.page_1.field_2", type="text", mode="copied")
def taxpayer_id_copied(context):
    ev = embedded("SSN, ITIN, FEIN, CA SOS file no., or CA corporation no.")
    if (
        semantic_value(context, "taxpayer.name", type="text") is not None
        or semantic_value(context, "exemptions.total_amount", type="money") is not None
    ):
        val = fact(context, "taxpayer_ssn", type="text", label="Your SSN or ITIN")
    elif (
        semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        or semantic_value(context, "ca.form540nr.total_exemption_amount", type="money") is not None
    ):
        val = fact(context, "taxpayer_ssn", type="text", label="Your SSN or ITIN")
    elif (
        semantic_value(context, "total_assets_end_of_year", type="money") is not None
        or semantic_value(context, "net_gross_receipts", type="money") is not None
    ):
        val = fact(context, "ca_sos_file_number", type="text", label="CA SOS file number")
        if val is None or val == "":
            val = fact(context, "fein", type="text", label="FEIN")
    else:
        val = fact(context, "taxpayer_id", type="text", label="SSN, ITIN, FEIN, CA SOS file no., or CA corporation no.")
    if val is None or val == "":
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])

@field_rule(target="ca.source_documents.2025_3805e.page_1.field_3", type="text", mode="user_entry")
def installment_sale_property_description(context):
    val = fact(context, "installment_sale.property_description", type="text", label="Description of property")
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_3805e.page_1.field_4", type="date", mode="user_entry")
def installment_sale_date_acquired(context):
    val = fact(context, "installment_sale.date_acquired", type="date", label="Date acquired (mm/dd/yyyy)")
    return value(val, evidence=[embedded("a Date acquired (mm/dd/yyyy)")])

@field_rule(target="ca.source_documents.2025_3805e.page_1.field_5", type="date", mode="user_entry")
def installment_sale_date_sold(context):
    val = fact(context, "installment_sale.date_sold", type="date", label="Date sold (mm/dd/yyyy)")
    return value(val, evidence=[embedded("2 b Date sold (mm/dd/yyyy)")])

@field_rule(target="ca.source_documents.2025_3805e.page_1.field_6", type="choice", mode="choice")
def related_party_sale_yes_box(context):
    answer = choice(
        context,
        "installment_sale.property_sold_to_related_party",
        label="Was the property sold to a related party after December 31, 1980?",
        description="If yes, complete Part III for the year of sale and 2 years after the year of the sale unless you received the final payment during the tax year.",
        options={"no": "No", "yes": "Yes"},
    )
    source = embedded("Was the property sold to a related party after December 31, 1980? If “Yes,” complete Part III for the year of")
    if answer == "yes":
        return value("yes", evidence=[source])
    return no_value(evidence=[source])


@field_rule(target="ca.source_documents.2025_3805e.page_1.field_7", type="choice", mode="choice")
def related_party_sale_no_box(context):
    answer = choice(
        context,
        "installment_sale.property_sold_to_related_party",
        label="Was the property sold to a related party after December 31, 1980?",
        description="If yes, complete Part III for the year of sale and 2 years after the year of the sale unless you received the final payment during the tax year.",
        options={"no": "No", "yes": "Yes"},
    )
    source = embedded("Was the property sold to a related party after December 31, 1980? If “Yes,” complete Part III for the year of")
    if answer == "no":
        return value("no", evidence=[source])
    return no_value(evidence=[source])


@field_rule(target="ca.source_documents.2025_3805e.page_1.field_8", type="choice", mode="choice")
def selling_price_determinable_yes_box(context):
    answer = choice(
        context,
        "installment_sale.total_selling_price_determinable",
        label="Can the total selling price be determined by the close of the tax year of the sale?",
        description="Answer whether the total selling price can be determined by the close of the tax year in which the sale or other disposition occurs.",
        options={"no": "No", "yes": "Yes"},
    )
    source = embedded("Can the total selling price be determined by the close of the tax year in which such sale or other disposition occurs?")
    if answer == "yes":
        return value("yes", evidence=[source])
    return no_value(evidence=[source])


@field_rule(target="ca.source_documents.2025_3805e.page_1.field_9", type="choice", mode="choice")
def selling_price_determinable_no_box(context):
    answer = choice(
        context,
        "installment_sale.total_selling_price_determinable",
        label="Can the total selling price be determined by the close of the tax year of the sale?",
        description="Answer whether the total selling price can be determined by the close of the tax year in which the sale or other disposition occurs.",
        options={"no": "No", "yes": "Yes"},
    )
    source = embedded("Can the total selling price be determined by the close of the tax year in which such sale or other disposition occurs?")
    if answer == "no":
        return value("no", evidence=[source])
    return no_value(evidence=[source])


@field_rule(target="ca.source_documents.2025_3805e.page_1.field_10", type="money", mode="user_entry")
def installment_sale_selling_price(context):
    part_scope = embedded("Part I Gross Profit and Contract Price. Complete this part for the year of sale only.")
    label_quote = embedded("5 Selling price including mortgages and other debts (do not include stated or unstated interest)")
    date_sold = field(context, "ca.source_documents.2025_3805e.page_1.field_5", type="date")
    if date_sold is None:
        return no_value(evidence=[part_scope])
    if date_sold < date("2025-01-01") or date_sold > date("2025-12-31"):
        return no_value(evidence=[part_scope])
    price = fact(
        context,
        "installment_sale.selling_price",
        type="money",
        label="Selling price including mortgages and other debts",
        description="Do not include stated or unstated interest.",
    )
    return value(price, evidence=[label_quote, part_scope])

@field_rule(target="ca.source_documents.2025_3805e.page_1.field_11", type="money", mode="user_entry")
def installment_sale_mortgages_assumed(context):
    part_scope = embedded("Part I Gross Profit and Contract Price. Complete this part for the year of sale only.")
    label_quote = embedded("6 Mortgages and other debts the buyer assumed or took the property subject")
    date_sold = field(context, "ca.source_documents.2025_3805e.page_1.field_5", type="date")
    if date_sold is None:
        return no_value(evidence=[part_scope])
    if date_sold < date("2025-01-01") or date_sold > date("2025-12-31"):
        return no_value(evidence=[part_scope])
    amount = fact(
        context,
        "installment_sale.mortgages_and_debts_assumed",
        type="money",
        label="Mortgages and other debts the buyer assumed",
        description="Mortgages and other debts the buyer assumed or took the property subject to, but not new mortgages the buyer got from a bank or other source.",
    )
    return value(amount, evidence=[label_quote, part_scope, instruction("ca.source_documents.2025_3805e_instructions.section_0006", "• Line 6 – Mortgages and other debts")])


@field_rule(target="ca.source_documents.2025_3805e.page_1.field_12", type="money", mode="calculated", provides="installment_sale.selling_price_less_mortgages")
def installment_sale_line_7_price_less_mortgages(context):
    source = embedded("7 Subtract line 6 from line 5")
    line_5 = field(context, "ca.source_documents.2025_3805e.page_1.field_10", type="money")
    line_6 = field(context, "ca.source_documents.2025_3805e.page_1.field_11", type="money", blank="zero")
    if line_5 is None:
        return no_value(evidence=[source])
    return value(line_5 - line_6, evidence=[source])


@field_rule(target="ca.source_documents.2025_3805e.page_1.field_13", type="money", mode="user_entry")
def installment_sale_cost_or_basis(context):
    part_scope = embedded("Part I Gross Profit and Contract Price. Complete this part for the year of sale only.")
    label_quote = embedded("8 Cost or other basis of property sold")
    date_sold = field(context, "ca.source_documents.2025_3805e.page_1.field_5", type="date")
    if date_sold is None:
        return no_value(evidence=[part_scope])
    if date_sold < date("2025-01-01") or date_sold > date("2025-12-31"):
        return no_value(evidence=[part_scope])
    amount = fact(
        context,
        "installment_sale.cost_or_other_basis",
        type="money",
        label="Cost or other basis of property sold",
    )
    return value(amount, evidence=[label_quote, part_scope, instruction("ca.source_documents.2025_3805e_instructions.section_0006", "• Line 8 – Cost or other basis of property sold")])


@field_rule(target="ca.source_documents.2025_3805e.page_1.field_14", type="money", mode="user_entry")
def installment_sale_depreciation(context):
    part_scope = embedded("Part I Gross Profit and Contract Price. Complete this part for the year of sale only.")
    label_quote = embedded("9 Depreciation allowed or allowable. Use California amounts")
    date_sold = field(context, "ca.source_documents.2025_3805e.page_1.field_5", type="date")
    if date_sold is None:
        return no_value(evidence=[part_scope])
    if date_sold < date("2025-01-01") or date_sold > date("2025-12-31"):
        return no_value(evidence=[part_scope])
    amount = fact(
        context,
        "installment_sale.depreciation_allowed_or_allowable",
        type="money",
        label="Depreciation allowed or allowable (California amounts)",
        description="Use California amounts. Partners, shareholders, or members may not include costs expensed by the entity under IRC Section 179.",
    )
    return value(amount, evidence=[label_quote, part_scope, instruction("ca.source_documents.2025_3805e_instructions.section_0006", "If partnerships, S corporations, or LLCs elect to expense costs under IRC Section 179, then the partners,\nshareholders, or members may not include the expensed costs on line 9.")])


@field_rule(target="ca.source_documents.2025_3805e.page_1.field_15", type="money", mode="calculated", provides="installment_sale.adjusted_basis")
def installment_sale_line_10_adjusted_basis(context):
    source = embedded("10 Adjusted basis. Subtract line 9 from line 8")
    line_8 = field(context, "ca.source_documents.2025_3805e.page_1.field_13", type="money")
    line_9 = field(context, "ca.source_documents.2025_3805e.page_1.field_14", type="money", blank="zero")
    if line_8 is None:
        return no_value(evidence=[source])
    return value(line_8 - line_9, evidence=[source])

@field_rule(target="ca.source_documents.2025_3805e.page_1.field_16", type="money", mode="user_entry")
def installment_sale_commissions_and_expenses(context):
    part_scope = embedded("Part I Gross Profit and Contract Price. Complete this part for the year of sale only.")
    label_quote = embedded("11 Commissions and other expenses of sale")
    date_sold = field(context, "ca.source_documents.2025_3805e.page_1.field_5", type="date")
    if date_sold is None:
        return no_value(evidence=[part_scope])
    if date_sold < date("2025-01-01") or date_sold > date("2025-12-31"):
        return no_value(evidence=[part_scope])
    amount = fact(
        context,
        "installment_sale.commissions_and_expenses_of_sale",
        type="money",
        label="Commissions and other expenses of sale",
    )
    return value(amount, evidence=[label_quote, part_scope, instruction("ca.source_documents.2025_3805e_instructions.section_0006", "• Line 11 – Commissions and other expenses of sale")])


@field_rule(target="ca.source_documents.2025_3805e.page_1.field_17", type="money", mode="copied")
def installment_sale_income_recapture(context):
    part_scope = embedded("Part I Gross Profit and Contract Price. Complete this part for the year of sale only.")
    label_quote = embedded("12 Income recapture from Schedule D-1, Part III and Part IV. See instructions")
    source = instruction("ca.source_documents.2025_3805e_instructions.section_0007", "Figure the amount of recapture on Schedule D-1, Part III and Part IV.")
    date_sold = field(context, "ca.source_documents.2025_3805e.page_1.field_5", type="date")
    if date_sold is None:
        return no_value(evidence=[part_scope])
    if date_sold < date("2025-01-01") or date_sold > date("2025-12-31"):
        return no_value(evidence=[part_scope])
    recapture = fact(
        context,
        "installment_sale.property_income_recapture",
        type="money",
        label="Income recapture for this installment sale property from Schedule D-1, Part III and Part IV",
        description="Depreciation/expense recapture from Schedule D-1, Part III and Part IV attributable specifically to this installment sale property.",
    )
    if recapture is None:
        return no_value(evidence=[label_quote, part_scope, source])
    return value(recapture, evidence=[label_quote, part_scope, source])


@field_rule(target="ca.source_documents.2025_3805e.page_1.field_18", type="money", mode="calculated", provides="installment_sale.basis_plus_expenses_and_recapture")
def installment_sale_line_13_total(context):
    source = embedded("13 Add line 10, line 11, and line 12")
    line_10 = field(context, "ca.source_documents.2025_3805e.page_1.field_15", type="money")
    line_11 = field(context, "ca.source_documents.2025_3805e.page_1.field_16", type="money", blank="zero")
    line_12 = field(context, "ca.source_documents.2025_3805e.page_1.field_17", type="money", blank="zero")
    if line_10 is None:
        return no_value(evidence=[source])
    return value(line_10 + line_11 + line_12, evidence=[source])


@field_rule(target="ca.source_documents.2025_3805e.page_1.field_19", type="money", mode="calculated", provides="installment_sale.preliminary_gross_profit")
def installment_sale_line_14_preliminary_gross_profit(context):
    source = embedded("14 Subtract line 13 from line 5. If zero or less, stop here. Do not complete the rest of this form")
    line_5 = field(context, "ca.source_documents.2025_3805e.page_1.field_10", type="money")
    line_13 = field(context, "ca.source_documents.2025_3805e.page_1.field_18", type="money")
    if line_5 is None or line_13 is None:
        return no_value(evidence=[source])
    return value(line_5 - line_13, evidence=[source])


@field_rule(target="ca.source_documents.2025_3805e.page_1.field_20", type="money", mode="user_entry")
def installment_sale_excluded_gain_main_home(context):
    part_scope = embedded("Part I Gross Profit and Contract Price. Complete this part for the year of sale only.")
    label_quote = embedded("15 If the above property was your main home, using California amounts, enter your excluded gain.")
    stop_rule = embedded("14 Subtract line 13 from line 5. If zero or less, stop here. Do not complete the rest of this form")
    date_sold = field(context, "ca.source_documents.2025_3805e.page_1.field_5", type="date")
    if date_sold is None:
        return no_value(evidence=[part_scope])
    if date_sold < date("2025-01-01") or date_sold > date("2025-12-31"):
        return no_value(evidence=[part_scope])
    line_14 = field(context, "ca.source_documents.2025_3805e.page_1.field_19", type="money")
    if line_14 is None or line_14 <= dollars(0):
        return no_value(evidence=[stop_rule])
    amount = fact(
        context,
        "installment_sale.excluded_gain_main_home",
        type="money",
        label="Excluded gain on sale of main home (California amounts)",
        description="If the property was your main home, enter the gain you can exclude using California amounts (see federal Pub. 523). Otherwise, enter 0.",
    )
    return value(amount, evidence=[label_quote, part_scope, instruction("ca.source_documents.2025_3805e_instructions.section_0008", "If the property described on line 1 was your main home, you may be able to exclude part or all of your gain.")])

@field_rule(target="ca.source_documents.2025_3805e.page_1.field_21", type="money", mode="calculated", provides="installment_sale.gross_profit")
def installment_sale_line_16_gross_profit(context):
    stop_rule = embedded("14 Subtract line 13 from line 5. If zero or less, stop here. Do not complete the rest of this form")
    source = embedded("16 Gross profit. Subtract line 15 from line 14.")
    line_14 = field(context, "ca.source_documents.2025_3805e.page_1.field_19", type="money")
    if line_14 is None or line_14 <= dollars(0):
        return no_value(evidence=[stop_rule])
    line_15 = field(context, "ca.source_documents.2025_3805e.page_1.field_20", type="money", blank="zero")
    return value(line_14 - line_15, evidence=[source])


@field_rule(target="ca.source_documents.2025_3805e.page_1.field_22", type="money", mode="calculated", provides="installment_sale.excess_mortgage_over_basis")
def installment_sale_line_17_excess_mortgage_over_basis(context):
    stop_rule = embedded("14 Subtract line 13 from line 5. If zero or less, stop here. Do not complete the rest of this form")
    source = embedded("17 Subtract line 13 from line 6. If zero or less, enter 0")
    line_14 = field(context, "ca.source_documents.2025_3805e.page_1.field_19", type="money")
    if line_14 is None or line_14 <= dollars(0):
        return no_value(evidence=[stop_rule])
    line_6 = field(context, "ca.source_documents.2025_3805e.page_1.field_11", type="money", blank="zero")
    line_13 = field(context, "ca.source_documents.2025_3805e.page_1.field_18", type="money")
    if line_13 is None:
        return no_value(evidence=[source])
    return value(max(line_6 - line_13, dollars(0)), evidence=[source])


@field_rule(target="ca.source_documents.2025_3805e.page_1.field_23", type="money", mode="calculated", provides="installment_sale.contract_price")
def installment_sale_line_18_contract_price(context):
    part_scope = embedded("Part I Gross Profit and Contract Price. Complete this part for the year of sale only.")
    stop_rule = embedded("14 Subtract line 13 from line 5. If zero or less, stop here. Do not complete the rest of this form")
    source = embedded("18 Contract price. Add line 7 and line 17")
    date_sold = field(context, "ca.source_documents.2025_3805e.page_1.field_5", type="date")
    if date_sold is None or date_sold < date("2025-01-01") or date_sold > date("2025-12-31"):
        return no_value(evidence=[part_scope])
    line_14 = field(context, "ca.source_documents.2025_3805e.page_1.field_19", type="money")
    if line_14 is None or line_14 <= dollars(0):
        return no_value(evidence=[stop_rule])
    line_7 = field(context, "ca.source_documents.2025_3805e.page_1.field_12", type="money")
    line_17 = field(context, "ca.source_documents.2025_3805e.page_1.field_22", type="money", blank="zero")
    if line_7 is None:
        return no_value(evidence=[source])
    return value(line_7 + line_17, evidence=[source])


@field_rule(target="ca.source_documents.2025_3805e.page_1.field_24", type="rate", mode="calculated", provides="installment_sale.gross_profit_percentage")
def installment_sale_line_19_gross_profit_percentage(context):
    part_ii_scope = embedded("Part II Installment Sale Income. Complete this part for the year of sale and any year you receive a payment or have certain debts you must treat as")
    stop_rule = embedded("14 Subtract line 13 from line 5. If zero or less, stop here. Do not complete the rest of this form")
    line_19_quote = embedded("Divide line 16 by line 18. For years after the sale, see instructions.")
    prior_year_instr = instruction(
        "ca.source_documents.2025_3805e_instructions.section_0004",
        "• For Years After the Year of Sale – Complete Part II for any year you receive a payment from an installment sale.",
    )
    line_19_prior_instr = instruction(
        "ca.source_documents.2025_3805e_instructions.section_0009",
        "Enter the gross proﬁt percentage determined for the year of sale even if you did not ﬁle form FTB 3805E for that year.",
    )
    line_19_round_instr = instruction(
        "ca.source_documents.2025_3805e_instructions.section_0009",
        "Enter it as a decimal rounded to at least 4 digits, and include all zeros.",
    )
    part_iii_instr = instruction(
        "ca.source_documents.2025_3805e_instructions.section_0005",
        "Figure the gain, if any, on line 30 through line 37.",
    )
    line_29_instr = instruction(
        "ca.source_documents.2025_3805e_instructions.section_0013",
        "If one of the conditions is met, check the appropriate box and skip line 30 through line 37.",
    )
    date_sold = field(context, "ca.source_documents.2025_3805e.page_1.field_5", type="date")
    if date_sold is None or date_sold > date("2025-12-31"):
        return no_value(evidence=[part_ii_scope])
    if date_sold >= date("2025-01-01"):
        line_14 = field(context, "ca.source_documents.2025_3805e.page_1.field_19", type="money")
        if line_14 is None or line_14 <= dollars(0):
            return no_value(evidence=[stop_rule])
        line_16 = field(context, "ca.source_documents.2025_3805e.page_1.field_21", type="money")
        line_18 = field(context, "ca.source_documents.2025_3805e.page_1.field_23", type="money")
        if line_16 is None or line_18 is None or line_18 <= dollars(0):
            return no_value(evidence=[line_19_quote])
        return value(round_rate(line_16 / line_18, 4), evidence=[line_19_quote, line_19_round_instr])
    line_21 = field(context, "ca.source_documents.2025_3805e.page_1.field_26", type="money")
    has_payment = line_21 is not None and line_21 > dollars(0)
    part_iii_applies = False
    if not has_payment:
        line_3_yes = field(context, "ca.source_documents.2025_3805e.page_1.field_6", type="choice")
        if line_3_yes == "yes":
            line_28_yes = field(context, "ca.source_documents.2025_3805e.page_2.field_6", type="choice")
            if line_28_yes == "yes":
                line_29a = field(context, "ca.source_documents.2025_3805e.page_2.field_8", type="choice")
                line_29b = field(context, "ca.source_documents.2025_3805e.page_2.field_10", type="choice")
                line_29c = field(context, "ca.source_documents.2025_3805e.page_2.field_11", type="choice")
                line_29d = field(context, "ca.source_documents.2025_3805e.page_2.field_12", type="choice")
                line_29e = field(context, "ca.source_documents.2025_3805e.page_2.field_13", type="choice")
                if (
                    line_29a is None
                    and line_29b is None
                    and line_29c is None
                    and line_29d is None
                    and line_29e is None
                ):
                    part_iii_applies = True
    if not has_payment and not part_iii_applies:
        return no_value(evidence=[part_ii_scope, prior_year_instr, part_iii_instr, line_29_instr])
    prior_rate = fact(
        context,
        "installment_sale.year_of_sale_gross_profit_percentage",
        type="rate",
        label="Gross profit percentage from year of sale (prior-year form FTB 3805E, line 19)",
        description="Enter the gross profit percentage determined for the year of sale from your prior-year form FTB 3805E, line 19 (or federal Form 6252, line 19), even if you did not file form FTB 3805E for that year.",
    )
    if prior_rate is None:
        return no_value(evidence=[line_19_prior_instr])
    return value(prior_rate, evidence=[line_19_quote, line_19_prior_instr])


@field_rule(target="ca.source_documents.2025_3805e.page_1.field_25", type="money", mode="calculated", provides="installment_sale.year_of_sale_excess_mortgage")
def installment_sale_line_20_year_of_sale_excess_mortgage(context):
    part_ii_scope = embedded("Part II Installment Sale Income. Complete this part for the year of sale and any year you receive a payment or have certain debts you must treat as")
    stop_rule = embedded("14 Subtract line 13 from line 5. If zero or less, stop here. Do not complete the rest of this form")
    source = embedded("20 For year of sale only – Enter amount from line 17 above. Otherwise, enter 0")
    prior_year_instr = instruction(
        "ca.source_documents.2025_3805e_instructions.section_0004",
        "• For Years After the Year of Sale – Complete Part II for any year you receive a payment from an installment sale.",
    )
    date_sold = field(context, "ca.source_documents.2025_3805e.page_1.field_5", type="date")
    if date_sold is None or date_sold > date("2025-12-31"):
        return no_value(evidence=[part_ii_scope])
    if date_sold >= date("2025-01-01"):
        line_14 = field(context, "ca.source_documents.2025_3805e.page_1.field_19", type="money")
        if line_14 is None or line_14 <= dollars(0):
            return no_value(evidence=[stop_rule])
        line_17 = field(context, "ca.source_documents.2025_3805e.page_1.field_22", type="money")
        if line_17 is None:
            return no_value(evidence=[source])
        return value(line_17, evidence=[source])
    line_21 = field(context, "ca.source_documents.2025_3805e.page_1.field_26", type="money")
    if line_21 is not None and line_21 > dollars(0):
        return value(dollars(0), evidence=[source, prior_year_instr])
    return no_value(evidence=[part_ii_scope, prior_year_instr])

@field_rule(
    target="ca.source_documents.2025_3805e.page_1.field_26",
    type="money",
    mode="user_entry",
)
def installment_sale_line_21_payments_received(context):
    part_ii_scope = embedded(
        "Part II Installment Sale Income. Complete this part for the year of sale and any year you receive a payment or have certain debts you must treat as\npayments on installment obligations."
    )
    stop_rule = embedded(
        "14 Subtract line 13 from line 5. If zero or less, stop here. Do not complete the rest of this form"
    )
    label_quote = embedded(
        "21 Payments received during the year (do not include stated or unstated interest)"
    )
    instr_quote = instruction(
        "ca.source_documents.2025_3805e_instructions.section_0006",
        "• Line 21 – Payments received during the year",
    )
    after_sale_instr = instruction(
        "ca.source_documents.2025_3805e_instructions.section_0004",
        "• For Years After the Year of Sale – Complete Part II for any year you receive a payment from an installment sale.",
    )
    date_sold = field(context, "ca.source_documents.2025_3805e.page_1.field_5", type="date")
    if date_sold is None or date_sold > date("2025-12-31"):
        return no_value(evidence=[part_ii_scope])
    if date_sold >= date("2025-01-01"):
        line_14 = field(context, "ca.source_documents.2025_3805e.page_1.field_19", type="money")
        if line_14 is None or line_14 <= dollars(0):
            return no_value(evidence=[stop_rule])
        payments = fact(
            context,
            "installment_sale.payments_received",
            type="money",
            label="Payments received during the year",
            description="Payments received during 2025 on this installment sale (do not include stated or unstated interest).",
        )
        if payments is None:
            return no_value(evidence=[label_quote, instr_quote])
        return value(payments, evidence=[label_quote, instr_quote, part_ii_scope])
    payments = fact(
        context,
        "installment_sale.payments_received",
        type="money",
        label="Payments received during the year",
        description="Payments received during 2025 on this installment sale (do not include stated or unstated interest).",
    )
    if payments is None or payments <= dollars(0):
        return no_value(evidence=[part_ii_scope, after_sale_instr])
    return value(payments, evidence=[label_quote, instr_quote, after_sale_instr])


@field_rule(
    target="ca.source_documents.2025_3805e.page_1.field_27",
    type="money",
    mode="calculated",
    provides="installment_sale.total_payments_received",
)
def installment_sale_line_22_total_payments_received(context):
    part_ii_scope = embedded(
        "Part II Installment Sale Income. Complete this part for the year of sale and any year you receive a payment or have certain debts you must treat as\npayments on installment obligations."
    )
    source = embedded("22 Add line 20 and line 21")
    after_sale_instr = instruction(
        "ca.source_documents.2025_3805e_instructions.section_0004",
        "• For Years After the Year of Sale – Complete Part II for any year you receive a payment from an installment sale.",
    )
    date_sold = field(context, "ca.source_documents.2025_3805e.page_1.field_5", type="date")
    if date_sold is None or date_sold > date("2025-12-31"):
        return no_value(evidence=[part_ii_scope])
    line_20 = field(context, "ca.source_documents.2025_3805e.page_1.field_25", type="money")
    line_21 = field(context, "ca.source_documents.2025_3805e.page_1.field_26", type="money")
    if date_sold < date("2025-01-01") and (line_21 is None or line_21 <= dollars(0)):
        return no_value(evidence=[part_ii_scope, after_sale_instr])
    if line_20 is None and line_21 is None:
        return no_value(evidence=[source])
    amount_20 = dollars(0) if line_20 is None else line_20
    amount_21 = dollars(0) if line_21 is None else line_21
    return value(amount_20 + amount_21, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3805e.page_2.field_1",
    type="money",
    mode="user_entry",
)
def installment_sale_line_23_payments_received_prior_years(context):
    label_quote = embedded(
        "23 Payments received in prior years (do not include stated or unstated interest)"
    )
    instr_quote = instruction(
        "ca.source_documents.2025_3805e_instructions.section_0006",
        "• Line 23 – Payments received in prior years",
    )
    after_sale_instr = instruction(
        "ca.source_documents.2025_3805e_instructions.section_0004",
        "• For Years After the Year of Sale – Complete Part II for any year you receive a payment from an installment sale.",
    )
    part_iii_instr = instruction(
        "ca.source_documents.2025_3805e_instructions.section_0005",
        "Figure the gain, if any, on line 30 through line 37. This rule does not apply if any\nof the exceptions listed in Part III, line 29 are met.",
    )
    date_sold = field(context, "ca.source_documents.2025_3805e.page_1.field_5", type="date")
    if date_sold is None or date_sold > date("2025-12-31"):
        return no_value(evidence=[label_quote, after_sale_instr])
    if date_sold >= date("2025-01-01"):
        return no_value(evidence=[label_quote, instr_quote])
    line_21 = field(context, "ca.source_documents.2025_3805e.page_1.field_26", type="money")
    has_payment = line_21 is not None and line_21 > dollars(0)
    part_iii_applies = False
    if not has_payment:
        line_3_yes = field(
            context, "ca.source_documents.2025_3805e.page_1.field_6", type="choice"
        )
        if line_3_yes == "yes":
            line_28_yes = field(
                context, "ca.source_documents.2025_3805e.page_2.field_6", type="choice"
            )
            if line_28_yes == "yes":
                line_29a = field(
                    context, "ca.source_documents.2025_3805e.page_2.field_8", type="choice"
                )
                line_29b = field(
                    context, "ca.source_documents.2025_3805e.page_2.field_10", type="choice"
                )
                line_29c = field(
                    context, "ca.source_documents.2025_3805e.page_2.field_11", type="choice"
                )
                line_29d = field(
                    context, "ca.source_documents.2025_3805e.page_2.field_12", type="choice"
                )
                line_29e = field(
                    context, "ca.source_documents.2025_3805e.page_2.field_13", type="choice"
                )
                if (
                    line_29a is None
                    and line_29b is None
                    and line_29c is None
                    and line_29d is None
                    and line_29e is None
                ):
                    part_iii_applies = True
    if not has_payment and not part_iii_applies:
        return no_value(evidence=[after_sale_instr, part_iii_instr])
    prior_payments = fact(
        context,
        "installment_sale.payments_received_prior_years",
        type="money",
        label="Payments received in prior years",
        description="Payments received in prior years on this installment sale (do not include stated or unstated interest).",
    )
    if prior_payments is None:
        return no_value(evidence=[label_quote, instr_quote])
    return value(prior_payments, evidence=[label_quote, instr_quote])


@field_rule(
    target="ca.source_documents.2025_3805e.page_2.field_2",
    type="money",
    mode="calculated",
    provides="installment_sale.installment_sale_income",
)
def installment_sale_line_24_installment_sale_income(context):
    source = embedded(
        "24 Installment sale income. Multiply line 22 by line 19. This amount cannot be less than zero. See instructions."
    )
    instr_source = instruction(
        "ca.source_documents.2025_3805e_instructions.section_0010",
        "You may use the installment method to report a sale only if the sale results in a gain. You cannot claim a loss under\nthe installment method. Do not \ufb01le form FTB 3805E if the amount calculated for line 24 is less than zero.",
    )
    line_19 = field(context, "ca.source_documents.2025_3805e.page_1.field_24", type="rate")
    line_22 = field(context, "ca.source_documents.2025_3805e.page_1.field_27", type="money")
    if line_19 is None or line_22 is None:
        return no_value(evidence=[source])
    income = round_dollars(line_22 * line_19)
    if income < dollars(0):
        return no_value(evidence=[source, instr_source])
    return value(income, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3805e.page_2.field_3",
    type="money",
    mode="user_entry",
)
def installment_sale_line_25_ordinary_income_recapture(context):
    label_quote = embedded(
        "25 Enter the part of line 24 that is ordinary income under recapture rules. See instructions"
    )
    instr_quote = instruction(
        "ca.source_documents.2025_3805e_instructions.section_0011",
        "Report on line 25 or line 36 any ordinary income recapture on IRC Sections 1252, 1254, and 1255 property.",
    )
    cap_quote = instruction(
        "ca.source_documents.2025_3805e_instructions.section_0011",
        "The amounts on line 25 and line 36 may not exceed the total of the amounts on line 24 and line 35.",
    )
    date_sold = field(context, "ca.source_documents.2025_3805e.page_1.field_5", type="date")
    if date_sold is None or date_sold > date("2025-12-31"):
        return no_value(evidence=[label_quote, instr_quote])
    if date_sold >= date("2025-01-01"):
        line_14 = field(context, "ca.source_documents.2025_3805e.page_1.field_19", type="money")
        if line_14 is None or line_14 <= dollars(0):
            return no_value(evidence=[label_quote, instr_quote])
    line_24 = field(context, "ca.source_documents.2025_3805e.page_2.field_2", type="money")
    if line_24 is None or line_24 <= dollars(0):
        return no_value(evidence=[label_quote, instr_quote])
    amount = fact(
        context,
        "installment_sale.ordinary_income_recapture",
        type="money",
        label="Ordinary income recapture from installment sale income",
        description="Part of line 24 that is ordinary income under recapture rules (IRC Sections 1252, 1254, and 1255, or remaining prior-year recapture on IRC Sections 1245 and 1250 property sold before January 1, 1985; do not include IRC Section 179).",
    )
    if amount is None:
        return no_value(evidence=[label_quote, instr_quote])
    return value(min(amount, line_24), evidence=[label_quote, instr_quote, cap_quote])

@field_rule(
    target="ca.source_documents.2025_3805e.page_2.field_4",
    type="money",
    mode="calculated",
    provides="installment_sale.installment_sale_gain_after_recapture",
)
def installment_sale_line_26_gain_after_recapture(context):
    source = embedded(
        "Line 26. Subtract line 25 from line 24. Enter the result here and on Schedule D (540, 540NR, 541, 565, 568, or 100S) or Schedule D-1."
    )
    line_24 = field(context, "ca.source_documents.2025_3805e.page_2.field_2", type="money")
    line_25 = field(context, "ca.source_documents.2025_3805e.page_2.field_3", type="money", blank="zero")
    if line_24 is None:
        return no_value(evidence=[source])
    return value(line_24 - line_25, evidence=[source])


@field_rule(target="ca.source_documents.2025_3805e.page_2.field_5", type="text", mode="user_entry")
def installment_sale_line_27_related_party_info(context):
    part_iii_scope = embedded(
        "Part III Related Party Installment Sale Income. Do not complete this part if you received the final installment payment this taxable year."
    )
    label_quote = embedded(
        "Part III, Line 27. Name, address, and taxpayer identification number of related party."
    )
    instr_gain_only = instruction(
        "ca.source_documents.2025_3805e_instructions.section_0010",
        "You may use the installment method to report a sale only if the sale results in a gain.",
    )
    line_3_yes = field(context, "ca.source_documents.2025_3805e.page_1.field_6", type="choice")
    if line_3_yes != "yes":
        return no_value(evidence=[part_iii_scope])
    date_sold = field(context, "ca.source_documents.2025_3805e.page_1.field_5", type="date")
    if date_sold is None or date_sold <= date("1980-12-31") or date_sold > date("2025-12-31"):
        return no_value(evidence=[part_iii_scope])
    if date_sold >= date("2025-01-01"):
        line_14 = field(context, "ca.source_documents.2025_3805e.page_1.field_19", type="money")
        if line_14 is None or line_14 <= dollars(0):
            return no_value(evidence=[part_iii_scope, instr_gain_only])
    else:
        final_payment_received = fact(
            context,
            "installment_sale.final_installment_received_this_year",
            type="boolean",
            label="Did you receive the final installment payment on this sale during 2025?",
            description="Do not complete Part III if you received the final installment payment this taxable year.",
        )
        if final_payment_received:
            return no_value(evidence=[part_iii_scope])
    related_party_info = fact(
        context,
        "installment_sale.related_party_info",
        type="text",
        label="Name, address, and taxpayer identification number of related party",
    )
    if related_party_info is None:
        return no_value(evidence=[label_quote, part_iii_scope])
    return value(related_party_info, evidence=[label_quote, part_iii_scope])


@field_rule(target="ca.source_documents.2025_3805e.page_2.field_6", type="choice", mode="choice")
def installment_sale_line_28_second_disposition_yes_box(context):
    part_iii_scope = embedded(
        "Part III Related Party Installment Sale Income. Do not complete this part if you received the final installment payment this taxable year."
    )
    source = embedded(
        "28 Did the related party, during this taxable year, resell or dispose of the property (“second disposition”)?"
    )
    instr_gain_only = instruction(
        "ca.source_documents.2025_3805e_instructions.section_0010",
        "You may use the installment method to report a sale only if the sale results in a gain.",
    )
    line_3_yes = field(context, "ca.source_documents.2025_3805e.page_1.field_6", type="choice")
    if line_3_yes != "yes":
        return no_value(evidence=[part_iii_scope])
    date_sold = field(context, "ca.source_documents.2025_3805e.page_1.field_5", type="date")
    if date_sold is None or date_sold <= date("1980-12-31") or date_sold > date("2025-12-31"):
        return no_value(evidence=[part_iii_scope])
    if date_sold >= date("2025-01-01"):
        line_14 = field(context, "ca.source_documents.2025_3805e.page_1.field_19", type="money")
        if line_14 is None or line_14 <= dollars(0):
            return no_value(evidence=[part_iii_scope, instr_gain_only])
    else:
        final_payment_received = fact(
            context,
            "installment_sale.final_installment_received_this_year",
            type="boolean",
            label="Did you receive the final installment payment on this sale during 2025?",
            description="Do not complete Part III if you received the final installment payment this taxable year.",
        )
        if final_payment_received:
            return no_value(evidence=[part_iii_scope])
    answer = choice(
        context,
        "installment_sale.related_party_second_disposition",
        label="Did the related party resell or dispose of the property during this taxable year?",
        description="Answer whether the related party, during this taxable year, resold or disposed of the property (a second disposition).",
        options={"no": "No", "yes": "Yes"},
    )
    if answer == "yes":
        return value("yes", evidence=[source, part_iii_scope])
    return no_value(evidence=[source, part_iii_scope])


@field_rule(target="ca.source_documents.2025_3805e.page_2.field_7", type="choice", mode="choice")
def installment_sale_line_28_second_disposition_no_box(context):
    part_iii_scope = embedded(
        "Part III Related Party Installment Sale Income. Do not complete this part if you received the final installment payment this taxable year."
    )
    source = embedded(
        "28 Did the related party, during this taxable year, resell or dispose of the property (“second disposition”)?"
    )
    instr_gain_only = instruction(
        "ca.source_documents.2025_3805e_instructions.section_0010",
        "You may use the installment method to report a sale only if the sale results in a gain.",
    )
    line_3_yes = field(context, "ca.source_documents.2025_3805e.page_1.field_6", type="choice")
    if line_3_yes != "yes":
        return no_value(evidence=[part_iii_scope])
    date_sold = field(context, "ca.source_documents.2025_3805e.page_1.field_5", type="date")
    if date_sold is None or date_sold <= date("1980-12-31") or date_sold > date("2025-12-31"):
        return no_value(evidence=[part_iii_scope])
    if date_sold >= date("2025-01-01"):
        line_14 = field(context, "ca.source_documents.2025_3805e.page_1.field_19", type="money")
        if line_14 is None or line_14 <= dollars(0):
            return no_value(evidence=[part_iii_scope, instr_gain_only])
    else:
        final_payment_received = fact(
            context,
            "installment_sale.final_installment_received_this_year",
            type="boolean",
            label="Did you receive the final installment payment on this sale during 2025?",
            description="Do not complete Part III if you received the final installment payment this taxable year.",
        )
        if final_payment_received:
            return no_value(evidence=[part_iii_scope])
    answer = choice(
        context,
        "installment_sale.related_party_second_disposition",
        label="Did the related party resell or dispose of the property during this taxable year?",
        description="Answer whether the related party, during this taxable year, resold or disposed of the property (a second disposition).",
        options={"no": "No", "yes": "Yes"},
    )
    if answer == "no":
        return value("no", evidence=[source, part_iii_scope])
    return no_value(evidence=[source, part_iii_scope])

@field_rule(target="ca.source_documents.2025_3805e.page_2.field_8", type="choice", mode="choice")
def second_disposition_exception_box_a(context):
    source = embedded("Line 29. If you checked \"Yes,\" on line 28, complete line 30 through line 37 below unless one of the following conditions is met. Check only the box that applies")
    skip = instruction("ca.source_documents.2025_3805e_instructions.section_0013", "If one of the conditions is met, check the appropriate box and skip line 30 through line 37.")
    line_3 = field(context, "ca.source_documents.2025_3805e.page_1.field_6", type="choice")
    line_28 = field(context, "ca.source_documents.2025_3805e.page_2.field_6", type="choice")
    if line_3 != "yes" or line_28 != "yes":
        return no_value(evidence=[source])
    answer = choice(
        context,
        "installment_sale.related_party_second_disposition_exception",
        label="Which condition applies to the related party's second disposition?",
        description="If one of these conditions is met, lines 30 through 37 are skipped. Choose 'None of these conditions applies' otherwise.",
        options={
            "a": "The second disposition was more than two years after the first disposition (other than dispositions of marketable securities)",
            "b": "The first disposition was a sale or exchange of stock to the issuing corporation",
            "c": "The second disposition was an involuntary conversion where the threat of conversion occurred after the first disposition",
            "d": "The second disposition occurred after the death of the original seller or buyer",
            "e": "Tax avoidance was not a principal purpose for either of the dispositions",
            "none": "None of these conditions applies",
        },
    )
    if answer == "a":
        return value("a", evidence=[source, embedded("The second disposition was more than two years after the first disposition (other than dispositions"), skip])
    return no_value(evidence=[source])


@field_rule(target="ca.source_documents.2025_3805e.page_2.field_9", type="date", mode="user_entry")
def second_disposition_date(context):
    source = embedded("If this box is checked, enter the date of the disposition (mm/dd/yyyy)")
    line_3 = field(context, "ca.source_documents.2025_3805e.page_1.field_6", type="choice")
    line_28 = field(context, "ca.source_documents.2025_3805e.page_2.field_6", type="choice")
    if line_3 != "yes" or line_28 != "yes":
        return no_value(evidence=[source])
    box_a = field(context, "ca.source_documents.2025_3805e.page_2.field_8", type="choice")
    if box_a != "a":
        return no_value(evidence=[source])
    disposition_date = fact(
        context,
        "installment_sale.second_disposition_date",
        type="date",
        label="Date of the related party's second disposition",
        description="Date the related party resold or disposed of the property.",
    )
    return value(disposition_date, evidence=[source])


@field_rule(target="ca.source_documents.2025_3805e.page_2.field_10", type="choice", mode="choice")
def second_disposition_exception_box_b(context):
    source = embedded("Line 29. If you checked \"Yes,\" on line 28, complete line 30 through line 37 below unless one of the following conditions is met. Check only the box that applies")
    skip = instruction("ca.source_documents.2025_3805e_instructions.section_0013", "If one of the conditions is met, check the appropriate box and skip line 30 through line 37.")
    line_3 = field(context, "ca.source_documents.2025_3805e.page_1.field_6", type="choice")
    line_28 = field(context, "ca.source_documents.2025_3805e.page_2.field_6", type="choice")
    if line_3 != "yes" or line_28 != "yes":
        return no_value(evidence=[source])
    answer = choice(
        context,
        "installment_sale.related_party_second_disposition_exception",
        label="Which condition applies to the related party's second disposition?",
        description="If one of these conditions is met, lines 30 through 37 are skipped. Choose 'None of these conditions applies' otherwise.",
        options={
            "a": "The second disposition was more than two years after the first disposition (other than dispositions of marketable securities)",
            "b": "The first disposition was a sale or exchange of stock to the issuing corporation",
            "c": "The second disposition was an involuntary conversion where the threat of conversion occurred after the first disposition",
            "d": "The second disposition occurred after the death of the original seller or buyer",
            "e": "Tax avoidance was not a principal purpose for either of the dispositions",
            "none": "None of these conditions applies",
        },
    )
    if answer == "b":
        return value("b", evidence=[source, embedded("The first disposition was a sale or exchange of stock to the issuing corporation."), skip])
    return no_value(evidence=[source])


@field_rule(target="ca.source_documents.2025_3805e.page_2.field_11", type="choice", mode="choice")
def second_disposition_exception_box_c(context):
    source = embedded("Line 29. If you checked \"Yes,\" on line 28, complete line 30 through line 37 below unless one of the following conditions is met. Check only the box that applies")
    skip = instruction("ca.source_documents.2025_3805e_instructions.section_0013", "If one of the conditions is met, check the appropriate box and skip line 30 through line 37.")
    line_3 = field(context, "ca.source_documents.2025_3805e.page_1.field_6", type="choice")
    line_28 = field(context, "ca.source_documents.2025_3805e.page_2.field_6", type="choice")
    if line_3 != "yes" or line_28 != "yes":
        return no_value(evidence=[source])
    answer = choice(
        context,
        "installment_sale.related_party_second_disposition_exception",
        label="Which condition applies to the related party's second disposition?",
        description="If one of these conditions is met, lines 30 through 37 are skipped. Choose 'None of these conditions applies' otherwise.",
        options={
            "a": "The second disposition was more than two years after the first disposition (other than dispositions of marketable securities)",
            "b": "The first disposition was a sale or exchange of stock to the issuing corporation",
            "c": "The second disposition was an involuntary conversion where the threat of conversion occurred after the first disposition",
            "d": "The second disposition occurred after the death of the original seller or buyer",
            "e": "Tax avoidance was not a principal purpose for either of the dispositions",
            "none": "None of these conditions applies",
        },
    )
    if answer == "c":
        return value("c", evidence=[source, embedded("The second disposition was an involuntary conversion where the threat of conversion occurred after the first disposition."), skip])
    return no_value(evidence=[source])


@field_rule(target="ca.source_documents.2025_3805e.page_2.field_12", type="choice", mode="choice")
def second_disposition_exception_box_d(context):
    source = embedded("Line 29. If you checked \"Yes,\" on line 28, complete line 30 through line 37 below unless one of the following conditions is met. Check only the box that applies")
    skip = instruction("ca.source_documents.2025_3805e_instructions.section_0013", "If one of the conditions is met, check the appropriate box and skip line 30 through line 37.")
    line_3 = field(context, "ca.source_documents.2025_3805e.page_1.field_6", type="choice")
    line_28 = field(context, "ca.source_documents.2025_3805e.page_2.field_6", type="choice")
    if line_3 != "yes" or line_28 != "yes":
        return no_value(evidence=[source])
    answer = choice(
        context,
        "installment_sale.related_party_second_disposition_exception",
        label="Which condition applies to the related party's second disposition?",
        description="If one of these conditions is met, lines 30 through 37 are skipped. Choose 'None of these conditions applies' otherwise.",
        options={
            "a": "The second disposition was more than two years after the first disposition (other than dispositions of marketable securities)",
            "b": "The first disposition was a sale or exchange of stock to the issuing corporation",
            "c": "The second disposition was an involuntary conversion where the threat of conversion occurred after the first disposition",
            "d": "The second disposition occurred after the death of the original seller or buyer",
            "e": "Tax avoidance was not a principal purpose for either of the dispositions",
            "none": "None of these conditions applies",
        },
    )
    if answer == "d":
        return value("d", evidence=[source, embedded("The second disposition occurred after the death of the original seller or buyer."), skip])
    return no_value(evidence=[source])


@field_rule(target="ca.source_documents.2025_3805e.page_2.field_13", type="choice", mode="choice")
def second_disposition_exception_box_e(context):
    source = embedded("Line 29. If you checked \"Yes,\" on line 28, complete line 30 through line 37 below unless one of the following conditions is met. Check only the box that applies")
    skip = instruction("ca.source_documents.2025_3805e_instructions.section_0013", "If one of the conditions is met, check the appropriate box and skip line 30 through line 37.")
    attach = instruction("ca.source_documents.2025_3805e_instructions.section_0013", "If you checked box “e,”\nattach an explanation.")
    line_3 = field(context, "ca.source_documents.2025_3805e.page_1.field_6", type="choice")
    line_28 = field(context, "ca.source_documents.2025_3805e.page_2.field_6", type="choice")
    if line_3 != "yes" or line_28 != "yes":
        return no_value(evidence=[source])
    answer = choice(
        context,
        "installment_sale.related_party_second_disposition_exception",
        label="Which condition applies to the related party's second disposition?",
        description="If one of these conditions is met, lines 30 through 37 are skipped. Choose 'None of these conditions applies' otherwise.",
        options={
            "a": "The second disposition was more than two years after the first disposition (other than dispositions of marketable securities)",
            "b": "The first disposition was a sale or exchange of stock to the issuing corporation",
            "c": "The second disposition was an involuntary conversion where the threat of conversion occurred after the first disposition",
            "d": "The second disposition occurred after the death of the original seller or buyer",
            "e": "Tax avoidance was not a principal purpose for either of the dispositions",
            "none": "None of these conditions applies",
        },
    )
    if answer == "e":
        supporting(
            context,
            "installment_sale.nontax_avoidance_explanation",
            type="text",
            label="Explanation that tax avoidance was not a principal purpose for either disposition",
            evidence=[attach, embedded("purpose for either of the dispositions. If you check this box, attach an explanation.")],
        )
        return value("e", evidence=[source, embedded("It can be established to the satisfaction of the Franchise Tax Board that tax avoidance was not a principal"), skip, attach])
    return no_value(evidence=[source])

@field_rule(target="ca.source_documents.2025_3805e.page_2.field_14", type="money", mode="user_entry")
def related_party_line_30_selling_price(context):
    gate = embedded("Line 29. If you checked \"Yes,\" on line 28, complete line 30 through line 37 below unless one of the following conditions is met. Check only the box that applies")
    label_quote = embedded("30 Selling price of property sold by related party.")
    line_3 = field(context, "ca.source_documents.2025_3805e.page_1.field_6", type="choice")
    line_28 = field(context, "ca.source_documents.2025_3805e.page_2.field_6", type="choice")
    if line_3 != "yes" or line_28 != "yes":
        return no_value(evidence=[gate])
    box_a = field(context, "ca.source_documents.2025_3805e.page_2.field_8", type="choice")
    box_b = field(context, "ca.source_documents.2025_3805e.page_2.field_10", type="choice")
    box_c = field(context, "ca.source_documents.2025_3805e.page_2.field_11", type="choice")
    box_d = field(context, "ca.source_documents.2025_3805e.page_2.field_12", type="choice")
    box_e = field(context, "ca.source_documents.2025_3805e.page_2.field_13", type="choice")
    if box_a is not None or box_b is not None or box_c is not None or box_d is not None or box_e is not None:
        return no_value(evidence=[gate])
    amount = fact(
        context,
        "installment_sale.related_party_selling_price",
        type="money",
        label="Selling price of property sold by related party",
        description="The amount the related party received on its resale or other disposition (second disposition) of the property.",
    )
    return value(amount, evidence=[label_quote, gate, instruction("ca.source_documents.2025_3805e_instructions.section_0006", "• Line 30 – Selling price of property sold by related party")])


@field_rule(target="ca.source_documents.2025_3805e.page_2.field_15", type="money", mode="calculated", provides="installment_sale.contract_price_year_of_first_sale")
def related_party_line_31_contract_price_first_sale(context):
    gate = embedded("Line 29. If you checked \"Yes,\" on line 28, complete line 30 through line 37 below unless one of the following conditions is met. Check only the box that applies")
    source = embedded("31 Enter contract price from line 18 for year of first sale")
    line_3 = field(context, "ca.source_documents.2025_3805e.page_1.field_6", type="choice")
    line_28 = field(context, "ca.source_documents.2025_3805e.page_2.field_6", type="choice")
    if line_3 != "yes" or line_28 != "yes":
        return no_value(evidence=[gate])
    box_a = field(context, "ca.source_documents.2025_3805e.page_2.field_8", type="choice")
    box_b = field(context, "ca.source_documents.2025_3805e.page_2.field_10", type="choice")
    box_c = field(context, "ca.source_documents.2025_3805e.page_2.field_11", type="choice")
    box_d = field(context, "ca.source_documents.2025_3805e.page_2.field_12", type="choice")
    box_e = field(context, "ca.source_documents.2025_3805e.page_2.field_13", type="choice")
    if box_a is not None or box_b is not None or box_c is not None or box_d is not None or box_e is not None:
        return no_value(evidence=[gate])
    date_sold = field(context, "ca.source_documents.2025_3805e.page_1.field_5", type="date")
    if date_sold is None:
        return no_value(evidence=[source])
    if date_sold >= date("2025-01-01") and date_sold <= date("2025-12-31"):
        line_18 = field(context, "ca.source_documents.2025_3805e.page_1.field_23", type="money")
        if line_18 is None:
            return no_value(evidence=[source])
        return value(line_18, evidence=[source, gate])
    prior = fact(
        context,
        "installment_sale.contract_price_year_of_first_sale_from_prior_form_3805e",
        type="money",
        label="Contract price from line 18 of the prior-year form FTB 3805E for the year of first sale",
        description="The contract price shown on line 18 of the form FTB 3805E filed for the year the property was originally sold to the related party.",
    )
    return value(prior, evidence=[source, gate])


@field_rule(target="ca.source_documents.2025_3805e.page_2.field_16", type="money", mode="calculated", provides="installment_sale.smaller_of_selling_price_or_contract_price")
def related_party_line_32_smaller(context):
    gate = embedded("Line 29. If you checked \"Yes,\" on line 28, complete line 30 through line 37 below unless one of the following conditions is met. Check only the box that applies")
    source = embedded("32 Enter the smaller of line 30 or line 31")
    line_30 = field(context, "ca.source_documents.2025_3805e.page_2.field_14", type="money")
    line_31 = field(context, "ca.source_documents.2025_3805e.page_2.field_15", type="money")
    if line_30 is None or line_31 is None:
        return no_value(evidence=[source, gate])
    return value(min(line_30, line_31), evidence=[source])


@field_rule(target="ca.source_documents.2025_3805e.page_2.field_17", type="money", mode="calculated", provides="installment_sale.total_payments_received_through_tax_year")
def related_party_line_33_total_payments(context):
    gate = embedded("Line 29. If you checked \"Yes,\" on line 28, complete line 30 through line 37 below unless one of the following conditions is met. Check only the box that applies")
    source = embedded("33 Total payments received by the end of your 2025 taxable year. Add line 22 and line 23")
    line_3 = field(context, "ca.source_documents.2025_3805e.page_1.field_6", type="choice")
    line_28 = field(context, "ca.source_documents.2025_3805e.page_2.field_6", type="choice")
    if line_3 != "yes" or line_28 != "yes":
        return no_value(evidence=[gate])
    box_a = field(context, "ca.source_documents.2025_3805e.page_2.field_8", type="choice")
    box_b = field(context, "ca.source_documents.2025_3805e.page_2.field_10", type="choice")
    box_c = field(context, "ca.source_documents.2025_3805e.page_2.field_11", type="choice")
    box_d = field(context, "ca.source_documents.2025_3805e.page_2.field_12", type="choice")
    box_e = field(context, "ca.source_documents.2025_3805e.page_2.field_13", type="choice")
    if box_a is not None or box_b is not None or box_c is not None or box_d is not None or box_e is not None:
        return no_value(evidence=[gate])
    line_22 = field(context, "ca.source_documents.2025_3805e.page_1.field_27", type="money", blank="zero")
    line_23 = field(context, "ca.source_documents.2025_3805e.page_2.field_1", type="money", blank="zero")
    return value(line_22 + line_23, evidence=[source, instruction("ca.source_documents.2025_3805e_instructions.section_0006", "• Line 33 – Total payments received")])


@field_rule(target="ca.source_documents.2025_3805e.page_2.field_18", type="money", mode="calculated", provides="installment_sale.related_party_selling_price_less_payments")
def related_party_line_34_difference(context):
    source = embedded("34 Subtract line 33 from line 32. If zero or less, enter - 0 - 34")
    line_32 = field(context, "ca.source_documents.2025_3805e.page_2.field_16", type="money")
    if line_32 is None:
        return no_value(evidence=[source])
    line_33 = field(context, "ca.source_documents.2025_3805e.page_2.field_17", type="money", blank="zero")
    return value(max(line_32 - line_33, dollars(0)), evidence=[source])

@field_rule(
    target="ca.source_documents.2025_3805e.page_2.field_19",
    type="money",
    mode="calculated",
    provides="installment_sale.related_party_installment_sale_income",
)
def related_party_line_35_installment_sale_income(context):
    gate = embedded(
        'Line 29. If you checked "Yes," on line 28, complete line 30 through line 37 below unless one of the following conditions is met. Check only the box that applies'
    )
    source = embedded(
        "35 Multiply line 34 by the gross profit percentage on line 19 for year of first sale"
    )
    line_3 = field(context, "ca.source_documents.2025_3805e.page_1.field_6", type="choice")
    line_28 = field(context, "ca.source_documents.2025_3805e.page_2.field_6", type="choice")
    if line_3 != "yes" or line_28 != "yes":
        return no_value(evidence=[gate])
    box_a = field(context, "ca.source_documents.2025_3805e.page_2.field_8", type="choice")
    box_b = field(context, "ca.source_documents.2025_3805e.page_2.field_10", type="choice")
    box_c = field(context, "ca.source_documents.2025_3805e.page_2.field_11", type="choice")
    box_d = field(context, "ca.source_documents.2025_3805e.page_2.field_12", type="choice")
    box_e = field(context, "ca.source_documents.2025_3805e.page_2.field_13", type="choice")
    if (
        box_a is not None
        or box_b is not None
        or box_c is not None
        or box_d is not None
        or box_e is not None
    ):
        return no_value(evidence=[gate])
    line_34 = field(context, "ca.source_documents.2025_3805e.page_2.field_18", type="money")
    line_19 = field(context, "ca.source_documents.2025_3805e.page_1.field_24", type="rate")
    if line_34 is None or line_19 is None:
        return no_value(evidence=[source, gate])
    return value(round_dollars(line_34 * line_19), evidence=[source, gate])


@field_rule(
    target="ca.source_documents.2025_3805e.page_2.field_20",
    type="money",
    mode="user_entry",
)
def related_party_line_36_ordinary_income_recapture(context):
    label_quote = embedded(
        "36 Enter the part of line 35 that is ordinary income under recapture rules. See instructions"
    )
    instr_quote = instruction(
        "ca.source_documents.2025_3805e_instructions.section_0011",
        "Report on line 25 or line 36 any ordinary income recapture on IRC Sections 1252, 1254, and 1255 property.",
    )
    cap_quote = instruction(
        "ca.source_documents.2025_3805e_instructions.section_0011",
        "The amounts on line 25 and line 36 may not exceed the total of the amounts on line 24 and line 35.",
    )
    line_35 = field(context, "ca.source_documents.2025_3805e.page_2.field_19", type="money")
    if line_35 is None or line_35 <= dollars(0):
        return no_value(evidence=[label_quote, instr_quote])
    amount = fact(
        context,
        "installment_sale.related_party_ordinary_income_recapture",
        type="money",
        label="Ordinary income recapture from related party installment sale income",
        description="Part of line 35 that is ordinary income under recapture rules (IRC Sections 1252, 1254, and 1255, or remaining prior-year recapture on IRC Sections 1245 and 1250 property sold before January 1, 1985; do not include IRC Section 179).",
    )
    if amount is None:
        return no_value(evidence=[label_quote, instr_quote])
    return value(min(amount, line_35), evidence=[label_quote, instr_quote, cap_quote])


@field_rule(
    target="ca.source_documents.2025_3805e.page_2.field_21",
    type="money",
    mode="calculated",
    provides="installment_sale.related_party_installment_sale_gain_after_recapture",
)
def related_party_line_37_gain_after_recapture(context):
    gate = embedded(
        'Line 29. If you checked "Yes," on line 28, complete line 30 through line 37 below unless one of the following conditions is met. Check only the box that applies'
    )
    source = embedded(
        "Line 37. Subtract line 36 from line 35. Enter the result here and on Schedule D (540, 540NR, 541, 565, 568, or 100S) or Schedule D-1."
    )
    line_3 = field(context, "ca.source_documents.2025_3805e.page_1.field_6", type="choice")
    line_28 = field(context, "ca.source_documents.2025_3805e.page_2.field_6", type="choice")
    if line_3 != "yes" or line_28 != "yes":
        return no_value(evidence=[gate])
    box_a = field(context, "ca.source_documents.2025_3805e.page_2.field_8", type="choice")
    box_b = field(context, "ca.source_documents.2025_3805e.page_2.field_10", type="choice")
    box_c = field(context, "ca.source_documents.2025_3805e.page_2.field_11", type="choice")
    box_d = field(context, "ca.source_documents.2025_3805e.page_2.field_12", type="choice")
    box_e = field(context, "ca.source_documents.2025_3805e.page_2.field_13", type="choice")
    if (
        box_a is not None
        or box_b is not None
        or box_c is not None
        or box_d is not None
        or box_e is not None
    ):
        return no_value(evidence=[gate])
    line_35 = field(context, "ca.source_documents.2025_3805e.page_2.field_19", type="money")
    if line_35 is None:
        return no_value(evidence=[source, gate])
    line_36 = field(
        context, "ca.source_documents.2025_3805e.page_2.field_20", type="money", blank="zero"
    )
    return value(line_35 - line_36, evidence=[source, gate])
