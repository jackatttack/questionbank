"""Drawings for Standard form: place value, powers, counting and scale.

Role: present · Part of: worksheet_studio/standard_form · Pure

Looks chosen by the teacher from standard_form_gallery_lab.py: C3 digits
crossing the units boundary, D2 powers in both directions, E3 opposing changes,
F1 and F2 counting, G1 a scale of powers. Backgrounds are drawn first and every
arrow label has its own lane. The gallery is never imported. Field names are
described in questionbank/standard_form_work.py.
"""

from questionbank.standard_form_model import full, power, ten

from . import geometry_marks
from .geometry_scene import Scene


# ---- Settings (editable) ---------------------------------------------

MINT, PEACH, PALE = "#deeee4", "#f7e6da", "#eef4ec"
COLUMN = 50                  # one place-value column
ROW = 38                     # one value in a place-value chart
NAMES = 74                   # room for the names of the rows
CELL = 42                    # one digit of a counted number
STEP = 42                    # between two powers in the pattern
SCALE_STEP = 27              # between two powers on the scale


# ---- Pieces ----------------------------------------------------------

def box(scene, name, x, y, w, h, colour):
    scene.add(name, "area", "fill", colour=colour, commands=[
        ["M", x, y], ["L", x + w, y], ["L", x + w, y + h], ["L", x, y + h],
        ["Z"]])


def blank(scene, name, x, y, w, h):
    """An empty box for the student to write in."""
    scene.add(name, "block", "blank", x=x, y=y, w=w, h=h)


def arrow(scene, name, a, b, role):
    scene.line(name, a, b, role)
    geometry_marks.arrow(scene, name + "_head", b,
                         geometry_marks.direction(a, b), role)


def finished(scene, width, height):
    result = scene.result()
    result["width"], result["height"] = width, height
    return result


# ---- Studies ---------------------------------------------------------

def places(fig):
    """Digits in fixed columns. The decimal point never moves."""
    scene = Scene("places")
    high, low, rows = fig["high"], fig["low"], fig["rows"]
    columns = list(range(high, low - 1, -1))
    top, left = 30, NAMES
    width = left + COLUMN * len(columns) + 4
    bottom = top + ROW * len(rows)
    edge = left + COLUMN * (high + 1)

    def x_of(column):
        return left + COLUMN * (high - column + 0.5)

    box(scene, "head", left, 2, COLUMN * len(columns), top - 2, PALE)
    for r, row in enumerate(rows):
        if row["band"] and row["digits"]:
            first, last = row["band"]
            box(scene, "band_%d" % r, x_of(first) - COLUMN / 2 + 4,
                top + ROW * r + 5, COLUMN * (first - last + 1) - 8, ROW - 10,
                MINT)
    for i in range(len(columns) + 1):
        x = left + COLUMN * i
        if x != edge:
            scene.line("column_%d" % i, (x, 2), (x, bottom), "grid")
    for r in range(len(rows) + 1):
        y = top + ROW * r
        scene.line("row_%d" % r, (left, y), (width - 4, y), "guide_solid")
    scene.line("point", (edge, 2), (edge, bottom), "angle")
    for column in columns:
        scene.label("head_%d" % (column - low), (x_of(column), 16),
                    full(ten(column)), size=13)
    for r, row in enumerate(rows):
        y = top + ROW * (r + 0.5)
        scene.label("name_%d" % r, (left - 8, y), row["label"], "angle_label",
                    anchor="end", size=15)
        for column, digit in row["digits"]:
            scene.label("digit_%d_%d" % (r, column - low), (x_of(column), y),
                        digit, size=23)
        if any(column < 0 for column, _ in row["digits"]):
            scene.circle("dot_%d" % r, (edge, y + 8), 3, "centre")
    return finished(scene, width, bottom + 3)


def powers(fig):
    """Each row is one tenth of the row above. None leaves a box."""
    scene = Scene("powers")
    rows = fig["rows"]
    left, width = 78, 360
    for i, (n, _) in enumerate(rows):
        if n == 0:
            box(scene, "zero", left, 20 + STEP * i - 16, 204, 32, PEACH)
    for i, (n, value) in enumerate(rows):
        y = 20 + STEP * i
        scene.label("power_%d" % i, (left + 42, y), power(n), size=20)
        scene.label("equals_%d" % i, (left + 84, y), "=", size=18)
        if value is None:
            blank(scene, "answer_%d" % i, left + 108, y - 14, 82, 28)
        else:
            scene.label("value_%d" % i, (left + 149, y), value, size=20)
        if i == len(rows) - 1:
            continue
        up, down, half = left - 16, left + 220, y + STEP / 2
        arrow(scene, "up_%d" % i, (up, half + 12), (up, half - 12), "angle")
        arrow(scene, "down_%d" % i, (down, half - 12), (down, half + 12),
              "construction")
        scene.label("times_%d" % i, (up - 12, half), "× 10", "angle_label",
                    anchor="end", size=14)
        scene.label("divide_%d" % i, (down + 12, half), "÷ 10",
                    anchor="start", size=14)
    return finished(scene, width, 40 + STEP * (len(rows) - 1))


