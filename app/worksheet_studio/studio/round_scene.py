"""Draws shapes with curved edges from questionbank/round_figure.py.

Role: present · Part of: worksheet_studio/geometry · Pure

The look is that of the circles in geometry_scene: a mint shape, a dark edge
and thin construction lines. Labels are moved clear of lines by label_room.
"""

import math

from .geometry_scene import Scene
from .label_room import Room, box, walk
from .percentages_scene import MINT, PAPER, PEACH, finished


# ---- Settings (editable) ---------------------------------------------

WIDTH, HEIGHT = 250, 172     # the most room for the shape itself
EDGE = 5                     # blank edge round the picture
LETTER, NUMBER = 19, 18      # type sizes
BESIDE = 13                  # from a line to its length
APART = 15                   # from the shape to a separate length arrow
OUT = 14                     # from a point to its name
MARKS = (22, 17, 13)         # radius of an angle mark, smaller if no room
SQUARE = 10
TONES = {"green": MINT, "peach": PEACH, "none": PAPER}


# ---- Fitting ---------------------------------------------------------

def along(row, step=3):
    """Points on an arc, from its start to its end."""
    count = max(2, math.ceil(abs(row["sweep"]) / step))
    return [(row["centre"][0] + row["radius"] * math.cos(t),
             row["centre"][1] + row["radius"] * math.sin(t))
            for t in (math.radians(row["from"] + row["sweep"] * i / count)
                      for i in range(count + 1))]


def outline(path):
    points = []
    for part in path:
        points.extend(along(part) if isinstance(part, dict) else [part])
    return points


def frame(fig):
    points = [p for row in fig["lines"] for p in (row["a"], row["b"])]
    points += [p for row in fig["arcs"] for p in along(row)]
    xs, ys = zip(*points)
    return min(xs), max(xs), min(ys), max(ys)


def places_near(x, y):
    """Places for a label, a little further away each time."""
    for far in range(4, 41, 4):
        for turn in range(0, 360, 30):
            t = math.radians(turn)
            yield x + far * math.cos(t), y + far * math.sin(t)


def places_inside(corner, start, sweep, mark):
    """Places for an angle's label. All of them are inside the angle."""
    for far in range(0, 45, 4):
        for part in (.5, .42, .58, .34, .66, .26, .74):
            t = math.radians(start + sweep * part)
            reach = mark + 13 + far
            yield (corner[0] + reach * math.cos(t),
                   corner[1] - reach * math.sin(t))


def settle_angles(scene, fig, at):
    """Give each angle's label room, with a smaller mark if it needs one."""
    marks = {node["id"]: node for node in scene.nodes}
    for i, row in enumerate(fig["angles"]):
        if not row["label"]:
            continue
        for mark in MARKS:
            marks["angle_%d" % i]["radius"] = mark
            room, name = Room(scene.nodes), "angle_%d_label" % i
            if mark != MARKS[0]:
                room.labels[name]["position"] = list(next(places_inside(
                    at(row["at"]), row["from"], row["sweep"], mark)))
            if room.settle(name, list(places_inside(
                    at(row["at"]), row["from"], row["sweep"], mark)),
                    at(row["at"])):
                break


# ---- Drawing ---------------------------------------------------------

def build(fig):
    """The finished scene, with the page trimmed to what is drawn."""
    left, right, low, high = extent(drawn(fig, 0, 0))
    scene = drawn(fig, EDGE - left, EDGE - low)
    return finished(scene, right - left + 2 * EDGE, high - low + 2 * EDGE)


def extent(scene):
    points = [p for node in scene.nodes for p in walk(node)]
    for node in scene.nodes:
        if node["kind"] == "label":
            x0, y0, x1, y1 = box(node)
            points += [(x0, y0), (x1, y1)]
    xs, ys = zip(*points)
    return min(xs), max(xs), min(ys), max(ys)


