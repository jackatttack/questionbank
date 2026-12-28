"""The teaching pictures: shared pieces for cards, and for anything else.

Role: present · Part of: worksheet_studio/teaching_cards

Everything here is drawn with a Canvas (card_ink.py), so it is real ink in
GoodNotes and a sharp picture in a PDF. See every piece with its name:

    RUN projects/questionbank/tools/card_kit.py

    Moves(canvas)             equations and inequalities, as tiles that move
      .row(y, [...])          a line of maths. Gives back where each part went
      .carry(a, b)            a term moves over the equals sign
      .drop(a, b)             a number moves over as a division
      .lift(a, b)             a bottom moves up to the other side
      .label, .hop, .join     a note, a jump over a bracket, a plain arrow
    moving, staying, other, over     what a row can hold besides words
    result                    the answer and its check, in the band
    pieces, bracket, arrow    equal pieces, a measure, a straight arrow
    mixed, sum_line           a mixed number, a line with roots in it
    NumberLine                circles, rays and spans
    grid                      a multiplication grid
    curve                     a graph's shape through given points
    Plane                     a coordinate grid: lines, points and steps
    strike                    a factor that cancels
    split                     one line that gives two
    figure                    any of these at any size, for another page

Colour means something. The peach tile with rust ink is the piece that
moves. Rust notes say what was done. Forest green is algebra, deep blue is
number and geometry, and gold on the band is the answer. How to choose what
to draw: docs/TEACHING_KIT.txt in QuestionBank.
"""
from typing import NamedTuple

from goodink import my_hand

from .card_ink import BLUE as CHALK
from .card_ink import FOREST, GOLD, GREEN, INK, PAPER, RED, Canvas

RUST = "a54930"          # the moving piece, its path and what was done
MINT = "dcebe1"
PEACH = "fbe5ce"
RULE = "cbd8ce"
SKY = "dbe8ef"           # a second family of terms, beside MINT
SIGNS = ("=", "<", ">", "≤", "≥")


# ---- What a row holds --------------------------------------------------

class Tile(NamedTuple):
    text: str
    moves: bool
    room: float = 0          # at least this wide
    second: bool = False     # the other family of like terms


class Over(NamedTuple):
    top: object              # words, a tile, or a list of them
    bottom: object


def moving(text, room=0):
    """The piece about to move, or the one that has just moved."""
    return Tile(text, True, room)


def staying(text, room=0):
    return Tile(text, False, room)


def other(text, room=0):
    """A second kind of term, such as y beside x. Blue, where x is green."""
    return Tile(text, False, room, True)


def over(top, bottom):
    return Over(top, bottom)


class Spot(NamedTuple):
    """Where part of a row went. Arrows start and end at these."""
    x: float
    y: float
    wide: float
    high: float
    top: tuple = ()          # of a fraction: the spots of its top
    bottom: tuple = ()       # and of its bottom

    @property
    def above(self):
        return self.x, self.y - self.high / 2 - 8

    @property
    def below(self):
        return self.x, self.y + self.high / 2 + 8

    @property
    def left(self):
        return self.x - self.wide / 2 - 8, self.y

    @property
    def right(self):
        return self.x + self.wide / 2 + 8, self.y


# ---- Equations ---------------------------------------------------------

