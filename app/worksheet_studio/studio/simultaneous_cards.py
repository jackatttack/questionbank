"""Simultaneous equation cards. Add or subtract to lose a letter.

Role: present · Part of: worksheet_studio/teaching_cards

Different signs add, and the same signs subtract. If nothing matches,
multiply a whole equation first. The answer is always checked in the other
equation.
"""
from .card_ink import FOREST, GOLD, INK, PAPER
from .card_kit import RULE, Moves, moving

COLUMNS = (120, 206, 278, 344)       # x term, y term, equals, number


def pair(c, y, one, two, gap=62, size=27):
    """Two equations in columns. The y terms are the ones to lose."""
    for row, (first, second, total) in enumerate((one, two)):
        at = y + gap * row
        c.maths(COLUMNS[0], at, first, size, 100)
        c.put(COLUMNS[1], at, moving(second), size, 84)
        c.equals(COLUMNS[2], at, size)
        c.maths(COLUMNS[3], at, total, size, 90)


def total(c, canvas, y, first, number, size=27):
    canvas.line(72, y - 34, 392, y - 34, FOREST, 3)
    c.maths(COLUMNS[0], y, first, size, 100)
    c.equals(COLUMNS[2], y, size)
    c.maths(COLUMNS[3], y, number, size, 90)


def foot(canvas, rule, x, y, check):
    canvas.text(300, 687, rule, 18, PAPER, 540)
    canvas.text(200, 740, "x = %d" % x, 33, GOLD, bold=True)
    canvas.text(400, 740, "y = %d" % y, 33, GOLD, bold=True)
    canvas.text(300, 799, check, 19, PAPER, 540)


# ---- 1. A letter that already matches ----------------------------------

def eliminate(canvas):
    c = Moves(canvas)
    pair(c, 166, ("2x", "+ 5y", "24"), ("3x", "− 5y", "11"))
    c.label(486, 184, "Different signs,", 18, 160)
    c.label(486, 210, "so add", 18, 160)
    total(c, canvas, 298, "5x", "35")
    c.label(486, 298, "y has gone", 18, 160)
    c.maths(COLUMNS[0], 354, "x", 27)
    c.equals(COLUMNS[2], 354, 27)
    c.maths(COLUMNS[3], 354, "7", 27)
    canvas.line(52, 396, 548, 396, RULE, 2)
    canvas.text(300, 430, "Put x = 7 into the first equation.", 17, INK)
    one = c.row(486, [moving("14"), "+ 5y", "=", "24"], eq=278, size=26)
    two = c.row(588, ["5y", "=", "24", moving("− 14")], eq=278, size=26)
    c.carry(one[0], two[3])
    c.label(500, 530, "5y = 10", 19, 120)
    c.label(500, 560, "y = 2", 19, 120)
    foot(canvas, "Different signs add. The same signs subtract.", 7, 2,
         "Check in the other one:   3 × 7 − 5 × 2 = 21 − 10 = 11")


# ---- 2. Make a letter match --------------------------------------------

def make_match(canvas):
    c = Moves(canvas)
    pair(c, 158, ("3x", "+ y", "21"), ("5x", "+ 3y", "43"), 56)
    c.label(486, 146, "Multiply all of", 17, 160)
    c.label(486, 170, "this one by 3", 17, 160)
    canvas.line(52, 256, 548, 256, RULE, 2)
    pair(c, 300, ("9x", "+ 3y", "63"), ("5x", "+ 3y", "43"), 60)
    c.label(486, 316, "Same signs,", 18, 160)
    c.label(486, 342, "so subtract", 18, 160)
    total(c, canvas, 430, "4x", "20")
    c.label(486, 430, "x = 5", 21, 160)
    canvas.line(52, 474, 548, 474, RULE, 2)
    canvas.text(300, 506, "Put x = 5 into the first equation.", 17, INK)
    c.row(554, ["15", "+ y", "=", "21"], eq=278, size=26)
    c.row(606, ["y", "=", "21", moving("− 15")], eq=278, size=26)
    c.label(486, 606, "y = 6", 21, 160)
    foot(canvas, "Multiply every term, even the number at the end.", 5, 6,
         "Check in the other one:   5 × 5 + 3 × 6 = 25 + 18 = 43")


FRONTS = {}

BACKS = {
    "eliminate": ("Add to lose the y", eliminate),
    "make_match": ("Make the y's match first", make_match),
}
