"""End-to-end tests covering Compiler -> TaxPack Engine -> PDF Export -> Portal Guide -> RPC."""

from __future__ import annotations

from datetime import date
from pathlib import Path

import pymupdf

from swiftfile.engine import Money
from swiftfile.export import (
    build_portal_filing_guide,
    export_filing_packet,
    render_portal_guide_html,
)
from swiftfile.model import (
    W2,
    Address,
    Box12Entry,
    Filer,
    FilingStatus,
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
from swiftfile.rpc import SwiftFileRpcServer
from swiftfile.taxpack import TaxPackRepository
from tests.taxpack.test_loader import create_synthetic_taxpack


def _sample_return() -> TaxReturnInput:
    return TaxReturnInput(
        tax_year=2025,
        filing_status=FilingStatus.SINGLE,
        primary_filer=Filer(
            id="filer_1",
            first_name="Jane",
            middle_initial="A",
            last_name="Doe",
            date_of_birth=date(1990, 5, 10),
            tin=Tin(value="123-45-6789", type=TinType.SSN),
        ),
        address=Address(
            line1="123 Market St",
            line2="Apt 4B",
            city="San Francisco",
            state="CA",
            postal_code="94105",
        ),
        state_residencies=(StateResidency(state="CA", status=ResidencyStatus.FULL_YEAR),),
        w2s=(
            W2(
                id="w2_1",
                filer_id="filer_1",
                employer_name="Acme Corp",
                employer_ein="12-3456789",
                box1_wages=dollars("85000"),
                box2_federal_income_tax_withheld=dollars("12000"),
                box12_items=(Box12Entry(code="W", amount=dollars("1000")),),
                state_rows=(
                    W2StateRow(
                        state="CA",
                        box16_state_wages=dollars("85000"),
                        box17_state_income_tax=dollars("4500"),
                    ),
                ),
            ),
        ),
        form1099_ints=(
            Form1099INT(
                id="int_1",
                recipient_filer_id="filer_1",
                payer_name="TreasuryDirect",
                box1_interest_income=dollars("0"),
                box3_us_savings_bonds_interest=dollars("500"),
            ),
        ),
        manual_facts={"ca.had_full_year_health_care_coverage": True},
    )


def test_synthetic_end_to_end_pdf_portal_and_rpc(tmp_path: Path) -> None:
    """Self-contained end-to-end test using a synthetic TaxPack (runs in every environment)."""
    packs_root = tmp_path / "packs"
    create_synthetic_taxpack(packs_root, jurisdiction="federal", tax_year=2025)
    repo = TaxPackRepository(packs_root)

    model = TaxReturnInput(
        tax_year=2025,
        filing_status=FilingStatus.SINGLE,
        primary_filer=Filer(
            id="filer_1",
            first_name="Jane",
            last_name="Doe",
            date_of_birth=date(1990, 5, 10),
            tin=Tin(value="123-45-6789", type=TinType.SSN),
        ),
        address=Address(line1="123 Main St", city="Austin", state="TX", postal_code="78701"),
        w2s=(
            W2(
                id="w2_1",
                filer_id="filer_1",
                employer_name="Acme Corp",
                employer_ein="12-3456789",
                box1_wages=dollars("85000"),
                box2_federal_income_tax_withheld=dollars("12000"),
            ),
        ),
    )

    ev = evaluate_return(model, repo)
    assert not ev.has_blocking_errors
    assert ev.federal.get_semantic("total_tax") == Money(10000_00)

    # Export filled PDF and verify AcroForm widgets round-trip
    out_dir = tmp_path / "export"
    packet = export_filing_packet(ev.packs["federal"], ev.federal, out_dir)
    assert packet.combined_pdf_path.is_file()
    assert packet.individual_forms[0].populated_widgets == 3

    with pymupdf.open(packet.individual_forms[0].pdf_path) as doc:  # type: ignore[no-untyped-call]
        page = doc[0]
        values = {w.field_name: w.field_value for w in page.widgets()}
    assert values["f1_wages"] == "85,000"
    assert values["f1_tax"] == "10,000"
    assert values["c1_single"] == "Yes"

    # Portal Copy-Paste Companion
    guide = build_portal_filing_guide(ev.packs["federal"], ev.federal)
    html_out = render_portal_guide_html(guide)
    assert "IRS Free File Fillable Forms" in html_out
    assert "85,000" in html_out
    assert "10,000" in html_out

    # JSON-RPC sidecar flow
    rpc = SwiftFileRpcServer(repo)
    info = rpc.handle_request({"jsonrpc": "2.0", "id": 1, "method": "system.info"})
    assert info["result"]["available_packs"] == [{"jurisdiction": "federal", "tax_year": 2025}]

    eval_resp = rpc.handle_request(
        {
            "jsonrpc": "2.0",
            "id": 2,
            "method": "return.evaluate",
            "params": {"return_input": model.model_dump(mode="json")},
        }
    )
    assert eval_resp["result"]["federal"]["semantic_values"]["total_tax"]["cents"] == 10000_00

    explain_resp = rpc.handle_request(
        {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "eval.explain_field",
            "params": {
                "jurisdiction": "federal",
                "field_id": "federal.doc.page_1.field_1",
            },
        }
    )
    contribs = explain_resp["result"]["source_contributions"]
    assert any("Acme Corp" in c["label"] for c in contribs)


def test_real_ty2025_federal_and_ca_end_to_end_with_pdf_export(tmp_path: Path) -> None:
    """Full end-to-end verification on committed TY2025 Federal (34 forms) + CA (45 forms) TaxPacks."""
    repo = TaxPackRepository()
    model = _sample_return()

    ev = evaluate_return(model, repo)
    assert not ev.has_blocking_errors

    # Federal: $85,000 wages + $500 US Treasury interest = $85,500 AGI
    # Single TY2025 std ded $15,750 -> $69,750 taxable income
    assert ev.federal.filing_decision is not None
    assert ev.federal.filing_decision.outcome == "must_file"
    assert ev.federal.get_semantic("adjusted_gross_income") == Money(85500_00)
    assert ev.federal.get_semantic("taxable_income") == Money(69750_00)
    fed_total_tax = ev.federal.get_semantic("total_tax")
    assert isinstance(fed_total_tax, Money) and fed_total_tax.to_int_cents() > 10000_00

    # California: bridged Federal AGI ($85,500) -> CA Form 540
    assert "ca" in ev.states
    ca = ev.states["ca"]
    assert ca.active_return_form_id == "ca.form540"
    assert ca.filing_decision is not None
    assert ca.filing_decision.outcome == "must_file"
    assert ca.get_semantic("ca_adjusted_gross_income") == Money(85500_00)
    ca_total_tax = ca.get_semantic("total_tax")
    assert isinstance(ca_total_tax, Money) and ca_total_tax.to_int_cents() > 3500_00

    # Smart warnings fire for W-2 Box 12 W and 1099-INT Box 3 US Treasury interest
    diag_codes = {d.code for d in ev.diagnostics}
    assert "hsa_w2_box12_w_missing_8889" in diag_codes
    assert "ca_us_treasury_interest_subtraction" in diag_codes

    # Export real IRS Form 1040 + CA Form 540 PDFs and verify populated widgets
    fed_packet = export_filing_packet(ev.packs["federal"], ev.federal, tmp_path / "fed_out")
    ca_packet = export_filing_packet(ev.packs["ca"], ca, tmp_path / "ca_out")
    assert fed_packet.combined_pdf_path.is_file()
    assert ca_packet.combined_pdf_path.is_file()
    assert fed_packet.individual_forms[0].populated_widgets >= 15
    assert ca_packet.individual_forms[0].populated_widgets >= 15
    assert not fed_packet.individual_forms[0].skipped_widgets
    assert not ca_packet.individual_forms[0].skipped_widgets

    # Verify actual text written into IRS f1040.pdf widgets (Page 1 & Page 2)
    f1040_pdf = fed_packet.individual_forms[0].pdf_path
    with pymupdf.open(f1040_pdf) as doc:  # type: ignore[no-untyped-call]
        all_vals: list[str] = []
        for page_idx in range(len(doc)):
            page = doc[page_idx]
            all_vals.extend(str(w.field_value) for w in page.widgets() if w.field_value)
    assert "Jane" in all_vals
    assert "Doe" in all_vals
    assert "85,000" in all_vals
    assert "85,500" in all_vals
    assert "69,750" in all_vals

    # Verify Portal Filing Guides for both IRS FFFF and CA CalFile
    fed_guide_html = render_portal_guide_html(
        build_portal_filing_guide(ev.packs["federal"], ev.federal)
    )
    ca_guide_html = render_portal_guide_html(build_portal_filing_guide(ev.packs["ca"], ca))
    assert "IRS Free File Fillable Forms" in fed_guide_html
    assert "California FTB CalFile" in ca_guide_html
    assert "69,750" in fed_guide_html
    assert "85,500" in ca_guide_html
