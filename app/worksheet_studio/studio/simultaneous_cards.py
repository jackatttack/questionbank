"""Simultaneous equation cards. Add or subtract to lose a letter.

Role: present · Part of: worksheet_studio/teaching_cards

Different signs add, and the same signs subtract. If nothing matches,
multiply a whole equation first. The answer is always checked in the other
equation.
"""
from .card_ink import FOREST, GOLD, GREEN, INK, PAPER, RED
from .card_kit import RULE, Moves, Plane, arrow, bracket, moving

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


def two_rows(canvas, rows, top=333, size=36):
    """Keep each equation in four columns, including its signed y term."""
    for i, row in enumerate(rows):
        for x, term in zip((155, 265, 347, 434), row):
            canvas.text(x, top + 108 * i, term, size, PAPER, 106, True)


def starting_pair(canvas):
    two_rows(canvas, (("3x", "+ 7y", "=", "36"), ("2x", "+ 3y", "=", "19")))


def scale_pair(canvas):
    """Each multiplier applies to all three numbers along its row."""
    for y, a, b, d, factor in [(202, 3, 7, 36, 2), (284, 2, 3, 19, 3)]:
        canvas.text(64, y, "× %d" % factor, 22, RED, 60, True)
        bracket(canvas, 118, 504, y + 26, RED, -9)
        for x, term in zip((156, 277, 371, 460),
                           ("%dx" % a, "+ %dy" % b, "=", str(d))):
            canvas.text(x, y, term, 25, INK, 90, True)
    for x in (156, 277, 460):
        arrow(canvas, x, 329, x, 351, RED)
    for y, term, value in [(392, "+ 14y", "72"), (460, "+ 9y", "57")]:
        for x, text in zip((156, 277, 371, 460), ("6x", term, "=", value)):
            canvas.text(x, y, text, 26, RED if x == 156 else INK, 105, True)
        canvas.line(122, y + 18, 190, y - 18, RED, 3)
    canvas.text(65, 460, "−", 31, INK)
    canvas.line(95, 497, 513, 497, FOREST, 2)
    for x, text in [(277, "5y"), (371, "="), (460, "15")]:
        canvas.text(x, 533, text, 26, INK)
    canvas.text(300, 604, "y = 3      2x + 9 = 19      x = 5", 23, GREEN, 515, True)
    foot(canvas, "Both x terms are 6x. Subtract the second row.", 5, 3,
         "3 × 5 + 7 × 3 = 36       2 × 5 + 3 × 3 = 19")


def shared_point(canvas, solved=True):
    """The two lines stay put. Project the intersection onto both axes."""
    ink = INK if solved else PAPER
    up, down = (GREEN, RED) if solved else (PAPER, PAPER)
    for x, words, colour in [(165, "y = x + 3", up), (428, "y = 11 − x", down)]:
        canvas.text(x, 174, words, 24, colour, 224, True)
    p = Plane(canvas, 150, 226, (0, 9), (0, 12), 31, ink=ink,
              rule=RULE if solved else "658997")
    p.line(1, 3, up)
    p.line(-1, 11, down)
    canvas.text(453, p.y(0), "x", 16, ink)
    canvas.text(150, 205, "y", 16, ink)
    if not solved:
        return
    for i in range(0, 4 * 31, 12):
        canvas.line(150 + i, p.y(7), 156 + i, p.y(7), ink, 2)
    for i in range(0, 7 * 31, 12):
        canvas.line(p.x(4), p.y(7) + i, p.x(4), p.y(7) + i + 6, ink, 2)
    p.point(4, 7, ink, "(4, 7)", away=(0, -51), size=18)
    canvas.text(300, 714, "x = 4       y = 7", 32, GOLD, 520, True)
    canvas.text(300, 786, "4 + 3 = 7       11 − 4 = 7", 23, PAPER)


def swap_expression(canvas):
    """Move a complete expression into each copy of the same variable."""
    c = Moves(canvas)
    c.row(165, ["y", "=", moving("2x + 3")], size=26)
    c.row(238, ["4x", "+", "3", moving("y"), "=", "49"], size=26)
    arrow(canvas, 300, 270, 300, 305, RED)
    c.row(345, ["4x", "+", "3", moving("(2x + 3)"), "=", "49"], size=26)
    c.row(415, ["4x", "+", moving("6x + 9"), "=", "49"], size=26)
    c.row(487, ["10x", "+ 9", "=", "49"], size=24)
    canvas.text(300, 548, "10x = 40       x = 4", 24, GREEN, 500, True)
    canvas.text(300, 606, "y = 2 × 4 + 3 = 11", 24, GREEN, 500, True)
    foot(canvas, "The 3 multiplies both terms inside the brackets.", 4, 11,
         "4 × 4 + 3 × 11 = 16 + 33 = 49")


GIVEN = {"scale_pair": starting_pair,
         "shared_point": lambda canvas: shared_point(canvas, False)}

FRONTS = {}

BACKS = {
    "scale_pair": ("Make both x terms 6x", scale_pair),
    "shared_point": ("Read both coordinates", shared_point),
    "swap_expression": ("Replace the whole expression", swap_expression),
    "eliminate": ("Add to lose the y", eliminate),
    "make_match": ("Make the y's match first", make_match),
}
