"""Statistics pieces: charts, tables, lists and samples, for any card or page.

Role: present · Part of: worksheet_studio/teaching_cards

Each one draws on a Canvas (card_ink.py), so it is real ink in GoodNotes and a
sharp picture in a PDF. See them all, with their names:

    RUN projects/questionbank/tools/card_kit.py

    Chart(c, box, xs, ys)   two scales. at x, y a value has one place, and
                            everything below is drawn through it
      .grid .numbers        its lines, and the numbers along each side
      .histogram            bars whose area is a count, one tile for each
      .polygon              a running total, in straight pieces
      .read                 up from x and across, or across from y and down
      .crosses .trend       points, and a line with a dashed end past them
      .bars                 a bar for each name
    box_plot                five numbers on a scale
    pie                     sectors, clockwise from the top
    symbols                 a pictogram row, with a part symbol at the end
    cells                   a table
    number_row              a list, with some picked out or crossed off
    stacks                  one stack of blocks for each value
    dots                    one dot for each person
    pointer                 a straight arrow, in any direction

dark=True is for the front of a card. Data are never smoothed: a curve through
grouped data would change what it says.

To draw a ladder's own chart in ink instead, use scene_ink.py with
statistics_scene.build.
"""
from fractions import Fraction
from math import atan2, ceil, cos, radians, sin

from .card_ink import BLUE, GOLD, GREEN, INK, PAPER, RED
from .card_kit import MINT, PEACH, SKY

GRID, DARK_GRID = "d6e2db", "53798a"
SHADED = "ee995e"            # the part of a bar that is wanted
UNSHADED = "eeeae1"
FAINT = "c4d3db"             # someone who was not chosen
FILLS = (SKY, MINT, PEACH, SKY)          # classes, in order
EDGES = (BLUE, GREEN, RED, BLUE)


def number(value):
    """As a student writes it: 22.5, 8 and −3."""
    return ("%g" % float(value)).replace("-", "−")


def pointer(c, x, y, u, v, colour=RED, width=3):
    c.line(x, y, u, v, colour, width)
    way = atan2(v - y, u - x)
    for turn in (-.52, .52):
        c.line(u, v, u - 11 * cos(way + turn), v - 11 * sin(way + turn), colour,
               width)


def outline(c, x, y, wide, high, colour, width=2):
    corners = [(x, y), (x + wide, y), (x + wide, y + high), (x, y + high), (x, y)]
    for a, b in zip(corners, corners[1:]):
        c.line(*a, *b, colour, width)


# ---- Charts ------------------------------------------------------------

