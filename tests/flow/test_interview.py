"""Tests for TurboTax-style interview prompt enrichment and smart suppression."""

from __future__ import annotations

from datetime import date

from swiftfile.flow.interview import enrich_prompts
from swiftfile.model import (
    W2,
    Address,
    Filer,
    FilingStatus,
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


def _single_w2_model(*, withheld_dollars: str = "12000") -> TaxReturnInput:
    return TaxReturnInput(
        tax_year=2025,
        filing_status=FilingStatus.SINGLE,
        primary_filer=Filer(
            id="f1",
            first_name="Jane",
            last_name="Doe",
            date_of_birth=date(1990, 5, 10),
            tin=Tin(value="123-45-6789", type=TinType.SSN),
        ),
        address=Address(
            line1="123 Market St", city="San Francisco", state="CA", postal_code="94105"
        ),
        state_residencies=(StateResidency(state="CA", status=ResidencyStatus.FULL_YEAR),),
        w2s=(
            W2(
                id="w2_1",
                filer_id="f1",
                employer_name="Acme",
                employer_ein="12-3456789",
                box1_wages=dollars("85000"),
                box2_federal_income_tax_withheld=dollars(withheld_dollars),
                state_rows=(
                    W2StateRow(
                        state="CA",
                        box16_state_wages=dollars("85000"),
                        box17_state_income_tax=dollars("4500"),
                    ),
                ),
            ),
        ),
    )


def test_interview_enrichment_tiers_and_plain_english() -> None:
    repo = TaxPackRepository()
    model = _single_w2_model(withheld_dollars="12000")  # refund > 0
    ev = evaluate_return(model, repo)

    # Committed TaxPacks ship SHA-256-verified interview.json metadata!
    fed_pack = ev.packs["federal"]
    ca_pack = ev.packs["ca"]
    assert fed_pack.interview is not None
    assert ca_pack.interview is not None
    assert len(fed_pack.interview.fields) > 1500
    assert len(ca_pack.interview.fields) > 3500

    fed = enrich_prompts(model, ev.federal, taxpack=fed_pack)
    ca = enrich_prompts(model, ev.states["ca"], taxpack=ca_pack)

    fed_by_id = {p.id: p for p in fed}
    ca_by_id = {p.id: p for p in ca}

    # Core questions get plain-English wording, where_to_find, & pill controls from TaxPack interview.json
    assert fed_by_id["digital_assets_indicator"].tier == "core"
    assert "cryptocurrency" in fed_by_id["digital_assets_indicator"].question.lower()
    assert fed_by_id["digital_assets_indicator"].control == "yes_no_pills"
    assert fed_by_id["digital_assets_indicator"].where_to_find is not None

    # With a refund, direct deposit is surfaced as core
    assert "direct_deposit_routing_number" in fed_by_id

    # Dependent-only & combat-zone follow-ups are suppressed for a single filer with 0 dependents
    assert "child_dividends_included_in_line_3a_indicator" not in fed_by_id
    assert "combat_zone_name" not in fed_by_id
    assert "third_party_designee_name" not in fed_by_id

    # Verify inactive Schedule 2 prompts do NOT leak via filing-requirements.py
    assert "golden_parachute_payments_tax" not in fed_by_id
    assert "additional_tax_archer_msa_distributions" not in fed_by_id
    assert not any(p.topic_id.startswith("schedule:") for p in fed if p.tier == "common")
    assert not any(p.topic_id.startswith("schedule:") for p in ca if p.tier == "common")

    # CA voluntary contributions are grouped under ca_contributions (not cluttering core)
    assert ca_by_id["had_full_year_health_care_coverage"].tier == "core"
    assert ca_by_id["had_full_year_health_care_coverage"].where_to_find is not None
    contrib_prompts = [p for p in ca if p.topic_id == "ca_contributions"]
    assert len(contrib_prompts) >= 10
    assert all(p.tier == "common" for p in contrib_prompts)


def test_direct_deposit_suppressed_when_owing_tax() -> None:
    repo = TaxPackRepository()
    model = _single_w2_model(withheld_dollars="1000")  # owes federal tax (no refund)
    ev = evaluate_return(model, repo)

    fed_ids = {p.id for p in enrich_prompts(model, ev.federal, taxpack=ev.packs["federal"])}
    assert "direct_deposit_routing_number" not in fed_ids
    assert "direct_deposit_account_number" not in fed_ids
    assert "amount_applied_to_estimated_tax" not in fed_ids
