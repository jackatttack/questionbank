"""Shapes with curved edges, as public drawing data.

Role: contracts · Part of: questionbank/measures · Pure

A figure has kind "round_shape". Coordinates are true lengths with y upwards,
and directions are degrees anticlockwise from the positive horizontal.

    lines    {"a", "b", "role"}
    arcs     {"centre", "radius", "from", "sweep", "role"}
    fills    {"tone", "path"}: points and arcs, in order round the edge
    sizes    {"text", "a", "b", "side", "apart"}: a label beside a length.
             side is 1 for the left of a to b. apart draws it as a separate
             arrow beside the shape.
    names    {"text", "at", "towards"}
    angles   {"at", "from", "sweep", "label"}: a right angle without a label
             is drawn as a square
    dots     points

Roles are boundary, guide, construction and highlight. The picture is made by
studio/round_scene.py.
"""

import math


def polar(centre, radius, degrees):
    turn = math.radians(degrees)
    return [centre[0] + radius * math.cos(turn),
            centre[1] + radius * math.sin(turn)]


def line(a, b, role="boundary"):
    return {"a": list(a), "b": list(b), "role": role}


def arc(centre, radius, start=0, sweep=360, role="boundary"):
    return {"centre": list(centre), "radius": radius, "from": start,
            "sweep": sweep, "role": role}


def fill(path, tone="green"):
    return {"tone": tone, "path": path}


def size(text, a, b, side=1, apart=False):
    return {"text": str(text), "a": list(a), "b": list(b), "side": side,
            "apart": apart}


def name(text, at, towards):
    return {"text": text, "at": list(at), "towards": towards}


def angle(at, start, sweep, label=None):
    return {"at": list(at), "from": start, "sweep": sweep, "label": label}


def figure(lines=(), arcs=(), fills=(), sizes=(), names=(), angles=(),
           dots=()):
    return {"kind": "round_shape", "lines": list(lines), "arcs": list(arcs),
            "fills": list(fills), "sizes": list(sizes), "names": list(names),
            "angles": list(angles), "dots": [list(d) for d in dots]}


# ---- Common shapes ---------------------------------------------------

O = (0.0, 0.0)


def circle(radius, label, diameter=False, turn=30, shaded=True):
    """A circle with its radius or its diameter marked."""
    end = polar(O, radius, turn)
    start = polar(O, radius, turn + 180) if diameter else O
    return figure(
        lines=[line(start, end, "construction")], arcs=[arc(O, radius)],
        fills=[fill([arc(O, radius)])] if shaded else (),
        sizes=[size(label, start, end)], dots=[O])


def sector(radius, sweep, start, label=None, turn=None, tone="green",
           rest=False):
    """A sector. turn is the printed angle. rest draws the whole circle."""
    first, last = polar(O, radius, start), polar(O, radius, start + sweep)
    arcs = [arc(O, radius, start, sweep)]
    if rest:
        arcs.append(arc(O, radius, start + sweep, 360 - sweep))
    marks = [angle(O, start, sweep, turn)] if turn or sweep == 90 else []
    return figure(
        lines=[line(O, first), line(O, last)], arcs=arcs,
        fills=[fill([list(O), arc(O, radius, start, sweep)], tone)],
        sizes=[size(label, O, first, -1)] if label else (), angles=marks,
        dots=[O])
