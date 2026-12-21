"""Flow routing evaluation."""

from swiftfile.flow.graph import FlowGraph, ScreenId
from swiftfile.model.facts import FactStore


class NoRouteMatched(Exception):
    pass


def next_screen(graph: FlowGraph, current_screen_id: ScreenId, facts: FactStore) -> ScreenId:
    screens = graph.screen_by_id()
    screen = screens[current_screen_id]

    for route in screen.routes:
        if route.when is None or bool(facts.maybe_get(route.when)):
            return route.to

    raise NoRouteMatched(f"No route matched for screen {current_screen_id}")
