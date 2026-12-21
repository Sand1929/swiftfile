"""Static validation for authored flow graphs."""

from swiftfile.flow.graph import FlowGraph, ScreenId, ScreenType


class FlowValidationError(ValueError):
    pass


def validate_flow(graph: FlowGraph) -> None:
    seen: set[ScreenId] = set()
    duplicate_ids: set[ScreenId] = set()

    for screen in graph.screens:
        if screen.id in seen:
            duplicate_ids.add(screen.id)
        seen.add(screen.id)

    if duplicate_ids:
        raise FlowValidationError(f"Duplicate screen ids: {sorted(duplicate_ids)}")

    if graph.start_at not in seen:
        raise FlowValidationError(f"Start screen does not exist: {graph.start_at}")

    for screen in graph.screens:
        for route in screen.routes:
            if route.to not in seen:
                raise FlowValidationError(f"{screen.id} routes to missing screen {route.to}")

        default_route_indexes = [idx for idx, route in enumerate(screen.routes) if route.when is None]

        if screen.screen_type == ScreenType.KNOCKOUT:
            if screen.routes:
                raise FlowValidationError(f"Knockout screen must be terminal: {screen.id}")
            continue

        if not screen.routes:
            raise FlowValidationError(f"Non-terminal screen has no routes: {screen.id}")

        if len(default_route_indexes) > 1:
            raise FlowValidationError(f"Screen has multiple default routes: {screen.id}")

        if default_route_indexes and default_route_indexes[0] != len(screen.routes) - 1:
            raise FlowValidationError(f"Default route must be last: {screen.id}")
