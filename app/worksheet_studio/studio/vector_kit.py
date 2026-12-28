"""Vectors, written and drawn: arrows, letters with a line under, and columns.

Role: present · Part of: worksheet_studio/teaching_cards

    phrase       a line of words and maths. "OP⃗ = 𝐚 + 5/7(𝐛 − 𝐚)" has an arrow
                 over OP, a line under a and b, and a stacked fraction
    band         the band at the foot, with a phrase as its answer
    Journey      named points, with .go for an arrow, .line and .spot
    squares      a plain grid, one unit to a square

A vector is printed bold and written underlined, so the pen underlines it, as
it does in the GoodNotes ladders. a is green and b is orange, wherever they go
and even when they are negative. Blue is the journey that is being found.
"""
from math import atan2, degrees, hypot
import re

from .angle_kit import Sketch
from .card_ink import BLUE, GOLD, GREEN, INK, PAPER, RED
from .card_kit import Moves

A, B = "𝐚", "𝐛"
PAIR, OVER, LETTER = "[A-Z]{2}\u20d7", r"\d+/\d+", "[%s%s]" % (A, B)
STOPS = "|".join((PAIR, OVER, LETTER, "[()]", r"[.,]$"))
PIECE = re.compile("%s|.+?(?=%s|$)" % (STOPS, STOPS))
MINTY = "8aead5"


def pieces(word):
    return PIECE.findall(word)


def room(c, piece, size):
    if re.fullmatch(r"\d+/\d+", piece):
        return size * .62 * max(map(len, piece.split("/")))
    plain = piece.replace("\u20d7", "").replace(A, "a").replace(B, "b")
    return c.measure(plain, size) + size * (.12 if "\u20d7" in piece else .04)


def phrase(c, x, y, words, size, colour=INK, colours=(GREEN, RED), bold=True,
           widest=540):
    """Centred on x. colours are for a and for b."""
    split = [pieces(word) for word in words.split()]
    wide = sum(room(c, piece, size) + size * .1 for word in split
               for piece in word) + size * .38 * (len(split) - 1)
    if wide > widest:
        return phrase(c, x, y, words, size * widest / wide, colour, colours, bold,
                      widest * 1.01)
    left = x - wide / 2
    for word in split:
        for piece in word:
            took = room(c, piece, size)
            write(c, left + took / 2, y, piece, size, took, colour, colours, bold)
            left += took + size * .1
        left += size * .38


def write(c, x, y, piece, size, wide, colour, colours, bold):
    if re.fullmatch(r"\d+/\d+", piece):
        c.fraction(x, y, *piece.split("/"), size * .68, colour, wide)
    elif piece in (A, B):
        ink = colours[piece == B] or colour
        letter = "ab"[piece == B]
        c.text(x, y + Moves.settle(letter, size), letter, size, ink, 200, bold)
        c.line(x - wide * .55, y + size * .53, x + wide * .55, y + size * .53, ink,
               max(1.8, size * .085))
    elif "\u20d7" in piece:
        c.text(x, y, piece[:2], size, colour, 200, bold)
        high, end = y - size * .66, x + wide * .5
        c.line(x - wide * .5, high, end, high, colour, max(1.6, size * .07))
        for way in (-1, 1):
            c.line(end, high, end - size * .24, high + way * size * .17, colour,
                   max(1.6, size * .07))
    elif piece in ".,":
        c.text(x, y + size * .38, piece, size, colour, 540, bold)
    else:
        c.text(x, y + Moves.settle(piece, size), piece, size, colour, 540, bold)


def band(c, rule, answer, check, size=32, x=300):
    c.text(300, 677, rule, 18, PAPER, 540)
    phrase(c, x, 741, answer, size, GOLD, (GOLD, GOLD))
    c.text(300, 808, check, 20, PAPER, 540)


def squares(c, left, top, across, down, unit, front=False):
    pale = "3f6f82" if front else "ccdad6"
    for i in range(across + 1):
        c.line(left + unit * i, top, left + unit * i, top + unit * down, pale, 1)
    for i in range(down + 1):
        c.line(left, top + unit * i, left + unit * across, top + unit * i, pale, 1)


def between(start, end, part):
    return tuple(p + (q - p) * float(part) for p, q in zip(start, end))


class Journey(Sketch):
    """Points by name, on a front or a back."""

    def __init__(self, canvas, answer, **points):
        super().__init__(canvas, answer)
        self.points = points
        self.colours = (GREEN, RED) if answer else (MINTY, GOLD)
        self.found = BLUE if answer else PAPER

    def put(self, name, start, end, part):
        """A point this far along the way from one to another."""
        self.points[name] = between(self.points[start], self.points[end], part)

    def side(self, names, width=2.4):
        self.line(*(self.points[name] for name in names), None, width)

    def go(self, names, colour=None, name="", away=26, at=.55, middle=.5, width=4,
           size=25):
        """An arrow along the whole of a side. The head is part of the way, so
        that it does not hide a point. away is to the left of the journey."""
        start, end = (self.points[key] for key in names)
        colour = colour or self.found
        self.line(start, end, colour, width)
        dx, dy = end[0] - start[0], end[1] - start[1]
        self.head(between(start, end, at), degrees(atan2(-dy, dx)), colour, 16)
        if name:
            x, y = between(start, end, middle)
            far = hypot(dx, dy)
            phrase(self.canvas, x + dy / far * away, y - dx / far * away, name,
                   size, colour, self.colours)

    def spot(self, **away):
        for name, (right, down) in away.items():
            x, y = self.points[name]
            self.canvas.circle(x, y, 4, self.ink, self.ink)
            self.say((x + right, y + down), name, 19)

    def cuts(self, start, end, many):
        """Short marks that cut a side into equal parts."""
        (x, y), (u, v) = self.points[start], self.points[end]
        far = hypot(u - x, v - y)
        a, b = -(v - y) / far * 9, (u - x) / far * 9
        for i in range(1, many):
            p, q = between((x, y), (u, v), i / many)
            self.line((p - a, q - b), (p + a, q + b), None, 2.2)
