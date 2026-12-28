"""Indices cards: copies, dividing down, flips, brackets, one base.

Role: present · Part of: worksheet_studio/teaching_cards
"""
from fractions import Fraction
from math import pi, sin

from questionbank import power_cards as numbers

from .card_ink import BLUE, GOLD, GREEN, INK, PAPER, RED
from .card_kit import RULE, Moves, arrow, moving, result
from .chart_kit import pointer
from .power_kit import lifted, step, tile

raised = numbers.raised


def copies(c, y, blocks):
    """Factors of p in blocks, with a wider gap from one block to the next."""
    gap, between = 72, 22
    x = 300 - ((sum(blocks) - 1) * gap + between) / 2
    for i, many in enumerate(blocks):
        for j in range(many):
            tile(c, x, y, "p", RED if i else GREEN, 48, 55, 25)
            last = j == many - 1
            if not (i and last):
                c.text(x + (gap + between * last) / 2, y, "×", 17, INK)
            x += gap + between * last


def groups(c):
    one, two = numbers.COPIES
    c.text(300, 146, "p³ × p²", 30, BLUE, bold=True)
    copies(c, 218, (one, two))
    c.text(300, 288, "%d copies, then %d more" % (one, two), 19, INK)
    c.text(300, 332, "%d + %d = %d" % (one, two, one + two), 25, RED, bold=True)
    c.line(52, 370, 548, 370, RULE, 2)
    c.text(300, 412, "( p³ )²", 30, BLUE, bold=True)
    copies(c, 484, (one,) * two)
    c.text(300, 554, "%d groups of %d copies" % (two, one), 19, INK)
    c.text(300, 598, "%d × %d = %d" % (one, two, one * two), 25, RED, bold=True)
    result(c, "p⁵     and     p⁶", "p⁵ × p = p⁶, so the second has one more p.",
           "Count how many times p is multiplied.")


def down(c):
    base, last = numbers.DOWN
    powers = range(2, last - 1, -1)
    for i, power in enumerate(powers):
        y = 172 + i * 104
        tile(c, 176, y, "%d%s" % (base, raised(power)),
             RED if power < 0 else GREEN, 110, 74, 29)
        c.text(276, y, "=", 26, INK, bold=True)
        value = Fraction(base) ** power
        if value.denominator == 1:
            c.text(366, y, value, 29, BLUE, bold=True)
        else:
            c.fraction(366, y, 1, value.denominator, 23, BLUE, 52)
        if power != last:
            step(c, 446, y + 12, y + 92, "÷ %d" % base, away=43)
    c.text(300, 677, "One less in the index. One more ÷ %d." % base, 18, PAPER)
    c.fraction(300, 740, 1, base ** -last, 24, GOLD, 60)
    c.text(300, 808, "1/49 × 49 = 1", 20, PAPER)


def read_flip(c):
    base, power, root = numbers.FLIP
    first = 10
    assert first ** root == base
    lifted(c, 276, 226, str(base), ("−", power, root), 56, BLUE)
    c.text(478, 160, "Cube", 21, GREEN, bold=True)
    c.text(484, 232, "Square root", 20, RED, bold=True)
    c.text(118, 158, "Flip", 21, BLUE, bold=True)
    pointer(c, 366, 171, 440, 162, GREEN)
    pointer(c, 366, 207, 410, 225, RED)
    pointer(c, 296, 178, 156, 160, BLUE)
    c.line(52, 306, 548, 306, RULE, 2)
    for x, words, colour in ((106, "Root", RED), (300, "Power", GREEN),
                             (494, "Flip", BLUE)):
        c.text(x, 352, words, 23, colour, bold=True)
    c.radical(114, 430, base, 58, 28, RED)
    c.text(300, 430, "%d³" % first, 32, GREEN, bold=True)
    c.fraction(494, 430, 1, first ** power, 24, BLUE, 74)
    arrow(c, 180, 430, 246, 430, INK)
    arrow(c, 350, 430, 426, 430, INK)
    c.text(106, 520, "= %d" % first, 27, RED, bold=True)
    c.text(300, 520, "= %d" % first ** power, 27, GREEN, bold=True)
    c.text(300, 588, "The minus only means flip. The answer is positive.", 20,
           INK, 500)
    c.text(300, 677, "Take the root first, while the number is small.", 18, PAPER)
    c.fraction(300, 740, 1, first ** power, 24, GOLD, 82)
    c.text(300, 808, "1/%d × %d = 1" % (first ** power, first ** power), 20, PAPER)


def same_base(c):
    base, more, value = numbers.SAME_BASE
    index = "x + %d" % more
    times = 4
    assert base ** times == value
    lifted(c, 176, 190, str(base), index, 44, GREEN)
    c.text(306, 190, "=", 28, INK, bold=True)
    c.text(424, 190, value, 36, BLUE, bold=True)
    arrow(c, 424, 226, 424, 306, RED)
    c.text(300, 266, " × ".join([str(base)] * times), 21, RED, 190, True)
    lifted(c, 176, 354, str(base), index, 44, GREEN)
    c.text(306, 354, "=", 28, INK, bold=True)
    lifted(c, 424, 354, str(base), str(times), 44, GREEN)
    c.line(52, 410, 548, 410, RULE, 2)
    c.text(300, 440, "Same base, so the indices are equal.", 19, INK, 480)
    m = Moves(c, BLUE)
    one = m.row(492, ["x", moving("+ %d" % more), "=", str(times)], size=28, eq=300)
    two = m.row(588, ["x", "=", str(times), moving("− %d" % more)], size=28, eq=300)
    m.carry(one[1], two[3])
    m.label(478, 540, "Move %d over" % more, 16, 140)
    x = times - more
    result(c, "x = %d" % x, "%d%s = %d" % (base, raised(x + more), value),
           "Write both sides with base %d." % base)


