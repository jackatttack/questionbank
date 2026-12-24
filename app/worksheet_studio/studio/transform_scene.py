"""Coordinate grids for the Transformations ladders, made at printed size.

Role: present · Part of: worksheet_studio/transformations · Pure

    build(fig, width, height)  -> a scene no larger than width by height

One unit of the scene is one point on paper, and one scale serves both axes, so
a drawing can be traced or measured. Follows plates 01 to 07 of
questionbank/docs/TRANSFORM_VISUAL.txt: green source, orange image, blue dashed
mirror, grey dashed joins. Field names are in questionbank/transform_work.py.

Shapes are shaded under the grid lines, so squares can still be counted. The
names go on last. Each one takes the clearest place round its point, away from
other names, axis numbers and lines.
"""

from fractions import Fraction as F
import math

from . import geometry_marks as marks
from .geometry_scene import Scene


# ---- Settings (editable) ---------------------------------------------

SQUARE = 17.0                # the most one square is allowed, 6 mm on paper
EDGE = 13                    # room round a grid for arrowheads and x and y
LOW_EDGE = 6                 # below a grid there is only half a number
NUMBER = 7.4                 # size of the numbers on the axes
NAME = 11.5
SMALL_NAME = 10
LETTER = 0.52                # width of a typical letter, for a size of 1
FILLS = {"source": "#d7eade", "image": "#f4d9c8", "middle": "#f1f3ea"}
LINES = {"source": "boundary", "image": "angle", "middle": "guide"}
DOTS = {"source": "#174e42", "image": "#ab4e32", "middle": "#5f6f68"}
WORDS = {"source": "label", "image": "angle_label", "middle": "label"}
MIRROR = "median_level"
CROSS = 3.4                  # half the width of the cross at a centre
ARC = 19                     # radius of the small arc that shows a turn
CLOCK = 74                   # radius of the clock face
DOT = 2.7
ROOMY = 8.5                  # a triangle with less room inside is named outside
CROWDED = 9                  # so is one with this much in the way inside it


# ---- Placing names ---------------------------------------------------

def box_at(x, y, text, size):
    wide = LETTER * size * len(text.replace("′", "")) + 2 * text.count("′")
    return x - wide / 2, y - size * .42, x + wide / 2, y + size * .42


def overlap(a, b, gap=3.0):
    return (a[0] < b[2] + gap and b[0] < a[2] + gap
            and a[1] < b[3] + gap and b[1] < a[3] + gap)


def crosses(box, a, b, gap=1.2):
    """Whether a segment passes through a box, clipped side by side."""
    x0, y0, x1, y1 = box[0] - gap, box[1] - gap, box[2] + gap, box[3] + gap
    dx, dy = b[0] - a[0], b[1] - a[1]
    low, high = 0.0, 1.0
    for p, q in ((-dx, a[0] - x0), (dx, x1 - a[0]),
                 (-dy, a[1] - y0), (dy, y1 - a[1])):
        if abs(p) < 1e-9:
            if q < 0:
                return False
            continue
        t = q / p
        if p < 0:
            low = max(low, t)
        else:
            high = min(high, t)
    return low < high


