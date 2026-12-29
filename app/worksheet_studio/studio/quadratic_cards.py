"""Quadratic cards: factorising an expression, and solving an equation.

Role: present · Part of: worksheet_studio/teaching_cards

Factorising ends with two brackets. Solving starts when they multiply to 0,
and splits into two short equations, each solved by one move.
"""
from .card_ink import GOLD, INK, PAPER
from .card_kit import (
    FOREST, MINT, PEACH, RULE, RUST, Moves, moving, result, split, staying)


# ---- Factorising -------------------------------------------------------

def opposite_signs(canvas):
    c = Moves(canvas)
    c.row(154, ["x²", moving("− 7x"), staying("− 44")], size=34)
    canvas.text(300, 212, "− 44 means one plus and one minus", 18, FOREST, 480)
    c.label(300, 238, "so look at how far apart the pair is", 18, 480)
    for i, (a, b) in enumerate(((1, 44), (2, 22), (4, 11))):
        y, found = 292 + 60 * i, b - a == 7
        if found:
            canvas.box(92, y - 27, 416, 54, PEACH)
        c.maths(190, y, "%d × %d = 44" % (a, b), 25, 180)
        canvas.text(396, y, "%d − %d = %d" % (b, a, b - a), 25,
                    RUST if found else FOREST, 180, True)
    canvas.line(52, 456, 548, 456, RULE, 2)
    c.label(300, 490, "− 7 is negative, so the bigger one takes the minus", 17, 500)
    c.row(566, ["(", "x", moving("− 11"), ")", "(", "x", moving("+ 4"), ")"],
          size=34, gap=.22)
    result(canvas, "( x − 11 )( x + 4 )", "Expand it: x² + 4x − 11x − 44",
           "− 11 + 4 = − 7        − 11 × 4 = − 44")


def arrangements(canvas):
    c = Moves(canvas)
    c.row(154, [staying("5x²"), moving("+ 17x"), staying("+ 6")], size=34)
    canvas.text(160, 210, "5x and x", 18, FOREST, 200)
    canvas.text(440, 210, "1 and 6, or 2 and 3", 18, FOREST, 230)
    c.label(300, 246, "Try them. Check only the x terms.", 19, 460)
    for i, (a, b) in enumerate(((1, 6), (6, 1), (3, 2), (2, 3))):
        y, middle = 302 + 62 * i, 5 * b + a
        found = middle == 17
        if found:
            canvas.box(56, y - 27, 488, 54, PEACH)
        ink = RUST if found else FOREST
        canvas.text(176, y, "( 5x + %d )( x + %d )" % (a, b), 25, ink, 220, True)
        canvas.text(424, y, "%dx + %s = %dx" % (
            5 * b, "x" if a == 1 else "%dx" % a, middle), 23, ink, 200, True)
    canvas.line(52, 538, 548, 538, RULE, 2)
    c.row(592, ["(", "5x", moving("+ 2"), ")", "(", "x", moving("+ 3"),
                ")"], size=33, gap=.22)
    result(canvas, "( 5x + 2 )( x + 3 )", "Expand it: 5x² + 15x + 2x + 6",
           "Swapping the numbers changes the middle.")


# ---- Solving -----------------------------------------------------------

SIDES = (152, 448)


def branches(canvas, y, first, size=26):
    """Two short equations. first is (left, moving, right, moved)."""
    c, tops = Moves(canvas), []
    for x, (left, piece, right, moved) in zip(SIDES, first):
        one = c.row(y, [left, moving(piece), "=", right], size=size, x=x)
        two = c.row(y + 104, [left, "=", right, moving(moved)], size=size, x=x)
        c.carry(one[1], two[3])
        tops.append((x, y - size - 6))
    return c, tops


def answers(canvas, first, second, check_one, check_two, rule):
    canvas.text(300, 687, rule, 18, PAPER, 540)
    for x, answer, check in ((SIDES[0], first, check_one),
                             (SIDES[1], second, check_two)):
        canvas.text(x, 740, answer, 32, GOLD, 250, True)
        canvas.text(x, 799, check, 18, PAPER, 270)
    canvas.text(300, 740, "or", 20, PAPER, 60)


def two_roots(canvas):
    c = Moves(canvas)
    c.row(164, [staying("( x − 5 )²"), "=", "64"], size=36)
    canvas.text(300, 232, "Two numbers have a square of 64:", 19, INK, 480)
    c.label(300, 262, "8 × 8  and  − 8 × − 8", 22, 480)
    _, tops = branches(canvas, 380, (("x", "− 5", "8", "+ 5"),
                                     ("x", "− 5", "− 8", "+ 5")))
    split(c, (300, 286), tops)
    canvas.text(300, 380, "or", 21, INK, 60)
    c.label(300, 432, "Move 5 over", 16, 130)
    canvas.line(300, 456, 300, 612, RULE, 2)
    for x, line in zip(SIDES, ("x = 13", "x = − 3")):
        c.maths(x, 578, line, 32, 220)
    answers(canvas, "x = 13", "x = − 3", "( 13 − 5 )² = 8² = 64",
            "( − 3 − 5 )² = ( − 8 )² = 64", "A square gives two answers.")