def fraction_to(c, x, y, top, bottom, index, colours, size=30):
    """A fraction in tall brackets, with its index outside."""
    for way in (-1, 1):
        c.path([(x + way * size * (1.25 + .36 * sin(pi * i / 20)),
                 y - size * 1.75 + size * 3.5 * i / 20) for i in range(21)],
               colours[2], size * .13)
    for value, side, colour in ((top, -1, colours[0]), (bottom, 1, colours[1])):
        c.text(x, y + side * size * .92, value, size, colour, bold=True)
    c.line(x - size * .72, y, x + size * .72, y, colours[2], size * .1)
    c.text(x + size * 2.4, y - size * 1.7, index, size * .72, colours[2],
           bold=True)


def fraction_turn(c):
    top, bottom = numbers.TURNED
    fraction_to(c, 142, 230, top, bottom, "− 2", (GREEN, RED, BLUE), 36)
    fraction_to(c, 430, 230, bottom, top, "2", (RED, GREEN, BLUE), 36)
    pointer(c, 214, 212, 362, 258, GREEN)
    pointer(c, 214, 252, 362, 204, RED)
    c.text(300, 340, "Flip the fraction. Then the index is positive.", 20,
           INK, 510)
    c.line(52, 378, 548, 378, RULE, 2)
    c.text(300, 418, "Now square the top and the bottom.", 20, INK, 480)
    for x, a, b, size, colour, wide in (
            (150, "8", "5", 32, BLUE, 44), (326, "8 × 8", "5 × 5", 28, BLUE, 104),
            (482, bottom ** 2, top ** 2, 32, RED, 72)):
        c.fraction(x, 522, a, b, size, colour, wide)
    c.text(112, 522, "(", 78, BLUE)
    c.text(188, 522, ")", 78, BLUE)
    c.text(210, 480, "2", 24, BLUE, bold=True)
    for x in (244, 414):
        c.text(x, 522, "=", 26, INK, bold=True)
    c.text(300, 677, "A negative index flips. It does not change the sign.", 18,
           PAPER)
    c.fraction(300, 740, bottom ** 2, top ** 2, 24, GOLD, 60)
    c.text(300, 808, "64/25 × 25/64 = 1", 20, PAPER)


def under(c, left, right, y):
    for a, b in (((left, y - 8), (left, y)), ((left, y), (right, y)),
                 ((right, y), (right, y - 8))):
        c.line(*a, *b, RED, 3)


def cover(c):
    many, index = numbers.COVERED
    c.text(270, 156, "5", 36, RED, bold=True)
    c.text(312, 152, "x³", 36, GREEN, bold=True)
    under(c, 288, 312, 190)
    for i, words in enumerate(("5", "x", "x", "x")):
        tile(c, 150 + 100 * i, 246, words, GREEN if i else RED, 58, 56, 26)
        if i:
            c.text(100 + 100 * i, 246, "×", 19, INK)
    c.text(300, 306, "The 3 is only on the x. There is one 5.", 20, INK, 480)
    c.line(52, 344, 548, 344, RULE, 2)
    c.text(300, 392, "( 5x )³", 36, BLUE, bold=True)
    under(c, 252, 322, 432)
    for i in range(index):
        x = 140 + 160 * i
        tile(c, x - 26, 488, "5", RED, 48, 56, 26)
        tile(c, x + 26, 488, "x", GREEN, 48, 56, 26)
        if i:
            c.text(x - 80, 488, "×", 19, INK)
    c.text(300, 550, "The 3 is on all of the bracket. Three 5s.", 20, INK, 480)
    c.text(300, 600, "5 × 5 × 5 = %d" % many ** index, 25, RED, bold=True)
    result(c, "5x³     and     125x³", "x = 1 gives 5 and 125, so they are different.",
           "What is the 3 on?")


# ---- The fronts --------------------------------------------------------

def equation(c):
    base, more, value = numbers.SAME_BASE
    lifted(c, 176, 404, str(base), "x + %d" % more, 62, GOLD)
    c.text(330, 404, "=", 42, GOLD, bold=True)
    c.text(452, 404, value, 56, GOLD, bold=True)


def fractional(c):
    base, power, root = numbers.FLIP
    lifted(c, 300, 404, str(base), ("−", power, root), 74, GOLD)


FRONTS = {
    "groups": ("p³ × p²", "( p³ )²"), "down": ("7⁻²",),
    "read_flip": fractional, "same_base": equation,
    "fraction_turn": lambda c: fraction_to(
        c, 280, 404, *numbers.TURNED, "− 2", (GOLD,) * 3, 52),
    "cover": ("5x³", "( 5x )³"),
}
BACKS = {
    "groups": ("How many copies of p?", groups),
    "down": ("Divide by 7 each time", down),
    "read_flip": ("Root, then power, then flip", read_flip),
    "same_base": ("Make the bases match", same_base),
    "fraction_turn": ("Flip first, then square", fraction_turn),
    "cover": ("What does the 3 cover?", cover),
}
SECOND = {}
