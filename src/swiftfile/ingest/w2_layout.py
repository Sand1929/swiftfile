"""Read the standard W-2 grid using the printed rows and columns as a local scale."""

from __future__ import annotations

import re
from typing import Any

from swiftfile.ingest.pdf_layout import Rect, Word, checkbox, rows, source, words_in
from swiftfile.ingest.w2 import AMOUNTS, CHECKS, MONEY, Copy, cents, parse_scalar


def _text(words: list[Word]) -> str:
    return " ".join(w.text for w in words)


def _items(page: Any, copy: Copy, words: list[Word], key: str, rect: Rect) -> None:
    items = []
    is_code = key == "box12_items"
    for line in rows(words_in(words, rect)):
        text = _text(line)
        match = re.fullmatch(rf"(.+?)[:\s]+({MONEY})", text)
        if not match or cents(match[2]) is None:
            copy.uncertain.add(key)
            continue
        label = match[1].strip(": ")
        if is_code and not re.fullmatch("[A-Z]{1,2}", label):
            copy.uncertain.add(key)
            continue
        items.append({"code" if is_code else "label": label, "amount": cents(match[2])})
    copy.record(key, items, source(page, rect), blank=not items)


def _states(page: Any, copy: Copy, words: list[Word], rect: Rect, h: float) -> None:
    left, top, right, bottom = rect
    headers = words_in(words, (left, top - h * 0.25, right, top + h * 0.45))
    columns = {int(w.text): w.x - 0.15 * h for w in headers if re.fullmatch("1[5-9]|20", w.text)}
    if not all(n in columns for n in (15, 16, 17)):
        return
    if sorted(columns) != list(range(15, max(columns) + 1)):
        return
    body = words_in(words, (left, top + 0.45 * h, right, bottom))
    states = []
    for line in rows(body):
        cells: dict[int, list[Word]] = {i: [] for i in columns}
        for w in line:
            col = max((n for n, start in columns.items() if w.x >= start), default=15)
            cells[col].append(w)
        if not cells[15] or not re.fullmatch("[A-Z]{2}", cells[15][0].text):
            copy.uncertain.add("state_rows")
            continue
        state: dict[str, Any] = {"state": cells[15][0].text}
        if len(cells[15]) > 1:
            state["employer_state_id"] = _text(cells[15][1:])
        for n, key in enumerate(
            (
                "box16_state_wages",
                "box17_state_income_tax",
                "box18_local_wages",
                "box19_local_income_tax",
            ),
            16,
        ):
            if cells.get(n):
                value = cents("".join(w.text for w in cells[n]))
                if value is None:
                    copy.uncertain.add("state_rows")
                else:
                    state[key] = value
            elif n <= 17:
                copy.uncertain.add("state_rows")
        if cells.get(20):
            state["box20_locality_name"] = _text(cells[20])
        states.append(state)
    copy.record("state_rows", states, source(page, rect), blank=not body)


def _checks(page: Any, copy: Copy, rect: Rect, h: float) -> None:
    left, top, right, bottom = rect
    squares = set()
    for drawing in page.get_drawings():
        for item in drawing["items"]:
            # A diagonal check mark also has a square bounding box.
            if item[0] != "re":
                continue
            r = item[1]
            if (
                left <= r.x0 < right
                and top <= r.y0 < bottom
                and 0.25 * h < r.width < 0.65 * h
                and abs(r.width - r.height) < 0.1 * h
            ):
                squares.add((r.x0, r.y0, r.x1, r.y1))
    if len(squares) == 3:
        for key, square in zip(CHECKS, sorted(squares), strict=True):
            copy.record(key, checkbox(page, square), source(page, square))


