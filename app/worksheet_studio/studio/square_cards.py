"""Completing the square: tiles, a grid, then the same curve twice.

Role: present · Part of: worksheet_studio/teaching_cards

Four tiles are missing, so the lowest value is four below zero. The number to
hit is the goal, as the ladder's own answers say: goal take away corner.
"""
from questionbank.quadratic_cards import SHARED

from .card_ink import GOLD, INK, PAPER
from .card_kit import (
    CHALK, FOREST, MINT, PEACH, RULE, RUST, Moves, arrow, grid, moving, result,
    staying)
from .curve_kit import Window, corner_tiles, square_tiles, steps_apart
from .quadratic_cards import answers, branches


def corner_gap(canvas):
    c = Moves(canvas)
    c.row(148, ["x²", "+ 5x", "+ 5x", moving("+ 21")], size=28, gap=.3)
    square_tiles(canvas, 164, 226, 168, 22, 5, 21)
    c.label(518, 430, "4 tiles", 19, 110)
    c.label(518, 456, "missing", 19, 110)
    canvas.text(300, 548, "The corner needs 5 × 5 = 25 tiles.", 22, CHALK, 480)
    c.row(602, ["21 − 25", "=", moving("− 4")], size=27)
    result(canvas, "( x + 5 )² − 4", "The constant:   25 − 4 = 21",
           "Half of 10 goes on each side.")


def signed_corner(canvas):
    c = Moves(canvas)
    c.row(156, ["x²", moving("− 12x"), "+ 41"], size=30, gap=.3)
    c.label(300, 206, "Half of − 12 is − 6", 20, 300)
    grid(canvas, 162, 280, ("x", "− 6"), ("x", "− 6"),
         (("x²", "− 6x"), ("− 6x", "+ 36")), wide=146, high=90, size=28,
         colours=((MINT, PEACH), (PEACH, MINT)))
    c.label(300, 494, "− 6 × − 6 = + 36", 19, 300)
    c.row(544, ["( x − 6 )²", "=", "x² − 12x", staying("+ 36")], size=25)
    c.row(602, ["41 − 36", "=", moving("5")], size=27)
    result(canvas, "( x − 6 )² + 5", "The constant:   36 + 5 = 41",
           "The minus stays with the 6.")


def two_corners(canvas):
    c = Moves(canvas)
    c.row(150, ["2( x² + 10x )", moving("+ 41")], size=29)
    for x in (72, 344):
        square_tiles(canvas, x, 222, 98, 18, 5, 0, size=18)
    c.label(300, 440, "Each corner needs 25, so together they need 50.", 20, 520)
    canvas.line(52, 470, 548, 470, RULE, 2)
    c.row(506, ["2 [ ( x + 5 )²", moving("− 25"), "] + 41"], size=26, gap=.3)
    c.row(566, ["2( x + 5 )²", moving("− 50"), "+ 41"], size=26, gap=.3)
    canvas.text(300, 619, "41 − 50 = − 9", 21, FOREST, 300, True)
    result(canvas, "2( x + 5 )² − 9", "The constant:   50 − 9 = 41",
           "The 2 multiplies the 25 as well.")


def lowest_value(canvas):
    c = Moves(canvas)
    c.row(150, ["y", "=", moving("( x + 5 )²"), "− 4"], size=31, gap=.3)
    c.label(300, 204, "A square is never less than 0", 20, 420)
    w = Window(canvas, 100, 244, (-8, -2), (-5, 5), (68, 27))
    w.curve(SHARED, FOREST, 4)
    w.across(-5, -4, to=-8)
    w.drop(-5, -4, to=-5)
    w.dot(-5, -4)
    canvas.text(w.x(-5) + 98, w.y(-4) + 13, "lowest here", 17, RUST, 120, True)
    canvas.text(w.right + 14, w.y(0), "x", 15, INK)
    canvas.text(w.left - 17, w.top - 24, "y", 15, INK)
    c.row(602, [moving("x + 5"), "=", "0", "when", "x = − 5"], size=25, gap=.45)
    result(canvas, "Lowest value − 4, when x = − 5",
           "x = − 4 gives 1² − 4 = − 3, which is higher.", "y = 0² − 4 = − 4")


