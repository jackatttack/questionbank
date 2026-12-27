"""Proportion: finding k, and the facts page with both graphs.

Role: present · Part of: worksheet_studio/teaching_cards

Every number comes from questionbank/proportion_cards.py, and every answer is
worked out from it here. The six rules share one layout, so that only the rule
changes. What the question gives stays at the top of the page. k is found with
moves, as in Equations: it is never made to appear. The moves are in
card_kit.py and the roots in shape_kit.py.
"""
from fractions import Fraction
from math import isqrt

from questionbank import proportion_cards as rule

from .card_ink import BLUE, GOLD, GREEN, PAPER, RED
from .card_kit import Moves, moving, over, question_page, result
from .chart_kit import Chart, number, pointer
from .shape_kit import surd, surd_fraction

NEW, KEPT = "da8555", "53a58b"       # squares that were added, and the rest
TERM = {1: "x", 2: "x²", Fraction(1, 2): "√x"}


def say(c, y, words, colour=BLUE, size=22, x=300, room=515):
    c.text(x, y, words, size, colour, room, True)


def value(power, x):
    """What x becomes: itself, its square or its root."""
    if power == Fraction(1, 2):
        assert isqrt(x) ** 2 == x
        return isqrt(x)
    return x ** int(power)


def found_k(power, inverse, x, y):
    part = value(power, x)
    return y * part if inverse else Fraction(y, part)


# ---- One rule ----------------------------------------------------------

def written(c, y, power, inverse, k, size=25):
    """y = kx², with k as a letter or a number."""
    term = TERM[power]
    if inverse:
        c.text(264, y, "y =", size, GREEN, 80, True)
        surd_fraction(c, 328, y, k, term, size * .96, GREEN, 62)
    elif "√" in term:
        surd(c, 300, y, "y = %s%s" % (k, term), size, GREEN, True)
    else:
        say(c, y, "y = %s%s" % (k, term), GREEN, size)


def rule_back(power, inverse, point, later):
    x, y = point
    part, k = value(power, x), found_k(power, inverse, x, y)
    answer = Fraction(k) / value(power, later) if inverse else k * value(power, later)
    grown = Fraction(answer) / y

    def draw(c):
        say(c, 146, "Given     x = %d     y = %d" % point, BLUE, 23)
        written(c, 217, power, inverse, "k")
        m = Moves(c)
        if power != 1:
            if power == 2:
                say(c, 304, "%d² = %d" % (x, part), BLUE, 21, 103, 130)
            else:
                surd(c, 73, 304, "√%d" % x, 21, BLUE)
                say(c, 304, "= %d" % part, BLUE, 21, 121, 60)
        if inverse:
            a = m.row(314, [str(y), "=", over("k", moving(str(part)))], 25, eq=291)
            b = m.row(433, [str(y), "×", moving(str(part)), "=", "k"], 25, eq=325)
            low, high = a[2].bottom[0].below, b[2].above
            m.bend(low, (low[0] + 14, (low[1] + high[1]) / 2 + 13), high)
        else:
            a = m.row(304, [str(y), "=", "k", "×", moving(str(part))], 25, eq=262)
            b = m.row(425, [over(str(y), moving(str(part))), "=", "k"], 25, eq=247)
            m.drop(a[4], b[0].bottom[0])
        c.box(195, 485, 210, 58, "cbeadd")
        say(c, 514, "k = %s" % number(k), GREEN, 26)
        written(c, 594, power, inverse, number(k), 24)
        put_in(c, power, inverse, k, later)
        c.text(300, 739, "y = %s" % number(answer), 33, GOLD, bold=True)
        c.text(300, 799, "%s     %s" % (GROWS["x", Fraction(later, x)],
                                        GROWS["y", grown]), 21, PAPER, 540)
    return draw


GROWS = {("x", 2): "x doubled.", ("x", 4): "x is 4 times as large.",
         ("y", 2): "y doubled.", ("y", 4): "y is 4 times as large.",
         ("y", Fraction(1, 2)): "y halved.",
         ("y", Fraction(1, 4)): "y is a quarter of what it was."}


def put_in(c, power, inverse, k, later):
    """The new x goes into the formula, in the band."""
    sign, y = "÷" if inverse else "×", 687
    if power == Fraction(1, 2):
        surd(c, 187, y, "√%d" % later, 18, PAPER)
        c.text(238, y, "= %d" % value(power, later), 18, PAPER, 60)
        c.text(390, y, "y = %s %s %d" % (number(k), sign, value(power, later)), 18,
               PAPER, 200)
    else:
        c.text(300, y, "Now x = %d     y = %s %s %d%s" % (
            later, number(k), sign, later, "²" if power == 2 else ""), 18, PAPER, 540)


def rule_front(power, inverse, point):
    how = "y is %s proportional" % ("inversely" if inverse else "directly")
    what = "to the square root of x." if power == Fraction(1, 2) else (
        "to %s." % TERM[power])
    return lines(how, what, "When x = %d, y = %d." % point)


# ---- Working back, and a change ----------------------------------------