class Names:
    """Chooses a clear place for each name, given what is already drawn."""

    def __init__(self, scene, bounds):
        self.scene, self.bounds = scene, bounds
        self.taken, self.numbers, self.lines, self.dots = [], [], [], []

    def cost(self, box, away, way, at=None):
        x0, y0, x1, y1 = self.bounds
        found = 0.0
        if box[0] < x0 or box[1] < y0 or box[2] > x1 or box[3] > y1:
            found += 60
        found += 40 * sum(overlap(box, other) for other in self.taken)
        found += 30 * sum(overlap(box, other, 0) for other in self.dots)
        found += 14 * sum(overlap(box, other, 2) for other in self.numbers)
        found += sum(weight for a, b, weight in self.lines
                     if crosses(box, a, b))
        if at is not None:                      # not beside another point
            found += 5 * sum(overlap(box, other, 4) for other in self.dots
                             if not (other[0] <= at[0] <= other[2]
                                     and other[1] <= at[1] <= other[3]))
        if away is not None:                    # keep outside its own shape
            found += 5 * (1 - math.cos(math.radians(way - away)))
        return found

    def place(self, name, at, text, role, away=None, size=NAME,
              reaches=(9.5, 12.5, 16)):
        best = None
        for reach in reaches:
            for way in range(0, 360, 30):
                x = at[0] + reach * math.cos(math.radians(way))
                y = at[1] + reach * math.sin(math.radians(way))
                box = box_at(x, y, text, size)
                cost = self.cost(box, away, way, at) + (reach - reaches[0]) * .5
                if best is None or cost < best[0] - 1e-9:
                    best = cost, x, y, box
        _, x, y, box = best
        self.taken.append(box)
        self.scene.label(name, (x, y), text, role, size=size)


# ---- The grid --------------------------------------------------------

def value(v):
    return float(F(v))


