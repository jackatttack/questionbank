"""Diagrams for vector routes and proofs: triangles, parallelograms and chains.

Role: present · Part of: worksheet_studio/transformations · Pure

    build(fig, width, height)  -> a scene no larger than width by height

There is no grid and no scale, so nothing can be measured. A side that is a
named vector has its arrow in the middle and its bold letter beside it, the way
an exam paper draws it. Field names are in questionbank/vector_work.py.
"""

from fractions import Fraction as F
import math

from . import geometry_marks as marks
from .geometry_scene import Scene
from .transform_scene import DOT, Names, box_at


# ---- Settings (editable) ---------------------------------------------

EDGE = 20                    # room round a shape for its names
NAME = 12.5
HEAD = 8                     # length of an arrowhead
HEADS = (.54, .7, .32, .8)   # places along a side for its arrowhead
ROUTE = "angle"


def build(fig, width, height):
    points = {n: tuple(float(F(v)) for v in p)
              for n, p in fig["points"].items()}
    xs, ys = zip(*points.values())
    wide, high = max(xs) - min(xs), max(ys) - min(ys)
    unit = min((width - 2 * EDGE) / max(wide, 1),
               (height - 2 * EDGE) / max(high, 1))
    at = {n: (EDGE + (x - min(xs)) * unit, EDGE + (max(ys) - y) * unit)
          for n, (x, y) in points.items()}
    size = wide * unit + 2 * EDGE, high * unit + 2 * EDGE

    scene = Scene("vectors")
    names = Names(scene, (0, 0, *size))
    middle = (sum(p[0] for p in at.values()) / len(at),
              sum(p[1] for p in at.values()) / len(at))

    def line(name, a, b, role, weight):
        scene.line(name, at[a], at[b], role)
        names.lines.append((at[a], at[b], weight))

    for i, (a, b) in enumerate(fig.get("lines", ())):
        line("line_%d" % i, a, b, "boundary", 10)
    for i, (a, b) in enumerate(fig.get("dashed", ())):
        line("dashed_%d" % i, a, b, "guide", 6)
    tips = []
    for i, row in enumerate(fig.get("arrows", ())):
        line("arrow_%d" % i, row["from"], row["to"], "boundary", 10)
        tips.append(free_place(at, row["from"], row["to"]))
        head(scene, "arrow_%d_tip" % i, at[row["from"]], at[row["to"]],
             "boundary", tips[-1])
    route = fig.get("route", ())
    for i, (a, b) in enumerate(zip(route, route[1:])):
        line("route_%d" % i, a, b, ROUTE, 10)
        # Going backwards, the two arrowheads must not meet.
        others = [along(at[row["from"]], at[row["to"]], tip)
                  for row, tip in zip(fig.get("arrows", ()), tips)
                  if (row["from"], row["to"]) != (a, b)]
        head(scene, "route_%d_tip" % i, at[a], at[b], ROUTE,
             free_place(at, a, b, others))

    for n, (x, y) in at.items():
        names.dots.append((x - DOT, y - DOT, x + DOT, y + DOT))
        scene.add("dot_" + n, "area", "fill", colour="#174e42", commands=[
            ["M", x - DOT, y], ["A", DOT, DOT, 0, 1, 0, x + DOT, y],
            ["A", DOT, DOT, 0, 1, 0, x - DOT, y], ["Z"]])

    for i, row in enumerate(fig.get("arrows", ())):
        a, b = at[row["from"]], at[row["to"]]
        beside(names, "vector_%d" % i, a, b, row["name"], middle, tips[i])
    for n, p in at.items():
        away = math.degrees(math.atan2(p[1] - middle[1], p[0] - middle[0]))
        names.place("name_" + n, p, n, "label", away, NAME,
                    reaches=(11, 13.5, 16.5))

    result = scene.result()
    result["width"], result["height"] = size
    result["schematic"] = True
    return result


def along(a, b, part):
    return tuple(p + part * (q - p) for p, q in zip(a, b))


def free_place(at, first, last, others=()):
    """The first place for an arrowhead clear of other points and heads."""
    a, b = at[first], at[last]
    size = math.dist(a, b)
    best = None
    for part in HEADS:
        tip = along(a, b, part)
        room = min([math.dist(tip, p) for n, p in at.items()
                    if n not in (first, last)] + [size]
                   + [math.dist(tip, p) - 4 for p in others])
        if room >= 14:
            return part
        if best is None or room > best[0]:
            best = room, part
    return best[1]


def head(scene, name, a, b, role, part):
    marks.arrow(scene, name, along(a, b, part), math.degrees(math.atan2(
        b[1] - a[1], b[0] - a[0])), role, HEAD)


def beside(names, name, a, b, text, middle, tip):
    """A vector's letter, next to its arrowhead and outside the shape."""
    length = math.dist(a, b)
    normal = (b[1] - a[1]) / length, (a[0] - b[0]) / length
    half = tuple((p + q) / 2 for p, q in zip(a, b))
    if sum(n * (h - m) for n, h, m in zip(normal, half, middle)) < 0:
        normal = -normal[0], -normal[1]
    best = None
    for part in (tip - .04, tip - .12, tip + .06, tip - .2, tip + .14):
        for side in (1, -1):
            for reach in (11, 14):
                x, y = (p + part * (q - p) + side * reach * n
                        for p, q, n in zip(a, b, normal))
                box = box_at(x, y, "a", NAME)
                cost = (names.cost(box, None, 0) + abs(part - tip) * 4
                        + (side < 0) * 3 + (reach > 11))
                if best is None or cost < best[0]:
                    best = cost, x, y, box
    _, x, y, box = best
    names.taken.append(box)
    names.scene.label(name, (x, y), text, "label", size=NAME)