class Moves:
    """Tiles, equals signs and moves. ink is the colour of what stays."""

    def __init__(self, canvas, ink=FOREST):
        self.canvas, self.ink = canvas, ink

    # A whole line at once. Start here for a new picture.

    def row(self, y, parts, size=28, eq=None, x=300, left=None, gap=.4):
        """Write a line of maths and give back a Spot for each part.

        The first equals or inequality sign goes at eq, so that lines stack
        up. Otherwise the line starts at left, or is centred on x.
        """
        rooms = [self.room(part, size) for part in parts]
        # A sign has more air round it than two terms have.
        gaps = [size * (max(gap, .55) if one in SIGNS or two in SIGNS else gap)
                for one, two in zip(parts, parts[1:])] + [0]
        start = -(sum(rooms) + sum(gaps)) / 2 + x
        if left is not None:
            start = left
        elif eq is not None:
            at = next(i for i, part in enumerate(parts) if part in SIGNS)
            start = eq - sum(rooms[:at]) - sum(gaps[:at]) - rooms[at] / 2
        spots = []
        for part, room, after in zip(parts, rooms, gaps):
            spots.append(self.put(start + room / 2, y, part, size, room))
            start += room + after
        return spots

    def room(self, part, size):
        if isinstance(part, Tile):
            return max(part.room, self.canvas.measure(part.text, size)
                       + size * .72)
        if isinstance(part, Over):
            return max(self.side(part.top, size),
                       self.side(part.bottom, size)) + size * .5
        return self.canvas.measure(part, size) * 1.04

    def side(self, parts, size):
        parts = parts if isinstance(parts, list) else [parts]
        return sum(self.room(part, size) for part in parts) + (
            size * .3 * (len(parts) - 1))

    @staticmethod
    def settle(text, size):
        """How far to lower words, so that y and x sit on the line that the
        numbers sit on. Canvas.text centres the ink, tail and all."""
        tail = any(letter in "gjpqy" for letter in text)
        tall = any(letter.isdigit() or letter.isupper() or letter in "bdfhklt()"
                   for letter in text)
        if not any(letter.isalpha() for letter in text):
            return 0
        return size * (.13 if tail and tall else .26 if tail else
                       0 if tall else .09)

    def put(self, x, y, part, size, room):
        if isinstance(part, Tile):
            high = size * 1.8
            self.canvas.box(x - room / 2, y - high / 2, room, high,
                            PEACH if part.moves else
                            SKY if part.second else MINT)
            self.canvas.text(x, y + self.settle(part.text, size), part.text,
                             size, RUST if part.moves else
                             CHALK if part.second else FOREST, room - 10,
                             True)
            return Spot(x, y, room, high)
        if isinstance(part, Over):
            self.canvas.line(x - room / 2, y, x + room / 2, y, self.ink,
                             max(2, size * .09))
            ends = []
            for parts, way in ((part.top, -1), (part.bottom, 1)):
                parts = parts if isinstance(parts, list) else [parts]
                tall = any(isinstance(p, Tile) for p in parts)
                ends.append(tuple(self.row(
                    y + way * size * (1.14 if tall else .92), parts, size,
                    x=x, gap=.3)))
            return Spot(x, y, room, size * 3.4, *ends)
        if part in SIGNS:
            self.canvas.text(x, y, part, size, self.sign_ink(), 60, True)
        else:
            self.canvas.text(x, y + self.settle(part, size), part, size,
                             self.ink, room * 1.2, True)
        return Spot(x, y, room, size * 1.2)

    def sign_ink(self):
        return CHALK if self.ink == FOREST else self.ink

    def carry(self, a, b, colour=RUST):
        """A term moves over the sign and lands in the next line."""
        self.swoop(*a.below, *b.above, colour)

    def drop(self, a, b, colour=RUST):
        """A number in front moves over, and lands underneath the others."""
        (x, y), way = a.below, 1 if b.x > a.x else -1
        stop, under = b.left if way > 0 else b.right
        self.canvas.path([(x + (stop - x) * t ** 5,
                           y + (under - y) * (2 * t - t * t))
                          for t in [i / 60 for i in range(61)]], colour, 3)
        for dy in (-9, 9):
            self.canvas.line(stop, under, stop - 14 * way, under + dy, colour, 3)

    def lift(self, a, b, bulge=60):
        """A bottom moves up to the other side, where it multiplies."""
        x, y = a.below
        u, v = b.below
        self.bend((x, y), ((x + u) / 2, max(y, v) + bulge), (u, v))

    def bend(self, start, by, end, colour=RUST, width=3):
        """A smooth arrow that heads for by on its way to end."""
        points = [tuple((1 - t) ** 2 * p + 2 * t * (1 - t) * q + t * t * r
                        for p, q, r in zip(start, by, end))
                  for t in [i / 60 for i in range(61)]]
        self.canvas.path(points, colour, width)
        dx, dy = end[0] - by[0], end[1] - by[1]
        far = max((dx * dx + dy * dy) ** .5, 1)
        dx, dy = dx / far * 13, dy / far * 13
        for side in (-.62, .62):
            self.canvas.line(*end, end[0] - dx - side * dy,
                             end[1] - dy + side * dx, colour, width)

    def hop(self, a, b, high=30, colour=RUST):
        """A jump over the line, from a multiplier to what it multiplies."""
        (x, y), (u, v) = a.above, b.above
        self.bend((x, y), ((x + u) / 2, min(y, v) - high * 2), (u, v), colour)

    def join(self, a, b, colour=RUST):
        """A plain arrow straight down from one line to the next."""
        self.bend(a.below, ((a.x + b.x) / 2, (a.y + b.y) / 2), b.above, colour)

    # Placed by hand. The first cards were drawn with these.

    def tile(self, x, y, text, wide=94, moving=False, size=28, high=56):
        self.canvas.box(x - wide / 2, y - high / 2, wide, high,
                 PEACH if moving else MINT)
        self.canvas.text(x, y, text, size, RUST if moving else FOREST, wide - 10, True)

    def maths(self, x, y, text, size=28, room=150):
        self.canvas.text(x, y, text, size, FOREST, room, True)

    def equals(self, x, y, size=28):
        self.canvas.text(x, y, "=", size, CHALK, 60, True)

    def label(self, x, y, text, size=16, room=170, colour=RUST):
        self.canvas.text(x, y, text, size, colour, room)

    def swoop(self, x, y, u, v, colour=RUST):
        """A term moving over the equals sign, ending in an arrow."""
        points = []
        for i in range(61):
            t = i / 60
            points.append((x + (u - x) * t * t * (3 - 2 * t), y + (v - y) * t))
        self.canvas.path(points, colour, 3)
        for dx in (-9, 9):
            self.canvas.line(u, v, u + dx, v - 13, colour, 3)

    def divide(self, y, down, number, total, tile_x=172, eq=310, right=390,
               size=28, wide=54, high=56):
        """[number] x = total, then the number moves over as a division.

        down is how far below y the finished fraction's line is.
        """
        self.tile(tile_x, y, number, wide, True, size, high)
        self.maths(tile_x + wide / 2 + size * .8, y, "x", size)
        self.equals(eq, y, size)
        self.maths(right, y, total, size)
        line, under = y + down, y + down + high / 2 + 8
        half = max(wide, size * 1.6) / 2 + 12
        self.maths(eq - size * 2, line, "x", size)
        self.equals(eq, line, size)
        self.maths(right, line - size * 1.05, total, size)
        self.canvas.line(right - half, line, right + half, line, CHALK, 3)
        self.tile(right, under, number, wide, True, size, high)
        start, stop = y + high / 2 + 7, right - wide / 2 - 8
        self.canvas.path([(tile_x + (stop - tile_x) * t ** 5,
                    start + (under - start) * (2 * t - t * t))
                   for t in [i / 60 for i in range(61)]], RUST, 3)
        for dy in (-9, 9):
            self.canvas.line(stop, under, stop - 14, under + dy, RUST, 3)