def count(fig):
    """A number in cells. Counted cells are shaded and numbered."""
    scene = Scene("count")
    x, place = 6, 0
    marks, boxes = fig["marks"], fig["boxes"]
    for symbol in fig["number"]:
        if symbol == ".":
            scene.circle("dot", (x + 2, 36), 3, "centre")
            x += 6
            continue
        if place < marks:
            box(scene, "cell_%d" % place, x + 2, 4, CELL - 4, 40, MINT)
        scene.label("digit_%d" % place, (x + CELL / 2, 24), symbol, size=26)
        if place < marks:
            scene.label("count_%d" % place, (x + CELL / 2, 59),
                        str(place + 1), "angle_label", size=16)
        elif boxes:
            blank(scene, "box_%d" % place, x + 7, 52, CELL - 14, 22)
        x += CELL
        place += 1
    return finished(scene, x + 6, 78 if boxes else 72 if marks else 48)


def products(fig):
    """The coefficient and the power change in opposite ways."""
    scene = Scene("products")
    rows = fig["rows"]
    left, step = 78, 44
    box(scene, "kept", left, 20 + step * fig["keep"] - 17, 204, 34, MINT)
    for i, (first, n) in enumerate(rows):
        y = 20 + step * i
        scene.label("first_%d" % i, (left + 86, y), first, anchor="end",
                    size=20)
        scene.label("times_%d" % i, (left + 108, y), "×", size=18)
        scene.label("power_%d" % i, (left + 130, y), power(n),
                    anchor="start", size=20)
        if i == len(rows) - 1:
            continue
        half = y + step / 2
        for side, sign, x, role in (("a", "÷ 10", left - 14, "construction"),
                                    ("b", "× 10", left + 218, "angle")):
            arrow(scene, side + "_%d" % i, (x, half - 12), (x, half + 12), role)
            scene.label(side + "_label_%d" % i,
                        (x - 12 if side == "a" else x + 12, half), sign,
                        "label" if side == "a" else "angle_label",
                        anchor="end" if side == "a" else "start", size=14)
    return finished(scene, 360, 40 + step * (len(rows) - 1))


def scale(fig):
    """Powers at equal steps. Each step up is ten times as large."""
    scene = Scene("scale")
    exponents = list(range(fig["high"], fig["low"] - 1, -1))
    axis, top = 62, 16
    bottom = top + SCALE_STEP * (len(exponents) - 1)
    scene.line("axis", (axis, top), (axis, bottom))
    for i, n in enumerate(exponents):
        y = top + SCALE_STEP * i
        scene.line("tick_%d" % i, (axis - 5, y), (axis + 5, y),
                   "angle" if n == 0 else "boundary")
        scene.label("power_%d" % i, (axis - 13, y), power(n),
                    "angle_label" if n == 0 else "label", anchor="end", size=16)
    x = axis + 26
    arrow(scene, "up", (x, bottom - 8), (x, top + 8), "angle")
    for i, words in enumerate(("each step", "up is", "10 times", "as large")):
        scene.label("words_%d" % i, (x + 12, (top + bottom) / 2 - 27 + 18 * i),
                    words, "angle_label", anchor="start", size=13)
    return finished(scene, 168, bottom + 16)


def orbits(fig):
    """Two planets on a line through their star, drawn to scale."""
    scene = Scene("orbits")
    near, far, same = fig["near"], fig["far"], fig["same_side"]
    width, margin, y = 360, 34, 34
    low, high = (0, far) if same else (-near, far)
    unit = (width - 2 * margin) / (high - low)

    def x_of(cm):
        return margin + (cm - low) * unit
    spots = (("star", 0, "star"),
             ("first", near if same else -near, fig["names"][0]),
             ("second", far, fig["names"][1]))
    scene.line("line", (x_of(low), y), (x_of(high), y), "guide_solid")
    for name, cm, text in spots:
        scene.circle(name, (x_of(cm), y), 7 if name == "star" else 5, "centre")
        scene.label(name + "_name", (x_of(cm), y - 21), text, size=15)
    start = x_of(near if same else -near)
    scene.line("gap", (start, y + 24), (x_of(far), y + 24), "angle")
    for i, x in enumerate((start, x_of(far))):
        scene.line("gap_end_%d" % i, (x, y + 18), (x, y + 30), "angle")
    scene.label("gap_name", ((start + x_of(far)) / 2, y + 42),
                "%d cm" % (far - near if same else far + near), "angle_label",
                size=15)
    return finished(scene, width, y + 56)


STUDIES = {"places": places, "powers": powers, "count": count,
           "products": products, "scale": scale, "orbits": orbits}


def build(fig):
    return STUDIES[fig["study"]](fig)
