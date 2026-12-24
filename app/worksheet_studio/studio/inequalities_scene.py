"""Drawings for Inequalities: number lines, a reflection, regions and curves.

Role: present · Part of: worksheet_studio/inequalities · Pure

Follows plate 4 in questionbank/docs/LADDER_PLATES.typ.txt. A closed circle is
filled. An open circle is a ring with the line broken inside it, so it never
hides the paper behind a white disc. Grids and curves use the Straight lines
and Quadratics drawings. Field names are in questionbank/inequalities_work.py.
"""

import re

from . import quadratic_plot_scene
from .coordinate_scene import CoordinateScene
from .geometry_scene import Scene
from .percentages_scene import box, finished


# ---- Settings (editable) ---------------------------------------------

INK, SHADE = "#174e42", "#cfe5d7"
WIDTH = 400
LEFT, NAMED_LEFT = 26, 52    # room before the first tick, without and with a name
ROW = 58                     # from one number line to the next
RING = 6
THICK = 4.4                  # the solution, against a thin axis
GRID = 5


# ---- Number lines ----------------------------------------------------

def arrow(scene, name, x, y, way):
    """A filled arrowhead pointing right (1) or left (−1)."""
    scene.add(name, "area", "fill", colour=INK, commands=[
        ["M", x + 10 * way, y], ["L", x - 1 * way, y - 6.5],
        ["L", x - 1 * way, y + 6.5], ["Z"]])


def pieces(start, end, holes):
    """The parts of a straight line outside every open circle."""
    cuts, at = [], start
    for hole in sorted(h for h in holes if start <= h <= end):
        if hole - RING > at:
            cuts.append((at, hole - RING))
        at = max(at, hole + RING)
    if at < end:
        cuts.append((at, end))
    return cuts


def lines(fig):
    scene = Scene("inequalities")
    low, high = fig["low"], fig["high"]
    named = any(line["name"] for line in fig["lines"])
    left = NAMED_LEFT if named else LEFT
    unit = (WIDTH - left - LEFT) / (high - low)
    at = lambda value: left + (value - low) * unit
    start, end = left - 14, WIDTH - LEFT + 14
    for i, line in enumerate(fig["lines"]):
        y = 14 + ROW * i
        if line["name"]:
            scene.label("name_%d" % i, (14, y), line["name"], size=18)
        holes = [at(p[side]) for p in line["parts"] for side in ("from", "to")
                 if p[side] is not None and not p[side + "_in"]]
        for k, (a, b) in enumerate(pieces(start, end, holes)):
            scene.line("axis_%d_%d" % (i, k), (a, y), (b, y), "construction")
        for value in range(low, high + 1):
            x = at(value)
            if x not in holes:
                scene.line("tick_%d_%d" % (i, value), (x, y - 5), (x, y + 5),
                           "construction")
            scene.label("number_%d_%d" % (i, value), (x, y + 21),
                        str(value).replace("-", "−"), size=15)
        for p, part in enumerate(line["parts"]):
            here = "%d_%d" % (i, p)
            a = start if part["from"] is None else at(part["from"])
            b = end if part["to"] is None else at(part["to"])
            for k, (c, d) in enumerate(pieces(a, b, holes)):
                box(scene, "solution_%s_%d" % (here, k), c, y - THICK / 2,
                    d - c, THICK, INK)
            if part["from"] is None:
                arrow(scene, "left_" + here, start, y, -1)
            if part["to"] is None:
                arrow(scene, "right_" + here, end, y, 1)
            for side, x in (("from", a), ("to", b)):
                if part[side] is not None:
                    inside = part[side + "_in"]
                    scene.circle("%s_%s_%s" % (
                        "closed" if inside else "open", side, here), (x, y),
                        RING, "centre" if inside else "boundary")
    return finished(scene, WIDTH, 14 + ROW * (len(fig["lines"]) - 1) + 32)