def givens(c, given):
    """What a front gives: a tuple of lines, or a function that draws."""
    if callable(given):
        given(c)
    else:
        for i, line in enumerate(given):
            c.text(300, 404 + 92 * (i - (len(given) - 1) / 2), line, 44, GOLD,
                   508, True)


def question_page(c, card, given):
    """The front of a card, with its givens. The question sits under the
    rule."""
    c.text(300, 116, card.title, 42, PAPER, bold=True)
    givens(c, given)
    c.line(38, 680, 562, 680, "8cb2bf")
    for i, words in enumerate(card.question.splitlines()):
        if any(letter in words for letter in "𝐚𝐛"):
            from .vector_kit import phrase             # it uses this file
            phrase(c, 300, 737 + 41 * i, words, 21, PAPER, (PAPER, PAPER), False)
        else:
            c.text(300, 737 + 41 * i, words, 19, PAPER)


def result(canvas, answer, check, rule=""):
    """The band at the foot: a rule to remember, the answer and its check."""
    if rule:
        canvas.text(300, 687, rule, 18, PAPER, 540)
    canvas.text(300, 737 if rule else 712, answer, 33, GOLD, bold=True)
    canvas.text(300, 799 if rule else 784, check, 21, PAPER, 540)


# ---- Numbers ----------------------------------------------------------

def mixed(c, x, y, whole, a, b, size, colour):
    """A mixed number, centred on x."""
    c.text(x - size * .62, y, whole, size * 1.35, colour)
    c.fraction(x + size * .5, y, a, b, size * .8, colour, size * 1.1)


def sum_line(c, x, y, words, size, left=False):
    """(word, colour) in a row, centred on x or starting there. "√13" is a
    root, and a number in front of one sits close. Gives where each went."""
    room, places = [], []
    for i, (word, _) in enumerate(words):
        root = word.startswith("√")
        wide = size * (.52 * len(word.lstrip("√")) + .06)
        close = i + 1 < len(words) and words[i + 1][0].startswith("√") \
            and word.isdigit()
        gap = 0 if i + 1 == len(words) else size * (.12 if close else .34)
        room.append((wide, size * .9 if root else 0, gap))
    x = x if left else x - sum(map(sum, room)) / 2
    for (word, colour), (wide, tick, gap) in zip(words, room):
        middle = x + tick + wide / 2
        if tick:
            c.radical(middle, y, word[1:], wide, size, colour)
        else:
            c.text(middle, y, word, size, colour, max(wide * 1.3, size))
        places.append(middle)
        x += tick + wide + gap
    return places


