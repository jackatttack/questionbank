"""Teaching pictures for quadratics: curves, squares made of tiles, the formula.

Role: present · Part of: worksheet_studio/teaching_cards

    Window             a graph whose numbers sit round the outside, clear of
                       the curve. x(value) and y(value) say where a value is
      .curve           y = ax² + bx + c, as far as the window goes
      .drop, .across   dashed guides from a point to the edge with the numbers
      .dot             a point, with a label
    dashed             a guide that is not part of the graph
    square_tiles       (x + n)² as x², two strips, and n rows of n small tiles
    corner_tiles       only that corner
    long_fraction      a fraction whose top can end in a root, such as the
                       quadratic formula
    steps_apart        one arrow with a head at both ends

Drawn with card_kit.py, so the colours and tiles mean the same here.
"""
from math import hypot

from .card_ink import INK
from .card_kit import CHALK, FOREST, MINT, PEACH, RULE, RUST, SKY, Moves
from .shape_kit import closed, join

SOLID = "5aa88c"         # a small tile that is there. A missing one is peach


def minus(value):
    return str(value).replace("-", "−")


def dashed(c, x, y, u, v, colour=RUST, width=2.2, dash=8, gap=6):
    far = hypot(u - x, v - y)
    count = max(1, round((far + gap) / (dash + gap)))
    size = (dash + gap) * far / max(count * (dash + gap) - gap, 1)
    for i in range(count):
        a, b = (i * size / far, min(1, (i + dash / (dash + gap)) * size / far))
        c.line(x + (u - x) * a, y + (v - y) * a, x + (u - x) * b,
               y + (v - y) * b, colour, width)


# ---- Graphs ------------------------------------------------------------

class Window:
    """xs and ys are the first and last values, and unit is the size of one of
    each on the page. every says which numbers are written, or None for none."""

    def __init__(self, canvas, left, top, xs, ys, unit, every=(1, 2), ink=INK,
                 rule=RULE, grid=(1, 1), size=13):
        self.canvas, self.xs, self.ys, self.ink = canvas, xs, ys, ink
        self.wide, self.high = unit
        self.left, self.top = left, top
        self.right, self.foot = self.x(xs[1]), self.y(ys[0])
        for value in range(xs[0], xs[1] + 1, grid[0]) if grid else ():
            canvas.line(self.x(value), top, self.x(value), self.foot, rule, 1)
        for value in range(ys[0], ys[1] + 1) if grid else ():
            if value % grid[1] == 0:
                canvas.line(left, self.y(value), self.right, self.y(value),
                            rule, 1)
        if ys[0] <= 0 <= ys[1]:
            canvas.line(left, self.y(0), self.right, self.y(0), ink, 2.2)
        if xs[0] <= 0 <= xs[1]:
            canvas.line(self.x(0), top, self.x(0), self.foot, ink, 2.2)
        across, up = every or (0, 0)
        for value in range(xs[0], xs[1] + 1) if across else ():
            if value % across == 0:
                canvas.text(self.x(value), self.foot + 15, minus(value), size,
                            ink, 34)
        for value in range(ys[0], ys[1] + 1) if up else ():
            if value % up == 0:
                canvas.text(left - 17, self.y(value), minus(value), size, ink,
                            30)

    def x(self, value):
        return self.left + (value - self.xs[0]) * self.wide

    def y(self, value):
        return self.top + (self.ys[1] - value) * self.high

    def name_axes(self, size=15):
        """x to the right of its axis, and y above its own."""
        self.canvas.text(self.right + 13, self.y(0), "x", size, self.ink)
        if self.xs[0] <= 0 <= self.xs[1]:
            self.canvas.text(self.x(0), self.top - 13, "y", size, self.ink)

    def curve(self, rule, colour=CHALK, width=3.6, ends=None):
        a, b, c = rule
        first, last = ends or self.xs
        points = [(x, a*x*x + b*x + c) for x in
                  (first + (last - first) * i / 240 for i in range(241))]
        self.canvas.path([(self.x(x), self.y(y)) for x, y in points
                          if self.ys[0] <= y <= self.ys[1]], colour, width)

    def line(self, m, c, colour=RUST, width=3.4):
        points = [(x, m * x + c) for x in
                  (self.xs[0] + (self.xs[1] - self.xs[0]) * i / 240
                   for i in range(241))]
        inside = [point for point in points
                  if self.ys[0] <= point[1] <= self.ys[1]]
        (a, b), (u, v) = inside[0], inside[-1]
        self.canvas.line(self.x(a), self.y(b), self.x(u), self.y(v), colour,
                         width)

    def drop(self, x, y, colour=RUST, to=None):
        """Down, or up, to the x-axis. to is another height to stop at."""
        dashed(self.canvas, self.x(x), self.y(y), self.x(x),
               self.y(0 if to is None else to), colour)

    def across(self, x, y, colour=RUST, to=None):
        """To the y-axis, or to another x."""
        dashed(self.canvas, self.x(x), self.y(y), self.x(0 if to is None else to),
               self.y(y), colour)

    def dot(self, x, y, name="", away=(0, -20), colour=RUST, size=17, room=110):
        self.canvas.circle(self.x(x), self.y(y), 6, colour, colour)
        if name:
            self.canvas.text(self.x(x) + away[0], self.y(y) + away[1],
                             minus(name), size, colour, room, True)