def two_steps(canvas):
    c = Moves(canvas)
    one = c.row(150, ["( x + 5 )²", moving("− 4"), "=", "0"], size=27, eq=338)
    two = c.row(230, ["( x + 5 )²", "=", moving("4")], size=27, eq=338)
    c.carry(one[1], two[2])
    c.label(478, 190, "Move 4 over", 16, 140)
    w = Window(canvas, 124, 274, (-8, -2), (-5, 4), (59, 15), every=(1, 4))
    w.curve(SHARED, FOREST, 3.6)
    w.drop(-5, -4)
    steps_apart(canvas, w.x(-7) + 3, w.x(-5) - 3, w.y(0) - 15)
    steps_apart(canvas, w.x(-5) + 3, w.x(-3) - 3, w.y(0) - 15)
    for x in (-6, -4):
        canvas.text(w.x(x), w.y(0) - 31, "2", 18, RUST, 40, True)
    for point in ((-7, 0), (-3, 0), (-5, -4)):
        w.dot(*point)
    branches(canvas, 480, (("x", "+ 5", "− 2", "− 5"), ("x", "+ 5", "2", "− 5")),
             size=25)
    canvas.text(300, 480, "or", 21, INK, 60)
    c.label(300, 532, "Move 5 over", 16, 130)
    answers(canvas, "x = − 7", "x = − 3", "( − 7 + 5 )² = ( − 2 )² = 4",
            "( − 3 + 5 )² = 2² = 4", "Both answers are 2 steps from − 5.")


# ---- Behind the facts card ---------------------------------------------

def four_short(canvas):
    """The same four twice: tiles that are missing, then the depth."""
    c = Moves(canvas)
    c.row(150, ["x² + 10x + 21", "=", "( x + 5 )²", moving("− 4")], size=25)
    corner_tiles(canvas, 66, 226, 32, 5, 21)
    canvas.text(146, 418, "4 tiles short", 21, RUST, 220, True)
    w = Window(canvas, 312, 210, (-8, -2), (-5, 5), (39, 17), every=None)
    w.curve(SHARED, FOREST, 3.8)
    arrow(canvas, w.x(-5), w.y(0) + 2, w.x(-5), w.y(-4) - 3, RUST)
    canvas.text(w.x(-5) + 19, w.y(-2), "4", 21, RUST, 40, True)
    for x, away in ((-7, (25, -17)), (-3, (-25, -17))):
        w.dot(x, 0, str(x), away, CHALK, 17)
    canvas.text(429, 418, "4 below the axis", 21, RUST, 240, True)
    canvas.line(52, 456, 548, 456, RULE, 2)
    c.label(300, 494, "The square is 0 when x = − 5.", 21, 480)
    c.label(300, 532, "For y to be 0, the square has to make 4.", 21, 500)
    c.row(590, ["( − 2 )²", "=", moving("4")], size=26, x=176)
    canvas.text(300, 590, "and", 21, INK, 80)
    c.row(590, ["2²", "=", moving("4")], size=26, x=424)
    result(canvas, "− 5", "middle", "Two steps each way from − 5")
    for x, words in ((130, "− 7"), (470, "− 3")):
        canvas.text(x, 737, words, 33, GOLD, 120, True)
        canvas.text(x, 799, "root", 20, PAPER, 120)


PAGES = {"four_short": four_short}
FRONTS = {
    "corner_gap": (("x²", "+ 10x", "+ 21"),),
    "signed_corner": (("x²", "− 12x", "+ 41"),),
    "two_corners": (("2x²", "+ 20x", "+ 41"),),
    "lowest_value": (("y", "=", "( x + 5 )²", "− 4"),),
    "two_steps": (("( x + 5 )²", "− 4", "=", "0"),),
}
BACKS = {
    "corner_gap": ("Split 10x into two strips", corner_gap),
    "signed_corner": ("Keep the minus on the 6", signed_corner),
    "two_corners": ("Two squares, two corners", two_corners),
    "lowest_value": ("Make the square zero", lowest_value),
    "two_steps": ("Two ways to square to 4", two_steps),
}
