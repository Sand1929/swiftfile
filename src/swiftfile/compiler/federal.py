"""Deterministic compiler from TaxReturnInput to canonical Federal TaxPack facts."""

from __future__ import annotations

from datetime import date

from swiftfile.compiler.base import CompiledInputs
from swiftfile.engine.money import Money
from swiftfile.model.taxpayer import Filer, FilingStatus, TaxReturnInput
from swiftfile.trace.models import SourceContribution


def _first_and_middle(filer: Filer) -> str:
    if filer.middle_initial:
        return f"{filer.first_name} {filer.middle_initial}"
    return filer.first_name


def _is_65_or_older(dob: date, tax_year: int) -> bool:
    # IRS rule: born before January 2 of (tax_year - 64) counts as 65+ for tax_year
    return dob <= date(tax_year - 64, 1, 1)


def _apply_scoped_manuals(compiled: CompiledInputs, model: TaxReturnInput, jurisdiction: str) -> None:
    prefix = f"{jurisdiction}."
    for key, val in model.manual_facts.items():
        if "." in key and key.split(".", 1)[0] in {"federal", "ca", "ny", "ma", "va", "md"}:
            if key.startswith(prefix):
                compiled.facts[key[len(prefix) :]] = val
        else:
            compiled.facts[key] = val

    for key, val in model.manual_choices.items():
        if "." in key and key.split(".", 1)[0] in {"federal", "ca", "ny", "ma", "va", "md"}:
            if key.startswith(prefix):
                compiled.choices[key[len(prefix) :]] = val
        else:
            compiled.choices[key] = val

    for key, raw_val in model.elections.items():
        if isinstance(raw_val, bool):
            compiled.elections[key] = raw_val

    for coll, rows in model.manual_rows.items():
        compiled.row_inputs.setdefault(coll, []).extend(dict(r) for r in rows)