def steps_apart(c, x, u, y, colour=RUST, width=2.6):
    c.line(x, y, u, y, colour, width)
    for end, way in ((x, 1), (u, -1)):
        join(c, [(end + 11 * way, y - 7), (end, y), (end + 11 * way, y + 7)],
             colour, width)


# ---- Completing the square ---------------------------------------------

def corner_tiles(c, x, y, small, n, have):
    """n rows of n tiles. have of them are solid, and the rest are missing."""
    for i in range(n * n):
        left = x + small * (i % n) + 1
        top = y + small * (i // n) + 1
        there = i < have
        c.box(left, top, small - 2, small - 2, SOLID if there else PEACH)
        if not there:
            c.line(left + small * .25, top + small * .7, left + small * .7,
                   top + small * .25, RUST, 1.8)


def square_tiles(c, x, y, big, small, n, have, size=22, names=True):
    """A square with sides of x + n. Its corner has n rows of n small tiles,
    and have of them are solid. The rest are missing."""
    side = big + small * n
    c.box(x, y, big, big, MINT)
    c.text(x + big / 2, y + big / 2, "x²", size * 1.5, FOREST, big, True)
    for i in range(n):
        c.box(x + big + small * i + 1, y, small - 2, big, SKY)
        c.box(x, y + big + small * i + 1, big, small - 2, SKY)
    # A plain patch behind each label, so that the strips do not cross it.
    for u, v in ((x + big + small * n / 2, y + big / 2),
                 (x + big / 2, y + big + small * n / 2)):
        c.box(u - size * .95, v - size * .75, size * 1.9, size * 1.5, SKY)
        c.text(u, v, "%dx" % n, size, CHALK, small * n, True)
    corner_tiles(c, x + big, y + big, small, n, have)
    closed(c, [(x, y), (x + side, y), (x + side, y + side), (x, y + side)],
           FOREST, 2)
    if names:
        for words, at, ink in (("x", big / 2, FOREST),
                               (str(n), big + small * n / 2, CHALK)):
            c.text(x + at, y - size * .95, words, size, ink, 60, True)
            c.text(x - size * .95, y + at, words, size, ink, 60, True)
    return side


# ---- The formula -------------------------------------------------------

def wide(moves, parts, size, gap):
    return (sum(moves.room(part, size) for part in parts)
            + size * gap * (len(parts) - 1))


def long_fraction(canvas, y, left, inside, bottom, size=24, x=None, lead="x =",
                  middle=300, gap=.26, ink=FOREST):
    """left, then the root of inside, all over bottom. Each is a list of what
    a row can hold. inside may be empty. Gives (left, inside, bottom) spots.

    One line goes under the whole top, because all of it is divided. x is
    where the lead starts, or the picture is centred on middle.
    """
    moves = Moves(canvas, ink)
    lead_room = canvas.measure(lead, size) + size * .6 if lead else 0
    first = wide(moves, left, size, gap)
    tick = size * 1.05 if inside else 0
    second = wide(moves, inside, size, gap) if inside else 0
    foot = wide(moves, bottom, size, gap)
    span = max(first + tick + second, foot) + size * .7
    start = middle - (lead_room + span) / 2 if x is None else x
    if lead:
        canvas.text(start + (lead_room - size * .6) / 2, y, lead, size, ink,
                    lead_room + 10, True)
    line = start + lead_room
    canvas.line(line, y, line + span, y, ink, max(2, size * .1))
    tall = any(hasattr(part, "moves") for part in left + inside)
    top = y - size * (1.22 if tall else .98)
    begin = line + (span - first - tick - second) / 2
    ones = moves.row(top, left, size, left=begin, gap=gap)
    twos = []
    if inside:
        at = begin + first + tick
        twos = moves.row(top, inside, size, left=at, gap=gap)
        lift = size * (1.02 if tall else .82)
        corners = [(at - size * .8, top + size * .08),
                   (at - size * .62, top - size * .04),
                   (at - size * .4, top + size * .62),
                   (at - size * .12, top - lift), (at + second + 3, top - lift)]
        join(canvas, corners, ink, max(2, size * .09))
    unders = moves.row(y + size * (1.22 if any(hasattr(part, "moves") for part
                                                in bottom) else .95),
                       bottom, size, x=line + span / 2, gap=gap)
    return ones, twos, unders
