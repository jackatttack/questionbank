"""Connected Quadratics drawings: border, triangle, circle and three forms.

Role: present · Part of: worksheet_studio/quadratics · Pure

Approved choices from quadratic_connected_gallery_lab.py (22 Dec 2026):
A2 broken lengths for the student, A3 cut into pieces for the key, and B2
the circle on clean axes. The gallery stays the design record and is
never imported. The triangle uses the shared geometry marks and the fill
colour of the Pythagoras drawings, with one fixed shape for every
question so that its proportions give nothing away.
"""

from . import expanding_print as art
from . import geometry_marks as marks
from .geometry_scene import Scene
from .quadratic_formula_card import box
from .quadratic_graph_scene import QuadraticGraphScene


# ---- Settings (editable) ---------------------------------------------

PHOTO_WIDE, PHOTO_TALL = 170, 102        # most room for the photograph
BORDER = 36                              # drawn size of x
TRIANGLE_FILL = "#d7eade"                # the Pythagoras drawings' green
POINT_SIZE = 16
LETTER_WIDTH = 0.56
CANVAS = 360


# ---- Shared pieces ---------------------------------------------------

def finish(scene, height):
    result = scene.result()
    result["width"], result["height"] = CANVAS, height
    return result


def tile(scene, name, x, y, w, h, role, text=None, size=16):
    scene.add(name, "block", role, x=x, y=y, w=w, h=h)
    if text is not None:
        scene.label(name + "_text", (x + w / 2, y + h / 2), text, size=size)


def span(scene, name, start, end, text, offset):
    """A measured length: a thin line with end marks and its label."""
    (x1, y1), (x2, y2) = start, end
    across = y1 == y2
    scene.line(name, start, end, "construction")
    for i, (x, y) in enumerate((start, end)):
        a, b = ((x, y - 4), (x, y + 4)) if across else ((x - 4, y), (x + 4, y))
        scene.line("%s_end_%d" % (name, i), a, b, "construction")
    middle = ((x1 + x2) / 2 + (0 if across else offset),
              (y1 + y2) / 2 + (offset if across else 0))
    scene.label(name + "_text", middle, text, size=17)


def photo_size(fig):
    unit = min(PHOTO_WIDE / fig["width"], PHOTO_TALL / fig["height"])
    return fig["width"] * unit, fig["height"] * unit


# ---- The border --------------------------------------------------------

def border(fig):
    wide, tall = photo_size(fig)
    left, top = 84 + BORDER + (PHOTO_WIDE - wide) / 2, 42
    right, bottom = left + wide, top + tall
    scene = Scene("border")
    tile(scene, "outside", left - BORDER, top, wide + 2 * BORDER, tall + 2 * BORDER,
         "prime_2")
    top, bottom = top + BORDER, bottom + BORDER
    tile(scene, "photo", left, top, wide, tall, "prime", "Photograph")
    edges = (left - BORDER, left, right, right + BORDER)
    for i, text in enumerate(("x", "%d cm" % fig["width"], "x")):
        span(scene, "across_%d" % i, (edges[i], 30), (edges[i + 1], 30), text, -16)
    edges, side = (top - BORDER, top, bottom, bottom + BORDER), left - BORDER - 12
    for i, text in enumerate(("x", "%d cm" % fig["height"], "x")):
        span(scene, "down_%d" % i, (side, edges[i]), (side, edges[i + 1]), text,
             -28 if i == 1 else -14)
    return finish(scene, bottom + BORDER + 8)


def border_pieces(fig):
    """The same border cut into nine areas, which add up to the total."""
    wide, tall = photo_size(fig)
    left, top = (CANVAS - wide) / 2, 10 + BORDER
    right, bottom = left + wide, top + tall
    w, h = "%dx" % fig["width"], "%dx" % fig["height"]
    scene = Scene("border_pieces")
    tile(scene, "photo", left, top, wide, tall, "prime",
         str(fig["width"] * fig["height"]), 19)
    for name, x, y, across, down, role, text in (
            ("up", left, top - BORDER, wide, BORDER, "prime_2", w),
            ("down", left, bottom, wide, BORDER, "prime_2", w),
            ("west", left - BORDER, top, BORDER, tall, "prime_2", h),
            ("east", right, top, BORDER, tall, "prime_2", h),
            ("nw", left - BORDER, top - BORDER, BORDER, BORDER, "prime_3", "x²"),
            ("ne", right, top - BORDER, BORDER, BORDER, "prime_3", "x²"),
            ("sw", left - BORDER, bottom, BORDER, BORDER, "prime_3", "x²"),
            ("se", right, bottom, BORDER, BORDER, "prime_3", "x²")):
        tile(scene, name, x, y, across, down, role, text)
    return finish(scene, bottom + BORDER + 10)