class Grid:
    def __init__(self, fig, width, height):
        if "box" in fig:
            self.box = fig["box"]
        else:
            n, (x, y) = fig["limit"], fig.get("middle", (0, 0))
            self.box = x - n, x + n, y - n, y + n
        left, right, low, top = self.box
        self.unit = min(SQUARE, (width - 2 * EDGE) / (right - left),
                        (height - EDGE - LOW_EDGE) / (top - low))
        self.width = (right - left) * self.unit + 2 * EDGE
        self.height = (top - low) * self.unit + EDGE + LOW_EDGE
        self.scene = Scene("transform")
        self.names = Names(self.scene, (1, 1, self.width - 1,
                                        self.height - 1))

    def at(self, p):
        """Where a mathematical point is on the page."""
        x, y = (value(v) for v in p)
        return (EDGE + (x - self.box[0]) * self.unit,
                EDGE + (self.box[3] - y) * self.unit)

    def span(self, way):
        """The first and last numbers on one axis."""
        return self.box[2 * way], self.box[2 * way + 1]

    def shade(self, name, corners, colour):
        marks.shade(self.scene, name, corners, colour)

    def line(self, name, a, b, role, weight=0):
        self.scene.line(name, a, b, role)
        if weight:
            self.names.lines.append((a, b, weight))

    def squares(self):
        (left, right), (low, top) = self.span(0), self.span(1)
        for k in range(left, right + 1):
            if k:
                self.line("up_%d" % k, self.at((k, low)), self.at((k, top)),
                          "grid")
        for k in range(low, top + 1):
            if k:
                self.line("over_%d" % k, self.at((left, k)),
                          self.at((right, k)), "grid")

    def axes(self):
        across, up = self.span(0), self.span(1)
        left, right = (self.at((k, 0)) for k in across)
        low, top = (self.at((0, k)) for k in up)
        self.line("x_axis", left, (right[0] + 6, right[1]), "construction", 3)
        self.line("y_axis", low, (top[0], top[1] - 6), "construction", 3)
        marks.arrow(self.scene, "x_tip", (right[0] + 7, right[1]), 0,
                    "construction", 4)
        marks.arrow(self.scene, "y_tip", (top[0], top[1] - 7), -90,
                    "construction", 4)
        # Small squares only have room for every second number.
        jump = 1 if self.unit >= 12.5 else 2
        for k in range(across[0], across[1] + 1):
            if k and not k % jump:
                x, y = self.at((k, 0))
                self.number("xl_%d" % k, (x - (1.5 if k < 0 else 0), y + 6.2),
                            str(k).replace("-", "−"))
        for k in range(up[0], up[1] + 1):
            if k and not k % jump:
                x, y = self.at((0, k))
                self.number("yl_%d" % k, (x - 6.4, y),
                            str(k).replace("-", "−"))
        x, y = self.at((0, 0))
        self.number("origin_0", (x - 5, y + 6.2), "0")
        self.scene.label("x_name", (right[0] + 7, right[1] - 8), "x", size=10)
        self.scene.label("y_name", (top[0] + 8, top[1] - 5), "y", size=10)
        self.names.taken += [box_at(right[0] + 7, right[1] - 8, "x", 10),
                             box_at(top[0] + 8, top[1] - 5, "y", 10)]

    def number(self, name, place, text):
        self.scene.label(name, place, text, size=NUMBER)
        self.names.numbers.append(box_at(*place, text, NUMBER))

    # ---- What the figure holds ---------------------------------------

    def mirror(self, i, row):
        line = row["line"]
        if isinstance(line, str):
            a, b = self.across((0, 0), (1, 1 if line == "y = x" else -1))
        elif line[0] == "x":
            a, b = self.across((line[1], 0), (0, 1))
        else:
            a, b = self.across((0, line[1]), (1, 0))
        self.line("mirror_%d" % i, self.at(a), self.at(b), MIRROR, 12)
        return row["name"], self.at(b)

    def across(self, through, along):
        """Where a line meets the edges of the grid, left or lower end first."""
        steps = []
        for k in (0, 1):
            if value(along[k]):
                ends = sorted((end - value(through[k])) / value(along[k])
                              for end in self.span(k))
                steps.append(ends)
        first, last = max(s[0] for s in steps), min(s[1] for s in steps)
        return [tuple(value(through[k]) + t * value(along[k]) for k in (0, 1))
                for t in (first, last)]

    def rule(self, i, row):
        a, b = self.across(row["through"], row["along"])
        self.line("rule_%d" % i, self.at(a), self.at(b), MIRROR, 12)

    def segment(self, i, row):
        self.line("segment_%d" % i, self.at(row["from"]), self.at(row["to"]),
                  LINES[row["tone"]], 10)

    def pin(self, i, row):
        x, y = self.at(row["at"])
        c = CROSS
        self.scene.line("pin_%d_a" % i, (x - c, y - c), (x + c, y + c))
        self.scene.line("pin_%d_b" % i, (x - c, y + c), (x + c, y - c))
        self.names.dots.append((x - c, y - c, x + c, y + c))

    def circle(self, i, row):
        a, b = self.at(row["centre"]), self.at(row["through"])
        self.scene.circle("circle_%d" % i, a, math.dist(a, b), MIRROR)

    def turn(self, i, row):
        """An arc from one radius to the other, with an arrow at its end."""
        o, a = self.at(row["centre"]), self.at(row["from"])
        radius = min(ARC, .7 * math.dist(o, a))
        start = math.degrees(math.atan2(a[1] - o[1], a[0] - o[0]))
        sweep = -90 * row["quarters"]           # up the page is negative here
        self.scene.arc("turn_%d" % i, o, radius, start, sweep, "angle")
        end = math.radians(start + sweep)
        tip = o[0] + radius * math.cos(end), o[1] + radius * math.sin(end)
        # The head leans back a little, to sit along the curve.
        lean = start + sweep + (75 if sweep > 0 else -75)
        marks.arrow(self.scene, "turn_%d_tip" % i, tip, lean, "angle", 5)
        for step in range(0, 5):
            way = math.radians(start + sweep * step / 4)
            x, y = o[0] + radius * math.cos(way), o[1] + radius * math.sin(way)
            self.names.dots.append((x - 2, y - 2, x + 2, y + 2))

    def shape(self, i, row):
        corners = [self.at(p) for p in row["points"]]
        for k, (a, b) in enumerate(zip(corners, corners[1:] + corners[:1])):
            self.line("shape_%d_%d" % (i, k), a, b, LINES[row["tone"]], 10)
        return corners

    def arrow(self, i, row):
        a, b = self.at(row["from"]), self.at(row["to"])
        role = LINES[row["tone"]]
        self.line("arrow_%d" % i, a, b, role, 8)
        marks.arrow(self.scene, "arrow_%d_tip" % i, b,
                    math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])), role,
                    6)

    def arrow_name(self, i, row):
        a, b = self.at(row["from"]), self.at(row["to"])
        half = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        self.names.place("name_arrow_%d" % i, half, row["name"],
                         WORDS[row["tone"]], reaches=(9, 11, 14))

    def dot(self, i, row):
        x, y = self.at(row["at"])
        colour = DOTS[row["tone"]]
        self.scene.add("dot_%d" % i, "area", "fill", colour=colour, commands=[
            ["M", x - DOT, y], ["A", DOT, DOT, 0, 1, 0, x + DOT, y],
            ["A", DOT, DOT, 0, 1, 0, x - DOT, y], ["Z"]])
        self.names.dots.append((x - DOT, y - DOT, x + DOT, y + DOT))


