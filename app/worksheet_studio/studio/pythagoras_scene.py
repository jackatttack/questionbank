"""Pythagoras drawings: Trigonometry's right triangle plus the two new
pictures the teacher picked.

Role: present · Part of: worksheet_studio/pythagoras · Pure

right_triangle figures go straight to trig_scene, so Pythagoras triangles
look exactly like Trigonometry's (gallery pick A1). pythagoras_squares is
card B3 (squares on the sides with the unit squares drawn) and
general_triangle card C1 (two sides and the angle between them, no right
angle). Every drawing is trimmed to its content (geometry_layout.trim) so
the paper can size it by height. pythagoras_gallery_lab.py stays as the
design record.
"""

import math

from .geometry_scene import Scene, WIDTH, HEIGHT, point
from . import trig_scene
from . import geometry_layout as layout
from . import geometry_marks as marks
from .geometry_layout import trim


# ---- Settings (editable) ---------------------------------------------

GREEN = "#d7eade"        # the Angles gallery fills
PEACH = "#f7dfcf"
SQUARES_MARGIN = 24
SMALL_SIZE = 15          # side lengths inside the small triangle
AREA_SIZE = 19
SMALL_RIGHT = 9          # right-angle mark inside the small triangle
ANGLE_RADIUS = 26
ANGLE_SIZE = 16


# ---- Small pieces ------------------------------------------------------

# Existing public names remain available to galleries and saved editions.
fit = layout.fit
unit = layout.unit
along = layout.along
middle = layout.middle
centre_of = layout.centre_of

shade = marks.shade
outline = marks.outline
right_mark = marks.right_segments


def unit_grid(scene, name, square, count):
    p0, p1, _, p3 = square
    u = (p1[0] - p0[0], p1[1] - p0[1])
    v = (p3[0] - p0[0], p3[1] - p0[1])
    for k in range(1, count):
        t = k / count
        start = (p0[0] + u[0] * t, p0[1] + u[1] * t)
        scene.line("%s_u%d" % (name, k), start,
                   (start[0] + v[0], start[1] + v[1]), "grid")
        start = (p0[0] + v[0] * t, p0[1] + v[1] * t)
        scene.line("%s_v%d" % (name, k), start,
                   (start[0] + u[0], start[1] + u[1]), "grid")


# ---- Squares on the sides (pick B3) -------------------------------------

def squares(figure):
    up, across = figure["legs"]          # vertical and horizontal sides
    longest = math.hypot(up, across)
    whole = all(float(v).is_integer() for v in (up, across, longest))
    p = fit({
        "O": (0, 0), "X": (across, 0), "Y": (0, up),
        "X2": (across, -across), "O2": (0, -across),
        "O3": (-up, 0), "Y3": (-up, up),
        "X4": (across + up, across), "Y4": (up, up + across),
    }, SQUARES_MARGIN)
    o, x, y = p["O"], p["X"], p["Y"]
    on_across = [o, x, p["X2"], p["O2"]]
    on_up = [o, p["O3"], p["Y3"], y]
    on_long = [x, p["X4"], p["Y4"], y]

    scene = Scene("pythagoras_squares")
    shade(scene, "fill_across", on_across, GREEN)
    shade(scene, "fill_up", on_up, GREEN)
    shade(scene, "fill_long", on_long, PEACH)
    if whole:
        unit_grid(scene, "grid_across", on_across, int(across))
        unit_grid(scene, "grid_up", on_up, int(up))
        unit_grid(scene, "grid_long", on_long, int(longest))
    outline(scene, "square_across", on_across, "construction")
    outline(scene, "square_up", on_up, "construction")
    outline(scene, "square_long", on_long, "construction")
    outline(scene, "triangle", [o, x, y])
    right_mark(scene, "right", o, x, y, SMALL_RIGHT)

    inner = centre_of([o, x, y])
    for name, a, b, text, gap in (("across", o, x, across, 11),
                                  ("up", o, y, up, 11),
                                  ("long", x, y, longest, 9)):
        m = middle(a, b)
        scene.label("len_" + name, along(m, unit(m, inner), gap),
                    "%g" % text, size=SMALL_SIZE)
    if figure.get("areas"):
        for name, square, side in (("across", on_across, across),
                                   ("up", on_up, up), ("long", on_long, longest)):
            scene.label("area_" + name, centre_of(square), "%g" % (side * side),
                        size=AREA_SIZE)
    return scene.result()


# ---- A triangle with no right angle (pick C1) ---------------------------

