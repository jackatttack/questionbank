"""Data-driven coordinate figures: one drawing from one exact figure record.

Role: present · Part of: worksheet_studio/straight_lines · Pure

Draws the "plot" figures that Straight lines v2 generates: lines (with
optional A/B names), vertical lines, marked points and any number of
gradient triangles, on a CoordinateScene with the figure's own ranges.
Keeps the approved coordinate look; adds no colours of its own.

    plot(figure)                     the student's drawing
    plot(figure, line_names="ring")  a style option under review
"""

from fractions import Fraction as F

from .coordinate_scene import CoordinateScene, _clip_line
from .fraction_scene import GREEN, RUST, PAPER, PALE


# ---- Style options (editable; defaults are the production look) -------

LINE_NAMES = "plain"        # "plain" letter beside the line, or "ring"
SECOND_TRIANGLE = "solid"   # later triangles "solid" like the first, or "dashed"
NAME_GAP = 15               # canvas px between a line and its name
LINE_ROLES = ("highlight", "boundary")   # first line, every other line


# ---- Placing names ----------------------------------------------------

def line_name_spot(scene, m, c, share=0.84):
    """A spot just above the line, most of the way along it."""
    (x1, y1), (x2, y2) = _clip_line(
        m, c, scene.x_min, scene.x_max, scene.y_min, scene.y_max)
    a = scene.at(x1, y1)
    b = scene.at(x2, y2)
    px = a[0] + (b[0] - a[0]) * share
    py = a[1] + (b[1] - a[1]) * share
    vx, vy = b[0] - a[0], b[1] - a[1]
    length = (vx * vx + vy * vy) ** 0.5
    nx, ny = -vy / length, vx / length
    if ny > 0:                      # canvas y grows downwards: keep it above
        nx, ny = -nx, -ny
    x = max(18, min(342, px + nx * NAME_GAP))
    y = max(14, min(scene.height - 14, py + ny * NAME_GAP))
    return x, y


def name_tag(scene, identity, spot, text, style):
    if style == "ring":
        x, y = spot
        r = 9.5
        scene.fill(identity + "_paper", [
            ["M", x - r, y],
            ["A", r, r, 0, 1, 0, x + r, y],
            ["A", r, r, 0, 1, 0, x - r, y],
            ["Z"],
        ], PAPER)
        scene.circle(identity + "_ring", spot, r, "boundary")
    scene.label(identity, spot, text, size=12)


def point_offset(scene, x, y, lines, segments=()):
    """Where a point's name goes.

    On a drawn line: beside the line on its left, so a gradient triangle
    (always drawn to the right, run then rise) stays clear. At the origin:
    up and to the left, clear of the tick numbers. At the free end of a
    segment: just beyond the end. Otherwise: the roomier side.
    """
    for m, c in lines:
        if m * x + c == y and x == 0:
            # On the y-axis the tick numbers sit to the left: go above,
            # on the side the line is not heading.
            return (-10 if m > 0 else 10), -14
        if m * x + c == y:
            a, b = scene.at(0, c), scene.at(1, m + c)
            vx, vy = b[0] - a[0], b[1] - a[1]
            length = (vx * vx + vy * vy) ** 0.5
            nx, ny = -vy / length, vx / length
            if nx > 0 or (nx == 0 and ny > 0):
                nx, ny = -nx, -ny
            return round(nx * NAME_GAP, 2), round(ny * NAME_GAP, 2)
    if (x, y) == (0, 0):
        return -12, -12
    ends = [(s["x1"], s["y1"], s["x2"], s["y2"]) for s in segments]
    away = [(x1, y1) if (x2, y2) == (x, y) else (x2, y2)
            for x1, y1, x2, y2 in ends if (x, y) in ((x1, y1), (x2, y2))]
    if len(away) == 1:
        a, b = scene.at(*away[0]), scene.at(x, y)
        vx, vy = b[0] - a[0], b[1] - a[1]
        length = (vx * vx + vy * vy) ** 0.5
        return round(vx / length * NAME_GAP, 2), round(vy / length * NAME_GAP, 2)
    dx = 15 if x <= (scene.x_min + scene.x_max) / 2 else -15
    dy = -13 if y <= (scene.y_min + scene.y_max) / 2 else 13
    return dx, dy


def unit(a, b):
    vx, vy = b[0] - a[0], b[1] - a[1]
    length = (vx * vx + vy * vy) ** 0.5
    return vx / length, vy / length


def segment(scene, identity, spec):
    a, b = scene.at(spec["x1"], spec["y1"]), scene.at(spec["x2"], spec["y2"])
    scene.line(identity, a, b, "highlight")
    ticks = spec.get("ticks", 0)
    if ticks:
        ux, uy = unit(a, b)
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        for k in range(ticks):
            shift = (k - (ticks - 1) / 2) * 4
            cx, cy = mx + ux * shift, my + uy * shift
            scene.line("%s_tick_%d" % (identity, k),
                       (cx - uy * 5, cy + ux * 5), (cx + uy * 5, cy - ux * 5),
                       "boundary")


