"""Quadratic formula cards: one long fraction, and what is under its root.

Role: present · Part of: worksheet_studio/teaching_cards

One line goes under the whole top until the last step, because all of it is
divided. Every number goes in with its brackets and its sign.
"""
from questionbank import quadratic_cards as numbers

from .card_ink import GOLD, INK, PAPER
from .card_kit import (
    CHALK, FOREST, RULE, RUST, Moves, moving, over, result, split, staying,
    strike, sum_line)
from .curve_kit import Window, long_fraction, minus


def letters(canvas, y, rule, size=23):
    """a, b and c with their signs. b is the one that needs care."""
    c, spots = Moves(canvas), []
    for x, name, value in zip((118, 300, 482), "abc", rule):
        tile = moving if name == "b" else staying
        spots.append(c.row(y, [name, "=", tile(minus(value).replace("−", "− "))],
                           size=size, x=x)[2])
    return spots


def rooted(canvas, x, y, line, size, colour=RUST):
    """A line in which √49 is a real root sign. Two spaces end each piece."""
    sum_line(canvas, x, y, [(piece, colour) for piece in line.split("  ")], size)


def sign_slots(canvas):
    c = Moves(canvas)
    c.row(142, ["3x²", moving("− 8x"), "− 2", "=", "0"], size=25, gap=.3)
    long_fraction(canvas, 236, ["−", moving("b"), "±"],
                  [moving("b²"), "− 4ac"], ["2a"], 23)
    b = letters(canvas, 338, numbers.SIGNS)[1]
    tops, roots, _ = long_fraction(
        canvas, 506, ["−", moving("( − 8 )"), "±"],
        [moving("( − 8 )²"), "− 4(3)( − 2 )"], ["2(3)"], 24)
    split(c, b.below, [tops[1].above, (roots[0].x, roots[0].above[1] - 6)])
    canvas.text(300, 604, "− 8 takes its sign into both places.", 21, RUST, 480)
    result(canvas, "( − 8 )² = 64", "− ( − 8 ) = 8",
           "Brackets round every number, and stop there.")


def two_entries(canvas):
    c = Moves(canvas)
    letters(canvas, 146, numbers.ENTRIES)
    long_fraction(canvas, 240, ["−", moving("( − 9 )"), "±"],
                  [moving("( − 9 )²"), "− 4(2)(4)"], ["2(2)"], 23)
    canvas.text(214, 316, "81 − 32 = 49", 19, RUST, 200)
    rooted(canvas, 392, 316, "√49  = 7", 19)
    c.row(388, ["x", "=", over("9 ± 7", "4")], size=26)
    tops = [(152, 474), (448, 474)]
    split(c, (322, 436), tops)
    for x, top, answer in ((152, "9 + 7", "4"), (448, "9 − 7", "0.5")):
        c.row(530, ["x", "=", over(top, "4"), "=", moving(answer)], size=24, x=x)
    canvas.text(300, 530, "or", 21, INK, 60)
    canvas.text(300, 610, "Use + once and − once.", 20, RUST, 400)
    result(canvas, "x = 4   or   x = 0.5",
           "Expand ( 2x − 1 )( x − 4 ) and you get it back.",
           "Keep the whole top over 4 until the end.")


def zero_then_read(canvas):
    c = Moves(canvas)
    one = c.row(150, ["3x²", "+ 1", "=", moving("8x")], size=27, eq=360)
    two = c.row(250, ["3x²", moving("− 8x"), "+ 1", "=", "0"], size=27, eq=400)
    c.carry(one[3], two[1])
    c.label(478, 196, "Move 8x over", 17, 150)
    letters(canvas, 322, numbers.REARRANGED)
    long_fraction(canvas, 414, ["8", "±"], ["52"], ["6"], 26)
    canvas.text(484, 400, "64 − 12", 18, RUST, 110)
    canvas.text(484, 424, "= 52", 18, RUST, 110)
    split(c, (322, 462), [(152, 496), (448, 496)])
    for x, sign, answer in ((152, "+", "≈ 2.54"), (448, "−", "≈ 0.13")):
        long_fraction(canvas, 552, ["8", sign], ["52"], ["6"], 21, middle=x - 38,
                      lead="")
        canvas.text(x + 72, 552, answer, 23, FOREST, 90, True)
    canvas.text(300, 618, "Round only at the very end.", 18, RUST, 400)
    result(canvas, "x ≈ 2.54   or   x ≈ 0.13",
           "x = 2.5352:   3x² + 1 = 20.28   and   8x = 20.28",
           "Get 0 on one side before you read a, b and c.")


