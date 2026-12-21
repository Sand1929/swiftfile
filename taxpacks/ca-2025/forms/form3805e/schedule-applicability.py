@decision_rule(target="ca.form3805e", kind="schedule")
def form_3805e_installment_sale_applicability(context):
    purpose = instruction("ca.source_documents.2025_3805e_instructions.section_0002", "Use form FTB 3805E to report income from casual sales of real or personal property other than inventory if you will receive any payments (including installment payments from sales before 1980) in a taxable year after the year of sale.")
    year_start = instruction("ca.source_documents.2025_3805e_instructions.section_0001", "In general, for taxable years beginning on or after January 1, 2025, California law conforms to the Internal Revenue Code (IRC) as of January 1, 2025.")
    marketable_securities = instruction("ca.source_documents.2025_3805e_instructions.section_0002", "Do not use form FTB 3805E to report sales after 1986 of stock or securities traded on an established securities market. Treat all payments from these sales as received in the year you sold the stock.")
    elect_out_rule = instruction("ca.source_documents.2025_3805e_instructions.section_0002", "Do not use form FTB 3805E if you elect not to report the sale on the installment method.")
    year_of_sale = instruction("ca.source_documents.2025_3805e_instructions.section_0004", "For the Year of Sale – Complete Part I and Part II. Also, complete Part III if applicable.")
    after_sale = instruction("ca.source_documents.2025_3805e_instructions.section_0004", "For Years After the Year of Sale – Complete Part II for any year you receive a payment from an installment sale.")
    gain_only = instruction("ca.source_documents.2025_3805e_instructions.section_0010", "You may use the installment method to report a sale only if the sale results in a gain. You cannot claim a loss under the installment method.")
    related_rule = instruction("ca.source_documents.2025_3805e_instructions.section_0005", "A special rule applies to ﬁrst disposition (sale or exchange) of property under the installment method to a related party who then makes a second disposition (sale, exchange, gift, or cancellation of installment note) before making all payments on the ﬁrst disposition.")
    related = instruction("ca.source_documents.2025_3805e_instructions.section_0005", "Under this rule, you treat part or all of the amount the related party realized, or the fair market value (FMV) if the disposed property is not sold or exchanged, from the second disposition as if you received it from the ﬁrst disposition at the time of the second disposition. Figure the gain, if any, on line 30 through line 37. This rule does not apply if any of the exceptions listed in Part III, line 29 are met.")
    depreciable_related = instruction("ca.source_documents.2025_3805e_instructions.section_0005", "Generally, if you sell depreciable property to a related person, as deﬁned in IRC Section 453(g)(3), you may not report the sale using the installment method. For this purpose, depreciable property is any property that can be depreciated by the person or entity to whom you transfer it.")
    depreciable_related_exception = instruction("ca.source_documents.2025_3805e_instructions.section_0005", "However, you may use the installment method if you can show to the satisfaction of the FTB that avoidance of state income taxes was not one of the principal purposes of the sale.")
    line_29_rule = instruction("ca.source_documents.2025_3805e_instructions.section_0013", "If one of the conditions is met, check the appropriate box and skip line 30 through line 37.")

    date_sold = fact(context, "installment_sale.date_sold", type="date", label="Date sold (mm/dd/yyyy)")
    if date_sold is None:
        return outcome("not_applicable", reason="No installment sale date reported, so there is no installment sale to report.", evidence=[purpose])

    start = date("2025-01-01")
    end = date("2025-12-31")

    if date_sold > end:
        return outcome("not_applicable", reason="The sale date is after the 2025 taxable year.", evidence=[purpose, year_start])

    if date_sold >= start:
        payment_after_2025 = fact(context, "installment_sale.payment_after_2025", type="boolean", label="Will you receive any payment from this sale in a taxable year after 2025?")
        if not payment_after_2025:
            return outcome("not_applicable", reason="No payment will be received in a taxable year after 2025, so the sale is not an installment sale.", evidence=[purpose, year_start])

        is_inventory = fact(context, "installment_sale.property_is_inventory", type="boolean", label="Was the property sold inventory?")
        if is_inventory:
            return outcome("not_applicable", reason="Sales of inventory cannot be reported on form FTB 3805E.", evidence=[purpose, year_start])

        is_traded_securities = fact(context, "installment_sale.property_is_traded_securities", type="boolean", label="Was the property sold stock or securities traded on an established securities market?")
        if is_traded_securities:
            return outcome("not_applicable", reason="Sales of stock or securities traded on an established securities market cannot be reported on form FTB 3805E.", evidence=[marketable_securities, year_start])

        selling_price = fact(context, "installment_sale.selling_price", type="money", label="Selling price including mortgages and other debts")
        cost_basis = fact(context, "installment_sale.cost_or_other_basis", type="money", label="Cost or other basis of property sold")
        depreciation = fact(context, "installment_sale.depreciation_allowed_or_allowable", type="money", label="Depreciation allowed or allowable (California amounts)")
        commissions = fact(context, "installment_sale.commissions_and_expenses_of_sale", type="money", label="Commissions and other expenses of sale")
        recapture = fact(context, "installment_sale.property_income_recapture", type="money", label="Income recapture for this installment sale property from Schedule D-1, Part III and Part IV")
        if selling_price is None or cost_basis is None:
            gross_profit = dollars(0)
        else:
            adjusted_basis = cost_basis - (depreciation if depreciation is not None else dollars(0))
            line_13 = adjusted_basis + (commissions if commissions is not None else dollars(0)) + (recapture if recapture is not None else dollars(0))
            gross_profit = selling_price - line_13
        if gross_profit <= dollars(0):
            return outcome("not_applicable", reason="2025 sale with zero or negative gross profit on line 14; the installment method cannot report a loss.", evidence=[gain_only, year_start])

        related_party = choice(context, "installment_sale.property_sold_to_related_party", label="Was the property sold to a related party after December 31, 1980?", options={"no": "No", "yes": "Yes"})
        if related_party == "yes":
            is_depreciable = fact(context, "installment_sale.property_depreciable_by_transferee", type="boolean", label="Can the property sold to the related person be depreciated by the person or entity to whom you transferred it?")
            if is_depreciable:
                no_tax_avoidance = fact(context, "installment_sale.tax_avoidance_not_principal_purpose", type="boolean", label="Can you show to the satisfaction of the FTB that avoidance of state income taxes was not one of the principal purposes of the sale?")
                if not no_tax_avoidance:
                    return outcome("not_applicable", reason="Sale of depreciable property to a related person does not qualify for the installment method without showing to the FTB's satisfaction that tax avoidance was not a principal purpose.", evidence=[depreciable_related, depreciable_related_exception, year_start])

        elect_out = election(context, "installment_sale.elect_out_of_installment_method", label="Do you elect out of reporting this sale on the installment method?")
        if elect_out:
            return outcome("not_applicable", reason="Taxpayer elected not to report the 2025 sale on the installment method.", evidence=[elect_out_rule, year_start])

        return outcome("required", reason="Eligible installment sale made in 2025 with a gain and no election out; complete Part I and Part II.", evidence=[year_of_sale, purpose, year_start])

    payments = fact(context, "installment_sale.payments_received", type="money", label="Payments received during the year (do not include stated or unstated interest)")
    if payments is not None and payments > dollars(0):
        return outcome("required", reason="Prior-year installment sale with payments received in 2025; complete Part II.", evidence=[after_sale, purpose, year_start])

    if date_sold > date("1980-12-31"):
        related_party = choice(context, "installment_sale.property_sold_to_related_party", label="Was the property sold to a related party after December 31, 1980?", options={"no": "No", "yes": "Yes"})
        if related_party == "yes":
            final_installment = fact(context, "installment_sale.final_installment_received_this_year", type="boolean", label="Did you receive the final installment payment on this sale during 2025?")
            if final_installment:
                return outcome("not_applicable", reason="Final installment payment was received during 2025 with no taxable payment, so Part III reporting is not required.", evidence=[related_rule, after_sale, year_start])
            if date_sold >= date("2023-01-01"):
                return outcome("required", reason="Related-party installment sale after December 31, 1980 within 2 years after the year of sale without final installment received; complete Part III.", evidence=[related_rule, year_of_sale, year_start])
            second = choice(context, "installment_sale.related_party_second_disposition", label="Did the related party, during this taxable year, resell or dispose of the property (“second disposition”)?", options={"no": "No", "yes": "Yes"})
            if second == "yes":
                second_exception = choice(
                    context,
                    "installment_sale.related_party_second_disposition_exception",
                    label="Does any Part III, line 29 exception apply to the related party's second disposition?",
                    options={
                        "a": "The second disposition was more than two years after the first disposition (other than dispositions of marketable securities)",
                        "b": "The first disposition was a sale or exchange of stock to the issuing corporation",
                        "c": "The second disposition was an involuntary conversion and the threat of conversion occurred after the first disposition",
                        "d": "The second disposition occurred after the death of the original seller or buyer",
                        "e": "Tax avoidance was not a principal purpose for either of the dispositions",
                        "none": "None of the line 29 exceptions apply",
                    },
                )
                if second_exception == "none":
                    return outcome("required", reason="Related party made a second disposition this year and no Part III, line 29 exception applies; report the resulting gain in Part III.", evidence=[related, related_rule, year_start])
                return outcome("not_applicable", reason="A Part III, line 29 exception applies to the related party's second disposition, so Part III gain reporting is not required.", evidence=[related, line_29_rule, after_sale, year_start])

    return outcome("not_applicable", reason="Prior-year sale with no 2025 payments and no required Part III related-party reporting.", evidence=[after_sale, year_start])
