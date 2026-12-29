"""Towers, tiles, pies and charts whose parts can be moved and counted.

Role: present · Part of: worksheet_studio/motion · Pure

Each part has one name for as long as it is the same object, so a book that
changes towers is still the same book. Positions come from the numbers: a
chart is given its scale once, and everything is placed through it.
"""
from math import cos, pi, sin
from typing import NamedTuple

from PIL import Image, ImageDraw
from studio.card_ink import FOREST, GREEN, PAPER
from studio.card_kit import MINT, PEACH, RUST
from .board import FILM, Board, Box, Dot, Path, Piece, Stroke, between, inks
from .figure import line, wedge
from .grid import FINE

# ---- Settings (editable) ---------------------------------------------
NUMBER, TITLE = 15, 16  # Sizes of the numbers and the names on a chart
ARM = 5                 # Half of one cross on a scatter graph
LIFT = 40               # How high a tile is carried between towers
TINT = {GREEN: MINT, RUST: PEACH}


def begin(hand, height=345):
    """A board whose palette has the tints of charts as well as shapes."""
    clip = Board(hand, height)
    clip.palette = chart_inks()
    return clip


def chart_inks():
    halves = ["%02x%02x%02x" % tuple(round(between(int(under[j:j+2], 16),
              int(tint[j:j+2], 16), FILM/255)) for j in (0, 2, 4))
              for tint in (MINT, PEACH) for under in (PAPER, FINE)]
    return inks(True, [FINE, *halves])


class Axes(NamedTuple):
    """A chart that may start anywhere. Give its place, then its two scales."""
    left: float
    top: float
    right: float
    base: float
    x0: float
    x1: float
    y0: float
    y1: float

    def at(self, x, y):
        return (between(self.left, self.right, (x-self.x0)/(self.x1-self.x0)),
                between(self.base, self.top, (y-self.y0)/(self.y1-self.y0)))

    def lay(self, clip, across=(), up=(), squares=((), ()), titles=("", ""), side=True):
        """Put the axes, numbers and names behind everything on this board.

        across and up are the numbers to write. squares are the places of the
        fine lines. Lay a second chart on the same board to have two.
        """
        scale = 3
        old = clip.back or Image.new("RGB", clip.size, "#"+PAPER)
        big = old.resize((scale*clip.size[0], scale*clip.size[1]), Image.NEAREST)
        pen = ImageDraw.Draw(big)

        def rule(a, b, colour, width):
            pen.line([tuple(scale*v for v in self.at(*p)) for p in (a, b)], "#"+colour, width)
        for x in squares[0]:
            rule((x, self.y0), (x, self.y1), FINE, 3)
        for y in squares[1]:
            rule((self.x0, y), (self.x1, y), FINE, 3)
        rule((self.x0, self.y0), (self.x1, self.y0), FOREST, 6)
        if side:
            rule((self.x0, self.y0), (self.x0, self.y1), FOREST, 6)
        clip.back = big.resize(clip.size, Image.BOX)

        def write(text, x, y, size=NUMBER, anchor=.5):
            glyph = clip.sprite(text, size, FOREST)
            clip.back.paste(glyph, (round(x-glyph.width*anchor), round(y-glyph.height/2)), glyph)
        for x in across:
            write("%g" % x, self.at(x, 0)[0], self.base+13)
        for y in up:
            write("%g" % y, self.left-15, self.at(0, y)[1])
        if titles[0]:
            write(titles[0], (self.left+self.right)/2, self.base+34, TITLE)
        if titles[1]:
            write(titles[1], self.left-22, self.top-17, TITLE, 0)

    # ---- Things to draw ----------------------------------------------
    def box(self, name, x0, x1, y0, y1, colour=MINT):
        """A bar or a tile between two places on each scale."""
        (left, low), (right, high) = self.at(x0, y0), self.at(x1, y1)
        return {name: Box((left+right)/2, (low+high)/2, right-left, low-high, colour)}

    def tiles(self, name, x0, x1, rows, colour=MINT):
        """A bar cut into squares, one across and one up. They are name0 and so on."""
        row = {}
        for j in range(rows):
            for i in range(x1-x0):
                row.update(self.box("%s%d" % (name, j*(x1-x0)+i), x0+i, x0+i+1, j, j+1, colour))
        return row

    def point(self, name, x, y, colour=FOREST, size=9):
        return {name: Dot(*self.at(x, y), colour, size, size)}

    def join(self, name, a, b, colour=FOREST, width=3, dash=0):
        return line(name, self.at(*a), self.at(*b), colour, width, dash)

    def crosses(self, name, points, colour=FOREST):
        row = {}
        for i, p in enumerate(points):
            x, y = self.at(*p)
            for key, way in (("a", 1), ("b", -1)):
                row["%s%d%s" % (name, i, key)] = Stroke(x-ARM, y-ARM*way, x+ARM, y+ARM*way,
                                                        colour, 2)
        return row

    def box_plot(self, name, five, y, high=44, colour=GREEN):
        """The whiskers, their ends, and the two halves of the box. y is on the board."""
        xs = [self.at(v, 0)[0] for v in five]
        half = high/2

        def panel(a, b):
            return Path(((a, y-half), (b, y-half), (b, y+half), (a, y+half)), colour, 2.5,
                        TINT.get(colour, MINT))
        return {name+"wl": Stroke(xs[1], y, xs[0], y, colour, 2.5),
                name+"wr": Stroke(xs[3], y, xs[4], y, colour, 2.5),
                name+"el": Stroke(xs[0], y-11, xs[0], y+11, colour, 2.5),
                name+"er": Stroke(xs[4], y-11, xs[4], y+11, colour, 2.5),
                name+"lo": panel(xs[1], xs[2]), name+"hi": panel(xs[2], xs[3])}