def right_angle(scene, identity, spec, size=9):
    v = scene.at(spec["x"], spec["y"])
    u = unit(v, scene.at(spec["ax"], spec["ay"]))
    w = unit(v, scene.at(spec["bx"], spec["by"]))
    p1 = (v[0] + u[0] * size, v[1] + u[1] * size)
    corner = (p1[0] + w[0] * size, p1[1] + w[1] * size)
    p2 = (v[0] + w[0] * size, v[1] + w[1] * size)
    scene.line(identity + "_a", p1, corner, "boundary")
    scene.line(identity + "_b", corner, p2, "boundary")


# ---- Drawing ----------------------------------------------------------

def triangle(scene, identity, spec, role):
    x1, y1, x2, y2 = spec["x1"], spec["y1"], spec["x2"], spec["y2"]
    p1, corner, p2 = scene.at(x1, y1), scene.at(x2, y1), scene.at(x2, y2)
    scene.line(identity + "_run", p1, corner, role)
    scene.line(identity + "_rise", corner, p2, role)
    if spec.get("run_label"):
        dy = 13 if y2 >= y1 else -13
        scene.label(identity + "_run_lbl", ((p1[0] + corner[0]) / 2, corner[1] + dy),
                    spec["run_label"], role="angle_label", size=12)
    if spec.get("rise_label"):
        dx = 16 if x2 >= x1 else -16
        scene.label(identity + "_rise_lbl", (corner[0] + dx, (corner[1] + p2[1]) / 2),
                    spec["rise_label"], role="angle_label", size=12)


def plot(figure, line_names=None, second_triangle=None):
    line_names = line_names or LINE_NAMES
    second_triangle = second_triangle or SECOND_TRIANGLE
    scene = CoordinateScene(
        "lines_plot",
        tuple(figure.get("x_range", (-5, 5))),
        tuple(figure.get("y_range", (-5, 5))),
    )
    lines = figure.get("lines", ())
    verticals = figure.get("verticals", ())
    segments = figure.get("segments", ())

    if figure.get("shaded"):
        corners = [scene.at(x, y) for x, y in figure["shaded"]]
        scene.fill("shaded", [["M"] + list(corners[0])]
                   + [["L"] + list(p) for p in corners[1:]] + [["Z"]], PALE)

    for i, spec in enumerate(lines):
        m, c = F(spec["m"]), F(spec["c"])
        scene.plot_line("line_%d" % i, m, c, LINE_ROLES[min(i, 1)])
        if spec.get("label"):
            name_tag(scene, "line_%d_name" % i, line_name_spot(scene, m, c),
                     spec["label"], line_names)

    for i, spec in enumerate(verticals):
        first = not lines and i == 0
        scene.plot_vertical("vertical_%d" % i, spec["x"],
                            "highlight" if first else "boundary")
        if spec.get("label"):
            px, top = scene.at(spec["x"], scene.y_max)
            name_tag(scene, "vertical_%d_name" % i, (px + NAME_GAP, top + 14),
                     spec["label"], line_names)

    for i, spec in enumerate(figure.get("triangles", ())):
        role = "guide" if i and second_triangle == "dashed" else "angle"
        triangle(scene, "tri_%d" % i, spec, role)

    for i, spec in enumerate(segments):
        segment(scene, "segment_%d" % i, spec)
    for i, spec in enumerate(figure.get("right_angles", ())):
        right_angle(scene, "right_%d" % i, spec)

    colour = GREEN if (lines or verticals or segments) else RUST
    exact = [(F(spec["m"]), F(spec["c"])) for spec in lines]
    for i, spec in enumerate(figure.get("points", ())):
        dx, dy = point_offset(scene, spec["x"], spec["y"], exact, segments)
        scene.plot_point("pt_%d" % i, spec["x"], spec["y"],
                         spec.get("label"), colour, dx, dy)

    return scene.result()


# ---- Unnumbered sketches (stage 22: signs of m and c) -----------------

SKETCH_SLOPE = 0.62     # canvas rise per px across, for a rising sketch
SKETCH_OFFSET = 17      # canvas px the line crosses above or below the origin


def sketches(figure):
    """Small axes with no numbers, one line each; only the signs show.

    figure["cases"]: [{"label": "A", "m": 1 or -1, "c": 1 or -1}, ...]
    """
    from .fraction_scene import FractionScene

    cases = figure["cases"]
    scene = FractionScene("lines_sketches", 150)
    width = 360 / len(cases)
    for i, case in enumerate(cases):
        cx, cy = width * (i + 0.5), 66
        name = "sketch_%d" % i
        scene.line(name + "_x", (cx - 46, cy), (cx + 46, cy), "boundary")
        scene.line(name + "_y", (cx, cy + 48), (cx, cy - 48), "boundary")
        scene.label(name + "_xn", (cx + 54, cy), "x", size=11)
        scene.label(name + "_yn", (cx, cy - 56), "y", size=11)
        py = cy - SKETCH_OFFSET * case["c"]
        run = 40
        rise = SKETCH_SLOPE * run * case["m"]
        scene.line(name + "_line", (cx - run, py + rise), (cx + run, py - rise),
                   "highlight")
        scene.label(name + "_name", (cx, cy + 70), case["label"], size=13)
    return scene.result()