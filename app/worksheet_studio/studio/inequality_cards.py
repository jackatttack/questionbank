"""Inequality cards. Solve them with the same moves as an equation.

Role: present · Part of: worksheet_studio/teaching_cards

A negative x moves over to become positive, so the sign never turns round.
With two signs, the same move goes to both ends at once.
"""
from .card_ink import BLUE, GOLD, INK, PAPER
from .card_kit import (
    RULE, RUST, Moves, NumberLine, curve, moving, over, result)


# ---- 1. On a number line -----------------------------------------------

def open_closed(canvas):
    c = Moves(canvas)
    for y, words, low, high, value, whole, note, test in (
            (166, "x > − 9", -12, -2, -9, False,
             "− 9 is not included, so leave the circle open.",
             "− 9 > − 9 is false"),
            (416, "x ≤ 10", 4, 14, 10, True,
             "10 is included, so fill the circle in.",
             "10 ≤ 10 is true")):
        c.maths(150, y, words, 34, 220)
        c.label(424, y, test, 17, 220)
        line = NumberLine(canvas, y + 92, low, high)
        if whole:
            line.span(None, value, (False, True))
        else:
            line.span(value, None)
        canvas.text(300, y + 166, note, 16, INK)
    canvas.line(52, 366, 548, 366, RULE, 2)
    for x, whole, signs in ((112, False, "<  and  >"), (356, True, "≤  and  ≥")):
        canvas.circle(x, 706, 14, GOLD, GOLD if whole else None, 4)
        canvas.text(x + 100, 706, signs, 25, PAPER, 130)
    canvas.text(300, 776, "The arrow covers every number that works.", 19, PAPER)


# ---- 2. A negative x ---------------------------------------------------

def negative_x(canvas):
    c = Moves(canvas)
    one = c.row(172, [moving("− 6x"), "<", "30"], eq=300)
    two = c.row(286, ["0", "<", "30", moving("+ 6x")], eq=300)
    c.carry(one[0], two[3])
    c.label(116, 230, "Move − 6x over")
    three = c.row(396, [moving("− 30"), "<", moving("6"), "x"], eq=300)
    c.carry(two[2], three[0])
    c.label(484, 346, "Move 30 over")
    four = c.row(530, [over("− 30", moving("6")), "<", "x"], eq=236)
    c.drop(three[2], four[0].bottom[0])
    c.label(484, 484, "Move 6 over")
    c.label(484, 508, "as a division")
    canvas.text(300, 624, "− 5 < x.   Read it from x:   x is more than − 5.",
                17, INK)
    result(canvas, "x > − 5", "x = 0:  0 < 30 is true.    x = − 6:  36 < 30 is false.",
           "Make x positive and the sign stays as it is.")


# ---- 3. Both ends at once ----------------------------------------------

def both_ends(canvas):
    c = Moves(canvas)
    one = c.row(160, ["5", "<", "2x", moving("+ 9"), "≤", "17"], size=26)
    two = c.row(268, ["5", moving("− 9"), "<", "2x", "≤", "17",
                      moving("− 9")], size=26)
    c.carry(one[3], two[1])
    c.carry(one[3], two[6])
    c.label(104, 208, "Move 9 to")
    c.label(104, 230, "both ends")
    three = c.row(358, ["− 4", "<", moving("2"), "x", "≤", "8"], size=26)
    c.row(462, ["<", "x", "≤"], size=26, x=three[2].x)
    for way, top in ((-1, "− 4"), (1, "8")):
        x = three[2].x + 128 * way
        end = c.row(462, [over(top, moving("2"))], size=26, x=x)[0].bottom[0]
        across, down = end.right if way < 0 else end.left
        c.bend((three[2].x + 8 * way, three[2].below[1]),
               (across - 14 * way, down - 40), (across, down))
    c.label(88, 372, "Move 2 to both", 15)
    c.label(88, 394, "ends, as a division", 15)
    line = NumberLine(canvas, 580, -4, 6)
    line.span(-2, 4, (False, True))
    result(canvas, "− 2 < x ≤ 4", "Try x = 0:   5 < 9 ≤ 17 is true.",
           "One move, made at both ends.")


# ---- 4. A quadratic ----------------------------------------------------

def below_zero(canvas):
    c = Moves(canvas)
    c.row(142, ["x²", "+ 2x", "− 15", "<", "0"], size=26, eq=398)
    c.row(192, ["( x + 5 )", "( x − 3 )", "<", "0"], size=26, eq=398)
    canvas.text(300, 236, "The left side is 0 at x = − 5 and at x = 3.", 16, INK)

    def place(x, y):
        return 300 + (x + 1) * 38, 416 - y * 9.4

    def value(x):
        return (x + 5) * (x - 3)
    left, axis = place(-7.1, 0)
    right = place(5.1, 0)[0]
    canvas.line(left - 20, axis, right + 20, axis, INK, 2)
    canvas.text(right + 38, axis, "x", 19, INK, 30)
    curve(canvas, value, -6.6, -5, place, BLUE)
    curve(canvas, value, 3, 4.6, place, BLUE)
    curve(canvas, value, -5, 3, place, RUST, 6)
    for root, words, shift in ((-5, "− 5", -40), (3, "3", 32)):
        x = place(root, 0)[0]
        canvas.circle(x, axis, 10, RUST, PAPER, 4)
        canvas.text(x + shift, axis + 25, words, 21, RUST, 50, True)
    canvas.line(place(-5, 0)[0] + 12, axis, place(3, 0)[0] - 12, axis, RUST, 6)
    c.label(300, axis + 72, "below 0", 21, 180)
    c.label(114, axis + 90, "above 0", 17, 100)
    c.label(488, axis + 90, "above 0", 17, 100)
    canvas.text(300, 624, "x² is positive, so the graph is a U.", 17, INK)
    result(canvas, "− 5 < x < 3",
           "x = 0 gives − 15, so 0 is a solution.",
           "Below 0 is between them. Above 0 is outside them.")


FRONTS = {}

BACKS = {
    "open_closed": ("Open or filled in?", open_closed),
    "negative_x": ("Move it over to be positive", negative_x),
    "both_ends": ("Move to both ends at once", both_ends),
    "below_zero": ("Factorise, then sketch it", below_zero),
}
