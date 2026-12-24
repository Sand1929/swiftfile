"""Golden end-to-end TY2025 Federal + California regression scenarios."""

from __future__ import annotations

from datetime import date
from pathlib import Path

import pymupdf

from swiftfile.engine import Money
from swiftfile.export import export_filing_packet
from swiftfile.model import (
    W2,
    Address,
    CapitalAssetLot,
    Dependent,
    Filer,
    FilingStatus,
    Form1099B,
    Form1099DIV,
    Form1099G,
    Form1099INT,
    Form1099NEC,
    Form1099R,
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

ADDR_CA = Address(
    line1="123 Market St", city="San Francisco", state="CA", postal_code="94105"
)
CA_FULL_YEAR = (StateResidency(state="CA", status=ResidencyStatus.FULL_YEAR),)


def _repo() -> TaxPackRepository:
    return TaxPackRepository()


def test_golden_1_single_85k_w2() -> None:
    model = TaxReturnInput(
        tax_year=2025,
        filing_status=FilingStatus.SINGLE,
        address=ADDR_CA,
        state_residencies=CA_FULL_YEAR,
        primary_filer=Filer(
            id="f1",
            first_name="Jane",
            last_name="Doe",
            date_of_birth=date(1990, 5, 10),
            tin=Tin(value="123-45-6789", type=TinType.SSN),
        ),
        w2s=(
            W2(
                id="w1",
                filer_id="f1",
                employer_name="Acme",
                employer_ein="12-3456789",
                box1_wages=dollars("85000"),
                box2_federal_income_tax_withheld=dollars("12000"),
                state_rows=(
                    W2StateRow(
                        state="CA",
                        box16_state_wages=dollars("85000"),
                        box17_state_income_tax=dollars("4500"),
                    ),
                ),
            ),
        ),
        manual_facts={"ca.had_full_year_health_care_coverage": True},
    )
    ev = evaluate_return(model, _repo())
    assert ev.federal.active_form_ids == ("federal.form1040",)
    assert ev.federal.get_semantic("adjusted_gross_income") == Money(85000_00)
    assert ev.federal.get_semantic("taxable_income") == Money(69250_00)
    assert ev.federal.get_semantic("total_tax") == Money(10155_00)
    assert ev.federal.get_semantic("overpaid_amount") == Money(1845_00)

    ca = ev.states["ca"]
    assert ca.active_return_form_id == "ca.form540"
    assert ca.get_semantic("ca_taxable_income") == Money(79294_00)
    assert ca.get_semantic("total_tax") == Money(3661_00)
    assert ca.get_semantic("refund_or_no_amount_due") == Money(839_00)


def test_golden_2_mfj_180k_two_kids_ctc() -> None:
    model = TaxReturnInput(
        tax_year=2025,
        filing_status=FilingStatus.MARRIED_FILING_JOINTLY,
        address=ADDR_CA,
        state_residencies=CA_FULL_YEAR,
        primary_filer=Filer(
            id="f1",
            first_name="Jane",
            last_name="Doe",
            date_of_birth=date(1988, 5, 10),
            tin=Tin(value="123-45-6789", type=TinType.SSN),
        ),
        spouse=Filer(
            id="f2",
            first_name="John",
            last_name="Doe",
            date_of_birth=date(1987, 3, 20),
            tin=Tin(value="987-65-4321", type=TinType.SSN),
        ),
        dependents=(
            Dependent(
                id="d1",
                first_name="Kid1",
                last_name="Doe",
                date_of_birth=date(2016, 4, 1),
                relationship="Child",
                months_lived_with_taxpayer=12,
                tin=Tin(value="111-11-1111", type=TinType.SSN),
            ),
            Dependent(
                id="d2",
                first_name="Kid2",
                last_name="Doe",
                date_of_birth=date(2019, 8, 15),
                relationship="Child",
                months_lived_with_taxpayer=12,
                tin=Tin(value="222-22-2222", type=TinType.SSN),
            ),
        ),
        w2s=(
            W2(
                id="w1",
                filer_id="f1",
                employer_name="Acme",
                employer_ein="12-3456789",
                box1_wages=dollars("100000"),
                box2_federal_income_tax_withheld=dollars("14000"),
                state_rows=(
                    W2StateRow(
                        state="CA",
                        box16_state_wages=dollars("100000"),
                        box17_state_income_tax=dollars("5000"),
                    ),
                ),
            ),
            W2(
                id="w2",
                filer_id="f2",
                employer_name="Beta",
                employer_ein="23-4567890",
                box1_wages=dollars("80000"),
                box2_federal_income_tax_withheld=dollars("10000"),
                state_rows=(
                    W2StateRow(
                        state="CA",
                        box16_state_wages=dollars("80000"),
                        box17_state_income_tax=dollars("4000"),
                    ),
                ),
            ),
        ),
        manual_facts={"ca.had_full_year_health_care_coverage": True},
    )
    ev = evaluate_return(model, _repo())
    assert "federal.schedule8812" in ev.federal.active_form_ids
    assert ev.federal.get_semantic("child_tax_credit_and_credit_for_other_dependents") == Money(
        4400_00
    )
    assert ev.federal.get_semantic("total_tax") == Money(18098_00)
    assert ev.federal.get_semantic("overpaid_amount") == Money(5902_00)

    ca = ev.states["ca"]
    assert ca.get_semantic("total_tax") == Money(7300_00)
    assert ca.get_semantic("refund_or_no_amount_due") == Money(1700_00)


def test_golden_3_high_earner_schedule_b_form8959_niit() -> None:
    model = TaxReturnInput(
        tax_year=2025,
        filing_status=FilingStatus.SINGLE,
        address=ADDR_CA,
        state_residencies=CA_FULL_YEAR,
        primary_filer=Filer(
            id="f1",
            first_name="Alex",
            last_name="Rich",
            date_of_birth=date(1985, 1, 1),
            tin=Tin(value="123-45-6789", type=TinType.SSN),
        ),
        w2s=(
            W2(
                id="w1",
                filer_id="f1",
                employer_name="BigTech",
                employer_ein="12-3456789",
                box1_wages=dollars("250000"),
                box2_federal_income_tax_withheld=dollars("55000"),
                box5_medicare_wages=dollars("250000"),
                box6_medicare_tax_withheld=dollars("4075"),
                state_rows=(
                    W2StateRow(
                        state="CA",
                        box16_state_wages=dollars("250000"),
                        box17_state_income_tax=dollars("20000"),
                    ),
                ),
            ),
        ),
        form1099_ints=(
            Form1099INT(
                id="i1",
                recipient_filer_id="f1",
                payer_name="Bank",
                box1_interest_income=dollars("3000"),
            ),
        ),
        form1099_divs=(
            Form1099DIV(
                id="d1",
                recipient_filer_id="f1",
                payer_name="Broker",
                box1a_ordinary_dividends=dollars("4000"),
                box1b_qualified_dividends=dollars("3000"),
            ),
        ),
        manual_facts={"ca.had_full_year_health_care_coverage": True},
    )
    ev = evaluate_return(model, _repo())
    for form_id in ("federal.scheduleb", "federal.form8959", "federal.form8960", "federal.schedule2"):
        assert form_id in ev.federal.active_form_ids
    # Regular QDCGTW $53,753 + NIIT $266 + Addl Medicare $450 = $54,469
    assert ev.federal.get_semantic("total_tax") == Money(54469_00)
    # Payments $55,000 W-2 + $450 Addl Medicare withholding = $55,450 -> $981 refund
    assert ev.federal.get_semantic("total_payments") == Money(55450_00)
    assert ev.federal.get_semantic("overpaid_amount") == Money(981_00)
    assert ev.states["ca"].get_semantic("total_tax") == Money(19668_00)


def test_golden_4_hoh_with_child() -> None:
    model = TaxReturnInput(
        tax_year=2025,
        filing_status=FilingStatus.HEAD_OF_HOUSEHOLD,
        address=ADDR_CA,
        state_residencies=CA_FULL_YEAR,
        primary_filer=Filer(
            id="f1",
            first_name="Pat",
            last_name="Lee",
            date_of_birth=date(1992, 6, 1),
            tin=Tin(value="123-45-6789", type=TinType.SSN),
        ),
        dependents=(
            Dependent(
                id="d1",
                first_name="Sam",
                last_name="Lee",
                date_of_birth=date(2017, 5, 1),
                relationship="Child",
                months_lived_with_taxpayer=12,
                tin=Tin(value="333-33-3333", type=TinType.SSN),
            ),
        ),
        w2s=(
            W2(
                id="w1",
                filer_id="f1",
                employer_name="Co",
                employer_ein="12-3456789",
                box1_wages=dollars("65000"),
                box2_federal_income_tax_withheld=dollars("5000"),
                state_rows=(
                    W2StateRow(
                        state="CA",
                        box16_state_wages=dollars("65000"),
                        box17_state_income_tax=dollars("1500"),
                    ),
                ),
            ),
        ),
        manual_facts={"ca.had_full_year_health_care_coverage": True},
    )
    ev = evaluate_return(model, _repo())
    assert "federal.schedule8812" in ev.federal.active_form_ids
    assert ev.federal.get_semantic("child_tax_credit_and_credit_for_other_dependents") == Money(
        2200_00
    )
    assert ev.federal.get_semantic("total_tax") == Money(2425_00)
    assert "ca.form3532" in ev.states["ca"].active_form_ids
    assert ev.states["ca"].get_semantic("total_tax") == Money(244_00)


def test_golden_5_senior_obbba_6000_deduction() -> None:
    model = TaxReturnInput(
        tax_year=2025,
        filing_status=FilingStatus.SINGLE,
        address=ADDR_CA,
        state_residencies=CA_FULL_YEAR,
        primary_filer=Filer(
            id="f1",
            first_name="Grace",
            last_name="Wu",
            date_of_birth=date(1958, 4, 10),
            tin=Tin(value="123-45-6789", type=TinType.SSN),
        ),
        w2s=(
            W2(
                id="w1",
                filer_id="f1",
                employer_name="Co",
                employer_ein="12-3456789",
                box1_wages=dollars("55000"),
                box2_federal_income_tax_withheld=dollars("5000"),
                state_rows=(
                    W2StateRow(
                        state="CA",
                        box16_state_wages=dollars("55000"),
                        box17_state_income_tax=dollars("2000"),
                    ),
                ),
            ),
        ),
        manual_facts={"ca.had_full_year_health_care_coverage": True},
    )
    ev = evaluate_return(model, _repo())
    assert "federal.schedule1a" in ev.federal.active_form_ids
    # $55,000 - $17,750 (age 65+ std ded) - $6,000 (OBBBA senior deduction) = $31,250
    assert ev.federal.get_semantic("taxable_income") == Money(31250_00)
    assert ev.federal.get_semantic("total_tax") == Money(3515_00)
    assert ev.states["ca"].get_semantic("total_tax") == Money(1187_00)


def test_golden_6_dependent_student_low_income() -> None:
    model = TaxReturnInput(
        tax_year=2025,
        filing_status=FilingStatus.SINGLE,
        address=ADDR_CA,
        state_residencies=CA_FULL_YEAR,
        primary_filer=Filer(
            id="f1",
            first_name="Tim",
            last_name="Jr",
            date_of_birth=date(2005, 9, 1),
            tin=Tin(value="123-45-6789", type=TinType.SSN),
            can_be_claimed_as_dependent=True,
        ),
        w2s=(
            W2(
                id="w1",
                filer_id="f1",
                employer_name="Cafe",
                employer_ein="12-3456789",
                box1_wages=dollars("10000"),
                box2_federal_income_tax_withheld=dollars("800"),
                state_rows=(
                    W2StateRow(
                        state="CA",
                        box16_state_wages=dollars("10000"),
                        box17_state_income_tax=dollars("200"),
                    ),
                ),
            ),
        ),
        manual_facts={"ca.had_full_year_health_care_coverage": True},
    )
    ev = evaluate_return(model, _repo())
    assert ev.federal.filing_decision is not None
    assert ev.federal.filing_decision.outcome == "not_required"
    assert ev.federal.get_semantic("taxable_income") == Money(0)
    assert ev.federal.get_semantic("overpaid_amount") == Money(800_00)
    assert any(d.code == "federal_refund_filing_recommended" for d in ev.diagnostics)

    # CA dependent std ded = min($5,706, $10,000 + $450) = $5,706 -> TI = $4,294 -> 1% tax = $43
    ca = ev.states["ca"]
    assert ca.get_semantic("ca_taxable_income") == Money(4294_00)
    assert ca.get_semantic("total_tax") == Money(43_00)
    assert ca.get_semantic("refund_or_no_amount_due") == Money(157_00)


def test_golden_7_balance_due_and_8_ca_part_year_540nr() -> None:
    owe_model = TaxReturnInput(
        tax_year=2025,
        filing_status=FilingStatus.SINGLE,
        address=ADDR_CA,
        state_residencies=CA_FULL_YEAR,
        primary_filer=Filer(
            id="f1",
            first_name="Bob",
            last_name="Owe",
            date_of_birth=date(1988, 2, 2),
            tin=Tin(value="123-45-6789", type=TinType.SSN),
        ),
        w2s=(
            W2(
                id="w1",
                filer_id="f1",
                employer_name="Co",
                employer_ein="12-3456789",
                box1_wages=dollars("120000"),
                box2_federal_income_tax_withheld=dollars("5000"),
                state_rows=(
                    W2StateRow(
                        state="CA",
                        box16_state_wages=dollars("120000"),
                        box17_state_income_tax=dollars("1000"),
                    ),
                ),
            ),
        ),
        manual_facts={"ca.had_full_year_health_care_coverage": True},
    )
    ev_owe = evaluate_return(owe_model, _repo())
    assert ev_owe.federal.get_semantic("amount_you_owe") == Money(12867_00)
    assert ev_owe.states["ca"].get_semantic("amount_you_owe") == Money(5915_00)

    # Part-year CA resident ($100k worldwide, $50k CA-sourced) -> Form 540NR + Schedule CA (540NR)
    nr_model = TaxReturnInput(
        tax_year=2025,
        filing_status=FilingStatus.SINGLE,
        address=ADDR_CA,
        state_residencies=(StateResidency(state="CA", status=ResidencyStatus.PART_YEAR),),
        primary_filer=Filer(
            id="f1",
            first_name="Maya",
            last_name="Move",
            date_of_birth=date(1993, 7, 7),
            tin=Tin(value="123-45-6789", type=TinType.SSN),
        ),
        w2s=(
            W2(
                id="w1",
                filer_id="f1",
                employer_name="Co",
                employer_ein="12-3456789",
                box1_wages=dollars("100000"),
                box2_federal_income_tax_withheld=dollars("16000"),
                state_rows=(
                    W2StateRow(
                        state="CA",
                        box16_state_wages=dollars("50000"),
                        box17_state_income_tax=dollars("2500"),
                    ),
                ),
            ),
        ),
        manual_facts={"ca.had_full_year_health_care_coverage": True},
    )
    ev_nr = evaluate_return(nr_model, _repo())
    ca_nr = ev_nr.states["ca"]
    assert ca_nr.active_return_form_id == "ca.form540nr"
    assert "ca.scheduleca540nr" in ca_nr.active_form_ids
    assert ca_nr.filing_decision is not None
    assert ca_nr.filing_decision.outcome == "must_file"
    assert ca_nr.get_semantic("ca.form540nr.total_tax") == Money(2526_00)
    assert ca_nr.get_semantic("ca.form540nr.total_payments") == Money(2500_00)
    assert ca_nr.get_semantic("ca.form540nr.amount_you_owe") == Money(26_00)


def test_golden_9_1099g_1099nec_1099b_1099r_and_pdf_checkboxes(tmp_path: Path) -> None:
    f1 = Filer(
        id="f1",
        first_name="Jane",
        last_name="Doe",
        date_of_birth=date(1990, 5, 10),
        tin=Tin(value="123-45-6789", type=TinType.SSN),
    )

    # 1099-G Unemployment + 1099-INT Box 3 US Treasury: taxed federally, subtracted on CA Schedule CA
    ev_unemp = evaluate_return(
        TaxReturnInput(
            tax_year=2025,
            filing_status=FilingStatus.SINGLE,
            address=ADDR_CA,
            state_residencies=CA_FULL_YEAR,
            primary_filer=f1,
            w2s=(
                W2(
                    id="w1",
                    filer_id="f1",
                    employer_name="Co",
                    employer_ein="12-3456789",
                    box1_wages=dollars("40000"),
                ),
            ),
            form1099_gs=(
                Form1099G(
                    id="g1",
                    recipient_filer_id="f1",
                    payer_name="CA EDD",
                    box1_unemployment_compensation=dollars("12000"),
                ),
            ),
            form1099_ints=(
                Form1099INT(
                    id="i1",
                    recipient_filer_id="f1",
                    payer_name="TreasuryDirect",
                    box3_us_savings_bonds_interest=dollars("500"),
                ),
            ),
            manual_facts={"ca.had_full_year_health_care_coverage": True},
        ),
        _repo(),
    )
    assert ev_unemp.federal.get_semantic("adjusted_gross_income") == Money(52500_00)
    assert "ca.scheduleca540" in ev_unemp.states["ca"].active_form_ids
    assert ev_unemp.states["ca"].get_semantic("ca_adjusted_gross_income") == Money(40000_00)

    # 1099-NEC Self-Employment ($40k) -> auto-chains Schedule C -> SE -> Schedule 1 & 2
    ev_nec = evaluate_return(
        TaxReturnInput(
            tax_year=2025,
            filing_status=FilingStatus.SINGLE,
            address=ADDR_CA,
            primary_filer=f1,
            form1099_necs=(
                Form1099NEC(
                    id="n1",
                    recipient_filer_id="f1",
                    payer_name="Client LLC",
                    box1_nonemployee_compensation=dollars("40000"),
                ),
            ),
        ),
        _repo(),
    )
    for fid in ("federal.schedulec", "federal.schedulese", "federal.schedule1", "federal.schedule2"):
        assert fid in ev_nec.federal.active_form_ids
    assert ev_nec.federal.get_semantic("adjusted_gross_income") == Money(37174_09)

    # 1099-B LTCG ($50k W-2 + $10k LTCG) -> Schedule D + 0% preferential LTCG bracket
    ev_cap = evaluate_return(
        TaxReturnInput(
            tax_year=2025,
            filing_status=FilingStatus.SINGLE,
            address=ADDR_CA,
            primary_filer=f1,
            w2s=(
                W2(
                    id="w1",
                    filer_id="f1",
                    employer_name="Co",
                    employer_ein="12-3456789",
                    box1_wages=dollars("50000"),
                ),
            ),
            form1099_bs=(
                Form1099B(
                    id="b1",
                    recipient_filer_id="f1",
                    broker_name="Fidelity",
                    lots=(
                        CapitalAssetLot(
                            description="100 VTI",
                            date_acquired=date(2020, 1, 1),
                            date_sold=date(2025, 6, 1),
                            proceeds=dollars("30000"),
                            cost_basis=dollars("20000"),
                            term="long",
                            basis_reported_to_irs=True,
                        ),
                    ),
                ),
            ),
        ),
        _repo(),
    )
    assert "federal.scheduled" in ev_cap.federal.active_form_ids
    assert ev_cap.federal.get_semantic("capital_gain_or_loss") == Money(10000_00)
    assert ev_cap.federal.get_semantic("total_tax") == Money(3875_00)

    # 1099-R IRA distribution ($20k taxable) -> flows to Form 1040 Line 4a/4b & AGI
    ev_ira = evaluate_return(
        TaxReturnInput(
            tax_year=2025,
            filing_status=FilingStatus.SINGLE,
            address=ADDR_CA,
            primary_filer=f1,
            w2s=(
                W2(
                    id="w1",
                    filer_id="f1",
                    employer_name="Co",
                    employer_ein="12-3456789",
                    box1_wages=dollars("50000"),
                ),
            ),
            form1099_rs=(
                Form1099R(
                    id="r1",
                    recipient_filer_id="f1",
                    payer_name="Vanguard",
                    box1_gross_distribution=dollars("20000"),
                    box2a_taxable_amount=dollars("20000"),
                    ira_sep_simple=True,
                ),
            ),
            manual_choices={"federal.digital_assets_indicator": "no"},
        ),
        _repo(),
    )
    assert ev_ira.federal.get_semantic("adjusted_gross_income") == Money(70000_00)

    # PDF checkbox regression: ONLY the selected choice option ("Single" + "Crypto: No") is checked!
    pkt = export_filing_packet(ev_ira.packs["federal"], ev_ira.federal, tmp_path / "pdf_chk")
    with pymupdf.open(pkt.individual_forms[0].pdf_path) as doc:  # type: ignore[no-untyped-call]
        checked = [
            (w.field_name, w.field_value)
            for w in doc[0].widgets()
            if w.field_type_string in {"CheckBox", "RadioButton"}
            and w.field_value not in (None, "", "Off")
        ]
    assert len(checked) == 2
    assert ("federal.source_documents.f1040.page_1.field_35", "Yes") in checked
    assert ("federal.source_documents.f1040.page_1.field_45", "Yes") in checked