def _read_grid(page: Any, words: list[Word], one: Word, dx: float, h: float) -> Copy:
    # The box numbers sit just inside the left borders. Both dimensions come
    # from this copy, so a page can contain multiple scaled or shifted forms.
    x, y = one.x - 0.065 * dx, one.y
    left, right = x - 2.45 * dx, x + 2 * dx
    copy = Copy(page.number + 1)
    region = words_in(words, (left, y - 1.1 * h, right, y + 12.7 * h))

    def rect(col: float, row: float, end: float, stop: float) -> Rect:
        return x + col * dx, y + row * h, x + end * dx, y + stop * h

    def has_label(label: str, col: float, row: float) -> bool:
        area = rect(col - 0.05, row - 0.2, col + 0.2, row + 0.4)
        return any(w.text.lower() == label for w in words_in(region, area))

    for n, key in AMOUNTS.items():
        row, col = divmod(n - 1, 2)
        if not has_label(str(n), col, row):
            continue
        box = rect(col, row + 0.4, col + 1, row + 1)
        tokens = words_in(region, box)
        raw = "".join(w.text for w in sorted(tokens, key=lambda item: item.x))
        # Never splice two separately printed amounts together.
        value = cents(raw) if len([w for w in tokens if w.text != "$"]) == 1 else None
        copy.record(key, value, source(page, box), blank=n == 10 and not tokens)

    if has_label("b", -2.4, 0):
        box = rect(-2.45, 0.4, 0, 1)
        raw = _text(words_in(region, box))
        copy.record("employer_ein", parse_scalar("employer_ein", raw), source(page, box))
    if has_label("c", -2.4, 1):
        box = rect(-2.45, 1.4, 0, 4)
        lines = rows(words_in(region, box))
        name = _text(lines[0]) if lines else ""
        copy.record("employer_name", parse_scalar("employer_name", name), source(page, box))
    if has_label("d", -2.4, 4):
        copy.control = _text(words_in(region, rect(-2.45, 4.4, 0, 5)))
    copy.employee = _text(words_in(region, rect(-2.45, 5.45, 0, 6.45)))

    if has_label("12a", 1, 5):
        # Ignore the narrow vertical "Code" legend and subsequent 12b–d labels.
        box = rect(1.07, 5.42, 2, 9)
        data = [w for w in region if w.text.lower() not in ("12b", "12c", "12d")]
        _items(page, copy, data, "box12_items", box)
    if has_label("13", 0, 6):
        _checks(page, copy, rect(0, 6, 1, 7), h)
    if has_label("14", 0, 7):
        _items(page, copy, region, "box14_items", rect(0, 7.4, 1, 9))
    if has_label("15", -2.4, 9.5):
        _states(page, copy, region, rect(-2.45, 9.5, 2, 11.45), h)
    year_box = rect(-2.45, 11.45, 2, 12.7)
    years = [w for w in words_in(region, year_box) if re.fullmatch(r"20\d\d", w.text)]
    if len(years) == 1:
        w = years[0]
        copy.record("tax_year", int(w.text), source(page, (w.x, w.y, w.right, w.bottom)))
    return copy


def grids(page: Any, words: list[Word]) -> list[Copy]:
    def anchors(number: str, label: str) -> list[Word]:
        result = []
        for w in words:
            if w.text != number:
                continue
            if any(
                t.text.lower().startswith(label)
                and abs(t.cy - w.cy) < 0.5 * w.height
                and w.x < t.x < w.right + 2 * w.height
                for t in words
            ):
                result.append(w)
        return result

    copies = []
    twos, threes = anchors("2", "federal"), anchors("3", "social")
    for one in anchors("1", "wages"):
        across = [
            t.x - one.x
            for t in twos
            if t.x > one.x + 6 * one.height and abs(t.cy - one.cy) < one.height * 0.5
        ]
        down = [
            t.y - one.y
            for t in threes
            if abs(t.x - one.x) < one.height and 1.5 * one.height < t.y - one.y < 6 * one.height
        ]
        if across and down and 3 < min(across) / min(down) < 8:
            copies.append(_read_grid(page, words, one, min(across), min(down)))
    return copies