class Chart:
    """box is (left, top, right, foot) on the page. xs and ys are the lowest
    and highest value on each scale."""

    def __init__(self, c, box, xs, ys, dark=False):
        self.c, self.box, self.xs, self.ys = c, box, xs, ys
        self.dark, self.ink = dark, PAPER if dark else INK
        self.left, self.top, self.right, self.foot = box

    def x(self, value):
        return self.left + (self.right - self.left) * float(
            value - self.xs[0]) / (self.xs[1] - self.xs[0])

    def y(self, value):
        return self.foot - (self.foot - self.top) * float(
            value - self.ys[0]) / (self.ys[1] - self.ys[0])

    def grid(self, across=(), up=()):
        """A pale line at each of these values."""
        colour = DARK_GRID if self.dark else GRID
        for value in up:
            self.c.line(self.left, self.y(value), self.right, self.y(value),
                        colour, 1.2)
        for value in across:
            self.c.line(self.x(value), self.top, self.x(value), self.foot,
                        colour, 1.2)

    def frame(self, ticks=(), side=True):
        self.c.line(self.left, self.foot, self.right, self.foot, self.ink, 2)
        if side:
            self.c.line(self.left, self.top, self.left, self.foot, self.ink, 2)
        for value in ticks:
            self.c.line(self.left - 7, self.y(value), self.left, self.y(value),
                        self.ink)

    def numbers(self, across=(), up=(), size=14, down=23, colour=None):
        for value in across:
            self.c.text(self.x(value), self.foot + down, number(value), size,
                        colour or self.ink, 44)
        for value in up:
            self.c.text(self.left - 24, self.y(value), number(value), size,
                        colour or self.ink, 34)

    def titles(self, across="", up="", size=16, down=54):
        if across:
            self.c.text((self.left + self.right) / 2, self.foot + down, across,
                        size, self.ink)
        if up:
            wide = self.c.measure(up, size)
            self.c.text(self.left + wide / 2 - 8, self.top - 27, up, size,
                        self.ink)

    # Bars

    def histogram(self, rows, lit=None):
        """rows is (start, end, count). One tile for each person, so whole
        densities only. lit is (start, end), to shade part of a bar."""
        for i, (start, end, count) in enumerate(rows):
            density = Fraction(count, end - start)
            if density.denominator != 1:
                raise ValueError("%s tiles do not make a bar" % density)
            inside = lit and start <= lit[0] < end
            wide = self.x(start + 1) - self.x(start)
            for unit in range(start, end):
                for level in range(int(density)):
                    fill = FILLS[i % 4] if not inside else (
                        SHADED if lit[0] <= unit < lit[1] else UNSHADED)
                    self.c.box(self.x(unit) + 1, self.y(level + 1) + 1, wide - 2,
                               self.y(level) - self.y(level + 1) - 2, fill)
            outline(self.c, self.x(start), self.y(density),
                    self.x(end) - self.x(start), self.foot - self.y(density),
                    BLUE if self.dark else EDGES[i % 4])

    def bars(self, rows, colours, size=17, share=.6):
        """rows is (name, height). The name goes below and the height above."""
        slot = (self.right - self.left) / len(rows)
        for i, (name, height) in enumerate(rows):
            wide, middle = slot * share, self.left + slot * (i + .5)
            self.c.box(middle - wide / 2, self.y(height), wide,
                       self.foot - self.y(height), colours[i])
            self.c.text(middle, self.y(height) - 20, number(height), size,
                        self.ink, slot, True)
            self.c.text(middle, self.foot + 27, name, size - 2, self.ink, slot)

    # Points and lines

    def polygon(self, points, colour=None, width=3):
        """Straight from each point to the next. Every piece is its own line,
        so the pen cannot round the corners."""
        colour = colour or self.ink
        spots = [(self.x(a), self.y(b)) for a, b in points]
        for one, two in zip(spots, spots[1:]):
            self.c.line(*one, *two, colour, width)
        for spot in spots:
            self.c.circle(*spot, 4, colour, colour)

    def read(self, x, y, colour=RED, up=True):
        """The two arrows of a reading. up starts from x, and otherwise it
        starts from y."""
        a, b = self.x(x), self.y(y)
        if up:
            pointer(self.c, a, self.foot, a, b, colour)
            pointer(self.c, a, b, self.left, b, colour)
        else:
            pointer(self.c, self.left, b, a, b, colour)
            pointer(self.c, a, b, a, self.foot, colour)

    def crosses(self, points, colour=None, arm=5.5, width=2.7):
        for a, b in points:
            u, v = self.x(a), self.y(b)
            for way in (-1, 1):
                self.c.line(u - arm, v - arm * way, u + arm, v + arm * way,
                            colour or (PAPER if self.dark else BLUE), width)

    def trend(self, line, start, end, colour, past=None, pieces=6):
        """line is (gradient, intercept). It is dashed from end as far as past,
        where there are no data."""
        slope, up = line
        self.c.line(self.x(start), self.y(slope * start + up), self.x(end),
                    self.y(slope * end + up), colour, 3)
        for i in range(pieces if past else 0):
            step = (past - end) / pieces
            one = end + step * (i + .22)
            two = one + step * .6
            self.c.line(self.x(one), self.y(slope * one + up), self.x(two),
                        self.y(slope * two + up), colour, 2.2)


def box_plot(c, five, y, x, colour=GREEN, dark=False, half=35, names=True,
             ends=True):
    """five numbers, with their middle line at y. x turns a value into a place
    across the page. ends=False is for when nobody knows the two extremes."""
    low, first, middle, third, high = [x(value) for value in five]
    if ends:
        c.line(low, y, first, y, colour, 3)
        c.line(third, y, high, y, colour, 3)
        for at in (low, high):
            c.line(at, y - half * .54, at, y + half * .54, colour, 3)
    edge = BLUE if dark else colour
    c.box(first, y - half, third - first, half * 2,
          PEACH if dark or colour == RED else MINT)
    outline(c, first, y - half, third - first, half * 2, edge)
    c.line(middle, y - half, middle, y + half, edge, 5 if dark else 3)
    if names:
        for at, value in zip((low, first, middle, third, high), five):
            c.text(at, y + half + 25, number(value), 15, PAPER if dark else INK,
                   46)


# ---- Pie charts --------------------------------------------------------

def rim(x, y, radius, turn):
    """turn is in degrees, clockwise from the top."""
    return (x + radius * sin(radians(turn)), y - radius * cos(radians(turn)))