def compile_federal_inputs(model: TaxReturnInput) -> CompiledInputs:
    """Compile taxpayer profile and source documents into Federal TY2025 canonical facts."""
    compiled = CompiledInputs(jurisdiction="federal")
    primary = model.primary_filer
    profile_src = SourceContribution(doc_type="profile", doc_id=primary.id, label="Taxpayer profile")

    # Filing status
    if model.filing_status is not None:
        compiled.choices["filing_status"] = model.filing_status.value

    # Primary filer identity & demographics
    compiled.set_fact("taxpayer_first_name", primary.first_name, profile_src)
    compiled.set_fact("taxpayer_first_name_and_middle_initial", _first_and_middle(primary), profile_src)
    compiled.set_fact("taxpayer_last_name", primary.last_name, profile_src)
    compiled.set_fact("taxpayer_ssn", primary.tin.formatted, profile_src)
    compiled.set_fact("taxpayer_date_of_birth", primary.date_of_birth, profile_src)
    compiled.set_fact("taxpayer_is_blind", primary.is_blind, profile_src)
    compiled.set_fact(
        "taxpayer_can_be_claimed_as_dependent", primary.can_be_claimed_as_dependent, profile_src
    )
    compiled.choices["taxpayer_can_be_claimed_as_dependent"] = (
        "yes" if primary.can_be_claimed_as_dependent else "no"
    )
    compiled.set_fact(
        "taxpayer_born_before_january_2_1961_indicator",
        _is_65_or_older(primary.date_of_birth, model.tax_year),
        profile_src,
    )

    # Spouse identity & demographics
    if model.spouse is not None:
        spouse = model.spouse
        spouse_src = SourceContribution(doc_type="profile", doc_id=spouse.id, label="Spouse profile")
        compiled.set_fact("spouse_first_name", spouse.first_name, spouse_src)
        compiled.set_fact(
            "spouse_first_name_and_middle_initial", _first_and_middle(spouse), spouse_src
        )
        compiled.set_fact("spouse_last_name", spouse.last_name, spouse_src)
        compiled.set_fact("spouse_ssn", spouse.tin.formatted, spouse_src)
        compiled.set_fact("spouse_date_of_birth", spouse.date_of_birth, spouse_src)
        compiled.set_fact("spouse_is_blind", spouse.is_blind, spouse_src)
        compiled.set_fact(
            "spouse_can_be_claimed_as_dependent", spouse.can_be_claimed_as_dependent, spouse_src
        )
        compiled.choices["spouse_can_be_claimed_as_dependent"] = (
            "yes" if spouse.can_be_claimed_as_dependent else "no"
        )
        compiled.set_fact(
            "spouse_born_before_january_2_1961_indicator",
            _is_65_or_older(spouse.date_of_birth, model.tax_year),
            spouse_src,
        )
        if model.filing_status == FilingStatus.MARRIED_FILING_SEPARATELY:
            compiled.set_fact(
                "married_filing_separately_spouse_full_name",
                f"{spouse.first_name} {spouse.last_name}",
                spouse_src,
            )

    # Address
    if model.address is not None:
        addr = model.address
        addr_src = SourceContribution(doc_type="profile", doc_id="address", label="Home address")
        compiled.set_fact("taxpayer_home_address_street", addr.line1, addr_src)
        if addr.line2:
            compiled.set_fact("taxpayer_home_address_apartment_number", addr.line2, addr_src)
        compiled.set_fact("taxpayer_home_address_city", addr.city, addr_src)
        compiled.set_fact("taxpayer_home_address_state", addr.state, addr_src)
        compiled.set_fact("taxpayer_home_address_zip_code", addr.postal_code, addr_src)

    # Dependents (Form 1040 has 4 physical rows + overflow indicator)
    compiled.set_fact("dependents_count", len(model.dependents))
    compiled.set_fact("more_than_four_dependents_indicator", len(model.dependents) > 4)
    for idx, dep in enumerate(model.dependents[:4], start=1):
        dep_src = SourceContribution(
            doc_type="dependent", doc_id=dep.id, label=f"Dependent {dep.first_name} {dep.last_name}"
        )
        suffix = f"dependent_{idx}"
        compiled.set_fact(f"dependent_first_name.{suffix}", dep.first_name, dep_src)
        compiled.set_fact(f"dependent_last_name.{suffix}", dep.last_name, dep_src)
        if dep.tin is not None:
            compiled.set_fact(f"dependent_ssn.{suffix}", dep.tin.formatted, dep_src)
        compiled.set_fact(f"dependent_relationship.{suffix}", dep.relationship, dep_src)
        compiled.set_fact(
            f"dependent_lived_with_taxpayer_more_than_half_year_indicator.{suffix}",
            dep.months_lived_with_taxpayer > 6,
            dep_src,
        )
        compiled.set_fact(f"dependent_full_time_student_indicator.{suffix}", dep.is_student, dep_src)
        compiled.set_fact(
            f"dependent_permanently_and_totally_disabled_indicator.{suffix}",
            dep.is_disabled,
            dep_src,
        )

    # W-2s
    for w2 in model.w2s:
        compiled.add_money(
            "wages_salaries_tips",
            w2.box1_wages,
            SourceContribution(
                doc_type="w2",
                doc_id=w2.id,
                label=f"W-2 ({w2.employer_name}) Box 1 Wages",
                amount_cents=w2.box1_wages,
            ),
        )
        compiled.add_money(
            "federal_income_tax_withheld_w2",
            w2.box2_federal_income_tax_withheld,
            SourceContribution(
                doc_type="w2",
                doc_id=w2.id,
                label=f"W-2 ({w2.employer_name}) Box 2 Federal tax withheld",
                amount_cents=w2.box2_federal_income_tax_withheld,
            ),
        )
        compiled.add_money(
            "dependent_care_benefits_w2",
            w2.box10_dependent_care_benefits,
            SourceContribution(
                doc_type="w2",
                doc_id=w2.id,
                label=f"W-2 ({w2.employer_name}) Box 10 Dependent care benefits",
                amount_cents=w2.box10_dependent_care_benefits,
            ),
        )
        for item in w2.box12_items:
            if item.code.upper() == "W":
                compiled.add_money(
                    "employer_hsa_contributions_w2_box12_w",
                    item.amount,
                    SourceContribution(
                        doc_type="w2",
                        doc_id=w2.id,
                        label=f"W-2 ({w2.employer_name}) Box 12 Code W (HSA)",
                        amount_cents=item.amount,
                    ),
                )

    # 1099-INT
    for f_int in model.form1099_ints:
        total_taxable_int = f_int.box1_interest_income + f_int.box3_us_savings_bonds_interest
        compiled.add_money(
            "taxable_interest",
            total_taxable_int,
            SourceContribution(
                doc_type="1099_int",
                doc_id=f_int.id,
                label=f"1099-INT ({f_int.payer_name}) Taxable interest",
                amount_cents=total_taxable_int,
            ),
        )
        compiled.add_money(
            "tax_exempt_interest",
            f_int.box8_tax_exempt_interest,
            SourceContribution(
                doc_type="1099_int",
                doc_id=f_int.id,
                label=f"1099-INT ({f_int.payer_name}) Box 8 Tax-exempt interest",
                amount_cents=f_int.box8_tax_exempt_interest,
            ),
        )
        compiled.add_money(
            "federal_income_tax_withheld_1099",
            f_int.box4_federal_income_tax_withheld,
            SourceContribution(
                doc_type="1099_int",
                doc_id=f_int.id,
                label=f"1099-INT ({f_int.payer_name}) Box 4 Federal tax withheld",
                amount_cents=f_int.box4_federal_income_tax_withheld,
            ),
        )

    # 1099-DIV
    for f_div in model.form1099_divs:
        compiled.add_money(
            "ordinary_dividends",
            f_div.box1a_ordinary_dividends,
            SourceContribution(
                doc_type="1099_div",
                doc_id=f_div.id,
                label=f"1099-DIV ({f_div.payer_name}) Box 1a Ordinary dividends",
                amount_cents=f_div.box1a_ordinary_dividends,
            ),
        )
        compiled.add_money(
            "qualified_dividends",
            f_div.box1b_qualified_dividends,
            SourceContribution(
                doc_type="1099_div",
                doc_id=f_div.id,
                label=f"1099-DIV ({f_div.payer_name}) Box 1b Qualified dividends",
                amount_cents=f_div.box1b_qualified_dividends,
            ),
        )
        compiled.add_money(
            "tax_exempt_interest",
            f_div.box12_exempt_interest_dividends,
            SourceContribution(
                doc_type="1099_div",
                doc_id=f_div.id,
                label=f"1099-DIV ({f_div.payer_name}) Box 12 Exempt-interest dividends",
                amount_cents=f_div.box12_exempt_interest_dividends,
            ),
        )
        compiled.add_money(
            "federal_income_tax_withheld_1099",
            f_div.box4_federal_income_tax_withheld,
            SourceContribution(
                doc_type="1099_div",
                doc_id=f_div.id,
                label=f"1099-DIV ({f_div.payer_name}) Box 4 Federal tax withheld",
                amount_cents=f_div.box4_federal_income_tax_withheld,
            ),
        )

    # 1099-G
    for f_g in model.form1099_gs:
        compiled.add_money(
            "unemployment_compensation",
            f_g.box1_unemployment_compensation,
            SourceContribution(
                doc_type="1099_g",
                doc_id=f_g.id,
                label=f"1099-G ({f_g.payer_name}) Box 1 Unemployment compensation",
                amount_cents=f_g.box1_unemployment_compensation,
            ),
        )
        compiled.add_money(
            "federal_income_tax_withheld_1099",
            f_g.box4_federal_income_tax_withheld,
            SourceContribution(
                doc_type="1099_g",
                doc_id=f_g.id,
                label=f"1099-G ({f_g.payer_name}) Box 4 Federal tax withheld",
                amount_cents=f_g.box4_federal_income_tax_withheld,
            ),
        )

    # 1099-NEC / 1099-R / 1099-B federal withholding
    for f_nec in model.form1099_necs:
        compiled.add_money(
            "federal_income_tax_withheld_1099",
            f_nec.box4_federal_income_tax_withheld,
            SourceContribution(
                doc_type="1099_nec",
                doc_id=f_nec.id,
                label=f"1099-NEC ({f_nec.payer_name}) Box 4 Federal tax withheld",
                amount_cents=f_nec.box4_federal_income_tax_withheld,
            ),
        )
    for f_r in model.form1099_rs:
        compiled.add_money(
            "federal_income_tax_withheld_1099",
            f_r.box4_federal_income_tax_withheld,
            SourceContribution(
                doc_type="1099_r",
                doc_id=f_r.id,
                label=f"1099-R ({f_r.payer_name}) Box 4 Federal tax withheld",
                amount_cents=f_r.box4_federal_income_tax_withheld,
            ),
        )
    for f_b in model.form1099_bs:
        compiled.add_money(
            "federal_income_tax_withheld_1099",
            f_b.federal_income_tax_withheld,
            SourceContribution(
                doc_type="1099_b",
                doc_id=f_b.id,
                label=f"1099-B ({f_b.broker_name}) Federal tax withheld",
                amount_cents=f_b.federal_income_tax_withheld,
            ),
        )

    # Ensure zero defaults for core withholding/income buckets when absent so rules stay clean
    for key in ("wages_salaries_tips",):
        compiled.facts.setdefault(key, Money(0))

    # Apply manual facts / choices / elections (takes precedence over defaults)
    _apply_scoped_manuals(compiled, model, "federal")
    return compiled