def reflect(fig):
    """Two numbers, and where one negative multiplier sends them."""
    scene = Scene("inequalities")
    (p, q), by = fig["pair"], fig["by"]
    edge = 16
    at = lambda value: WIDTH / 2 + value * (WIDTH / 2 - 22) / edge
    top, bottom = 34, 116
    for name, y in (("top", top), ("bottom", bottom)):
        scene.line(name, (8, y), (WIDTH - 8, y), "construction")
        scene.line(name + "_zero", (at(0), y - 6), (at(0), y + 6),
                   "construction")
    scene.label("zero_top", (at(0), top - 18), "0", size=15)
    scene.label("zero_bottom", (at(0), bottom + 20), "0", size=15)
    for i, value in enumerate((p, q)):
        a, b = (at(value), top), (at(value * by), bottom)
        scene.line("map_%d" % i, a, b, "angle")
        for name, spot, text, up in (("from", a, value, -18),
                                     ("to", b, value * by, 20)):
            scene.circle("%s_%d" % (name, i), spot, 5, "centre")
            scene.label("%s_text_%d" % (name, i), (spot[0], spot[1] + up),
                        str(text).replace("-", "−"), size=15)
    scene.label("by", (WIDTH - 40, (top + bottom) / 2),
                "× (−%d)" % -by, "angle_label", size=16)
    return finished(scene, WIDTH, bottom + 34)


# ---- Regions ---------------------------------------------------------

def grid(fig):
    """The shade goes under the grid, and boundaries go over the numbers."""
    scene = CoordinateScene("inequalities", (-GRID, GRID), (-GRID, GRID))
    background = len(scene.nodes)
    if fig["shade"]:
        spots = [scene.at(*p) for p in fig["shade"]]
        scene.add("shade", "area", "fill", colour=SHADE, commands=[
            ["M", *spots[0]]] + [["L", *s] for s in spots[1:]] + [["Z"]])
        shade = scene.nodes.pop(background)
        scene.nodes.insert(1, shade)         # straight after the paper
    numbered = len(scene.nodes)
    for i, bound in enumerate(fig["bounds"]):
        role = "level" if bound[-1] else "highlight"
        if bound[0] == "x":
            scene.plot_vertical("bound_%d" % i, bound[1], role)
        else:
            scene.plot_line("bound_%d" % i, bound[1], bound[2], role)
    for i, (x, y) in enumerate(fig["points"]):
        scene.plot_point("point_%d" % i, x, y, colour=INK)
    drawn = scene.nodes[numbered:]
    del scene.nodes[numbered:]
    result = scene.result()                  # this adds the numbers
    if fig["shade"]:
        result["nodes"] = [node for node in result["nodes"] if not re.match(
            r"(xl|yl|origin)_.*_bg$", node["id"])]
    result["nodes"] += drawn
    return result


# ---- Quadratic graphs ------------------------------------------------

def curve(fig):
    a, b, c = fig["rule"]
    roots = fig["roots"]
    if fig.get("sketch"):
        root = roots[0]
        view = [min(root, 0) - 3, max(root, 0) + 3, -2, 8]
        notes = [{"at": (root, 0), "text": str(root).replace("-", "−"),
                  "place": "below"}]
        return quadratic_plot_scene.build({
            "view": view, "sketch": True, "curves": [{"rule": (a, b, c)}],
            "points": [(root, 0)], "notes": notes})
    p, q = roots
    lowest = c - b * b / 4 / a
    return quadratic_plot_scene.build({
        "view": [p - 2, q + 2, int(lowest) - 2, 7],
        "curves": [{"rule": (a, b, c)}], "points": [(p, 0), (q, 0)],
        "notes": [
            {"at": (p, 0), "text": str(p).replace("-", "−"),
             "place": "above_right"},
            {"at": (q, 0), "text": str(q), "place": "above_left"}]})


STUDIES = {"lines": lines, "reflect": reflect, "grid": grid, "curve": curve}


def build(fig):
    return STUDIES[fig["study"]](fig)