def general(figure):
    points = trig_scene.fit(figure["vertices"])
    scene = Scene("general_triangle")
    scene.polygon(points, ["side_2", "side_0", "side_1"])

    at = figure["angle"]["at"]
    corner = points[at]
    p, q = [points[i] for i in range(3) if i != at]
    start = math.degrees(math.atan2(p[1] - corner[1], p[0] - corner[0]))
    end = math.degrees(math.atan2(q[1] - corner[1], q[0] - corner[0]))
    sweep = (end - start + 180) % 360 - 180
    scene.arc("angle_arc", corner, ANGLE_RADIUS, start, sweep, "angle")
    scene.label("angle_label",
                point(corner, ANGLE_RADIUS + 19, start + sweep / 2),
                figure["angle"]["label"], role="angle_label", size=ANGLE_SIZE)

    for index, side in enumerate(figure["sides"]):
        label = side.get("label")
        if label is None:
            continue
        i, j = side["ends"]
        remaining = ({0, 1, 2} - {i, j}).pop()
        scene.label("label_%d" % index,
                    trig_scene.outside(points[i], points[j], points[remaining]),
                    label, size=trig_scene.SIDE_SIZE)
    return scene.result()


# ---- Block B shapes (picks D1, D3, C3, E1, F1, F2) -----------------------

TONES = {"green": GREEN, "peach": PEACH}
SHAPE_MARGIN = 34
SHAPE_LENGTH_SIZE = 20
SHAPE_NAME_SIZE = 19
SHAPE_NAME_GAP = 16
SHAPE_LABEL_GAP = 18
SHAPE_RIGHT = 11


ticks = marks.ticks


def shape(figure):
    """One drawing from points, segments, fills, marks and an optional circle."""
    raw = {key: tuple(p) for key, p in figure["points"].items()}
    frame = dict(raw)
    circle = figure.get("circle")
    if circle:
        cx, cy = raw[circle["centre"]]
        tx, ty = raw[circle["through"]]
        r = math.hypot(tx - cx, ty - cy)
        frame.update({"_e": (cx + r, cy), "_w": (cx - r, cy),
                      "_n": (cx, cy + r), "_s": (cx, cy - r)})
    p = fit(frame, SHAPE_MARGIN)
    scene = Scene("pythagoras_shape")

    for i, f in enumerate(figure.get("fills", ())):
        shade(scene, "fill_%d" % i, [p[n] for n in f["corners"]], TONES[f["tone"]])
    if circle:
        centre, through = p[circle["centre"]], p[circle["through"]]
        scene.circle("circle", centre,
                     math.hypot(through[0] - centre[0], through[1] - centre[1]))
    for i, s in enumerate(figure["segments"]):
        a, b = (p[n] for n in s["ends"])
        scene.line("segment_%d" % i, a, b, s.get("role", "boundary"))
    for i, (corner, first, second) in enumerate(figure.get("rights", ())):
        right_mark(scene, "right_%d" % i, p[corner], p[first], p[second],
                   SHAPE_RIGHT)
    for i, t in enumerate(figure.get("ticks", ())):
        ticks(scene, "tick_%d" % i, p[t["ends"][0]], p[t["ends"][1]], t["count"])
    for name in figure.get("dots", ()):
        scene.dot("dot_" + name, p[name])

    figure_middle = centre_of([p[n] for n in raw])
    for i, s in enumerate(figure["segments"]):
        if s.get("label") is None:
            continue
        a, b = (p[n] for n in s["ends"])
        m = middle(a, b)
        away = p[s["away"]] if s.get("away") else figure_middle
        u = unit(a, b)
        normal = (-u[1], u[0])
        if (away[0] - m[0]) * normal[0] + (away[1] - m[1]) * normal[1] > 0:
            normal = (-normal[0], -normal[1])
        scene.label("length_%d" % i, along(m, normal, SHAPE_LABEL_GAP),
                    s["label"], size=SHAPE_LENGTH_SIZE)

    offsets = figure.get("offsets", {})
    for name in figure.get("names", ()):
        spot = p[name]
        if name in offsets:
            dx, dy = offsets[name]
            place = (spot[0] + dx, spot[1] + dy)
        else:
            place = along(spot, unit(figure_middle, spot), SHAPE_NAME_GAP)
            place = (place[0], place[1] + 6)
        text = figure.get("display", {}).get(name, name)
        scene.label("name_" + name, place, text, size=SHAPE_NAME_SIZE)
    return scene.result()


# ---- Entry ---------------------------------------------------------------

def build(figure):
    """The drawing for one public Pythagoras figure, trimmed to its content."""
    kind = figure["kind"]
    if kind == "right_triangle":
        return trim(trig_scene.layout(figure))
    if kind == "pythagoras_squares":
        return trim(squares(figure))
    if kind == "general_triangle":
        return trim(general(figure))
    if kind == "pythagoras_shape":
        return trim(shape(figure))
    if kind == "right_trapezium":
        from . import trapezium_scene
        return trim(trapezium_scene.layout(figure))
    if kind == "coordinate_grid":
        from . import coordinate_plot
        return coordinate_plot.plot(figure)
    raise ValueError("Unsupported Pythagoras figure: " + str(kind))