def arrow(c, x, y, u, v, colour=RED, width=2.4):
    """A straight arrow, pointing down or to the right."""
    c.line(x, y, u, v, colour, width)
    for sign in (-1, 1):
        end = (u - 10, v + 7 * sign) if abs(u - x) > abs(v - y) else (
            u + 7 * sign, v - 10)
        c.line(u, v, *end, colour, width)


def bracket(c, left, right, y, colour, down=8):
    """A line over (down 8) or under (down -8) the thing it measures."""
    c.line(left, y, right, y, colour)
    for x in (left, right):
        c.line(x, y, x, y + down, colour)


def pieces(c, x, y, wide, high, colours):
    """Equal pieces in a row, outlined."""
    for i, colour in enumerate(colours):
        c.box(x + wide * i, y, wide, high, colour)
    end = x + wide * len(colours)
    for i in range(len(colours) + 1):
        c.line(x + wide * i, y, x + wide * i, y + high, INK, 1.2)
    for row in (y, y + high):
        c.line(x, row, end, row, INK, 1.2)


# ---- Inequalities ------------------------------------------------------

class NumberLine:
    """A number line, with x(value) for where a value is."""

    def __init__(self, canvas, y, low, high, left=62, right=538, every=1):
        self.canvas, self.y = canvas, y
        self.low, self.high, self.left, self.right = low, high, left, right
        canvas.line(left - 16, y, right + 16, y, INK, 2.2)
        for value in range(low, high + 1):
            at = self.x(value)
            canvas.line(at, y - 7, at, y + 7, INK, 1.5)
            if value % every == 0:
                canvas.text(at, y + 25, str(value).replace("-", "−"), 14, INK, 40)

    def x(self, value):
        return self.left + (self.right - self.left) * (
            value - self.low) / (self.high - self.low)

    def span(self, start=None, end=None, closed=(False, False), colour=RUST,
             lift=0):
        """From start to end. None is an arrow that goes on for ever. closed
        says whether each end is included, and so is a filled circle."""
        y = self.y - lift
        a = self.left - 14 if start is None else self.x(start)
        b = self.right + 14 if end is None else self.x(end)
        self.canvas.line(a, y, b, y, colour, 6)
        for value, at, way in ((start, a, 1), (end, b, -1)):
            if value is None:
                for dy in (-10, 10):
                    self.canvas.line(at, y, at + 14 * way, y + dy, colour, 5)
        for value, at, whole in ((start, a, closed[0]), (end, b, closed[1])):
            if value is not None:
                self.canvas.circle(at, y, 11, colour,
                                   colour if whole else PAPER, 4)


# ---- Brackets and graphs -----------------------------------------------

def grid(c, x, y, across, down, cells, wide=120, high=84, size=26,
         ink=FOREST, colours=None):
    """A multiplication grid. cells is a list of rows. Its top left corner is
    at x, y, with across above it and down beside it."""
    spots = []
    for i, row in enumerate(cells):
        for j, text in enumerate(row):
            fill = colours[i][j] if colours else MINT
            c.box(x + wide * j, y + high * i, wide, high, fill)
            c.text(x + wide * (j + .5), y + high * (i + .5), text, size,
                   RUST if fill == PEACH else ink, wide - 12, True)
            spots.append(Spot(x + wide * (j + .5), y + high * (i + .5),
                              wide, high))
    for i in range(len(cells) + 1):
        c.line(x, y + high * i, x + wide * len(across), y + high * i, ink, 2)
    for j in range(len(across) + 1):
        c.line(x + wide * j, y, x + wide * j, y + high * len(cells), ink, 2)
    for j, text in enumerate(across):
        c.text(x + wide * (j + .5), y - size * .95, text, size, CHALK,
               wide - 8, True)
    for i, text in enumerate(down):
        c.text(x - size * 1.15, y + high * (i + .5), text, size, CHALK, 70, True)
    return spots


def curve(c, function, start, end, place, colour=CHALK, width=3.2):
    """The shape of a graph. place turns a point into one on the page."""
    c.path([place(x, function(x)) for x in
            [start + (end - start) * i / 80 for i in range(81)]], colour, width)