def whole_square_back(c):
    (x, y), k, later = rule.BACK, rule.BACK_K, rule.BACK_Y
    square = k // later
    found = isqrt(square)
    assert found ** 2 == square and square * later == k
    say(c, 142, "Given     x = %d     y = %d" % rule.BACK, BLUE, 21)
    m = Moves(c)
    m.row(203, ["y", "=", over("k", "x²")], 23)
    say(c, 289, "k = %d × %d² = %d" % (y, x, k), GREEN, 24)
    a = m.row(371, [str(later), "=", over(str(k), moving("x²"))], 23, eq=272)
    b = m.row(485, [moving("x²"), "×", moving(str(later)), "=", str(k)], 23, eq=339)
    low, high = a[2].bottom[0].below, b[0].above
    m.bend(low, (low[0] - 8, (low[1] + high[1]) / 2 + 4), high)
    end = m.row(592, ["x²", "=", over(str(k), moving(str(later))), "=", str(square)],
                22, eq=388)
    m.drop(b[2], end[2].bottom[0])
    result(c, "x = %d" % found, "%d ÷ %d² = %d" % (k, found, later),
           "Take the positive square root of %d." % square)


def quarter_more_back(c):
    small, large = rule.SIDE, rule.SIDE + 1
    more = Fraction(large, small)
    say(c, 146, "Let x go from %d to %d." % (small, large), BLUE, 23)
    foot, unit = 445, 41
    for side, x in ((small, 151), (large, 440)):
        say(c, foot - unit * side - 26, "x = %d" % side, BLUE, 23, x, 140)
        for i in range(side):
            for j in range(side):
                c.box(x - unit * side / 2 + unit * i + 2, foot - unit * (j + 1), 37, 37,
                      NEW if small in (i, j) else KEPT)
    added = large ** 2 - small ** 2
    say(c, 479, "%d squares" % small ** 2, GREEN, 21, 151, 200)
    say(c, 479, "%d extra squares" % added, RED, 21, 440, 220)
    pointer(c, 252, 360, 316, 360)
    say(c, 545, "%s%% more means × %s" % (number((more - 1) * 100), number(more)),
        BLUE, 23)
    say(c, 604, "%s² = %s" % (number(more), number(more ** 2)), GREEN, 25)
    percent = number((more ** 2 - 1) * 100)
    result(c, "%s%% increase" % percent, "%d extra out of %d is %s%%." % (
        added, small ** 2, percent), "%s%% of what it was" % number(more ** 2 * 100))


# ---- Facts page --------------------------------------------------------

def same_point(c):
    (x, y), later = rule.POINT, rule.TWICE
    direct, inverse = Fraction(y, x), x * y
    say(c, 142, "Both pass through (%d, %d)." % rule.POINT, BLUE, 23)
    top = int(5 * direct)
    assert top % 5 == 0
    g = Chart(c, (86, 214, 505, 532), (0, 5), (0, top))
    g.grid(range(6), range(0, top + 1, 5))
    g.frame()
    g.numbers(range(6), range(5, top + 1, 5))
    say(c, 532, "x", BLUE, 20, 531, 40)
    say(c, 187, "y", BLUE, 20, 86, 40)
    c.line(g.x(0), g.y(0), g.x(5), g.y(5 * direct), GREEN, 4)
    c.path([(g.x(i / 100), g.y(inverse * 100 / i)) for i in range(80, 501)], RED, 4)
    for at, up, colour in ((x, y, BLUE), (later, direct * later, GREEN),
                           (later, Fraction(inverse, later), RED)):
        c.circle(g.x(at), g.y(up), 7, colour, colour)
    say(c, 270, "y = %sx" % number(direct), GREEN, 22, 303, 110)
    say(c, 392, "y =", RED, 20, 396, 60)
    c.fraction(452, 392, str(inverse), "x", 20, RED, 48)
    say(c, 604, "What happens when x doubles to %d?" % later, BLUE, 22)
    result(c, "Direct   %s       Inverse   %s" % (
        number(direct * later), number(Fraction(inverse, later))),
           "One point alone cannot choose the rule.",
           "Start with the relationship in the question.")


# ---- Which goes where --------------------------------------------------

def lines(*given):
    """The front of a card, from what a question gives."""
    return lambda c: [say(c, 398 + 92 * (i - (len(given) - 1) / 2), words, GOLD,
                          38, room=520) for i, words in enumerate(given)]


HALF = Fraction(1, 2)
RULES = {                   # power, inverse, the point given, and the new x
    "direct_rule": (1, False, rule.POINT, rule.TWICE),
    "inverse_rule": (1, True, rule.POINT, rule.TWICE),
    "square_rule": (2, False, rule.POINT, rule.TWICE),
    "inverse_square": (2, True, rule.POINT, rule.TWICE),
    "root_rule": (HALF, False, rule.ROOT_POINT, rule.ROOT_TWICE),
    "inverse_root": (HALF, True, rule.ROOT_POINT, rule.ROOT_TWICE),
}
HEADINGS = {
    "direct_rule": "Direct proportion", "inverse_rule": "Inverse proportion",
    "square_rule": "Direct proportion to x²",
    "inverse_square": "Inverse proportion to x²",
    "root_rule": "Direct, with a square root",
    "inverse_root": "Inverse, with a square root",
}
FRONTS = {key: rule_front(*parts[:3]) for key, parts in RULES.items()}
FRONTS.update({
    "whole_square": lines("y is inversely proportional to x².",
                          "When x = %d, y = %d." % rule.BACK),
    "quarter_more": lines("y is directly proportional to x².", "x increases by 25%."),
})
BACKS = {key: (HEADINGS[key], rule_back(*parts)) for key, parts in RULES.items()}
BACKS.update({"whole_square": ("Move the whole square", whole_square_back),
              "quarter_more": ("Both sides grow by a quarter", quarter_more_back)})
SECOND = {}
PAGES = {"same_point": same_point}


def front(canvas, card):
    question_page(canvas, card, FRONTS[card.key])
