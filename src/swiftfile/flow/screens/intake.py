"""Minimal starter intake flow."""

from swiftfile.flow import FlowGraph, ScreenId, ScreenType, screen

INTAKE_SCREENS = (
    screen("welcome", section="intake")
    .route("filing_status")
    .build(),
    screen("filing_status", section="intake")
    .writes("filing_status")
    .complete_when("filing_status_complete")
    .route("w2_intro", when="has_w2_income")
    .route("review")
    .build(),
    screen("w2_intro", section="income")
    .reads("has_w2_income")
    .route("review")
    .build(),
    screen("review", section="review", screen_type=ScreenType.SUMMARY)
    .route("done")
    .build(),
    screen("done", section="review", screen_type=ScreenType.KNOCKOUT).build(),
)

INTAKE_FLOW = FlowGraph(screens=INTAKE_SCREENS, start_at=ScreenId("welcome"))
