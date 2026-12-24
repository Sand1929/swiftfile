"""End-to-end multi-jurisdiction routing, evaluation, and PDF export tests.

Dynamically discovers all installed TaxPacks via `TaxPackRepository().available_packs()` so
any newly added state or tax year is automatically exercised end-to-end.
"""

from __future__ import annotations

from datetime import date
from pathlib import Path

import pymupdf
import pytest

from swiftfile.engine.money import Money
from swiftfile.export import export_filing_packet
from swiftfile.model import (
    W2,
    Address,
    Filer,
    FilingStatus,
    Form1099DIV,
    Form1099INT,
    ResidencyStatus,
    StateResidency,
    TaxReturnInput,
    Tin,
    TinType,
    W2StateRow,
    dollars,
)
from swiftfile.pipeline import evaluate_return
from swiftfile.taxpack import TaxPackRepository


def _repo() -> TaxPackRepository:
    return TaxPackRepository()


def _discovered_jurisdictions(tax_year: int = 2025) -> list[str]:
    return sorted(jur for jur, year in _repo().available_packs() if year == tax_year)


def _discovered_states(tax_year: int = 2025) -> list[str]:
    return [jur for jur in _discovered_jurisdictions(tax_year) if jur != "federal"]


def _base_filer() -> Filer:
    return Filer(
        id="f1",
        first_name="Alex",
        middle_initial="M",
        last_name="Taylor",
        date_of_birth=date(1988, 4, 15),
        tin=Tin(value="123-45-6789", type=TinType.SSN),
        occupation="Engineer",
    )


@pytest.mark.parametrize(
    ("state", "status", "expected_form"),
    [
        ("CA", ResidencyStatus.FULL_YEAR, "ca.form540"),
        ("CA", ResidencyStatus.PART_YEAR, "ca.form540nr"),
        ("CA", ResidencyStatus.NONRESIDENT, "ca.form540nr"),
        ("MA", ResidencyStatus.FULL_YEAR, "ma.form1"),
        ("MA", ResidencyStatus.PART_YEAR, "ma.form1nrpy"),
        ("MA", ResidencyStatus.NONRESIDENT, "ma.form1nrpy"),
        ("MD", ResidencyStatus.FULL_YEAR, "md.form502"),
        ("MD", ResidencyStatus.PART_YEAR, "md.form502"),
        ("MD", ResidencyStatus.NONRESIDENT, "md.form505"),
        ("NY", ResidencyStatus.FULL_YEAR, "ny.formit201"),
        ("NY", ResidencyStatus.PART_YEAR, "ny.formit203"),
        ("NY", ResidencyStatus.NONRESIDENT, "ny.formit203"),
        ("VA", ResidencyStatus.FULL_YEAR, "va.form760"),
        ("VA", ResidencyStatus.PART_YEAR, "va.form760py"),
        ("VA", ResidencyStatus.NONRESIDENT, "va.form763"),
    ],
)
def test_generic_filing_requirements_return_routing(
    state: str,
    status: ResidencyStatus,
    expected_form: str,
) -> None:
    """Verify `select_return_form()` routes resident/part-year/nonresident forms via `filing-requirements.py`."""
    repo = _repo()
    model = TaxReturnInput(
        tax_year=2025,
        filing_status=FilingStatus.SINGLE,
        primary_filer=_base_filer(),
        address=Address(
            line1="100 Main St",
            city="Austin",
            state="TX",
            postal_code="78701",
        ),
        state_residencies=(StateResidency(state=state, status=status),),
        w2s=(
            W2(
                id="w1",
                filer_id="f1",
                employer_name="Acme Corp",
                employer_ein="12-3456789",
                box1_wages=dollars("85000"),
                box2_federal_income_tax_withheld=dollars("14000"),
                box3_social_security_wages=dollars("85000"),
                box4_social_security_tax_withheld=dollars("5270"),
                box5_medicare_wages=dollars("85000"),
                box6_medicare_tax_withheld=dollars("1232.50"),
                state_rows=(
                    W2StateRow(
                        state=state,
                        box16_state_wages=dollars("40000"),
                        box17_state_income_tax=dollars("2000"),
                    ),
                ),
            ),
        ),
    )
    ev = evaluate_return(model, repo)
    st_res = ev.states[state.lower()]
    assert st_res.active_return_form_id == expected_form
    assert st_res.filing_decision is not None
    assert st_res.filing_decision.outcome == "must_file"