def zero_product(canvas):
    c = Moves(canvas)
    one = c.row(168, [staying("( x + 7 )"), moving("( x − 12 )"), "=", "0"],
                size=34, gap=.3)
    c.label(300, 238, "They multiply to 0, so one of them is 0", 19, 480)
    _, tops = branches(canvas, 376, (("x", "+ 7", "0", "− 7"),
                                     ("x", "− 12", "0", "+ 12")))
    for spot, end in zip(one, tops):
        c.bend((spot.x, 262), (end[0] + (spot.x - end[0]) * .2, 300), end)
    canvas.text(300, 376, "or", 21, INK, 60)
    canvas.line(300, 402, 300, 612, RULE, 2)
    for x, line in zip(SIDES, ("x = − 7", "x = 12")):
        c.maths(x, 576, line, 32, 220)
    answers(canvas, "x = − 7", "x = 12", "0 × ( − 19 ) = 0", "19 × 0 = 0",
            "This works for 0. It does not work for = 5.")


def zero_first(canvas):
    c = Moves(canvas)
    one = c.row(158, ["x²", "=", moving("6x"), moving("+ 40")], size=29, eq=330)
    two = c.row(266, ["x²", moving("− 6x"), moving("− 40"), "=", "0"], size=29,
                eq=400)
    c.carry(one[2], two[1])
    c.carry(one[3], two[2])
    c.label(104, 188, "Move everything", 17, 160)
    c.label(104, 212, "to one side", 17, 160)
    three = c.row(356, ["( x − 10 )", "( x + 4 )", "=", "0"], size=29, eq=400)
    c.label(500, 316, "Factorise", 17, 110)
    tops = [(x, 430) for x in SIDES]
    for spot, end in zip(three, tops):
        c.bend((spot.x, 382), (end[0] + (spot.x - end[0]) * .3, 402), end)
    for x, line, answer in zip(SIDES, ("x − 10 = 0", "x + 4 = 0"),
                               ("x = 10", "x = − 4")):
        c.maths(x, 464, line, 27, 220)
        c.bend((x, 490), (x, 510), (x, 530))
        c.row(574, [moving(answer)], size=30, x=x)
    canvas.text(300, 464, "or", 21, INK, 60)
    answers(canvas, "x = 10", "x = − 4", "100 = 60 + 40", "16 = − 24 + 40",
            "Get 0 on one side, then factorise.")


# ---- When dividing loses an answer -------------------------------------

def lost_zero(canvas):
    c = Moves(canvas)
    canvas.line(300, 140, 300, 632, RULE, 2)
    canvas.text(150, 150, "Divide by x", 22, RUST, 250, True)
    canvas.text(450, 150, "Move 13x over", 22, FOREST, 250, True)
    c.row(222, ["x²", "=", "13x"], size=28, eq=150)
    c.label(150, 276, "÷ x", 18)
    c.row(330, ["x", "=", "13"], size=32, eq=150)
    canvas.box(30, 398, 240, 214, PEACH)
    for y, words, bold in ((432, "But try x = 0", False),
                           (476, "0² = 13 × 0", False),
                           (520, "It works too!", True),
                           (574, "We lost an answer.", True)):
        canvas.text(150, y, words, 20, RUST, 226, bold)
    one = c.row(222, ["x²", "=", moving("13x")], size=28, eq=446)
    two = c.row(330, ["x²", moving("− 13x"), "=", "0"], size=28, eq=498)
    c.carry(one[2], two[1])
    c.label(446, 374, "Factorise", 16)
    c.row(418, ["x", "( x − 13 )", "=", "0"], size=25, eq=508, gap=.32)
    canvas.text(450, 494, "x = 0   or   x − 13 = 0", 20, INK, 270)
    canvas.box(328, 546, 244, 66, MINT)
    canvas.text(450, 579, "x = 0 or x = 13", 25, FOREST, 236, True)
    result(canvas, "x = 0   or   x = 13", "0² = 13 × 0        13² = 13 × 13",
           "x could be 0, and you can't divide by 0.")


FRONTS = {
    "opposite_signs": (("x²", "− 7x", "− 44"),),
    "arrangements": (("5x²", "+ 17x", "+ 6"),),
    "two_roots": (("( x − 5 )²", "=", "64"),),
    "zero_product": (("( x + 7 )( x − 12 )", "=", "0"),),
    "zero_first": (("x²", "=", "6x", "+ 40"),),
    "lost_zero": (("x²", "=", "13x"),),
}
BACKS = {
    "opposite_signs": ("One of each sign", opposite_signs),
    "arrangements": ("Try each arrangement", arrangements),
    "two_roots": ("What could the bracket be?", two_roots),
    "zero_product": ("One bracket must be 0", zero_product),
    "zero_first": ("Make one side 0", zero_first),
    "lost_zero": ("Where did the other answer go?", lost_zero),
}
