"""Solving drawings: the zero-product columns and the lost solution.

Role: present · Part of: worksheet_studio/quadratics · Pure

Approved choices from quadratic_solving_gallery_lab.py (22 Dec 2026):
A3, two columns joined by "or", and B1, factorising beside dividing by x.
The gallery stays the design record and is never imported. The rectangle
is the shared geometry_scene drawing, trimmed to its labels.
"""

from . import geometry_scene
from .geometry_scene import Scene


# ---- Settings (editable) ---------------------------------------------

LEFT, MIDDLE, RIGHT = 92, 180, 268       # the canvas is 360 wide
RULE = 42                                # height of the line under the product
ROW = 42                                 # distance between rows of working
BLANK_HEIGHT = 112                       # writing room in a blank column


def finish(scene, height):
    result = scene.result()
    result["width"], result["height"] = 360, height
    return result


def zero_product(fig):
    """columns holds each side's lines of working. None is a blank."""
    columns = fig["columns"]
    rows = max(len(column) for column in columns)
    blank = columns[0][0] is None
    room = BLANK_HEIGHT if blank else max(rows * ROW + 14, 64)
    centre = RULE + room / 2

    scene = Scene("zero_product")
    scene.label("product", (MIDDLE, 20), fig["product"], size=22)
    scene.line("rule", (24, RULE), (336, RULE), "grid")
    scene.line("divide_top", (MIDDLE, RULE), (MIDDLE, centre - 15), "guide")
    scene.line("divide_bottom", (MIDDLE, centre + 15), (MIDDLE, RULE + room), "guide")
    scene.label("or", (MIDDLE, centre), "or", "angle_label", size=19)
    for i, (column, x) in enumerate(zip(columns, (LEFT, RIGHT))):
        for j, text in enumerate(column):
            if text is not None:
                y = centre + (j - (rows - 1) / 2) * ROW
                scene.label("line_%d_%d" % (i, j), (x, y), text, size=20)
    return finish(scene, RULE + room + 4)


def lost_root(fig):
    k = fig["multiple"]
    scene = Scene("lost_root")
    scene.label("start", (MIDDLE, 20), "x² = %dx" % k, size=22)
    scene.label("good", (LEFT, 56), "Factorise", size=16)
    scene.label("bad", (RIGHT, 56), "Divide by x", "angle_label", size=16)
    scene.line("divide", (MIDDLE, 46), (MIDDLE, 176), "guide")
    for i, text in enumerate(("x² - %dx = 0" % k, "x(x - %d) = 0" % k)):
        scene.label("good_%d" % i, (LEFT, 86 + 28 * i), text, size=18)
    for name, x, role, text in (
            ("good_a", LEFT - 38, "prime", "x = 0"),
            ("good_b", LEFT + 38, "prime", "x = %d" % k),
            ("lost", RIGHT - 38, "blank", "lost"),
            ("kept", RIGHT + 38, "prime", "x = %d" % k)):
        scene.add(name, "block", role, x=x - 34, y=142, w=68, h=32)
        scene.label(name + "_text", (x, 158), text, size=17)
    return finish(scene, 184)


def rectangle(fig):
    result = geometry_scene.rectilinear({"shape": "rectangle",
                                         "labels": fig["labels"]})
    result["height"] = 182
    return result


DRAWINGS = {"zero_product": zero_product, "lost_root": lost_root,
            "rectangle_area": rectangle}


def build(fig):
    if fig["kind"] not in DRAWINGS:
        raise ValueError("Unsupported solving figure: " + str(fig["kind"]))
    return DRAWINGS[fig["kind"]](fig)
