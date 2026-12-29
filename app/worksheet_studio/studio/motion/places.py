"""Place value columns, where the digits move and the decimal point never does.

Role: present · Part of: worksheet_studio/motion · Pure

A column is named by its power of ten: 2 is hundreds, 0 is ones, −1 is tenths.
A number is a string of digits and the column of its first digit.
"""
from typing import NamedTuple

from studio.card_ink import FOREST, PAPER
from studio.card_kit import MINT
from .board import Box, Dot, Piece

# ---- Settings (editable) ---------------------------------------------
DIGIT, NAME = 34, 17    # Sizes of the digits, and of the names of the columns
RAISED = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def ten(power):
    """10 to a power, as it is written on the cards."""
    return "10" + str(power).translate(RAISED)


def title(power):
    """The name of a column: 100, 10, 1, 0.1, 0.01, and then powers of ten."""
    return ("%g" % 10**power) if -2 <= power <= 2 else ten(power)


class Places(NamedTuple):
    first: int           # The column on the left, as a power of ten
    last: int            # The column on the right
    y: float
    left: float = 40     # The two edges of all the columns
    right: float = 560
    high: float = 54

    @property
    def wide(self):
        return (self.right-self.left)/(self.first-self.last+1)

    def x(self, power):
        return self.left + (self.first-power+.5)*self.wide

    def frame(self, name="p", names=True, tint=PAPER):
        """The empty columns, their names, and the point after the ones."""
        row = {}
        for power in range(self.last, self.first+1):
            row["%s.c%d" % (name, power)] = Box(self.x(power), self.y, self.wide-6, self.high,
                                                tint)
            if names:
                row["%s.n%d" % (name, power)] = Piece(title(power), self.x(power),
                                                      self.y-self.high/2-15, NAME)
        if self.last < 0:
            row[name+".dot"] = Dot(self.x(0)+self.wide/2, self.y+self.high/2-9, FOREST, 9, 9)
        return row

    def lit(self, powers, name="p", tint=MINT):
        """Some of the columns in another colour."""
        return {"%s.c%d" % (name, p): Box(self.x(p), self.y, self.wide-6, self.high, tint)
                for p in powers}

    def digits(self, name, text, power, colour=FOREST, keep=1):
        """The digits, with the first in this column. Digits keep their own names.

        keep is how many of them always show. After those, a zero shows only
        while it is holding a place, in the ones or to the left of them.
        """
        return {"%s%d" % (name, i): Piece(digit, self.x(power-i), self.y, DIGIT, colour)
                for i, digit in enumerate(text)
                if self.last <= power-i <= self.first and (i < keep or power-i >= 0)}

    def zeros(self, name, power, colour=FOREST):
        """The zeros in front of a small number, from the ones to its first digit."""
        return {"%s%d" % (name, p): Piece("0", self.x(p), self.y, DIGIT, colour)
                for p in range(0, power, -1)}
