"""Drawings for Percentages: hundred squares, equal strips and change bars.

Role: present · Part of: worksheet_studio/percentages · Pure

Follows the plates P1 (same length, different partitions) and P2 (a rise and a
fall) in questionbank/docs/LADDER_PLATES.typ.txt. Every bar in one drawing uses
the same scale. Field names are in questionbank/percentages_work.py.
"""

from .geometry_scene import Scene


# ---- Settings (editable) ---------------------------------------------

GREEN, MINT, PEACH, PAPER = "#8fbca6", "#d7eade", "#f4d9c8", "#fffdf7"
SQUARE = 12                  # one square of a hundred
GAP = 34                     # between two grids
STRIP, STRIP_ROW = 30, 50    # height of a strip, and from one to the next
BAR, BAR_ROW = 34, 50
WIDTH = 400


# ---- Pieces ----------------------------------------------------------

def box(scene, name, x, y, w, h, colour):
    scene.add(name, "area", "fill", colour=colour, commands=[
        ["M", x, y], ["L", x + w, y], ["L", x + w, y + h], ["L", x, y + h],
        ["Z"]])


def frame(scene, name, x, y, w, h, role="construction"):
    corners = ((x, y), (x + w, y), (x + w, y + h), (x, y + h))
    for i, (a, b) in enumerate(zip(corners, corners[1:] + corners[:1])):
        scene.line("%s_%d" % (name, i), a, b, role)


def bracket(scene, name, x, y, w, text):
    """A line over a length, with its name above."""
    scene.line(name, (x, y), (x + w, y), "construction")
    for i, end in enumerate((x, x + w)):
        scene.line("%s_%d" % (name, i), (end, y), (end, y + 6), "construction")
    scene.label(name + "_text", (x + w / 2, y - 11), text, size=15)


def finished(scene, width, height):
    result = scene.result()
    result["width"], result["height"] = width, height
    return result


# ---- Studies ---------------------------------------------------------

def grids(fig, columns=4):
    """Hundred squares, filled along each row from the top left."""
    scene = Scene("percentages")
    side = SQUARE * 10
    for g, (name, shaded) in enumerate(fig["grids"]):
        row, column = divmod(g, columns)
        x0 = 4 + column * (side + GAP)
        y0 = 28 + row * (side + 44)
        scene.label("name_" + name, (x0 + side / 2, y0 - 14), name, size=17)
        full, extra = divmod(shaded, 10)
        for i in range(full):
            box(scene, "%s_row_%d" % (name, i), x0, y0 + SQUARE * i, side,
                SQUARE, GREEN)
        if extra:
            box(scene, "%s_extra" % name, x0, y0 + SQUARE * full,
                SQUARE * extra, SQUARE, GREEN)
        for i in range(11):
            role = "construction" if i in (0, 10) else "guide_solid"
            at = SQUARE * i
            scene.line("%s_across_%d" % (name, i), (x0, y0 + at),
                       (x0 + side, y0 + at), role)
            scene.line("%s_down_%d" % (name, i), (x0 + at, y0),
                       (x0 + at, y0 + side), role)
    rows = -(-len(fig["grids"]) // columns)
    return finished(scene, 8 + columns * side + (columns - 1) * GAP,
                    28 + rows * side + (rows - 1) * 44 + 4)


def strips(fig):
    """Equal wholes, each cut into its own number of equal parts."""
    scene = Scene("percentages")
    left, width, top = 34, WIDTH - 40, 34
    bracket(scene, "whole", left, 24, width, "100%")
    for s, (name, shaded, count) in enumerate(fig["strips"]):
        y = top + STRIP_ROW * s
        scene.label("name_" + name, (14, y + STRIP / 2), name, size=17)
        box(scene, "shaded_" + name, left, y, width * shaded / count, STRIP,
            GREEN)
        for i in range(1, count):
            x = left + width * i / count
            scene.line("cut_%s_%d" % (name, i), (x, y), (x, y + STRIP),
                       "construction")
        frame(scene, "edge_" + name, left, y, width, STRIP)
    return finished(scene, WIDTH, top + STRIP_ROW * len(fig["strips"]) - 16)


def bars(fig):
    """Amounts on one scale. A gain is added on; a loss is outlined."""
    scene = Scene("percentages")
    rows = fig["rows"]
    left, room = 88, WIDTH - 88 - 64
    longest = max(row["amount"] + abs(row["extra"]) for row in rows)
    y = 4
    for r, row in enumerate(rows):
        if row["total"]:
            y += 26
        long = room * row["amount"] / longest
        more = room * abs(row["extra"]) / longest
        scene.label("name_%d" % r, (left - 10, y + BAR / 2), row["name"],
                    anchor="end", size=15)
        if row["total"]:
            bracket(scene, "total_%d" % r, left, y - 8, long + more,
                    row["total"])
        box(scene, "amount_%d" % r, left, y, long, BAR, MINT)
        frame(scene, "edge_%d" % r, left, y, long, BAR)
        scene.label("text_%d" % r, (left + long / 2, y + BAR / 2), row["text"],
                    size=16)
        if more:
            x = left + long
            gain = row["extra"] > 0
            box(scene, "extra_%d" % r, x, y, more, BAR, PEACH if gain else PAPER)
            frame(scene, "change_%d" % r, x, y, more, BAR,
                  "angle" if gain else "level")
            inside = more >= 9 * len(row["extra_text"]) + 6
            scene.label("change_text_%d" % r,
                        (x + more / 2 if inside else x + more + 7, y + BAR / 2),
                        row["extra_text"], "angle_label",
                        anchor="middle" if inside else "start", size=14)
        y += BAR_ROW
    return finished(scene, WIDTH, y - BAR_ROW + BAR + 4)


STUDIES = {"grids": grids, "strips": strips, "bars": bars}


def build(fig, **options):
    return STUDIES[fig["study"]](fig, **options)
