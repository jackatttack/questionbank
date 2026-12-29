"""A number line for the board, with its circles and arrows.

Role: present · Part of: worksheet_studio/motion · Pure

Each method returns named pieces to add to a row. A new line or arrow draws
itself, so say where it should start.
"""
from typing import NamedTuple

from studio.card_ink import FOREST, PAPER
from studio.card_kit import RUST
from .board import Dot, Piece, Stroke

# ---- Settings (editable) ---------------------------------------------
LEFT, RIGHT = 60, 540   # Where the first and last numbers stand.
PAST = 26               # How far the line carries on beyond them.
SMALL = 18              # The numbers under the line.
RING, HOLE = 20, 13     # An open or filled circle, and the gap in an open one.


class NumberLine(NamedTuple):
    name: str            # Starts every piece's name, so that two lines can share a board
    first: int
    last: int
    y: float

    def x(self, value):
        return LEFT + (RIGHT-LEFT) * (value-self.first) / (self.last-self.first)

    def pieces(self):
        """The line, a mark for each whole number, and the number under it."""
        row = {self.name+"line": Stroke(LEFT-PAST, self.y, RIGHT+PAST, self.y)}
        for n in range(self.first, self.last+1):
            x = self.x(n)
            row[self.name+"mark%d" % n] = Stroke(x, self.y-6, x, self.y+6)
            row[self.name+"n%d" % n] = Piece(str(n), x, self.y+25, SMALL)
        return row

    def ring(self, value, included, key="ring"):
        row = {self.name+key: Dot(self.x(value), self.y, RUST, RING, RING)}
        if not included:
            row[self.name+key+"hole"] = Dot(self.x(value), self.y, PAPER, HOLE, HOLE)
        return row

    def dot(self, value, colour=FOREST):
        """One number that has been tried."""
        return {self.name+"try%d" % value: Dot(self.x(value), self.y, colour, 12, 12)}

    def between(self, a, b):
        return {self.name+"span": Stroke(self.x(a), self.y, self.x(b), self.y, RUST, 5)}

    def onwards(self, value, way):
        """From a value to the end of the line, way +1 or -1."""
        end = RIGHT+PAST if way > 0 else LEFT-PAST
        return {self.name+"span": Stroke(self.x(value), self.y, end, self.y, RUST, 5)}

    def arrow(self, way):
        """The head of that arrow. Draw it once the line has arrived."""
        end, row = RIGHT+PAST if way > 0 else LEFT-PAST, {}
        for name, side in (("up", -1), ("down", 1)):
            row[self.name+name] = Stroke(end, self.y, end-11*way, self.y+9*side, RUST, 4)
        return row
