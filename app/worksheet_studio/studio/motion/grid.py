"""Coordinate axes for the board, with shapes that really turn, fold and grow.

Role: present · Part of: worksheet_studio/motion · Pure

Give every position as a coordinate. Each method returns named pieces, so any
part can be moved, traced or pointed at. For movement, hand turned, folded,
scaled or slid to Board.drive: the path is the transformation itself, never a
short cut between the first place and the last.
"""
from math import atan2, cos, degrees, hypot, pi, radians, sin
from typing import NamedTuple

from PIL import Image, ImageDraw
from studio.card_ink import BLUE, FOREST, GREEN, PAPER
from studio.card_kit import MINT, PEACH, RUST
from .board import Arc, Dot, Path, Piece, Stroke, between, inks

# ---- Settings (editable) ---------------------------------------------
FINE, AXIS = "CFDDD3", FOREST       # The squares and the two axes.
NUMBER = 15                         # Size of the numbers on the axes.
POINT = 11                          # Across one marked point.
HEAD = 9                            # Length of an arrow's head.
CURVE = 48                          # Points along a curve.


class Grid(NamedTuple):
    left: float          # Place of the first column on the board
    top: float           # Place of the highest row
    unit: float          # Points for one square across
    x0: int
    x1: int
    y0: int
    y1: int
    up: float = 0        # Points for one square up, if it is different
    every: int = 2       # Which numbers are written
    every_up: int = 0

    def at(self, x, y):
        return (self.left + (x-self.x0)*self.unit, self.top + (self.y1-y)*(self.up or self.unit))

    def lay(self, clip):
        """Put the squares, axes and numbers behind everything on this board."""
        scale = 3
        big = Image.new("RGB", (scale*clip.size[0], scale*clip.size[1]), "#"+PAPER)
        pen = ImageDraw.Draw(big)

        def rule(a, b, colour, width):
            pen.line([tuple(scale*v for v in self.at(*p)) for p in (a, b)], "#"+colour, width)
        for x in range(self.x0, self.x1+1):
            rule((x, self.y0), (x, self.y1), FINE, 3)
        for y in range(self.y0, self.y1+1):
            rule((self.x0, y), (self.x1, y), FINE, 3)
        if self.y0 <= 0 <= self.y1:
            rule((self.x0, 0), (self.x1, 0), AXIS, 5)
        if self.x0 <= 0 <= self.x1:
            rule((0, self.y0), (0, self.y1), AXIS, 5)
        clip.back = big.resize(clip.size, Image.BOX)

        def write(text, x, y):
            glyph = clip.sprite(text, NUMBER, FOREST)
            clip.back.paste(glyph, (round(x-glyph.width/2), round(y-glyph.height/2)), glyph)
        bottom, side = self.at(0, self.y0)[1] + 13, self.left - 15
        for x in range(self.x0, self.x1+1):
            if x % self.every == 0:
                write(str(x), self.at(x, 0)[0], bottom)
        for y in range(self.y0, self.y1+1):
            # The lowest number would sit on top of the ones along the bottom.
            if y % (self.every_up or self.every) == 0 and y > self.y0:
                write(str(y), side, self.at(0, y)[1])
        halves = ["%02x%02x%02x" % tuple(round(between(int(under[j:j+2], 16),
                  int(tint[j:j+2], 16), 150/255)) for j in (0, 2, 4))
                  for tint in (MINT, PEACH) for under in (PAPER, FINE)]
        clip.palette = inks(True, [FINE, *halves])

    # ---- Things to draw ----------------------------------------------
    def shape(self, name, corners, colour=GREEN, fill=True, dash=0):
        tint = "" if not fill else PEACH if colour == RUST else MINT
        return {name: Path(tuple(self.at(*c) for c in corners), colour, 3, tint, True, 1, dash)}

    def point(self, name, p, colour=GREEN, label="", way=(-1, -1), size=22):
        """A dot, with its letter up and to the left unless way says otherwise."""
        x, y = self.at(*p)
        row = {name: Dot(x, y, colour, POINT, POINT)}
        if label:
            row[name+"_"] = Piece(label, x+18*way[0], y+19*way[1], size, colour)
        return row

    def join(self, name, a, b, colour=FOREST, width=2, dash=0):
        return {name: Stroke(*self.at(*a), *self.at(*b), colour, width, 1, dash)}

    def arrow(self, name, a, b, t=1, colour=RUST, width=3):
        """An arrow that has gone t of the way, with its head on the end."""
        tip = tuple(between(u, v, t) for u, v in zip(a, b))
        (x1, y1), (x, y) = self.at(*a), self.at(*tip)
        far = hypot(x-x1, y-y1)
        row = {name: Stroke(x1, y1, x, y, colour, width)}
        if far > 4:
            u, v = (x-x1)/far*HEAD, (y-y1)/far*HEAD
            for key, side in (("a", 1), ("b", -1)):
                row[name+key] = Stroke(x, y, x-u-side*v*.6, y-v+side*u*.6, colour, width)
        return row

    def line(self, name, m, c, colour=BLUE, width=3, dash=0):
        """y = mx + c, cut off at the edges. It draws itself from the left."""
        ends = [(x, m*x+c) for x in (self.x0, self.x1)]
        if m:
            ends += [((y-c)/m, y) for y in (self.y0, self.y1)]
        inside = sorted({(round(x, 6), round(y, 6)) for x, y in ends
                         if self.x0-1e-6 <= x <= self.x1+1e-6 and self.y0-1e-6 <= y <= self.y1+1e-6})
        return self.join(name, inside[0], inside[-1], colour, width, dash)

    def upright(self, name, x, colour=BLUE, width=3, dash=0):
        return self.join(name, (x, self.y0), (x, self.y1), colour, width, dash)

    def curve(self, name, rule, first, last, colour=GREEN, width=3):
        points = [between(first, last, i/CURVE) for i in range(CURVE+1)]
        return {name: Path(tuple(self.at(x, rule(x)) for x in points), colour, width, "", False)}

    def corner(self, name, p, toward, size=11, colour=FOREST):
        """The square mark of a right angle at p. Toward is along one of its lines."""
        x, y = self.at(*p)
        qx, qy = self.at(*toward)
        far = hypot(qx-x, qy-y)
        u, v = (qx-x)/far*size, (qy-y)/far*size
        a, b, c = (x+u, y+v), (x+u-v, y+v+u), (x-v, y+u)
        return {name+"1": Stroke(*a, *b, colour), name+"2": Stroke(*b, *c, colour)}

    def sweep(self, name, centre, start, angle, radius=30, colour=RUST):
        """The arc of a turn. Angle is in degrees, and clockwise is positive."""
        x, y = self.at(*centre)
        sx, sy = self.at(*start)
        first = degrees(atan2(sy-y, sx-x))
        return {name: Arc(x, y, radius, first, first+angle, colour)}


# ---- The four transformations, part of the way through ----------------
def slid(points, vector, t=1):
    return [(x+vector[0]*t, y+vector[1]*t) for x, y in points]


def turned(points, centre, angle, t=1):
    """Clockwise is positive, as pupils are told to turn."""
    a = radians(-angle*t)
    cx, cy = centre
    return [(cx + (x-cx)*cos(a) - (y-cy)*sin(a), cy + (x-cx)*sin(a) + (y-cy)*cos(a))
            for x, y in points]


def folded(points, on, along, t=1):
    """Turn the paper over along a line through on, so each corner crosses square to it."""
    length = hypot(*along)
    u, v = along[0]/length, along[1]/length
    k = cos(pi*t)
    moved = []
    for x, y in points:
        d = (x-on[0])*u + (y-on[1])*v
        fx, fy = on[0]+d*u, on[1]+d*v            # The nearest place on the fold
        moved.append((fx + (x-fx)*k, fy + (y-fy)*k))
    return moved


def scaled(points, centre, factor, t=1):
    """The scale factor changes steadily from 1, so a negative one passes through 0."""
    k = between(1, factor, t)
    return [(centre[0]+(x-centre[0])*k, centre[1]+(y-centre[1])*k) for x, y in points]
