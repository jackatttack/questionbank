"""Vector counter drawings for generated ratio questions.

Role: present · Part of: worksheet_studio/ratio · Pure

Turns a public counters drawing from questionbank.ratio_questions into a
RatioScene, then into Typst exactly as fraction_print does: geometry as
vector art, any text as native Typst labels. Layouts: row, grid,
scattered (a grid with mixed colours and staggered rows) and groups
(boxed groups, one row per colour, as in the approved gallery).
"""

import json
from math import ceil

from .ratio_scene import RatioScene, GREEN, RUST, PEACH
from .fraction_paper import prose
from . import geometry_typst


# ---- Settings (editable) ---------------------------------------------

COLOURS = {"green": GREEN, "orange": RUST, "pink": PEACH}
WIDTH = 360          # scene width shared with every Studio scene
MARGIN = 18          # space around the counters
STEP = 34            # distance between counter centres in rows and grids
RADIUS = 13          # counter radius in rows and grids
GROUP_STEP = 26      # distance between counters inside one group
GROUP_RADIUS = 10    # counter radius inside groups
GROUP_GAP = 14       # space between group boxes


# ---- Layouts ---------------------------------------------------------

def counter_rows(d):
    colours = d["colours"]
    count = len(colours)

    if d["layout"] == "row":
        per_row = count if count <= 10 else ceil(count / 2)
    else:
        per_row = min(8, max(4, ceil(count / 3)))
    per_row = min(per_row, count)

    usable = WIDTH - 2 * MARGIN
    step = STEP
    if per_row > 1:
        step = min(STEP, (usable - 2 * RADIUS) / (per_row - 1))
    radius = min(RADIUS, step * 0.4)
    rows = ceil(count / per_row)

    scene = RatioScene("ratio_counters", 1)
    top = MARGIN + radius

    for index, colour in enumerate(colours):
        row, column = divmod(index, per_row)
        in_row = min(per_row, count - row * per_row)
        left = (WIDTH - (in_row - 1) * step) / 2
        if d["layout"] == "scattered" and row % 2:
            left += step / 4
        scene.counter(
            "c%d" % index, left + column * step, top + row * step,
            radius, COLOURS[colour],
        )

    scene.height = 2 * (MARGIN + radius) + (rows - 1) * step
    return scene.result()


