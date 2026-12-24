"""Completing the square drawings: missing corner, copies and adjustment.

Role: present · Part of: worksheet_studio/quadratics · Pure

Approved choices from quadratic_square_gallery_lab.py (22 Dec 2026):
A1 one square, printed beside A4 the shared multiplication grid; B1 two
copies side by side; C1 a number line. The gallery stays the design
record and is never imported. Lengths are never negative, so the square
is only used for x + n. The grid also covers x - n.
"""

from . import expanding_print
from .geometry_scene import Scene


# ---- Settings (editable) ---------------------------------------------

BIG, SMALL = 104, 46             # drawn lengths of x and of the number
COPY_BIG, COPY_SMALL = 84, 40
LINE_LEFT, LINE_RIGHT = 22, 338
CLOSE = 48                       # labels this near turn away from each other
MOST_TICKS = 24                  # above this, one tick for every five
GRID_WIDTH = 170


# ---- Shared pieces ---------------------------------------------------

def finish(scene, height):
    result = scene.result()
    result["width"], result["height"] = 360, height
    return result


def tile(scene, name, x, y, w, h, role, text=None, size=19):
    scene.add(name, "block", role, x=x, y=y, w=w, h=h)
    if text is not None:
        scene.label(name + "_text", (x + w / 2, y + h / 2), text, size=size)


def square(scene, name, x, y, n, corner, big, small, size):
    """x², two strips and the corner. An empty corner is for the student."""
    tile(scene, name + "_x", x, y, big, big, "prime", "x²", size + 3)
    strip = "%dx" % n
    tile(scene, name + "_right", x + big, y, small, big, "prime_2", strip, size)
    tile(scene, name + "_below", x, y + big, big, small, "prime_2", strip, size)
    tile(scene, name + "_corner", x + big, y + big, small, small,
         "prime_3" if corner else "blank", str(n * n) if corner else None, size)
    for tag, at, value in (("x", big / 2, "x"), ("n", big + small / 2, str(n))):
        scene.label("%s_top_%s" % (name, tag), (x + at, y - 13), value, size=size)
        scene.label("%s_left_%s" % (name, tag), (x - 13, y + at), value, size=size)


# ---- The drawings ------------------------------------------------------

def missing_corner(fig):
    scene = Scene("missing_corner")
    square(scene, "whole", 108, 30, fig["n"], fig["corner"], BIG, SMALL, 19)
    return finish(scene, 186)


def corner_grid(fig):
    """The same four products in the shared multiplication grid."""
    n = fig["n"]
    middle = "%dx" % n
    corner = str(n * n) if fig["corner"] else None
    return expanding_print.multiplication_grid(
        {"rows": ["x", str(n)], "columns": ["x", str(n)], "focus": [[1, 1]],
         "cells": [["x²", middle], [middle, corner]]}, GRID_WIDTH)


def copies(fig):
    if fig["copies"] != 2:
        raise ValueError("The approved drawing shows two copies")
    n, corner = fig["n"], fig["corner"]
    scene = Scene("copies")
    for i, x in enumerate((36, 212)):
        square(scene, "copy_%d" % i, x, 30, n, corner, COPY_BIG, COPY_SMALL, 17)
    if corner:
        scene.label("total", (180, 178), "2 × %d = %d" % (n * n, 2 * n * n), size=20)
    return finish(scene, 194 if corner else 162)


def adjustment(fig):
    """From the constant already made to the goal number."""
    made, goal = fig["made"], fig["goal"]
    low, high = min(goal, 0) - 1, max(made, goal) + 1
    right = LINE_RIGHT
    if abs(goal - made) * (right - LINE_LEFT) / (high - low) < CLOSE:
        right -= 26                          # room for a label turned outwards
    unit = (right - LINE_LEFT) / (high - low)

    def at(value):
        return LINE_LEFT + (value - low) * unit

    scene = Scene("adjustment")
    scene.line("axis", (LINE_LEFT, 72), (right, 72), "boundary")
    step = 1 if high - low <= MOST_TICKS else 5
    for value in range(low, high + 1):
        if value % step == 0:
            scene.line("tick_%d" % (value - low), (at(value), 67), (at(value), 77),
                       "construction")
    near = abs(at(goal) - at(made)) < CLOSE
    for name, value, other in (("made", made, goal), ("goal", goal, made)):
        x, anchor = at(value), "middle"
        if near:
            anchor, x = ("end", x + 2) if value < other else ("start", x - 2)
        scene.circle(name, (at(value), 72), 5,
                     "highlight" if name == "goal" else "boundary")
        scene.label(name + "_value", (x, 95), str(value), anchor=anchor, size=18)
        scene.label(name + "_name", (x, 115), name, anchor=anchor, size=15)
    if all(abs(at(0) - at(v)) >= CLOSE for v in (made, goal)):
        scene.label("zero_value", (at(0), 95), "0", size=15)

    start, end = at(made), at(goal)
    way = 1 if end > start else -1
    scene.line("jump", (start, 48), (end, 48), "angle")
    for i, side in enumerate((1, -1)):
        scene.line("jump_tip_%d" % i, (end, 48), (end - 8 * way, 48 + 5 * side), "angle")
    scene.label("step", ((start + end) / 2, 28), "%+d" % (goal - made),
                "angle_label", size=20)
    return finish(scene, 128)


DRAWINGS = {"missing_corner": missing_corner, "copies": copies,
            "adjustment": adjustment}


def build(fig):
    if fig["kind"] not in DRAWINGS:
        raise ValueError("Unsupported square figure: " + str(fig["kind"]))
    return DRAWINGS[fig["kind"]](fig)
