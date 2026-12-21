@decision_rule(target="ca.scheduled568", kind="schedule")
def schedule_d_568_capital_gain_or_loss(context):
    purpose = instruction("ca.source_documents.2025_568_d_instructions.section_0003", "Use Schedule D (568), Capital Gain or Loss, to report the sale or exchange of capital assets, by the limited liability")
    business_exit = instruction("ca.source_documents.2025_568_d_instructions.section_0003", "For sales of business properties, use California Schedule D-1, Sale of Business")
    passthrough_cite = instruction("ca.source_documents.2025_568_d_instructions.section_0004", "Enter specially allocated short-term capital gains (losses) received from LLCs classiﬁed as partnerships, partnerships,")
    special_alloc = instruction("ca.source_documents.2025_568_d_instructions.section_0004", "Enter short-term and long-term capital gains (losses) that are specially allocated to members on Schedule K-1")

    is_disregarded = choice(context, "llc_is_disregarded_entity", label="Is this LLC a business entity disregarded for tax purposes?", options={"yes": "Yes", "no": "No"})
    if is_disregarded == "yes":
        return outcome("not_applicable", reason="A disregarded single-member LLC reports its capital gains and losses on its owner's return and does not complete Schedule D (568).", evidence=[purpose])

    installment_gain = semantic_value(context, "installment_sale.installment_sale_gain_after_recapture", type="money", blank="zero")
    related_installment_gain = semantic_value(context, "installment_sale.related_party_installment_sale_gain_after_recapture", type="money", blank="zero")
    if installment_gain != dollars(0) or related_installment_gain != dollars(0):
        is_capital = fact(context, "installment_sale.property_is_capital_asset", type="boolean", label="Was the property sold on the installment basis (FTB 3805E) a capital asset (not business or IRC Section 1231 property reported on Schedule D-1)?")
        if is_capital:
            is_specially_allocated = fact(context, "installment_sale.gain_is_specially_allocated_to_members", type="boolean", label="Is the capital gain from the installment sale (FTB 3805E) specially allocated to any members?")
            if not is_specially_allocated:
                return outcome("required", reason="The LLC has installment-sale gain from FTB 3805E on a capital asset, which is reported on Schedule D (568).", evidence=[purpose])

    passthrough = fact(context, "llc_had_passthrough_capital_gains_or_distributions", type="boolean", label="During the year, did the LLC receive a share of capital gains or losses from other LLCs, partnerships, S corporations, or fiduciaries (Schedule K-1), or have any capital gain distributions?")
    if passthrough:
        return outcome("required", reason="The LLC received pass-through capital gains or losses or had capital gain distributions, which are reported on Schedule D (568).", evidence=[passthrough_cite, purpose])

    own_sales = fact(context, "llc_sold_or_exchanged_capital_assets", type="boolean", label="Did the LLC itself sell or exchange any property during the year (other than amounts received through Schedules K-1 or installment sales already covered)?")
    # A missing summary answer is not a negative answer. Read the individual
    # rows only when the summary was omitted, and preserve explicit exclusions.
    if own_sales is None:
        own_sales = (
            fact(context, "short_term_capital_gain_loss.sales_price.property_1", type="money", label='Part I Line 1 (d) Sales price') is not None
            or fact(context, "short_term_capital_gain_loss.cost_or_basis.property_1", type="money", label='Part I Line 1 (e) Cost or other basis') is not None
            or fact(context, "short_term_capital_gain_loss.sales_price.property_2", type="money", label='Part I Line 1 (d) Sales price') is not None
            or fact(context, "short_term_capital_gain_loss.cost_or_basis.property_2", type="money", label='Part I Line 1 (e) Cost or other basis') is not None
            or fact(context, "short_term_capital_gain_loss.sales_price.property_3", type="money", label='Part I Line 1 (d) Sales price') is not None
            or fact(context, "short_term_capital_gain_loss.cost_or_basis.property_3", type="money", label='Part I Line 1 (e) Cost or other basis') is not None
            or fact(context, "short_term_capital_gain_loss.sales_price.property_4", type="money", label='Part I Line 1 (d) Sales price') is not None
            or fact(context, "short_term_capital_gain_loss.cost_or_basis.property_4", type="money", label='Part I Line 1 (e) Cost or other basis') is not None
            or fact(context, "short_term_capital_gain_loss.sales_price.property_5", type="money", label='Part I Line 1 (d) Sales price') is not None
            or fact(context, "short_term_capital_gain_loss.cost_or_basis.property_5", type="money", label='Part I Line 1 (e) Cost or other basis') is not None
            or fact(context, "short_term_capital_gain_loss.sales_price.property_6", type="money", label='Part I Line 1 (d) Sales price') is not None
            or fact(context, "short_term_capital_gain_loss.cost_or_basis.property_6", type="money", label='Part I Line 1 (e) Cost or other basis') is not None
            or fact(context, "short_term_capital_gain_loss.sales_price.property_7", type="money", label='Part I Line 1 (d) Sales price') is not None
            or fact(context, "short_term_capital_gain_loss.cost_or_basis.property_7", type="money", label='Part I Line 1 (e) Cost or other basis') is not None
            or fact(context, "short_term_capital_gain_loss.sales_price.property_8", type="money", label='Part I Line 1 (d) Sales price') is not None
            or fact(context, "short_term_capital_gain_loss.cost_or_basis.property_8", type="money", label='Part I Line 1 (e) Cost or other basis') is not None
            or fact(context, "short_term_capital_gain_loss.sales_price.property_9", type="money", label='Part I Line 1 (d) Sales price') is not None
            or fact(context, "short_term_capital_gain_loss.cost_or_basis.property_9", type="money", label='Part I Line 1 (e) Cost or other basis') is not None
            or fact(context, "short_term_capital_gain_loss.sales_price.property_10", type="money", label='Part I Line 1 (d) Sales price') is not None
            or fact(context, "short_term_capital_gain_loss.cost_or_basis.property_10", type="money", label='Part I Line 1 (e) Cost or other basis') is not None
            or fact(context, "short_term_capital_gain_loss.sales_price.property_11", type="money", label='Part I Line 1 (d) Sales price') is not None
            or fact(context, "short_term_capital_gain_loss.cost_or_basis.property_11", type="money", label='Part I Line 1 (e) Cost or other basis') is not None
            or fact(context, "short_term_capital_gain_loss.sales_price.property_12", type="money", label='Part I Line 1 (d) Sales price') is not None
            or fact(context, "short_term_capital_gain_loss.cost_or_basis.property_12", type="money", label='Part I Line 1 (e) Cost or other basis') is not None
            or fact(context, "short_term_capital_gain_loss.sales_price.property_13", type="money", label='Part I Line 1 (d) Sales price') is not None
            or fact(context, "short_term_capital_gain_loss.cost_or_basis.property_13", type="money", label='Part I Line 1 (e) Cost or other basis') is not None
            or fact(context, "short_term_capital_gain_loss.sales_price.property_14", type="money", label='Part I Line 1 (d) Sales price') is not None
            or fact(context, "short_term_capital_gain_loss.cost_or_basis.property_14", type="money", label='Part I Line 1 (e) Cost or other basis') is not None
            or fact(context, "short_term_capital_gain_loss.sales_price.property_15", type="money", label='Part I Line 1 (d) Sales price') is not None
            or fact(context, "short_term_capital_gain_loss.cost_or_basis.property_15", type="money", label='Part I Line 1 (e) Cost or other basis') is not None
            or fact(context, "long_term_capital_gain_loss.sales_price.property_1", type="money", label='Part II Line 5 (d) Sales price') is not None
            or fact(context, "long_term_capital_gain_loss.cost_or_basis.property_1", type="money", label='Part II Line 5 (e) Cost or other basis') is not None
            or fact(context, "long_term_capital_gain_loss.sales_price.property_2", type="money", label='Part II Line 5 (d) Sales price') is not None
            or fact(context, "long_term_capital_gain_loss.cost_or_basis.property_2", type="money", label='Part II Line 5 (e) Cost or other basis') is not None
            or fact(context, "long_term_capital_gain_loss.sales_price.property_3", type="money", label='Part II Line 5 (d) Sales price') is not None
            or fact(context, "long_term_capital_gain_loss.cost_or_basis.property_3", type="money", label='Part II Line 5 (e) Cost or other basis') is not None
            or fact(context, "long_term_capital_gain_loss.sales_price.property_4", type="money", label='Part II Line 5 (d) Sales price') is not None
            or fact(context, "long_term_capital_gain_loss.cost_or_basis.property_4", type="money", label='Part II Line 5 (e) Cost or other basis') is not None
            or fact(context, "long_term_capital_gain_loss.sales_price.property_5", type="money", label='Part II Line 5 (d) Sales price') is not None
            or fact(context, "long_term_capital_gain_loss.cost_or_basis.property_5", type="money", label='Part II Line 5 (e) Cost or other basis') is not None
            or fact(context, "long_term_capital_gain_loss.sales_price.property_6", type="money", label='Part II Line 5 (d) Sales price') is not None
            or fact(context, "long_term_capital_gain_loss.cost_or_basis.property_6", type="money", label='Part II Line 5 (e) Cost or other basis') is not None
            or fact(context, "long_term_capital_gain_loss.sales_price.property_7", type="money", label='Part II Line 5 (d) Sales price') is not None
            or fact(context, "long_term_capital_gain_loss.cost_or_basis.property_7", type="money", label='Part II Line 5 (e) Cost or other basis') is not None
            or fact(context, "long_term_capital_gain_loss.sales_price.property_8", type="money", label='Part II Line 5 (d) Sales price') is not None
            or fact(context, "long_term_capital_gain_loss.cost_or_basis.property_8", type="money", label='Part II Line 5 (e) Cost or other basis') is not None
            or fact(context, "long_term_capital_gain_loss.sales_price.property_9", type="money", label='Part II Line 5 (d) Sales price') is not None
            or fact(context, "long_term_capital_gain_loss.cost_or_basis.property_9", type="money", label='Part II Line 5 (e) Cost or other basis') is not None
            or fact(context, "long_term_capital_gain_loss.sales_price.property_10", type="money", label='Part II Line 5 (d) Sales price') is not None
            or fact(context, "long_term_capital_gain_loss.cost_or_basis.property_10", type="money", label='Part II Line 5 (e) Cost or other basis') is not None
            or fact(context, "long_term_capital_gain_loss.sales_price.property_11", type="money", label='Part II Line 5 (d) Sales price') is not None
            or fact(context, "long_term_capital_gain_loss.cost_or_basis.property_11", type="money", label='Part II Line 5 (e) Cost or other basis') is not None
            or fact(context, "long_term_capital_gain_loss.sales_price.property_12", type="money", label='Part II Line 5 (d) Sales price') is not None
            or fact(context, "long_term_capital_gain_loss.cost_or_basis.property_12", type="money", label='Part II Line 5 (e) Cost or other basis') is not None
            or fact(context, "long_term_capital_gain_loss.sales_price.property_13", type="money", label='Part II Line 5 (d) Sales price') is not None
            or fact(context, "long_term_capital_gain_loss.cost_or_basis.property_13", type="money", label='Part II Line 5 (e) Cost or other basis') is not None
            or fact(context, "long_term_capital_gain_loss.sales_price.property_14", type="money", label='Part II Line 5 (d) Sales price') is not None
            or fact(context, "long_term_capital_gain_loss.cost_or_basis.property_14", type="money", label='Part II Line 5 (e) Cost or other basis') is not None
            or fact(context, "long_term_capital_gain_loss.sales_price.property_15", type="money", label='Part II Line 5 (d) Sales price') is not None
            or fact(context, "long_term_capital_gain_loss.cost_or_basis.property_15", type="money", label='Part II Line 5 (e) Cost or other basis') is not None
        )
    if not own_sales:
        return outcome("not_applicable", reason="The LLC had no capital asset sales, pass-through capital gains or losses, capital gain distributions, or capital-asset installment gains.", evidence=[purpose])

    only_business = fact(context, "llc_capital_sales_only_business_property", type="boolean", label="Were all of the LLC's own sales or exchanges of business property (reported on Schedule D-1 rather than capital assets)?")
    if only_business:
        return outcome("not_applicable", reason="The LLC's own sales were only of business property, which is reported on Schedule D-1.", evidence=[business_exit, purpose])

    all_special = fact(context, "llc_capital_gains_all_specially_allocated", type="boolean", label="Are all of the capital gains (losses) from the LLC's own sales specially allocated to members (reported on Schedule K-1 (568))?")
    if all_special:
        return outcome("not_applicable", reason="All of the LLC's own capital gains (losses) are specially allocated to members and reported on Schedule K-1 (568), not Schedule D (568).", evidence=[special_alloc, purpose])

    return outcome("required", reason="The LLC sold or exchanged capital assets with gains (losses) that are not specially allocated to members.", evidence=[purpose])
