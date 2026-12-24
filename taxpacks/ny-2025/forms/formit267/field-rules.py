@field_rule(target="ny.source_documents.it267_2025_fill_in.page_1.field_1", type="text", mode="copied")
def taxpayer_name_copy(context):
    name = fact(context, "taxpayer_name", type="text", label="Name(s) as shown on return")
    return value(name, evidence=[embedded("Name(s) as shown on return")])

@field_rule(target="ny.source_documents.it267_2025_fill_in.page_1.field_2", type="text", mode="copied")
def taxpayer_ssn_copy(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your Social Security number")
    return value(ssn, evidence=[embedded("Your Social Security number")])

@field_rule(target="ny.source_documents.it267_2025_fill_in.page_1.field_3", type="date", mode="user_entry")
def geothermal_purchase_date_placed_in_service(context):
    service_date = fact(
        context,
        "geothermal_system_date_placed_in_service.purchase",
        type="date",
        label="Purchase: Date equipment placed in service",
        description="Date geothermal energy system equipment was placed in service (mmddyyyy)",
    )
    return value(service_date, evidence=[embedded("Date equipment\nplaced in service (mmddyyyy)")])

@field_rule(target="ny.source_documents.it267_2025_fill_in.page_1.field_4", type="money", mode="user_entry")
def geothermal_purchase_qualified_expenditures(context):
    expenditures = fact(
        context,
        "geothermal_system_qualified_expenditures",
        type="money",
        label="Purchase: Qualified expenditures",
        description="Expenditures for the purchase of geothermal energy system equipment installed and placed in service",
    )
    return value(expenditures, evidence=[embedded("Qualified expenditures")])

@field_rule(
    target="ny.source_documents.it267_2025_fill_in.page_1.field_5",
    type="money",
    mode="calculated",
    provides="geothermal_system_purchase_tentative_credit",
)
def geothermal_purchase_tentative_credit(context):
    expenditures = field(context, "ny.source_documents.it267_2025_fill_in.page_1.field_4", type="money")
    service_date = field(context, "ny.source_documents.it267_2025_fill_in.page_1.field_3", type="date")
    cite_calc = instruction(
        "ny.source_documents.it267i_2025.section_0006",
        "Column C: Multiply the amount from column B by 0.25; this\namount is limited based on when you placed the system in\nservice.",
    )
    if expenditures is None:
        return no_value(evidence=[cite_calc])
    calculated_amount = round_dollars(expenditures * 0.25)
    if service_date is not None and service_date > date("2025-06-30"):
        cite_limit = instruction(
            "ny.source_documents.it267i_2025.section_0006",
            "on or after July 1, 2025, enter the calculated amount or\n10000, whichever is less.",
        )
        credit = min(calculated_amount, dollars(10000))
        return value(credit, evidence=[cite_calc, cite_limit])
    cite_limit = instruction(
        "ny.source_documents.it267i_2025.section_0006",
        "on or before June 30, 2025, enter the calculated amount or\n5000, whichever is less",
    )
    credit = min(calculated_amount, dollars(5000))
    return value(credit, evidence=[cite_calc, cite_limit])

@field_rule(
    target="ny.source_documents.it267_2025_fill_in.page_1.field_6",
    type="date",
    mode="user_entry",
)
def geothermal_lease_date_placed_in_service(context):
    service_date = fact(
        context,
        "geothermal_system_date_placed_in_service.lease",
        type="date",
        label="Lease: Date equipment placed in service",
        description="Date geothermal energy system equipment was placed in service under lease (mmddyyyy)",
    )
    return value(service_date, evidence=[embedded("Date equipment placed\n\nin service (mmddyyyy)")])

@field_rule(
    target="ny.source_documents.it267_2025_fill_in.page_1.field_7",
    type="money",
    mode="user_entry",
)
def geothermal_lease_qualified_payments(context):
    payments = fact(
        context,
        "geothermal_system_qualified_lease_payments",
        type="money",
        label="Lease: Qualified lease payments",
        description="Total amount of all payments required to make under written agreement to lease geothermal energy system equipment",
    )
    return value(payments, evidence=[embedded("Qualified lease payments")])

@field_rule(
    target="ny.source_documents.it267_2025_fill_in.page_1.field_8",
    type="money",
    mode="calculated",
    provides="geothermal_system_lease_tentative_credit",
)
def geothermal_lease_tentative_credit(context):
    lease_payments = field(context, "ny.source_documents.it267_2025_fill_in.page_1.field_7", type="money")
    service_date = field(context, "ny.source_documents.it267_2025_fill_in.page_1.field_6", type="date")
    cite_calc = instruction(
        "ny.source_documents.it267i_2025.section_0006",
        "Column C: Multiply the amount from column B by 0.25; this amount is limited based on when you placed the system in service.",
    )
    if lease_payments is None:
        return no_value(evidence=[cite_calc])
    calculated_amount = round_dollars(lease_payments * 0.25)
    if service_date is not None and service_date > date("2025-06-30"):
        cite_limit = instruction(
            "ny.source_documents.it267i_2025.section_0006",
            "• on or after July 1, 2025, enter the calculated amount or 10000, whichever is less.",
        )
        credit = min(calculated_amount, dollars(10000))
        return value(credit, evidence=[cite_calc, cite_limit])
    cite_limit = instruction(
        "ny.source_documents.it267i_2025.section_0006",
        "• on or before June 30, 2025, enter the calculated amount or 5000, whichever is less, or",
    )
    credit = min(calculated_amount, dollars(5000))
    return value(credit, evidence=[cite_calc, cite_limit])

@field_rule(
    target="ny.source_documents.it267_2025_fill_in.page_1.field_9",
    type="money",
    mode="user_entry",
)
def geothermal_lease_payments_paid_current_year(context):
    amount_paid = fact(
        context,
        "geothermal_system_lease_payments_paid_current_year",
        type="money",
        label="Lease: Amount from column B paid in current tax year",
        description="Total amount of lease payments paid in the current tax year",
    )
    return value(amount_paid, evidence=[embedded("Amount from column B\npaid in current tax year")])

@field_rule(
    target="ny.source_documents.it267_2025_fill_in.page_1.field_10",
    type="money",
    mode="calculated",
    provides="geothermal_system_lease_credit_limit",
)
def geothermal_lease_credit_limit(context):
    col_c = field(context, "ny.source_documents.it267_2025_fill_in.page_1.field_8", type="money")
    cite = instruction(
        "ny.source_documents.it267i_2025.section_0006",
        "Column E: Enter the difference between column C and the total amount of payments made related to this lease from any previous\nyears’ Forms IT-267, line 1. If the amount of all payments made related to the lease are equal to or greater than column C, enter 0.",
    )
    if col_c is None:
        return no_value(evidence=[cite])
    prior_credit = fact(
        context,
        "geothermal_system_lease_prior_years_credit",
        type="money",
        label="Total amount related to this lease from all previous years’ Forms IT-267, line 1",
        description="Total amount of payments made related to this lease from any previous years’ Forms IT-267, line 1",
    )
    if prior_credit is None:
        prior_credit = dollars(0)
    difference = col_c - prior_credit
    if difference <= dollars(0):
        return value(dollars(0), evidence=[cite])
    return value(difference, evidence=[cite])

@field_rule(
    target="ny.source_documents.it267_2025_fill_in.page_1.field_11",
    type="money",
    mode="calculated",
    provides="geothermal_credit_current_year",
)
def geothermal_credit_current_year(context):
    col_c = field(context, "ny.source_documents.it267_2025_fill_in.page_1.field_5", type="money")
    col_d = field(context, "ny.source_documents.it267_2025_fill_in.page_1.field_9", type="money")
    col_e = field(context, "ny.source_documents.it267_2025_fill_in.page_1.field_10", type="money")
    cite = instruction(
        "ny.source_documents.it267i_2025.section_0006",
        "Line 1\n\nFollow the instructions for your transaction type.\n\nPurchase: Enter the amount from column C.\n\nLease: Enter the lesser of column D or column E.",
    )
    if col_c is not None:
        return value(col_c, evidence=[cite])
    if col_d is not None and col_e is not None:
        lease_credit = min(col_d, col_e)
        if lease_credit <= dollars(0):
            cite_example = instruction(
                "ny.source_documents.it267i_2025.section_0006",
                "Because you have already claimed the full amount of the credit, you would not enter an amount on line 1.",
            )
            return no_value(evidence=[cite, cite_example])
        return value(lease_credit, evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(
    target="ny.source_documents.it267_2025_fill_in.page_1.field_12",
    type="money",
    mode="user_entry",
)
def geothermal_credit_carryover_prior_year_entry(context):
    carryover = fact(
        context,
        "geothermal_credit_carryover_prior_year",
        type="money",
        label="Carryover credit from last year’s Form IT-267, line 10",
        description="Enter the carryover credit from last year’s Form IT-267, line 10",
    )
    return value(
        carryover,
        evidence=[
            embedded(
                "2 Enter the carryover credit from last year’s Form IT-267, line 10..........................................................."
            )
        ],
    )

@field_rule(
    target="ny.source_documents.it267_2025_fill_in.page_1.field_13",
    type="money",
    mode="calculated",
    provides="geothermal_credit_total",
)
def geothermal_credit_total(context):
    line_1_raw = field(context, "ny.source_documents.it267_2025_fill_in.page_1.field_11", type="money")
    line_2_raw = field(context, "ny.source_documents.it267_2025_fill_in.page_1.field_12", type="money")
    cite = embedded(
        "3 Geothermal energy system credit (add lines 1 and 2)............................................................................."
    )
    if line_1_raw is None and line_2_raw is None:
        return no_value(evidence=[cite])
    line_1 = field(
        context,
        "ny.source_documents.it267_2025_fill_in.page_1.field_11",
        type="money",
        blank="zero",
    )
    line_2 = field(
        context,
        "ny.source_documents.it267_2025_fill_in.page_1.field_12",
        type="money",
        blank="zero",
    )
    return value(line_1 + line_2, evidence=[cite])

@field_rule(
    target="ny.source_documents.it267_2025_fill_in.page_1.field_14",
    type="money",
    mode="copied",
)
def tax_due_before_credits_copy(context):
    tax_due = semantic_value(context, "tax_due_before_credits", type="money")
    if tax_due is None:
        tax_due = semantic_value(context, "nys_tax", type="money")
    cite = embedded(
        "4 Tax due before credits (see instructions) ................................................................................................"
    )
    if tax_due is None:
        return no_value(evidence=[cite])
    return value(tax_due, evidence=[cite])

@field_rule(
    target="ny.source_documents.it267_2025_fill_in.page_1.field_15",
    type="money",
    mode="user_entry",
)
def geothermal_other_credits_applied_before_credit(context):
    credits_applied = fact(
        context,
        "other_credits_applied_before_credit",
        type="money",
        label="Other credits that you applied before this credit",
        description="Other credits that you applied before this credit (see instructions)",
    )
    return value(
        credits_applied,
        evidence=[
            embedded(
                "5 Other credits that you applied before this credit (see instructions) ........................................................."
            )
        ],
    )

@field_rule(
    target="ny.source_documents.it267_2025_fill_in.page_1.field_16",
    type="money",
    mode="calculated",
    provides="geothermal_tax_less_other_credits",
)
def geothermal_tax_less_other_credits(context):
    line_4 = field(
        context,
        "ny.source_documents.it267_2025_fill_in.page_1.field_14",
        type="money",
    )
    line_5 = field(
        context,
        "ny.source_documents.it267_2025_fill_in.page_1.field_15",
        type="money",
        blank="zero",
    )
    cite = embedded(
        "6 Subtract line 5 from line 4 ...................................................................................................................."
    )
    if line_4 is None:
        return no_value(evidence=[cite])
    return value(max(dollars(0), line_4 - line_5), evidence=[cite])

@field_rule(
    target="ny.source_documents.it267_2025_fill_in.page_1.field_17",
    type="money",
    mode="calculated",
    provides="geothermal_credit_applied_current_year",
)
def geothermal_credit_applied_current_year(context):
    line_3 = field(
        context,
        "ny.source_documents.it267_2025_fill_in.page_1.field_13",
        type="money",
    )
    line_6 = field(
        context,
        "ny.source_documents.it267_2025_fill_in.page_1.field_16",
        type="money",
    )
    cite = embedded(
        "7 Enter the lesser of line 3 (or your portion of line 3) or line 6 (see instructions) ......................................."
    )
    if line_3 is None or line_6 is None:
        return no_value(evidence=[cite])
    return value(min(line_3, line_6), evidence=[cite])

@field_rule(
    target="ny.source_documents.it267_2025_fill_in.page_1.field_18",
    type="money",
    mode="calculated",
    provides="geothermal_credit_remaining",
)
def geothermal_credit_remaining(context):
    line_3 = field(
        context,
        "ny.source_documents.it267_2025_fill_in.page_1.field_13",
        type="money",
    )
    line_7 = field(
        context,
        "ny.source_documents.it267_2025_fill_in.page_1.field_17",
        type="money",
        blank="zero",
    )
    cite = embedded(
        "8 Subtract line 7 from line 3 (or your portion of line 3; see instructions) ........................................................"
    )
    if line_3 is None:
        return no_value(evidence=[cite])
    return value(max(dollars(0), line_3 - line_7), evidence=[cite])

@field_rule(
    target="ny.source_documents.it267_2025_fill_in.page_1.field_19",
    type="money",
    mode="calculated",
    provides="geothermal_credit_carryover_available_next_year",
)
def geothermal_credit_carryover_available_next_year(context):
    line_8 = field(
        context,
        "ny.source_documents.it267_2025_fill_in.page_1.field_18",
        type="money",
    )
    cite_10 = embedded(
        "10 Amount of credit available for carryover to next year (subtract line 9 from line 8) ...................................."
    )
    cite_9 = embedded(
        "9 Amount, if any, included on line 8 that expired this tax year (leave blank, not applicable for this tax year)"
    )
    if line_8 is None:
        return no_value(evidence=[cite_10])
    return value(line_8, evidence=[cite_10, cite_9])
