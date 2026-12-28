"""Teaching pictures for angles: rays, sectors, parallel lines and north.

Role: present · Part of: worksheet_studio/teaching_cards

    Sketch(canvas, answer)     knows the colours for a front and for a back
      .line, .ray              between two points, or in a direction
      .sector                  an arc from one direction to another. A bearing
                               has an arrowhead at its end
      .parallels               level lines, with the marks that say so
      .north                   a north line with its N
      .dashed                  a line that was added
      .say                     words, at a point

Directions are in degrees, anticlockwise from the right, as in shape_kit. A
bearing b points along 90 - b. On a front everything is one colour, and only
what is asked for is gold, so nothing hints at which angles match.
"""
from math import cos, radians, sin

from .card_ink import BLUE, GOLD, GREEN, INK, PAPER, RED
from .curve_kit import dashed
from .shape_kit import arc, join, point


def plain(value):
    return "%d°" % value


def figures(bearing):
    return "%03d°" % bearing


class Sketch:
    def __init__(self, canvas, answer):
        self.canvas, self.answer = canvas, answer
        self.ink = BLUE if answer else PAPER
        # Two families on a back. On a front they are the same as the lines.
        self.one = GREEN if answer else PAPER
        self.two = RED if answer else PAPER
        self.asked = RED if answer else GOLD
        self.pale = INK if answer else PAPER

    def line(self, start, end, colour=None, width=3):
        self.canvas.line(*start, *end, colour or self.ink, width)

    def ray(self, start, direction, length, colour=None, width=3):
        end = point(*start, length, direction)
        self.line(start, end, colour, width)
        return end

    def head(self, tip, direction, colour=None, size=14):
        """An arrowhead at tip, going that way."""
        ends = [point(*tip, size, direction + turn) for turn in (-152, 152)]
        join(self.canvas, [ends[0], tip, ends[1]], colour or self.ink, 3)

    def say(self, at, words, size=20, colour=None, room=200):
        self.canvas.text(*at, words, size, colour or self.ink, room, True)

    def sector(self, corner, start, end, radius, words="", colour=None, away=27,
               size=21, arrow=False, at=None, pen=3.4):
        """From one direction to another, with its label outside the arc. at
        is the direction to write the label in."""
        colour = colour or self.ink
        arc(self.canvas, *corner, radius, start, end - start, colour, pen)
        if arrow:
            way = 1 if end > start else -1
            # Lean the head with the curve, so that it lies along the arc.
            lean = 7 / radius * 57
            self.head(point(*corner, radius, end), end + way * (90 - lean),
                      colour, 13)
        if words:
            middle = (start + end) / 2 if at is None else at
            self.say(point(*corner, radius + away, middle), words, size, colour)

    def parallels(self, *heights, left=60, right=540):
        for y in heights:
            self.line((left, y), (right, y))
            self.head((left + 50, y), 0)

    def added(self, y, left=74, right=526):
        """The parallel line that was not there before."""
        dashed(self.canvas, left, y, right, y, INK, 2.4)
        self.head((left + 36, y), 0, INK)

    def tick(self, one, two, colour=None):
        (a, b), (u, v) = one, two
        far = ((u - a) ** 2 + (v - b) ** 2) ** .5
        x, y = (a + u) / 2, (b + v) / 2
        dx, dy = -(v - b) / far * 11, (u - a) / far * 11
        self.line((x - dx, y - dy), (x + dx, y + dy), colour)

    def north(self, at, length, colour=None):
        end = self.ray(at, 90, length, colour)
        self.head(end, 90, colour)
        self.say((end[0], end[1] - 19), "N", 18, colour)


def meet(foot, slope, base, other):
    """The top of a triangle that stands on a base of this length, with these
    two angles."""
    length = base * sin(radians(other)) / sin(radians(slope + other))
    return point(*foot, length, slope)


def across(start, slope, drop):
    """How far along a line has gone when it has fallen by drop."""
    x, y = start
    return x - drop * cos(radians(slope)) / sin(radians(slope)), y + drop
