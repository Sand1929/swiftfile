import pytest

from swiftfile.flow import FlowValidationError, next_screen, validate_flow
from swiftfile.flow.graph import FlowGraph, ScreenId, ScreenType
from swiftfile.flow.screens.intake import INTAKE_FLOW
from swiftfile.flow.builder import screen
from swiftfile.model.facts import Fact, FactId, FactStore


def test_intake_flow_validates() -> None:
    validate_flow(INTAKE_FLOW)


def test_next_screen_uses_first_matching_fact_route() -> None:
    facts = FactStore((Fact(id=FactId("has_w2_income"), value=True),))

    assert next_screen(INTAKE_FLOW, ScreenId("filing_status"), facts) == ScreenId("w2_intro")


def test_next_screen_uses_default_route() -> None:
    facts = FactStore((Fact(id=FactId("has_w2_income"), value=False),))

    assert next_screen(INTAKE_FLOW, ScreenId("filing_status"), facts) == ScreenId("review")


def test_missing_route_target_fails_validation() -> None:
    graph = FlowGraph(
        screens=(
            screen("start", section="test").route("missing").build(),
        ),
        start_at=ScreenId("start"),
    )

    with pytest.raises(FlowValidationError):
        validate_flow(graph)


def test_knockout_screens_must_be_terminal() -> None:
    graph = FlowGraph(
        screens=(
            screen("start", section="test").route("stop").build(),
            screen("stop", section="test", screen_type=ScreenType.KNOCKOUT).route("start").build(),
        ),
        start_at=ScreenId("start"),
    )

    with pytest.raises(FlowValidationError):
        validate_flow(graph)
