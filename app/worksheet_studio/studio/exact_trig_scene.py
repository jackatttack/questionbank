"""The quarter circle in Exact trigonometric values: axes and a line of 1.

Role: present · Part of: worksheet_studio/trigonometry · Pure

    build(fig, width, height)  -> a scene no larger than width by height

OP always has the same length. At 0° and 90° it lies on an axis, so there is
no triangle, no right angle and no angle mark to draw. Field names are in
questionbank/exact_trig_work.py.
"""

import math

from . import geometry_marks as marks
from .geometry_scene import Scene, point


# ---- Settings (editable) ---------------------------------------------

LEFT, RIGHT, TOP, BOTTOM = 26, 24, 20, 24      # room round the axes
PAST = 1.2                   # an axis, compared with the length of OP
ARC = 21                     # radius of the angle mark
NAME = 12.5
ANGLE = 11.5


def build(fig, width, height):
    size = min((width - LEFT - RIGHT) / PAST, (height - TOP - BOTTOM) / PAST)
    reach = PAST * size
    width, height = LEFT + reach + RIGHT, TOP + reach + BOTTOM
    o = LEFT, TOP + reach
    scene = Scene("quarter_circle")

    right, up = (o[0] + reach, o[1]), (o[0], o[1] - reach)
    for name, end, way in (("x", right, 0), ("y", up, -90)):
        scene.line(name + "_axis", o, end, "construction")
        marks.arrow(scene, name + "_axis_tip", end, way, "construction")
    scene.label("x_name", (right[0] + 11, right[1]), "x", size=NAME)
    scene.label("y_name", (up[0], up[1] - 11), "y", size=NAME)
    scene.arc("quarter", o, size, 0, -90, "guide")
    scene.label("name_O", (o[0] - 10, o[1] + 10), "O", size=NAME)

    angle = fig.get("angle")
    if angle is not None:
        radius(scene, fig, o, size, angle)
    result = scene.result()
    result["width"], result["height"] = width, height
    return result


def radius(scene, fig, o, size, angle):
    p = point(o, size, -angle)
    d = p[0], o[1]
    if fig.get("drop"):
        for name, a, b, lit in (("OD", o, d, "across"), ("PD", d, p, "up")):
            scene.line(name, a, b, "highlight" if fig.get(lit)
                       else "boundary")
        marks.right_segments(scene, "right", d, o, p, 9)
        scene.label("name_D", (d[0], d[1] + 12), "D", size=NAME)
    scene.line("OP", o, p, "boundary")
    if 0 < angle < 90:
        scene.arc("angle", o, ARC, 0, -angle, "highlight")
        spot = point(o, ARC + 14, -angle / 2)
        scene.label("angle_name", spot, "%d°" % angle, "angle_label",
                    size=ANGLE)
    scene.dot("dot_P", p)
    away = {0: -45, 90: -45}.get(angle, -angle)
    scene.label("name_P", point(p, 13, away), "P", size=NAME)
    if fig.get("long"):
        middle = (o[0] + p[0]) / 2, (o[1] + p[1]) / 2
        side = {0: 90, 90: 180}.get(angle, -angle - 90)
        scene.label("length_OP", point(middle, 12, side), "1", size=NAME)