def sector(c, x, y, radius, start, degrees, colour):
    """Shaded with one pen stroke, so it can be picked up in one go."""
    # About a point apart at the rim, so that the strokes always overlap.
    count = ceil(degrees * max(1, radius / 70))
    points = []
    for i in range(count + 1):
        points += [(x, y), rim(x, y, radius, start + degrees * i / count)]
    # GoodInk needs a repeated point at each turn, or smoothing shortens the
    # spokes at both the centre and the rim.
    c.path([point for point in points for _ in range(2)], colour, 3.2)


def pie(c, x, y, radius, degrees, words="", dark=False, slices=0, size=20):
    """One sector shaded, from the top. slices draws that many equal ones."""
    ink = PAPER if dark else BLUE
    sector(c, x, y, radius - 2, 0, degrees, GOLD if dark else "f8d3b0")
    if slices:
        for i in range(slices):
            c.line(x, y, *rim(x, y, radius, 360 * i / slices), ink, 1.2)
    for turn in (0, degrees):
        c.line(x, y, *rim(x, y, radius, turn), ink, 2.6)
    c.circle(x, y, radius, ink, width=2.6)
    if words:
        c.text(*rim(x, y, radius * .58, degrees / 2), words, size, INK,
               radius * .8, True)


# ---- Pictograms, tables and lists --------------------------------------

def symbols(c, x, y, many, radius=46, step=130, colour=GREEN):
    """A row of circles, such as 7/2 of them. The part comes last. Gives the
    middle of each one."""
    many = Fraction(many)
    whole, part = divmod(many, 1)
    spots = [(x + step * i, y) for i in range(int(whole) + bool(part))]
    for u, v in spots[:int(whole)]:
        c.circle(u, v, radius, colour, width=3)
    if part:
        u, v = spots[-1]
        turn = 360 * float(part)
        # The left side of it, as the ladder draws a part symbol.
        c.path([rim(u, v, radius, 360 - turn * i / 90) for i in range(91)],
               colour, 3)
        c.line(u, v - radius, *((u, v) if part != Fraction(1, 2)
                                else (u, v + radius)), colour, 3)
        if part != Fraction(1, 2):
            c.line(u, v, *rim(u, v, radius, 360 - turn), colour, 3)
    return spots


def cells(c, x, y, rows, widths, high=50, gap=4, lit=(), size=17, fills=None,
          head=True):
    """A table. x, y is its top left corner. lit has (row, column) pairs. The
    first row is its headings, unless head is False. fills gives a colour to
    each column after the first."""
    for i, row in enumerate(rows):
        left = x
        for j, (value, wide) in enumerate(zip(row, widths)):
            hot = (i, j) in lit
            top = head and i == 0
            fill = PEACH if hot else SKY if top else MINT
            ink = RED if hot else BLUE if top else GREEN
            if fills and j:
                fill, ink = FILLS[(j - 1) % 4], EDGES[(j - 1) % 4]
            c.box(left, y + i * (high + gap), wide - gap, high, fill)
            c.text(left + (wide - gap) / 2, y + i * (high + gap) + high / 2,
                   value, size, ink, wide - gap - 8, True)
            left += wide


def number_row(c, y, values, lit=(), struck=(), most=72, high=50, size=18,
               room=528, middle=300):
    """A list, centred on the page. lit and struck hold places, from 0. Gives
    the x of each one."""
    step = min(most, room / len(values))
    spots = []
    for i, value in enumerate(values):
        x = middle + (i - (len(values) - 1) / 2) * step
        c.box(x - step / 2 + 2, y - high / 2, step - 4, high,
              PEACH if i in lit else SKY)
        c.text(x, y, value, size, RED if i in lit else BLUE, step - 8, True)
        if i in struck:
            c.line(x - 13, y + 19, x + 13, y - 19, GREEN, 3)
        spots.append(x)
    return spots


def stacks(c, foot, values, high=20, level=None, dark=False, step=43, wide=36,
           names=True, middle=300):
    """One stack for each value. The blocks above level are another colour."""
    low, over = (MINT, GOLD) if dark else (GREEN, RED)
    for i, value in enumerate(values):
        x = middle + (i - (len(values) - 1) / 2) * step
        for j in range(value):
            c.box(x - wide / 2, foot - (j + 1) * high, wide, high - 2,
                  over if level is not None and j >= level else low)
        if names:
            c.text(x, foot + 22, str(value), 15, PAPER if dark else INK, step)


def dots(c, x, y, colours, across, step=26, radius=8, down=None):
    """One for each person. A colour of None is an empty ring. x, y is the
    middle of the first."""
    for i, colour in enumerate(colours):
        u, v = x + i % across * step, y + i // across * (down or step)
        c.circle(u, v, radius, colour or RED, colour or PAPER)