def keep_root(canvas):
    c = Moves(canvas)
    letters(canvas, 146, numbers.SURD)
    long_fraction(canvas, 262, ["6", "±"], [moving("28")], ["4"], 27, x=78)
    c.label(446, 222, "36 − 8 = 28", 20, 200)
    c.label(446, 256, "28 = 4 × 7", 20, 200)
    rooted(canvas, 446, 292, "√28  =  √4  ×  √7  =  2  √7", 19)
    tops, _, unders = long_fraction(
        canvas, 412, [staying("6"), "±", moving("2")], ["7"], [staying("4")], 27,
        x=78)
    strike(canvas, tops[0], tops[2], unders[0])
    c.label(446, 392, "Halve all three:", 20, 200)
    c.label(446, 424, "6, 2 and 4", 22, 200)
    long_fraction(canvas, 562, ["3", "±"], ["7"], ["2"], 30, x=78)
    rooted(canvas, 446, 562, "√7  stays as it is", 20, CHALK)
    canvas.text(300, 675, "Never halve the number inside the root.", 18, PAPER, 540)
    long_fraction(canvas, 740, ["3", "±"], ["7"], ["2"], 27, ink=GOLD)
    canvas.text(300, 810, "That is about 2.82 or 0.18.", 19, PAPER, 540)


def three_equations(canvas):
    for i, rule in enumerate(numbers.COUNTED):
        Moves(canvas, GOLD).row(290 + 110 * i, ["x²", "+ 8x", "+ %d" % rule[2],
                                               "=", "0"], size=46)


def count_crossings(canvas):
    c = Moves(canvas)
    looks = (("Two", (-4 - 3 ** .5, -4 + 3 ** .5), "crosses twice"),
             ("One", (-4,), "touches once"), ("None", (), "never meets it"))
    for i, (rule, (count, roots, words)) in enumerate(zip(numbers.COUNTED, looks)):
        a, b, constant = rule
        x = 108 + 192 * i
        inside = b * b - 4 * a * constant
        c.row(152, ["x² + 8x", moving("+ %d" % constant)], size=20, x=x, gap=.25)
        w = Window(canvas, x - 78, 196, (-7, -1), (-4, 9), (26, 14.5), every=None,
                   grid=None)
        w.curve(rule, FOREST, 3.8)
        for root in roots:
            w.dot(root, 0)
        lowest = constant - 16
        canvas.text(x, w.y(lowest) + (20 if lowest <= 0 else 16),
                    minus(lowest), 17, CHALK, 40, True)
        canvas.text(x, 420, words, 19, INK, 170)
        canvas.text(x, 470, "64 − 4 × %d" % constant, 21, FOREST, 170)
        c.row(516, ["=", moving(minus(inside).replace("−", "− "))], size=24, x=x)
        canvas.text(x, 582, count, 29, RUST, 150, True)
        if i:
            canvas.line(x - 96, 136, x - 96, 606, RULE, 2)
    canvas.text(300, 626, "One scale for all three. The lowest y is at x = − 4.",
                16, INK, 500)
    result(canvas, "Two, one, none", "At x = − 4:   16 − 32 + 13 = − 3,   then 0,   then 3",
           "b² − 4ac:   more than 0,   equal to 0,   less than 0")


FRONTS = {
    "sign_slots": (("3x²", "− 8x", "− 2", "=", "0"),),
    "two_entries": (("2x²", "− 9x", "+ 4", "=", "0"),),
    "zero_then_read": (("3x²", "+ 1", "=", "8x"),),
    "keep_root": (("2x²", "− 6x", "+ 1", "=", "0"),),
}
GIVEN = {"count_crossings": three_equations}
BACKS = {
    "sign_slots": ("Take the sign with the number", sign_slots),
    "two_entries": ("One fraction, two answers", two_entries),
    "zero_then_read": ("Get 0 on one side first", zero_then_read),
    "keep_root": ("Halve every part of the top", keep_root),
    "count_crossings": ("What is under the root?", count_crossings),
}