def centre(points):
    return (sum(p[0] for p in points) / len(points),
            sum(p[1] for p in points) / len(points))


def middle_of(points):
    """The middle and radius of the largest circle inside a triangle."""
    a, b, c = points
    sides = math.dist(b, c), math.dist(a, c), math.dist(a, b)
    double = abs((b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1]))
    return tuple(sum(s * p[k] for s, p in zip(sides, points)) / sum(sides)
                 for k in (0, 1)), double / sum(sides)


def holds(corners, p):
    """Whether a triangle has a point inside it."""
    turns = [(b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
             for a, b in zip(corners, corners[1:] + corners[:1])]
    return min(turns) >= 0 or max(turns) <= 0


def room_inside(grid, corners, others, text):
    """The clearest place for a title: near the middle, and only in its shape."""
    (cx, cy), space = middle_of(corners)
    best = None
    for part in (0, .25, .5, .75, 1, 1.25, 1.5):
        for way in range(0, 360, 30 if part else 360):
            x = cx + part * space * math.cos(math.radians(way))
            y = cy + part * space * math.sin(math.radians(way))
            if not holds(corners, (x, y)):
                continue
            cost = (grid.names.cost(box_at(x, y, text, NAME), None, 0)
                    + 25 * sum(holds(c, (x, y)) for c in others) + part * 2)
            if best is None or cost < best[0] - 1e-9:
                best = cost, x, y
    return best[0], best[1:]


def clock(fig, width, height):
    """A clock face with one hand, and the turn it makes in an answer key."""
    radius = min(CLOCK, width / 2 - 8, height / 2 - 8)
    o = radius + 8, radius + 8
    scene = Scene("transform")
    scene.circle("face", o, radius)

    def out(hour, part):
        way = math.radians(30 * hour - 90)
        return (o[0] + part * radius * math.cos(way),
                o[1] + part * radius * math.sin(way))

    for hour in range(1, 13):
        scene.line("mark_%d" % hour, out(hour, .93), out(hour, 1), "guide")
        scene.label("hour_%d" % hour, out(hour, .8), str(hour), size=NAME)
    hands = [("hand", fig["hand"], "boundary")]
    if "to" in fig:
        hands.append(("end", fig["to"], "angle"))
        scene.arc("turn", o, .3 * radius, 30 * fig["hand"] - 90,
                  -90 * fig["quarters"], "angle")
        way = 30 * fig["to"] - 90
        marks.arrow(scene, "turn_tip", out(fig["to"], .3),
                    way + (-75 if fig["quarters"] > 0 else 75), "angle", 5)
    for name, hour, role in hands:
        scene.line(name, o, out(hour, .62), role)
        marks.arrow(scene, name + "_tip", out(hour, .62), 30 * hour - 90,
                    role, 7)
    result = scene.result()
    result["width"] = result["height"] = 2 * o[0]
    result["schematic"] = False
    return result


def build(fig, width, height):
    if fig["study"] == "clock":
        return clock(fig, width, height)
    grid = Grid(fig, width, height)
    shapes = fig.get("shapes", ())
    for i, row in enumerate(shapes):
        grid.shade("fill_%d" % i, [grid.at(p) for p in row["points"]],
                   FILLS[row["tone"]])
    grid.squares()
    grid.axes()
    for i, (a, b) in enumerate(fig.get("links", ())):
        grid.line("link_%d" % i, grid.at(a), grid.at(b), "guide", 4)
    lines = [grid.mirror(i, row) for i, row in enumerate(fig.get("mirrors",
                                                                 ()))]
    drawn = [grid.shape(i, row) for i, row in enumerate(shapes)]
    for part, draw in (("circles", grid.circle), ("rules", grid.rule),
                       ("segments", grid.segment), ("arrows", grid.arrow),
                       ("turns", grid.turn), ("pins", grid.pin)):
        for i, row in enumerate(fig.get(part, ())):
            draw(i, row)
    for i, row in enumerate(fig.get("dots", ())):
        grid.dot(i, row)

    # Names, once every line is known.
    for i, (row, corners) in enumerate(zip(shapes, drawn)):
        if row.get("title"):
            (x, y), space = middle_of(corners)
            others = [c for c in drawn if c is not corners]
            cost, spot = room_inside(grid, corners, others, row["title"])
            if space >= ROOMY and cost < CROWDED:
                x, y = spot
                grid.scene.label("title_%d" % i, (x, y), row["title"],
                                 WORDS[row["tone"]], size=NAME)
                grid.names.taken.append(box_at(x, y, row["title"], NAME))
            else:
                grid.names.place("title_%d" % i, (x, y), row["title"],
                                 WORDS[row["tone"]], reaches=(13, 17, 21, 26))
    for i, row in enumerate(fig.get("dots", ())):
        if row["name"]:
            grid.names.place("name_dot_%d" % i, grid.at(row["at"]),
                             row["name"], WORDS[row["tone"]])
    for i, row in enumerate(fig.get("arrows", ())):
        if row.get("name"):
            grid.arrow_name(i, row)
    for i, row in enumerate(fig.get("pins", ())):
        if row["name"]:
            grid.names.place("name_pin_%d" % i, grid.at(row["at"]),
                             row["name"], "label")
    for i, (row, corners) in enumerate(zip(shapes, drawn)):
        inside = centre(corners)
        for k, (text, p) in enumerate(zip(row.get("names", ()), corners)):
            away = math.degrees(math.atan2(p[1] - inside[1],
                                           p[0] - inside[0]))
            grid.names.place("name_%d_%d" % (i, k), p, text,
                             WORDS[row["tone"]], away)
    for i, (name, end) in enumerate(lines):
        if name:
            place_equation(grid, i, name, end)

    result = grid.scene.result()
    result["width"], result["height"] = grid.width, grid.height
    result["schematic"] = False
    return result


def place_equation(grid, i, name, end):
    """The equation of a mirror, beside the line and near its far end."""
    x, y = end
    level = name.startswith("y = ") and not name.endswith("x")
    best = None
    size = SMALL_NAME
    wide = LETTER * size * len(name)
    for step in range(9, 120, 6):
        if level:
            spots = [(x - step - wide / 2, y - 8), (x - step - wide / 2, y + 8)]
        elif name.startswith("x"):
            spots = [(x + 5 + wide / 2, y + step), (x - 5 - wide / 2, y + step)]
        else:
            down = 1 if name == "y = x" else -1
            at = x - step, y + down * step
            spots = [(at[0] - wide / 2 - 5, at[1]), (at[0] + wide / 2 + 5,
                                                     at[1])]
        for px, py in spots:
            box = box_at(px, py, name, size)
            cost = grid.names.cost(box, None, 0) + step * .03
            if best is None or cost < best[0]:
                best = cost, px, py, box
    _, px, py, box = best
    grid.names.taken.append(box)
    grid.scene.label("mirror_name_%d" % i, (px, py), name, size=size)
