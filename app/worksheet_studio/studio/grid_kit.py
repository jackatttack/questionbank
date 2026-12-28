"""Teaching pictures on a coordinate grid: shapes, mirrors, turns and rays.

Role: present · Part of: worksheet_studio/teaching_cards

    Grid(canvas, answer)     draws the grid, on a dark front or a pale back
      .shape, .ghost         a triangle with its first corner named, or a
                             dashed one that is only on the way
      .dot, .pin             a point, or the centre of a turn, with its name
      .mirror                a mirror line right across, with its equation
      .link, .journey        a dashed join, or an arrow from point to point
      .right                 a small square where two lines meet at 90°
      .swing                 an arc round a centre, with its arrowhead

Points are grid coordinates, and one unit is the same length both ways. The
shape that is given is green and its image is orange. A step between them is
grey, and a mirror is blue.
"""
from math import atan2, cos, degrees, radians, sin

from .card_ink import BLUE, GOLD, GREEN, PAPER, RED
from .chart_kit import pointer
from .curve_kit import dashed, minus
from .shape_kit import arc, point


class Grid:
    def __init__(self, canvas, answer, span=7, unit=35, high=5, middle=None):
        self.canvas, self.answer, self.unit = canvas, answer, unit
        self.span, self.high = span, high
        self.middle = middle or (350 if answer else 392)
        self.ink = BLUE if answer else PAPER
        self.given = GREEN if answer else "8aead5"
        self.image = RED if answer else GOLD
        self.glass = "3864ab" if answer else "a9d8ff"
        self.grey = "5f7681" if answer else "d8e9ed"
        self.squares("ccdad6" if answer else "3f6f82")

    def at(self, p):
        return 300 + float(p[0]) * self.unit, self.middle - float(p[1]) * self.unit

    def squares(self, pale):
        c, span, high = self.canvas, self.span, self.high
        for x in range(-span, span + 1):
            c.line(*self.at((x, -high)), *self.at((x, high)),
                   self.ink if x == 0 else pale, 2 if x == 0 else 1)
            if x % 2 == 0:
                c.text(self.at((x, 0))[0], self.at((0, -high))[1] + 17, minus(x),
                       14, self.ink, 34)
        for y in range(-high, high + 1):
            c.line(*self.at((-span, y)), *self.at((span, y)),
                   self.ink if y == 0 else pale, 2 if y == 0 else 1)
            if y % 2 == 0 and y:
                c.text(self.at((-span, 0))[0] - 17, self.at((0, y))[1], minus(y),
                       14, self.ink, 30)
        c.text(self.at((span, 0))[0] + 15, self.at((0, 0))[1], "x", 16, self.ink)
        c.text(300, self.at((0, high))[1] - 15, "y", 16, self.ink)

    def dot(self, p, name="", colour=None, away=(0, -21), size=19):
        x, y = self.at(p)
        colour = colour or self.given
        self.canvas.circle(x, y, 4.6, colour, colour)
        if name:
            self.canvas.text(x + away[0], y + away[1], name, size, colour, 60,
                             True)

    def pin(self, p, name="O", away=(-16, 16)):
        self.dot(p, name, self.ink, away)

    def shape(self, corners, name="", colour=None, away=(-18, 16), width=3.8):
        colour = colour or self.given
        spots = [self.at(p) for p in corners]
        for a, b in zip(spots, spots[1:] + spots[:1]):
            self.canvas.line(*a, *b, colour, width)
        if name:
            self.dot(corners[0], name, colour, away)

    def ghost(self, corners):
        for a, b in zip(corners, corners[1:] + corners[:1]):
            self.link(a, b)

    def link(self, p, q, colour=None, width=2):
        dashed(self.canvas, *self.at(p), *self.at(q), colour or self.grey, width)

    def journey(self, p, q, colour=None, width=2.6):
        pointer(self.canvas, *self.at(p), *self.at(q), colour or self.grey, width)

    def mirror(self, start, end, name="", at=None):
        self.link(start, end, self.glass, 2.8)
        if name:
            self.canvas.text(*self.at(at), minus(name), 18, self.glass, 90, True)

    def right(self, p, one, two):
        """one and two are directions, each 1 long."""
        size = .32
        a = p[0] + one[0] * size, p[1] + one[1] * size
        b = p[0] + two[0] * size, p[1] + two[1] * size
        corner = a[0] + two[0] * size, a[1] + two[1] * size
        for start, end in ((a, corner), (corner, b)):
            self.canvas.line(*self.at(start), *self.at(end), self.glass, 2.2)

    def direction(self, centre, p):
        return degrees(atan2(float(p[1] - centre[1]), float(p[0] - centre[0])))

    def swing(self, centre, start, sweep, radius, colour=None):
        """In degrees, anticlockwise from the right. A sweep below 0 is
        clockwise, and the arrowhead says so."""
        colour = colour or self.image
        x, y = self.at(centre)
        arc(self.canvas, x, y, radius, start, sweep, colour, 3)
        way = 1 if sweep > 0 else -1
        tip, end = point(x, y, radius, start + sweep), start + sweep
        lean = end + way * 90 - way * 9            # along the curve
        for turn in (150, -150):
            u, v = point(*tip, 13, lean + turn)
            self.canvas.line(*tip, u, v, colour, 3)

    def say(self, p, words, size=20, colour=None, room=160):
        self.canvas.text(*self.at(p), words, size, colour or self.image, room,
                         True)


def turned(p, centre, angle):
    """For drawing part of a turn, such as halfway through one."""
    x, y = float(p[0] - centre[0]), float(p[1] - centre[1])
    c, s = cos(radians(angle)), sin(radians(angle))
    return float(centre[0]) + x * c - y * s, float(centre[1]) + x * s + y * c


def column(c, x, y, top, bottom, colour=RED, size=22):
    """A column vector, centred on x."""
    c.text(x, y - size * .62, minus(top), size, colour, 40, True)
    c.text(x, y + size * .62, minus(bottom), size, colour, 40, True)
    reach, tall = size * .95, size * 1.15
    for way in (-1, 1):
        edge = x + way * reach
        c.path([(edge, y - tall), (edge + way * size * .28, y - tall * .45),
                (edge + way * size * .28, y + tall * .45), (edge, y + tall)],
               colour, 2.4)