class Towers:
    """Towers of equal tiles. A tile keeps its name when it moves to another tower."""

    def __init__(self, xs, base, wide, high):
        self.xs, self.base, self.wide, self.high = xs, base, wide, high
        self.stacks, self.colour = [[] for _ in xs], {}

    def add(self, i, count, name, colour=MINT):
        """New tiles on top of tower i. Returns their names."""
        names = ["%s%d.%d" % (name, i, j) for j in range(count)]
        self.stacks[i] += names
        self.colour.update(dict.fromkeys(names, colour))
        return names

    def move(self, moves, colour=PEACH):
        """Take the top tile from one tower to another, for each pair in moves."""
        taken = []
        for a, b in moves:
            name = self.stacks[a].pop()
            self.stacks[b].append(name)
            self.colour[name] = colour or self.colour[name]
            taken.append(name)
        return taken

    def level(self, count):
        """The height on the board of the top of this many tiles."""
        return self.base - count*self.high

    def row(self, front=()):
        """Every tile, with the ones in front drawn last."""
        row = {name: Box(self.xs[i], self.level(j+.5), self.wide, self.high, self.colour[name])
               for i, stack in enumerate(self.stacks) for j, name in enumerate(stack)}
        return {**{k: v for k, v in row.items() if k not in front}, **{k: row[k] for k in front}}

    def counts(self, texts=None, size=19, drop=16):
        """The number under each tower. It is counted from the tiles."""
        return {"n%d" % i: Piece(texts[i] if texts else str(len(stack)), x, self.base+drop, size)
                for i, (x, stack) in enumerate(zip(self.xs, self.stacks))}

    def carry(self, clip, moves, caption, steps=9, wait=0, colour=PEACH, numbers=True, lift=LIFT):
        """Move tiles on the board, one for each pair, then count again."""
        taken = self.move(moves, colour)
        for name in taken:
            clip.row[name] = clip.row.pop(name)._replace(colour=self.colour[name])
        rest = {k: v for k, v in clip.row.items() if k not in self.colour}
        clip.glide({**rest, **self.row(taken), **(self.counts() if numbers else {})}, caption,
                   dict.fromkeys(taken, lift), steps=steps)
        if wait:
            clip.pause(caption, wait)


def sector(name, at, first, size, radius, colour=RUST):
    """A slice of a pie. Angles are clockwise from the top, as pies are drawn."""
    return wedge(name, at, 90-first, -size, colour, radius)


def spoke(name, at, angle, radius, colour=FOREST, width=2):
    """The edge of a slice, from the middle to the rim."""
    x, y = around(at, angle, radius)
    return {name: Stroke(*at, x, y, colour, width)}


def around(at, angle, radius):
    """A place on a pie. The angle is clockwise from the top."""
    a = angle*pi/180
    return at[0]+radius*sin(a), at[1]-radius*cos(a)


def rolled(name, count, special, foot, radius, wide, high, t):
    """A row of equal pieces part of the way to being rolled up into a pie.

    It curls upward from its middle, so its two ends meet at the top. The last
    pieces, which are the special ones, then run clockwise from the top.
    """
    long, bend = between(wide, 2*pi*radius, t), max(t, 1e-4)*2*pi
    out = long/bend                              # Distance to the centre of the curl
    deep, x0, y0 = between(high, radius, t), foot[0], foot[1]-out

    def place(part, reach):
        a = (part-.5)*bend
        return x0 + reach*sin(a), y0 + reach*cos(a)
    row = {}
    for i in range(count):
        cuts = [(i+k/4)/count for k in range(5)]
        points = [place(c, out) for c in cuts] + [place(c, out-deep) for c in cuts[::-1]]
        ink = RUST if i >= count-special else GREEN
        row["%s%d" % (name, i)] = Path(tuple(points), ink, 2, TINT[ink])
    return row