# ---- The right-angled triangle ------------------------------------------

def right_triangle(fig):
    labels = fig["labels"]
    corner, across, up = (112, 158), (272, 158), (112, 38)
    scene = Scene("right_triangle")
    marks.shade(scene, "inside", [corner, across, up], TRIANGLE_FILL)
    marks.outline(scene, "side", [corner, across, up])
    marks.right_segments(scene, "right", corner, across, up, 12)
    scene.label("base", (192, 180), labels["base"], size=20)
    scene.label("height", (101, 98), labels["height"], anchor="end", size=20)
    scene.label("longest", (203, 84), labels["longest"], anchor="start", size=20)
    return finish(scene, 196)


# ---- The circle ----------------------------------------------------------

def place_point(scene, x, y, level):
    """(across, down, anchor) that keeps a point's name off the lines."""
    text = "(%d, %d)" % (x, y)
    room = len(text) * POINT_SIZE * LETTER_WIDTH
    px, _ = scene.at(x, y)
    right = px + 13 + room <= CANVAS - 4
    left = px - 13 - room >= 4
    if level:                                # name outside, above the line
        if x >= 0:
            return (13, -14, "start") if right else (-10, 16, "end")
        return (-13, -14, "end") if left else (10, 16, "start")
    if x >= 0:
        return (13, 1, "start") if right else (-12, -12, "end")
    return (13, 8, "start") if abs(x) >= abs(y) else (-13, -4, "end")


def circle_graph(fig):
    radius = fig["radius"]
    reach = radius + 1
    scene = QuadraticGraphScene("circle_graph", (-reach, reach), (-reach, reach),
                                1, 1, 1, 1, sketch=True, height=292 + 60)
    if abs(scene.x_scale - scene.y_scale) > 1e-9:
        raise ValueError("A circle needs equal scales")
    scene.circle("circle", scene.at(0, 0), radius * scene.x_scale, "highlight")
    for i, (gradient, start) in enumerate(fig["lines"]):
        scene.straight("line_%d" % i, gradient, start, "boundary")
    points = [tuple(p) for p in fig.get("points", ())]
    for name, x, y, text, dx, dy in (
            ("east", radius, 0, radius, 11, 14), ("west", -radius, 0, -radius, -15, 14),
            ("north", 0, radius, radius, -13, -10),
            ("south", 0, -radius, -radius, -16, 12)):
        if (x, y) not in points:
            scene.note("axis_" + name, x, y, str(text), dx=dx, dy=dy, size=POINT_SIZE)
    level = fig["lines"][0][0] == 0
    for i, (x, y) in enumerate(points):
        dx, dy, anchor = place_point(scene, x, y, level)
        scene.mark("point_%d" % i, x, y, False)
        scene.note("name_%d" % i, x, y, "(%d, %d)" % (x, y), dx=dx, dy=dy,
                   anchor=anchor, size=POINT_SIZE)
    return scene.result()


# ---- Three equal forms ---------------------------------------------------

def three_forms(fig, width, typeset):
    each = (min(width, 510) - 2 * 14) / 3
    cells = []
    for i, form in enumerate(fig["forms"], 1):
        cells.append("[%s]" % box(
            '#align(center)[#text(9.5pt,fill:rust,weight:"bold")[%s]\n#v(7pt)\n'
            "#text(14pt)[%s]]" % (art.text("Form %d" % i), typeset(form)),
            round(each, 2)))
    return "#grid(columns:3,column-gutter:14pt,\n%s)" % ",\n".join(cells)


CARDS = {"three_forms": three_forms}
DRAWINGS = {"border": border, "border_pieces": border_pieces,
            "right_triangle": right_triangle, "circle_graph": circle_graph}


def build(fig):
    if fig["kind"] not in DRAWINGS:
        raise ValueError("Unsupported connected figure: " + str(fig["kind"]))
    return DRAWINGS[fig["kind"]](fig)
