"""Typed user-flow graph models."""

from enum import StrEnum
from typing import NewType

from swiftfile.model.base import SwiftFileModel
from swiftfile.model.facts import FactId

ScreenId = NewType("ScreenId", str)


class ScreenType(StrEnum):
    SCREEN = "screen"
    KNOCKOUT = "knockout"
    SUMMARY = "summary"


class Route(SwiftFileModel):
    """A conditional transition to another screen.

    `when=None` is the default route and should normally be last.
    Non-default routes should reference named facts rather than embedding tax law
    directly in the flow graph.
    """

    to: ScreenId
    when: FactId | None = None


class Screen(SwiftFileModel):
    id: ScreenId
    section: str
    reads: tuple[FactId, ...] = ()
    writes: tuple[FactId, ...] = ()
    complete_when: FactId | None = None
    routes: tuple[Route, ...] = ()
    screen_type: ScreenType = ScreenType.SCREEN


class FlowGraph(SwiftFileModel):
    screens: tuple[Screen, ...]
    start_at: ScreenId

    def screen_by_id(self) -> dict[ScreenId, Screen]:
        return {screen.id: screen for screen in self.screens}
