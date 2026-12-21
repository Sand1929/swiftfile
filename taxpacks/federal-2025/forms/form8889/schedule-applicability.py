@decision_rule(target="federal.form8889", kind="schedule")
def form8889_required(context):
    who_must_file = instruction("federal.source_documents.i8889.section_0006", "You must file Form 8889 if any of the following applies.")

    contributions = (fact(context, "hsa_contributions_made", type="money", label="HSA contributions you made for 2025 (or those made on your behalf), including those made by the unextended due date of your tax return that were for 2025. Do not include employer contributions, contributions through a cafeteria plan, or rollovers. See instructions") or dollars(0))
    employer_contributions = (fact(context, "hsa_employer_contributions", type="money", label="Employer contributions made to your HSAs for 2025") or dollars(0))
    funding_distributions = (fact(context, "qualified_hsa_funding_distributions", type="money", label="Qualified HSA funding distributions") or dollars(0))
    if contributions > 0 or employer_contributions > 0 or funding_distributions > 0:
        return outcome("required", reason="Contributions were made to the taxpayer's HSA for 2025.", evidence=[who_must_file, instruction("federal.source_documents.i8889.section_0006", "You, your employer, or someone else made contributions")])

    distributions = (fact(context, "hsa_total_distributions_received", type="money", label="Total distributions you received in 2025 from all HSAs (see instructions)") or dollars(0))
    if distributions > 0:
        return outcome("required", reason="The taxpayer's HSA made a distribution in 2025.", evidence=[who_must_file, instruction("federal.source_documents.i8889.section_0006", "Your HSA made a distribution.")])

    last_month_income = (fact(context, "failure_to_maintain_hdhp_last_month_rule_income", type="money", label="Last-month rule") or dollars(0))
    funding_income = (fact(context, "failure_to_maintain_hdhp_qualified_hsa_funding_distribution_income", type="money", label="Qualified HSA funding distribution") or dollars(0))
    if last_month_income > 0 or funding_income > 0:
        return outcome("required", reason="The taxpayer failed to remain an eligible individual during a testing period and must recognize income.", evidence=[who_must_file, instruction("federal.source_documents.i8889.section_0006", "You failed to be an"), instruction("federal.source_documents.i8889.section_0028", "Use Part III to figure any additional income and adjustments")])

    acquired_by_death = fact(context, "hsa_interest_acquired_due_to_account_beneficiary_death", type="boolean", label="Did you (or your spouse, if filing jointly) acquire an interest in an HSA in 2025 because of the death of the account beneficiary?")
    if acquired_by_death:
        return outcome("required", reason="The taxpayer acquired an interest in an HSA because of the account beneficiary's death.", evidence=[who_must_file, instruction("federal.source_documents.i8889.section_0006", "You acquired an interest in an HSA because of the death of the account beneficiary.")])

    return outcome("not_applicable", reason="No HSA contributions, distributions, testing-period income, or inherited HSA interest for 2025.", evidence=[who_must_file])
