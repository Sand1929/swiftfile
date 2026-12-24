@decision_rule(target="ny.formit135", kind="schedule")
def formit135(context):
    return_type = choice(
        context,
        "sales_tax_return_type",
        label="Return on which sales or use tax is reported",
        options={
            "income_tax_return": "Income tax return (Form IT-201, IT-203, or IT-205)",
            "form_st_141": "Form ST-141 (Individual Purchaser’s Periodic Report of Sales and Use Tax)",
            "none": "None of the above",
        },
    )

    if return_type == "income_tax_return":
        sales_or_use_tax_reported = fact(
            context,
            "sales_or_use_tax_reported",
            type="money",
            label="Sales or use tax reported on your income tax return",
        )
        income_tax_rule = instruction(
            "ny.source_documents.it135_2025_fill_in.section_0001",
            "• the sales or use tax reported on your income tax return\n(Form IT-201, IT-203, or IT-205) is $1,700 or more, or",
        )
        if sales_or_use_tax_reported is not None and sales_or_use_tax_reported >= dollars(1700):
            return outcome(
                "required",
                reason="Sales or use tax reported on income tax return is $1,700 or more.",
                evidence=[income_tax_rule],
            )
        else:
            return outcome(
                "not_applicable",
                reason="Sales or use tax reported on income tax return is less than $1,700.",
                evidence=[income_tax_rule],
            )
    elif return_type == "form_st_141":
        st141_item_cost = fact(
            context,
            "st141_item_cost",
            type="money",
            label="Cost of the item or service reported on Form ST-141 (excluding shipping and handling)",
        )
        st141_rule = instruction(
            "ny.source_documents.it135_2025_fill_in.section_0001",
            "• the sales or use tax reported on your Form ST-141,\nIndividual Purchaser’s Periodic Report of Sales and Use\nTax is for one or more items or services costing $25,000\nor more each (excluding any charges for shipping and\nhandling).",
        )
        if st141_item_cost is not None and st141_item_cost >= dollars(25000):
            return outcome(
                "required",
                reason="Sales or use tax reported on Form ST-141 is for one or more items or services costing $25,000 or more each.",
                evidence=[st141_rule],
            )
        else:
            return outcome(
                "not_applicable",
                reason="Sales or use tax reported on Form ST-141 is not for an item or service costing $25,000 or more.",
                evidence=[st141_rule],
            )
    else:
        general_rule = instruction(
            "ny.source_documents.it135_2025_fill_in.section_0001",
            "You must complete and submit this form if:\n• the sales or use tax reported on your income tax return\n(Form IT-201, IT-203, or IT-205) is $1,700 or more, or\n• the sales or use tax reported on your Form ST-141,\nIndividual Purchaser’s Periodic Report of Sales and Use\nTax is for one or more items or services costing $25,000\nor more each (excluding any charges for shipping and\nhandling).",
        )
        return outcome(
            "not_applicable",
            reason="Taxpayer is not filing an income tax return or Form ST-141 with reportable sales or use tax.",
            evidence=[general_rule],
        )