def test_low_income_nonresident_routes_via_threshold_probe() -> None:
    """Low-income ($3k) nonresident refund filers still route to nonresident forms via decision probe."""
    repo = _repo()
    for state, expected_form in (
        ("CA", "ca.form540nr"),
        ("MA", "ma.form1nrpy"),
        ("MD", "md.form505"),
        ("NY", "ny.formit203"),
        ("VA", "va.form763"),
    ):
        model = TaxReturnInput(
            tax_year=2025,
            filing_status=FilingStatus.SINGLE,
            primary_filer=_base_filer(),
            address=Address(line1="100 Main St", city="Austin", state="TX", postal_code="78701"),
            state_residencies=(StateResidency(state=state, status=ResidencyStatus.NONRESIDENT),),
            w2s=(
                W2(
                    id="w1",
                    filer_id="f1",
                    employer_name="Acme Corp",
                    employer_ein="12-3456789",
                    box1_wages=dollars("3000"),
                    box2_federal_income_tax_withheld=dollars("300"),
                    state_rows=(
                        W2StateRow(
                            state=state,
                            box16_state_wages=dollars("3000"),
                            box17_state_income_tax=dollars("150"),
                        ),
                    ),
                ),
            ),
        )
        ev = evaluate_return(model, repo)
        assert ev.states[state.lower()].active_return_form_id == expected_form


def test_all_installed_jurisdictions_evaluate_and_export_pdf_e2e(tmp_path: Path) -> None:
    """Full end-to-end evaluation + flattened Filing Packet PDF export for every installed TaxPack."""
    repo = _repo()
    jurisdictions = _discovered_jurisdictions(2025)
    state_codes = tuple(jur.upper() for jur in _discovered_states(2025))
    assert "federal" in jurisdictions
    assert state_codes

    model = TaxReturnInput(
        tax_year=2025,
        filing_status=FilingStatus.SINGLE,
        primary_filer=_base_filer(),
        address=Address(
            line1="100 Main St",
            city="Boston",
            state="MA",
            postal_code="02108",
        ),
        state_residencies=tuple(
            StateResidency(state=s, status=ResidencyStatus.FULL_YEAR) for s in state_codes
        ),
        w2s=(
            W2(
                id="w1",
                filer_id="f1",
                employer_name="Acme Corp",
                employer_ein="12-3456789",
                box1_wages=dollars("90000"),
                box2_federal_income_tax_withheld=dollars("15000"),
                box3_social_security_wages=dollars("90000"),
                box4_social_security_tax_withheld=dollars("5580"),
                box5_medicare_wages=dollars("90000"),
                box6_medicare_tax_withheld=dollars("1305"),
                state_rows=tuple(
                    W2StateRow(
                        state=s,
                        box16_state_wages=dollars("90000"),
                        box17_state_income_tax=dollars("4500"),
                    )
                    for s in state_codes
                ),
            ),
        ),
        form1099_ints=(
            Form1099INT(
                id="i1",
                recipient_filer_id="f1",
                payer_name="Ally Bank",
                box1_interest_income=dollars("1200"),
                box3_us_savings_bonds_interest=dollars("800"),
            ),
        ),
        form1099_divs=(
            Form1099DIV(
                id="d1",
                recipient_filer_id="f1",
                payer_name="Vanguard",
                box1a_ordinary_dividends=dollars("2500"),
                box1b_qualified_dividends=dollars("2000"),
            ),
        ),
        manual_facts={
            "ca.had_full_year_health_care_coverage": True,
            "md.physical_address_county": "Montgomery County",
        },
        manual_choices={"federal.digital_assets_indicator": "no"},
    )

    ev = evaluate_return(model, repo)

    # Federal: $90,000 wages + $2,000 interest + $2,500 dividends = $94,500 AGI
    assert ev.federal.get_semantic("adjusted_gross_income") == Money(94500_00)
    fed_tax = ev.federal.get_semantic("total_tax")
    assert isinstance(fed_tax, Money) and fed_tax > Money(10000_00)

    # Verify every installed jurisdiction evaluates cleanly & exports a flattened PDF packet
    for jur in jurisdictions:
        res = ev.federal if jur == "federal" else ev.states[jur]
        assert res.filing_decision is not None
        assert res.filing_decision.outcome == "must_file"

        packet = export_filing_packet(ev.packs[jur], res, tmp_path / jur)
        assert packet.combined_pdf_path.is_file()
        assert len(packet.individual_forms) >= 1
        primary_pdf = packet.individual_forms[0]
        assert primary_pdf.populated_widgets >= 12
        assert not primary_pdf.skipped_widgets
        with pymupdf.open(packet.combined_pdf_path) as combined:  # type: ignore[no-untyped-call]
            assert len(combined) >= 1
            live_widgets = sum(len(list(combined[i].widgets() or ())) for i in range(len(combined)))
            assert live_widgets == 0