class Plane:
    """A coordinate grid in a box on the page. x(value) and y(value) say where
    a value is. unit is how far apart the lines are: one number, or one for
    each way when a graph is tall."""

    def __init__(self, canvas, left, top, xs, ys, unit=36, every=(1, 1),
                 ink=INK, rule=RULE, words=True):
        self.canvas, self.xs, self.ys, self.ink = canvas, xs, ys, ink
        self.wide, self.high = unit if isinstance(unit, tuple) else (unit, unit)
        self.left, self.top = left, top
        right, foot = self.x(xs[1]), self.y(ys[0])
        for value in range(xs[0], xs[1] + 1):
            canvas.line(self.x(value), top, self.x(value), foot, rule, 1)
        for value in range(ys[0], ys[1] + 1):
            canvas.line(left, self.y(value), right, self.y(value), rule, 1)
        canvas.line(left, self.y(0), right, self.y(0), ink, 2.2)
        canvas.line(self.x(0), top, self.x(0), foot, ink, 2.2)
        for value in range(xs[0], xs[1] + 1) if words else ():
            if value and value % every[0] == 0:
                canvas.text(self.x(value), self.y(0) + 13,
                            str(value).replace("-", "−"), 11, ink, 30)
        for value in range(ys[0], ys[1] + 1) if words else ():
            if value and value % every[1] == 0:
                canvas.text(self.x(0) - 13, self.y(value),
                            str(value).replace("-", "−"), 11, ink, 26)

    def x(self, value):
        return self.left + (value - self.xs[0]) * self.wide

    def y(self, value):
        return self.top + (self.ys[1] - value) * self.high

    def line(self, m, c, colour=CHALK, width=3.6):
        """y = mx + c, as far as the grid goes."""
        ends = [(x, m * x + c) for x in self.xs]
        ends += [((y - c) / m, y) for y in self.ys] if m else []
        inside = sorted({(round(float(x), 6), round(float(y), 6))
                         for x, y in ends
                         if self.xs[0] <= x <= self.xs[1]
                         and self.ys[0] <= y <= self.ys[1]})
        (a, b), (u, v) = inside[0], inside[-1]
        self.canvas.line(self.x(a), self.y(b), self.x(u), self.y(v), colour,
                         width)

    def point(self, x, y, colour=RUST, name="", away=(16, -16), size=17):
        self.canvas.circle(self.x(x), self.y(y), 6, colour, colour)
        if name:
            self.canvas.text(self.x(x) + away[0], self.y(y) + away[1], name,
                             size, colour, 90, True)

    def steps(self, one, two, across="", up="", colour=RUST, size=16):
        """Across, then up or down, from one point to another."""
        (a, b), (u, v) = one, two
        self.canvas.line(self.x(a), self.y(b), self.x(u), self.y(b), colour, 3)
        self.canvas.line(self.x(u), self.y(b), self.x(u), self.y(v), colour, 3)
        way = 1 if v > b else -1
        if across:
            self.canvas.text((self.x(a) + self.x(u)) / 2,
                             self.y(b) + 17 * way, across, size, colour, 120)
        if up:
            wide = self.canvas.measure(up, size)
            self.canvas.text(self.x(u) + (12 + wide / 2) * (1 if u > a else -1),
                             (self.y(b) + self.y(v)) / 2, up, size, colour, 120)

    def corner(self, at, one, two, colour=INK, size=13):
        """The square mark of a right angle at a point."""
        def toward(end):
            dx, dy = (self.x(end[0]) - self.x(at[0]),
                      self.y(end[1]) - self.y(at[1]))
            far = (dx * dx + dy * dy) ** .5
            return dx / far * size, dy / far * size
        (a, b), (u, v) = toward(one), toward(two)
        x, y = self.x(at[0]), self.y(at[1])
        for p, q in (((x + a, y + b), (x + a + u, y + b + v)),
                     ((x + a + u, y + b + v), (x + u, y + v))):
            self.canvas.line(*p, *q, colour, 2)


def strike(c, *spots, colour=RUST):
    """A line through each matching factor, one on the top and one below."""
    for spot in spots:
        half, high = spot.wide / 2 - 3, spot.high / 2 - 4
        c.line(spot.x - half, spot.y + high, spot.x + half, spot.y - high,
               colour, 3.4)


def split(moves, start, ends, colour=RUST):
    """Arrows from one line down to each of the two that it gives."""
    for end in ends:
        moves.bend(start, ((start[0] + end[0]) / 2 + (end[0] - start[0]) * .2,
                           (start[1] + end[1]) / 2 - 8), end, colour)


# ---- Anywhere else -----------------------------------------------------

def figure(wide, high, draw, hand=None):
    """Any of these pictures on its own paper, for a page that is not a card.

    draw(canvas) does the drawing. The Canvas that comes back has .svg() for
    a PDF and .page.strokes for GoodNotes.
    """
    canvas = Canvas(hand or my_hand(), band=None, size=(wide, high))
    draw(canvas)
    return canvas
