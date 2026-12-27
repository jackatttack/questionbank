"""Draws a ladder's own diagram with the pen, so that it can be edited.

Role: present · Part of: worksheet_studio/teaching_cards

    from studio import probability_scene, scene_ink
    fig = probability_scene.counters({"items": "RRBB"})
    scene_ink.draw(canvas, fig, 300, 290, 1.8)

fig is what any *_scene.py file returns: nodes, a width and a height. It is
centred on x, y and made the size you give. So a card, a facts page and the
printed ladder all show the same drawing, from one place.

draw(..., leave=("counter_3",)) omits counter_3 and its parts such as
counter_3_rim, while keeping counter_30.
A node it does not know is an error, never a gap.
"""
from math import atan2, cos, degrees, radians, sin
from unicodedata import normalize

from .card_ink import BLUE, INK
from .chart_kit import sector
from .shape_kit import fill as shade

# What a line is for decides its colour, unless pens says something else.
PENS = {"grid": "c3cec5", "guide_solid": BLUE, "level": "b6c4c0",
        "highlight": "a3462c", "angle": "a3462c"}
PLAIN = "eef4ec"         # the inside of a shape that names no colour


def plain(text):
    """The hand has one a, and a diagram may print the slanted one of maths."""
    return "".join(normalize("NFKC", letter) if "\U0001d400" <= letter <=
                   "\U0001d7ff" else letter for letter in str(text))


def curve(centre, radius, start, sweep):
    count = max(12, round(abs(sweep) / 3))
    return [(centre[0] + radius * cos(radians(start + sweep * i / count)),
             centre[1] + radius * sin(radians(start + sweep * i / count)))
            for i in range(count + 1)]


def is_disc(commands):
    return [step[0] for step in commands] == ["M", "A", "A", "Z"]


def is_box(commands):
    points = [step[1:] for step in commands if step[0] != "Z"]
    return (all(step[0] in "MLZ" for step in commands) and len(points) == 4
            and len({x for x, _ in points}) == len({y for _, y in points}) == 2)


def corners(commands):
    """The corners of a shape with straight sides and no dents, or None."""
    points = [tuple(step[1:]) for step in commands if step[0] != "Z"]
    if not all(step[0] in "MLZ" for step in commands) or len(points) < 3:
        return None
    bends = [(b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])
              for a, b, c in zip(points, points[1:] + points[:1],
                                 points[2:] + points[:2])]
    return points if min(bends) >= -1e-6 or max(bends) <= 1e-6 else None


def span(points, y):
    """Where a level line enters and leaves the shape."""
    cuts = []
    for (a, b), (u, v) in zip(points, points[1:] + points[:1]):
        if min(b, v) - 1e-9 <= y <= max(b, v) + 1e-9:
            cuts += [a, u] if abs(b - v) < 1e-9 else [
                a + (u - a) * (y - b) / (v - b)]
    return min(cuts), max(cuts)


def is_sector(commands):
    """A slice of a pie, going clockwise from its first edge."""
    return ([step[0] for step in commands] == ["M", "L", "A", "Z"]
            and commands[2][1] == commands[2][2])


def turns(commands):
    """Where a slice starts, clockwise from the top, and how far it goes."""
    (_, x, y), (_, *one), (*_, large, _, u, v) = commands[:3]
    start, end = (degrees(atan2(a - x, y - b)) % 360 for a, b in (one, (u, v)))
    # Both edges meet for a whole turn, and only the flag can say so.
    whole = large and min(abs(end - start), 360 - abs(end - start)) < 1e-6
    return start, 360.0 if whole else (end - start) % 360


def draw(c, fig, x, y, size=1, leave=(), pens=None):
    pens = dict(PENS, **(pens or {}))

    def at(point):
        return (x + (point[0] - fig["width"] / 2) * size,
                y + (point[1] - fig["height"] / 2) * size)

    for node in fig["nodes"]:
        name, kind = node["id"], node["kind"]
        if leave and any(name == key or name.startswith(key + "_")
                         for key in leave):
            continue
        colour = pens.get(node["role"], INK)
        if kind == "line":
            c.line(*at(node["a"]), *at(node["b"]), colour, 2)
        elif kind == "arc":
            c.path([at(point) for point in curve(
                node["centre"], node["radius"], node["start"], node["sweep"])],
                colour, 2)
        elif kind == "circle":
            solid = colour if node["role"] == "centre" else None
            c.circle(*at(node["centre"]), node["radius"] * size, colour, solid)
        elif kind == "label":
            letter, words = node["size"] * size * .8, plain(node["text"])
            across, down = at(node["position"])
            side = {"start": .5, "end": -.5}.get(node.get("anchor"), 0)
            c.text(across + side * c.measure(words, letter), down,
                   words, letter, INK)
        elif kind == "area" and is_disc(node["commands"]):
            (_, left, middle), (_, radius, *_) = node["commands"][:2]
            fill = node["colour"].lstrip("#")
            c.circle(*at((left + radius, middle)), radius * size, fill, fill)
        elif kind == "area" and is_box(node["commands"]):
            points = [at(step[1:]) for step in node["commands"] if step[0] != "Z"]
            left, top = (min(part) for part in zip(*points))
            right, foot = (max(part) for part in zip(*points))
            c.box(left, top, right - left, foot - top,
                  node["colour"].lstrip("#"))
        elif kind == "area" and is_sector(node["commands"]):
            commands = node["commands"]
            sector(c, *at(commands[0][1:]), commands[2][1] * size,
                   *turns(commands), node["colour"].lstrip("#"))
        elif kind == "area" and corners(node["commands"]):
            points = [at(point) for point in corners(node["commands"])]
            levels = [point[1] for point in points]
            shade(c, min(levels) + 1, max(levels) - 1,
                  lambda level: span(points, level),
                  node.get("colour", PLAIN).lstrip("#"))
        else:
            raise ValueError("scene_ink cannot draw %s, a %s" % (name, kind))
    return at
