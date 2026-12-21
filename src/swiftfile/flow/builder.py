"""Small builder DSL for authoring flow screens."""

from swiftfile.flow.graph import Route, Screen, ScreenId, ScreenType
from swiftfile.model.facts import FactId


class ScreenBuilder:
    def __init__(self, screen_id: str, *, section: str, screen_type: ScreenType = ScreenType.SCREEN):
        self._id = ScreenId(screen_id)
        self._section = section
        self._screen_type = screen_type
        self._reads: list[FactId] = []
        self._writes: list[FactId] = []
        self._complete_when: FactId | None = None
        self._routes: list[Route] = []

    def reads(self, *fact_ids: str | FactId) -> "ScreenBuilder":
        self._reads.extend(FactId(str(fact_id)) for fact_id in fact_ids)
        return self

    def writes(self, *fact_ids: str | FactId) -> "ScreenBuilder":
        self._writes.extend(FactId(str(fact_id)) for fact_id in fact_ids)
        return self

    def complete_when(self, fact_id: str | FactId) -> "ScreenBuilder":
        self._complete_when = FactId(str(fact_id))
        return self

    def route(self, to: str | ScreenId, *, when: str | FactId | None = None) -> "ScreenBuilder":
        self._routes.append(
            Route(
                to=ScreenId(str(to)),
                when=FactId(str(when)) if when is not None else None,
            )
        )
        return self

    def build(self) -> Screen:
        return Screen(
            id=self._id,
            section=self._section,
            reads=tuple(self._reads),
            writes=tuple(self._writes),
            complete_when=self._complete_when,
            routes=tuple(self._routes),
            screen_type=self._screen_type,
        )


def screen(
    screen_id: str,
    *,
    section: str,
    screen_type: ScreenType = ScreenType.SCREEN,
) -> ScreenBuilder:
    return ScreenBuilder(screen_id, section=section, screen_type=screen_type)