def counter_groups(d):
    colours = d["colours"]
    size = d["group_size"]
    groups = [colours[i:i + size] for i in range(0, len(colours), size)]

    order = []
    for colour in colours:
        if colour not in order:
            order.append(colour)

    columns = max(
        group.count(colour) for group in groups for colour in order
    )
    box_width = columns * GROUP_STEP + 10
    box_height = len(order) * GROUP_STEP + 10

    usable = WIDTH - 2 * MARGIN
    per_row = max(1, min(
        len(groups),
        int((usable + GROUP_GAP) // (box_width + GROUP_GAP)),
    ))
    rows = ceil(len(groups) / per_row)

    scene = RatioScene("ratio_groups", 1)

    for number, group in enumerate(groups):
        row, column = divmod(number, per_row)
        in_row = min(per_row, len(groups) - row * per_row)
        span = in_row * box_width + (in_row - 1) * GROUP_GAP
        left = (WIDTH - span) / 2 + column * (box_width + GROUP_GAP)
        top = MARGIN + row * (box_height + GROUP_GAP)

        scene.outline("g%d_box" % number, left, top, box_width, box_height,
                      "guide")

        for line, colour in enumerate(order):
            members = group.count(colour)
            start = left + (box_width - (members - 1) * GROUP_STEP) / 2
            y = top + 5 + GROUP_STEP / 2 + line * GROUP_STEP
            for index in range(members):
                scene.counter(
                    "g%d_%s%d" % (number, colour, index),
                    start + index * GROUP_STEP, y,
                    GROUP_RADIUS, COLOURS[colour],
                )

    scene.height = 2 * MARGIN + rows * box_height + (rows - 1) * GROUP_GAP
    return scene.result()


def pile_line(d):
    """Every pile in one line, shares separated, names bracketed below."""
    groups = d["groups"]
    per = d.get("per_pile")
    count = sum(group["piles"] for group in groups)
    gaps = len(groups) - 1

    step = min(46, (WIDTH - 2 * MARGIN - GROUP_GAP * gaps) / count)
    top = MARGIN + (34 if d.get("above") else 0)

    if per:
        radius = min(10, step * 0.36)
        rise = 2 * radius + 3
        glyph = per * rise
    else:
        side = step * 0.74
        glyph = side

    scene = RatioScene("ratio_piles", 1)
    x = (WIDTH - (count * step + GROUP_GAP * gaps)) / 2
    edges = []

    for number, group in enumerate(groups):
        start = x
        colour = COLOURS[group["colour"]]

        for pile in range(group["piles"]):
            centre = x + step / 2
            if per:
                for level in range(per):
                    scene.counter(
                        "g%d_p%d_%d" % (number, pile, level),
                        centre, top + glyph - radius - level * rise,
                        radius, colour,
                    )
            else:
                name = "g%d_p%d" % (number, pile)
                scene.rectangle(name, centre - side / 2, top, side, side,
                                colour)
                scene.outline(name + "_edge", centre - side / 2, top,
                              side, side)
            x += step

        edges.append((start + step * 0.12, x - step * 0.12))
        x += GROUP_GAP

    bottom = top + glyph

    for number, group in enumerate(groups):
        label = " ".join(p for p in (group["name"], group["value"]) if p)
        if label:
            scene.bracket("g%d_name" % number, edges[number][0],
                          edges[number][1], bottom + 6, label)

    if d.get("above"):
        scene.bracket("total", edges[0][0], edges[-1][1], top - 6,
                      d["above"], above=True)

    scene.height = bottom + 44
    return scene.result()


def pile_rows(d):
    """One row per share, aligned on the left, as in the gallery bars."""
    groups = d["groups"]
    most = max(group["piles"] for group in groups)
    left = 84
    step = min(34, (WIDTH - left - MARGIN) / most)
    side = min(26, step * 0.8)
    inset = (step - side) / 2
    spacing = side + 46
    difference = d.get("difference")

    scene = RatioScene("ratio_pile_rows", 1)
    tops = []

    for number, group in enumerate(groups):
        top = MARGIN + number * spacing
        tops.append(top)
        colour = COLOURS[group["colour"]]

        if group["name"]:
            scene.label("g%d_label" % number, (42, top + side / 2),
                        group["name"], size=15)

        for pile in range(group["piles"]):
            x = left + pile * step + inset
            name = "g%d_p%d" % (number, pile)
            scene.rectangle(name, x, top, side, side, colour)
            scene.outline(name + "_edge", x, top, side, side)

        bracketed = difference and difference["to"] == number
        if group["value"] and not bracketed:
            scene.bracket(
                "g%d_value" % number, left + inset,
                left + group["piles"] * step - inset,
                top + side + 6, group["value"],
            )

    if difference:
        first, second = difference["from"], difference["to"]
        start = left + groups[first]["piles"] * step
        end = left + groups[second]["piles"] * step - inset
        scene.line("difference_guide", (start, tops[first] + side),
                   (start, tops[second]), "guide")
        scene.bracket("difference", start, end, tops[second] + side + 6,
                      difference["text"])

    scene.height = tops[-1] + side + 44
    return scene.result()


def ratio_table(d):
    """Two named rows, columns of paired values, as in the gallery."""
    from .fraction_scene import PALE

    rows, columns = d["rows"], d["columns"]
    left, heading, right = 14, 96, WIDTH - 14
    width = (right - left - heading) / len(columns)
    top, height = 22, 40

    scene = RatioScene("ratio_table", 1)
    scene.rectangle("headings", left, top, heading, 2 * height, PALE)
    scene.outline("table", left, top, right - left, 2 * height)
    scene.line("rule", (left, top + height), (right, top + height),
               "construction")

    for index in range(len(columns)):
        x = left + heading + index * width
        scene.line("column%d" % index, (x, top), (x, top + 2 * height),
                   "construction")

    for row, name in enumerate(rows):
        scene.label("row%d" % row,
                    (left + heading / 2, top + height / 2 + row * height),
                    name, size=13)

    for index, column in enumerate(columns):
        for row, value in enumerate(column):
            scene.label(
                "c%d_%d" % (index, row),
                (left + heading + (index + 0.5) * width,
                 top + height / 2 + row * height),
                value, size=16,
            )

    scene.height = top + 2 * height + 22
    return scene.result()


def double_line(d):
    """Two aligned scales with equal steps, as in the gallery."""
    symbols, steps = d["symbols"], d["steps"]
    marks = {mark[0]: mark for mark in d["marks"]}
    start, end, top, bottom = 52, 332, 48, 106
    step = (end - start) / steps

    scene = RatioScene("double_number_line", 1)
    scene.label("top_symbol", (24, top), symbols[0], size=17)
    scene.label("bottom_symbol", (24, bottom), symbols[1], size=17)
    scene.line("top_axis", (start, top), (end + 8, top))
    scene.line("bottom_axis", (start, bottom), (end + 8, bottom))

    for index in range(steps + 1):
        x = start + index * step
        major = index in marks
        length = 9 if major else 5
        role = "boundary" if major else "construction"
        scene.line("top_tick%d" % index, (x, top - length),
                   (x, top + length), role)
        scene.line("bottom_tick%d" % index, (x, bottom - length),
                   (x, bottom + length), role)
        if major:
            _, upper, lower = marks[index]
            scene.label("top_value%d" % index, (x, top - 22), upper, size=15)
            scene.label("bottom_value%d" % index, (x, bottom + 24), lower,
                        size=15)

    scene.height = bottom + 44
    return scene.result()


def proportion_graph(d):
    """Axes with ticks, one straight line and labelled points."""
    from fractions import Fraction as F
    from questionbank.ratio_simplifying import decimal_text

    left, right, top, bottom = 56, 326, 26, 176
    x_max, y_max = F(d["x_max"]), F(d["y_max"])
    x_step, y_step = F(d["x_step"]), F(d["y_step"])

    def at(x, y):
        return (left + float(F(x) / x_max) * (right - left),
                bottom - float(F(y) / y_max) * (bottom - top))

    scene = RatioScene("proportion_graph", 1)
    scene.line("x_axis", (left, bottom), (right + 6, bottom))
    scene.line("y_axis", (left, bottom), (left, top - 8))

    count = int(x_max / x_step)
    for index in range(count + 1):
        value = x_step * index
        x, _ = at(value, 0)
        scene.line("x_tick%d" % index, (x, bottom), (x, bottom + 5),
                   "construction")
        scene.label("x_value%d" % index, (x, bottom + 16),
                    decimal_text(value), size=12)

    count = int(y_max / y_step)
    for index in range(1, count + 1):
        value = y_step * index
        _, y = at(0, value)
        scene.line("y_tick%d" % index, (left - 5, y), (left, y),
                   "construction")
        scene.label("y_value%d" % index, (left - 20, y),
                    decimal_text(value), size=12)

    start, end = d["line"]
    scene.line("graph_line", at(*start), at(*end), "boundary")

    for index, (x, y) in enumerate(d["points"]):
        cx, cy = at(x, y)
        scene.counter("point%d" % index, cx, cy, 4, RUST)
        # Left of a y-axis point sit the tick numbers; label inside instead.
        on_axis = F(x) == 0 and F(y) != 0
        place = (cx + 32, cy + 14) if on_axis else (cx - 30, cy - 12)
        scene.label("point%d_label" % index, place,
                    "(%s, %s)" % (decimal_text(F(x)), decimal_text(F(y))),
                    size=12)

    scene.label("x_name", ((left + right) / 2, bottom + 36), d["x_label"],
                size=13)
    scene.label("y_name", (left + 30, top - 14), d["y_label"], size=13)

    scene.height = bottom + 50
    return scene.result()


def linked_bars(d):
    """A : B above B : C, with both B bars the same length."""
    (a, b), (c, e) = d["first"], d["second"]
    names = d["names"]
    width = min(200, 260 * b / a, 260 * c / e)
    rows = (
        (names[0], a, width * a / b, GREEN, 22),
        (names[1], b, width, RUST, 62),
        (names[1], c, width, RUST, 122),
        (names[2], e, width * e / c, PEACH, 162),
    )

    scene = RatioScene("linked_bars", 1)
    for index, (name, parts, length, colour, top) in enumerate(rows):
        scene.label("name%d" % index, (30, top + 15), name, size=16)
        scene.bar("row%d" % index, 50, top, length, 30, parts, parts, colour)
    scene.line("separator", (20, 108), (340, 108), "construction")
    scene.height = 214
    return scene.result()


def change_bars(d):
    """Rows of equal cells before and after a change, as in the gallery."""
    rows = d["rows"]
    left = 66
    most = max(len(row["cells"]) for row in rows)
    unit = min(54, (WIDTH - left - MARGIN) / most)
    first_top = 44 if d.get("above") else 20
    tops = [first_top + index * 78 for index in range(len(rows))]

    scene = RatioScene("change_bars", 1)
    for index, row in enumerate(rows):
        scene.label("name%d" % index, (32, tops[index] + 20), row["name"],
                    size=14)
        scene.cells("row%d" % index, left, tops[index], unit, 40,
                    [COLOURS[colour] for colour in row["cells"]])

    if d.get("above"):
        scene.bracket("total", left, left + unit * len(rows[0]["cells"]),
                      tops[0] - 6, d["above"], above=True)

    mark = d.get("mark")
    if mark:
        row = mark["row"]
        start = left + mark["from"] * unit
        end = left + mark["to"] * unit
        if row:
            scene.line("mark_guide", (start, tops[row - 1] + 40),
                       (start, tops[row]), "guide")
        scene.bracket("mark", start, end, tops[row] + 46, mark["text"])

    scene.height = tops[-1] + 40 + 52
    return scene.result()


def layout(d):
    shape = d.get("shape")
    if shape == "linked":
        return linked_bars(d)
    if shape == "change":
        return change_bars(d)
    if shape == "graph":
        return proportion_graph(d)
    if shape == "table":
        return ratio_table(d)
    if shape == "number_line":
        return double_line(d)
    if shape == "counters":
        if d["layout"] == "groups":
            return counter_groups(d)
        return counter_rows(d)
    if shape == "piles":
        if d["arrangement"] == "rows":
            return pile_rows(d)
        return pile_line(d)
    raise ValueError("Unknown ratio drawing: " + str(shape))


# ---- Typst -----------------------------------------------------------

def render(drawing, width=196):
    """Keep text in Typst and geometry in vector paths."""
    scene = layout(drawing)
    scale = width / scene["width"]
    height = scene["height"] * scale
    art = geometry_typst.vector_art(scene)

    parts = [
        "#box(width:%.3fpt,height:%.3fpt,{" % (width, height),
        'place(top+left,image(bytes(%s),format:"svg",width:%.3fpt))'
        % (json.dumps(art), width),
    ]

    for node in scene["nodes"]:
        if node["kind"] != "label":
            continue

        x, y = node["position"]
        colour = "rust" if node["role"] == "angle_label" else "forest"
        size = max(9.5, node["size"] * scale)

        parts.extend([
            "context {",
            "let label = text(size:%.2fpt,fill:%s)[%s]"
            % (size, colour, prose(node["text"])),
            "let dims = measure(label)",
            "place(top+left,dx:%.3fpt-dims.width/2,"
            "dy:%.3fpt-dims.height/2,box(label))"
            % (x * scale, y * scale),
            "}",
        ])

    parts.append("})")
    return "\n".join(parts)