def drawn(fig, across, down):
    left, right, low, high = frame(fig)
    scale = min(WIDTH / (right - left), HEIGHT / (high - low))

    def at(p):
        return (round(across + (p[0] - left) * scale, 3),
                round(down + (high - p[1]) * scale, 3))

    scene = Scene("round_shape")
    for i, row in enumerate(fig["fills"]):
        points = [at(p) for p in outline(row["path"])]
        scene.add("fill_%d" % i, "area", "fill", colour=TONES[row["tone"]],
                  commands=[["M", *points[0]]]
                  + [["L", *p] for p in points[1:]] + [["Z"]])
    for i, row in enumerate(fig["lines"]):
        scene.line("line_%d" % i, at(row["a"]), at(row["b"]), row["role"])
    for i, row in enumerate(fig["arcs"]):
        centre, radius = at(row["centre"]), row["radius"] * scale
        if abs(row["sweep"]) == 360:
            scene.circle("arc_%d" % i, centre, radius, row["role"])
        else:
            scene.arc("arc_%d" % i, centre, radius, -row["from"],
                      -row["sweep"], row["role"])
    for i, p in enumerate(fig["dots"]):
        scene.dot("dot_%d" % i, at(p))
    draw_angles(scene, fig, at)
    draw_sizes(scene, fig, at)
    for i, row in enumerate(fig["names"]):
        x, y = at(row["at"])
        t = math.radians(row["towards"])
        scene.label("name_%d" % i, (x + OUT * math.cos(t),
                                    y - OUT * math.sin(t)), row["text"],
                    size=LETTER)
    settle_angles(scene, fig, at)
    room = Room(scene.nodes)
    for name, label in room.labels.items():
        if not name.startswith("angle_"):
            room.settle(name, list(places_near(*label["position"])))
    return scene


def draw_angles(scene, fig, at):
    for i, row in enumerate(fig["angles"]):
        x, y = at(row["at"])
        way = lambda turn, far: (x + far * math.cos(math.radians(turn)),
                                 y - far * math.sin(math.radians(turn)))
        start, sweep = row["from"], row["sweep"]
        if abs(sweep) == 90 and not row["label"]:
            a, b = way(start, SQUARE), way(start + sweep, SQUARE)
            corner = a[0] + b[0] - x, a[1] + b[1] - y
            scene.line("square_%d_a" % i, a, corner, "construction")
            scene.line("square_%d_b" % i, corner, b, "construction")
            continue
        scene.arc("angle_%d" % i, (x, y), MARKS[0], -start, -sweep, "angle")
        if row["label"]:
            far = MARKS[0] + (24 if abs(sweep) < 60 else 18)
            scene.label("angle_%d_label" % i, way(start + sweep / 2, far),
                        row["label"], role="angle_label", size=NUMBER - 1)


def draw_sizes(scene, fig, at):
    for i, row in enumerate(fig["sizes"]):
        (ax, ay), (bx, by) = at(row["a"]), at(row["b"])
        long = math.hypot(bx - ax, by - ay)
        # Left of a to b, on a page whose y goes down.
        nx, ny = (by - ay) / long * row["side"], -(bx - ax) / long * row[
            "side"]
        if row["apart"]:
            ax, ay, bx, by = (ax + nx * APART, ay + ny * APART,
                              bx + nx * APART, by + ny * APART)
            scene.line("size_%d" % i, (ax, ay), (bx, by), "construction")
            ux, uy = (bx - ax) / long, (by - ay) / long
            for end, (x, y, way) in enumerate(((ax, ay, 1), (bx, by, -1))):
                for wing in (1, -1):
                    scene.line("size_%d_%d_%d" % (i, end, wing), (x, y), (
                        x + way * ux * 5 + wing * nx * 3,
                        y + way * uy * 5 + wing * ny * 3), "construction")
        beside = BESIDE + 2.6 * (len(row["text"]) - 1) * abs(nx)
        scene.label("size_%d_label" % i, (
            (ax + bx) / 2 + nx * beside, (ay + by) / 2 + ny * beside),
            row["text"], size=NUMBER)
