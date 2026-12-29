"""Surds as lengths, then as products. Each strip unit is the same length.

Role: present · Part of: worksheet_studio/teaching_cards
"""
from .card_ink import GREEN, INK, PAPER, RED
from .card_kit import bracket, sum_line


def maths(c, y, expression, size=30, colour=INK, x=300):
    """Space separates pieces. A number and the following root sit together."""
    sum_line(c, x, y, [(word, colour) for word in expression.split()], size)


def strip(c, x, y, count, colour, width=88):
    for i in range(count):
        left = x + i * width
        c.path([(left, y), (left + width, y), (left + width, y + 64),
                (left, y + 64), (left, y)], colour, 2)
        maths(c, y + 34, "√13", 20, colour, left + width / 2)


def groups(c, solved=True):
    ink = INK if solved else PAPER
    unit = GREEN if solved else PAPER
    maths(c, 198, "2 √13 + 3 √13", 37, ink)
    strip(c, 60, 315, 2, unit)
    strip(c, 276, 315, 3, unit)
    maths(c, 347, "+", 26, ink, 256)
    if solved:
        for start, count in [(60, 2), (276, 3)]:
            bracket(c, start, start + 88 * count, 295, RED)
            maths(c, 262, str(count), 22, RED, start + 44 * count)
        strip(c, 80, 484, 5, unit)
        bracket(c, 80, 520, 568, RED, -9)
        maths(c, 609, "2 + 3 = 5", 24, RED)
        maths(c, 736, "5 √13", 42, PAPER)
    else:
        c.line(80, 510, 520, 510, ink, 3)
        bracket(c, 80, 532, 520, ink, -10)
        c.text(300, 578, "?", 30, ink)


def hidden(c, solved=True):
    ink = INK if solved else PAPER
    maths(c, 190, "√52 + √13", 36, ink)
    if solved:
        maths(c, 290, "√52", 28, RED)
        # A single radical spans the entire product.
        c.radical(310, 380, "4 × 13", 99, 26, RED)
        for y in (331, 429):
            c.line(300, y - 10, 300, y + 10, RED, 2)
            c.path([(293, y + 3), (300, y + 10), (307, y + 3)], RED, 2)
        maths(c, 473, "2 √13", 28, GREEN)
        strip(c, 139, 548, 2, GREEN)
        maths(c, 580, "+", 24, ink, 344)
        strip(c, 373, 548, 1, GREEN)
        maths(c, 736, "2 √13 + √13 = 3 √13", 32, PAPER)
    else:
        for x, width, value in [(139, 176, "√52"), (373, 88, "√13")]:
            c.line(x, 410, x + width, 410, ink, 4)
            bracket(c, x, x + width, 433, ink, -10)
            maths(c, 482, value, 25, ink, x + width / 2)
        maths(c, 410, "+", 24, ink, 344)


def square(c, solved=True):
    ink = INK if solved else PAPER
    unit = GREEN if solved else PAPER
    area = RED if solved else PAPER
    for x in (126, 300):
        c.line(x, 244, x + 174, 244, unit, 4)
        maths(c, 202, "√13", 25, unit, x + 87)
    for x in (126, 300, 474):
        c.line(x, 234, x, 254, unit, 3)
    c.path([(213, 406), (387, 406), (387, 580), (213, 580),
            (213, 406)], unit, 3)
    maths(c, 369, "√13", 24, unit)
    maths(c, 493, "√13", 24, unit, 152)
    if solved:
        maths(c, 295, "√13 + √13 = 2 √13", 25, unit)
        maths(c, 493, "13", 35, area)
        maths(c, 620, "√13 × √13 = √169 = 13", 23, area)
        c.text(300, 710, "Add the two lengths.", 24, PAPER)
        c.text(300, 776, "Multiply the sides for the area.", 24, PAPER)
    else:
        c.text(300, 493, "?", 30, ink)


def pair(c, solved=True):
    ink = INK if solved else PAPER
    maths(c, 180, "( 5 + √13 ) ( 5 − √13 )", 28, ink)
    for x in (200, 365, 530):
        c.line(x, 315, x, 535, ink, 1.7)
    for y in (315, 425, 535):
        c.line(200, y, 530, y, ink, 1.7)
    for x, y, text in [(282, 268, "5"), (447, 268, "− √13"),
                       (130, 370, "5"), (130, 480, "+ √13")]:
        maths(c, y, text, 23, ink, x)
    if solved:
        maths(c, 370, "25", 28, GREEN, 282)
        maths(c, 480, "− 13", 28, GREEN, 447)
        for x, y, sign in [(447, 370, "−"), (282, 480, "+")]:
            maths(c, y, sign + " 5 √13", 22, RED, x)
            c.line(x - 57, y + 25, x + 57, y - 25, RED, 2)
        maths(c, 599, "5 √13 − 5 √13 = 0", 24, RED)
        maths(c, 736, "25 − 13 = 12", 35, PAPER)


BACKS = {
    "root_groups": ("Count the equal lengths", groups),
    "hidden_root": ("Find the square inside", hidden),
    "root_square": ("Length and area", square),
    "root_pair": ("Two products cancel", pair),
}
