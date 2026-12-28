"""Standard form cards: writing it, calculating with it, and using it.

Role: present · Part of: worksheet_studio/teaching_cards

The number in front is green and the power of ten is orange, on every card
that changes one of them. One goes down and the other goes up.
"""
from questionbank import power_cards as numbers

from .card_ink import BLUE, GOLD, GREEN, INK, PAPER, RED
from .card_kit import MINT, RULE, arrow, result
from .chart_kit import pointer
from .power_kit import (
    FRONT, POWER, column, digits, headings, places, step, tile, trade)
from .shape_kit import lattice

form = numbers.form


def say(c, y, words, size=24, colour=RED, x=300, room=520):
    c.text(x, y, words, size, colour, room, True)


def rule(c, y):
    c.line(52, y, 548, y, RULE, 2)


# ---- Writing -----------------------------------------------------------

def columns(c):
    number = numbers.COLUMNS
    headings(c, 156)
    rows = 222, 366, 510
    for i, y in enumerate(rows):
        places(c, y, number, 2 - i)
    for i, y in enumerate(rows[:-1]):
        for j in range(len(number)):
            x = column(2 - i + j)
            pointer(c, x - 14, y + 41, x - 68, y + 103, GREEN if not j else RED)
        c.text(543, y + 72, "× 10", 20, RED, 76, True)
    c.text(300, 594, "Two places to the left. The point does not move.", 20, INK,
           500)
    result(c, "6.38 × 100 = 638", "638 ÷ 100 = 6.38",
           "6 ones have become 6 hundreds.")


def whole_count(c):
    front, power = numbers.WHOLE
    number = "7060000"
    assert float(form(front, power).split(" ")[0]) * 10 ** power == int(number)
    digits(c, 246, number, len(number))
    say(c, 346, "%d digits" % len(number), colour=INK)
    say(c, 412, "%d − 1 = %d" % (len(number), power), 31)
    rule(c, 462)
    for x, words, value, colour in ((FRONT, "In front", front, GREEN),
                                    (POWER, "Power of ten",
                                     "10" + numbers.raised(power), RED)):
        c.text(x, 502, words, 19, INK, 200)
        c.text(x, 556, value, 32, colour, 200, True)
    c.text(300, 556, "×", 26, INK, bold=True)
    c.text(300, 611, "Keep the 0 between the 7 and the 6.", 19, GREEN, 480)
    result(c, form(front, power), "%s × 1000000 = %s" % (front, number),
           "Count the digits, then take away one.")


def zero_count(c):
    front, power = numbers.SMALL
    number, zeros = "0.000706", 4
    assert abs(float(number) * 10 ** zeros - float(front)) < 1e-9
    assert zeros == -power
    at = digits(c, 250, number, zeros, first=RED)
    left, right = sum(at[:zeros]) / zeros, sum(at[zeros:]) / 3
    say(c, 340, "4 zeros before the 7", 21, x=left, room=270)
    say(c, 340, "Keep all three", 21, GREEN, right, 200)
    arrow(c, left, 374, left, 446, RED)
    arrow(c, right, 374, right, 446, GREEN)
    say(c, 496, "10" + numbers.raised(power), 34, x=left)
    say(c, 496, front, 34, GREEN, right)
    c.text(300, 576, "The first 0, before the point, counts too.", 20, INK, 500)
    result(c, form(front, power), "%s ÷ 10000 = %s" % (front, number),
           "Count the zeros before the first other digit.")


def swap(c):
    front, power = numbers.TRADE
    small = "8.3"
    assert float(front) / 10 == float(small)
    trade(c, 200, front, "10" + numbers.raised(power))
    step(c, FRONT, 252, 356, "÷ 10", GREEN, 43)
    step(c, POWER, 252, 356, "× 10", RED, 43)
    trade(c, 410, small, "10" + numbers.raised(power + 1))
    rule(c, 482)
    c.text(300, 522, "÷ 10 and × 10 undo each other, so they are equal.", 20, INK,
           510)
    say(c, 584, "Both are 0.00083", 26, BLUE)
    result(c, form(small, power + 1), "83 is too big to go in front.",
           "The number in front is at least 1, and less than 10.")


# ---- Calculating -------------------------------------------------------

def ordinary(c):
    (one, high), (two, low) = numbers.SUM
    values = [round(float(one) * 10 ** high), round(float(two) * 10 ** low)]
    total = sum(values)

    def across(y, value, colour, tiles=True):
        words = str(value)
        for i, digit in enumerate(words):
            x = 190 + 62 * (i + 6 - len(words))
            if tiles:
                tile(c, x, y, digit, colour, 55, 64, 28)
            else:
                c.text(x, y, digit, 31, colour, bold=True)
    say(c, 150, form(one, high), 25, GREEN)
    across(216, values[0], GREEN)
    say(c, 302, form(two, low), 25)
    across(368, values[1], RED)
    c.text(110, 368, "+", 31, INK, bold=True)
    c.line(82, 424, 536, 424, BLUE, 3)
    across(478, total, BLUE, False)
    c.text(300, 566, "Each digit is under one with the same place value.", 20, INK,
           510)
    result(c, "5.67 × 10⁵", "%d + %d = %d" % (*values, total),
           "Write both out in full, then add.")
    assert total == 567000


def lanes(c, y, parts, made):
    """The two parts of a product or a quotient, and what each one makes."""
    trade(c, y, *parts, wide=208, high=74, size=26)
    for x, colour in ((FRONT, GREEN), (POWER, RED)):
        arrow(c, x, y + 47, x, y + 103, colour)
    trade(c, y + 143, *made, size=34, tiles=False)


def regroup(c):
    (one, high), (two, low) = numbers.PRODUCT
    front, power = int(one) * int(two), high + low
    lanes(c, 176, ("%s × %s" % (one, two), "10⁴ × 10³"),
          (str(front), "10" + numbers.raised(power)))
    c.text(300, 372, "%d + %d = %d" % (high, low, power), 20, INK)
    rule(c, 408)
    say(c, 440, "%d is too big to go in front.  %d = 4.8 × 10¹" % (front, front),
        20, INK)
    step(c, FRONT, 466, 540, "÷ 10", GREEN, 43)
    step(c, POWER, 466, 540, "× 10", RED, 43)
    trade(c, 586, "4.8", "10" + numbers.raised(power + 1), size=34, tiles=False)
    result(c, form("4.8", power + 1), "60000 × 8000 = 480000000",
           "Numbers together. Powers of ten together.")
    assert 60000 * 8000 == 480000000 == 48 * 10 ** power


def whole_index(c):
    (one, high), (two, low) = numbers.QUOTIENT
    lanes(c, 176, ("%s ÷ %s" % (one, two), "10⁻⁴ ÷ 10⁻⁷"), ("3.2", "10³"))
    rule(c, 372)
    say(c, 418, "− 4 − ( − 7 ) = − 4 + 7 = 3", 27)
    x = lambda value: 96 + 58 * (value + 4)
    c.line(74, 540, 526, 540, BLUE, 2.4)
    for value in range(-4, 4):
        c.line(x(value), 533, x(value), 547, BLUE, 2.4)
        c.text(x(value), 570, str(value).replace("-", "−"), 18,
               RED if value in (high, high - low) else INK,
               bold=value in (high, high - low))
    arrow(c, x(high), 508, x(high - low), 508, RED)
    c.text(300, 482, "7 steps up", 19, RED, bold=True)
    c.text(300, 612, "Take away all of − 7, with its sign.", 20, INK, 480)
    result(c, "3.2 × 10³", "3.2 × 3 = 9.6   and   3 + ( − 7 ) = − 4",
           "Divide the powers: take away the second index.")
    assert (high, low, high - low) == (-4, -7, 3)


def match_power(c):
    (one, high), (two, low) = numbers.SUM
    big, small = ("10" + numbers.raised(power) for power in (high, low))
    trade(c, 182, one, big, high=68)
    c.text(62, 278, "+", 30, INK, bold=True)
    trade(c, 278, two, small, high=68)
    step(c, FRONT, 322, 410, "÷ 10", GREEN, 43)
    step(c, POWER, 322, 410, "× 10", RED, 43)
    trade(c, 454, "0.27", big, high=68)
    rule(c, 512)
    say(c, 550, "( %s + 0.27 ) × %s" % (one, big), 27, BLUE)
    c.text(300, 606, "Now it is like 5.4x + 0.27x.", 20, INK)
    result(c, "5.67 × 10⁵", "540000 + 27000 = 567000",
           "Make the powers match, then add.")


# ---- Problems ----------------------------------------------------------

def pulse(c):
    left, right = 92, 508
    for x, words in ((left, "Radar"), (right, "Target")):
        c.text(x, 148, words, 21, INK)
        c.line(x, 176, x, 386, INK, 2.4)
    for y, start, end, colour in ((246, left + 8, right - 8, GREEN),
                                  (346, right - 8, left + 8, RED)):
        pointer(c, start, y, end, y, colour)
        say(c, y - 27, "2.4 seconds", 23, colour)
    rule(c, 424)
    say(c, 462, "%s ÷ 2 = 2.4 seconds one way" % numbers.PULSE, 23, INK)
    say(c, 524, "3 × 10⁵ × 2.4", 28, GREEN)
    say(c, 586, "= 7.2 × 10⁵", 28, GREEN)
    result(c, "7.2 × 10⁵ km", "Both ways: 14.4 × 10⁵ km in 4.8 seconds",
           "Halve the time, because it goes there and back.")


def same_unit(c):
    cell, image = numbers.CELL
    rows = ((178, "Image", image + " cm", "4.8 × 10⁻² m", GREEN),
            (276, "Actual", cell + " µm", "6 × 10⁻⁶ m", RED))
    for y, name, given, metres, colour in rows:
        c.text(82, y, name, 21, INK, 100)
        tile(c, 218, y, given, colour, 138, 62, 26)
        arrow(c, 298, y, 356, y, colour)
        c.text(460, y, metres, 26, colour, 190, True)
    rule(c, 330)
    c.fraction(196, 412, "4.8 × 10⁻²", "6 × 10⁻⁶", 28, BLUE, 180)
    c.text(312, 412, "=", 27, INK, bold=True)
    c.text(436, 412, "0.8 × 10⁴", 28, BLUE, 180, True)
    c.text(300, 502, "4.8 ÷ 6 = 0.8   and   − 2 − ( − 6 ) = 4", 21, INK, 510)
    say(c, 572, "0.8 × 10000 = 8000", 27)
    result(c, "Magnification × 8000", "6 µm × 8000 = 48000 µm = 4.8 cm",
           "Both lengths in metres, then image ÷ actual.")


def interval(c):
    middle, power = numbers.LENGTH
    y = 330
    x = lambda value: 300 + (value - float(middle)) * 2250
    low, high = 6.75, 6.85
    c.text(300, 152, "Every mark is × 10⁻³ m.", 21, INK)
    for end, words in ((low, "− 0.05"), (high, "+ 0.05")):
        pointer(c, 300, 270, x(end), 270, RED)
        c.text((300 + x(end)) / 2, 240, words, 19, RED, 100, True)
    c.line(48, y, 552, y, BLUE, 2.4)
    for value in (6.7, 6.8, 6.9):
        c.line(x(value), y - 11, x(value), y + 11, BLUE, 2.4)
        c.text(x(value), y + 42, value, 22, INK, bold=True)
    c.line(x(low), y, x(high), y, GREEN, 7)
    for value, fill in ((low, GREEN), (high, "fffef8")):
        c.circle(x(value), y, 9, GREEN, fill, 3)
        c.text(x(value), y + 42, "%.2f" % value, 22, GREEN, bold=True)
    say(c, 424, "Included", 20, GREEN, x(low), 120)
    say(c, 424, "Not included", 20, RED, x(high), 150)
    rule(c, 464)
    say(c, 506, "6.75 rounds up to 6.8", 23, GREEN)
    say(c, 556, "6.85 rounds up to 6.9", 23)
    c.text(300, 608, "Put × 10⁻³ back on both ends.", 20, INK, 480)
    c.text(300, 687, "Half of 0.1 on each side", 18, PAPER)
    c.text(300, 741, "6.75 × 10⁻³ ≤ L < 6.85 × 10⁻³", 30, GOLD, 540, True)
    c.text(300, 799, "0.00675 m up to 0.00685 m", 21, PAPER)


def edge(c):
    size, power = numbers.EDGE
    side, wide = int(size), 126
    c.text(300, 146, "Every small edge is 10⁻³ m.", 21, INK)
    top, deep = 226, (54, -40)
    for x, solid in ((92, False), (340, True)):
        c.box(x, top, wide, wide, MINT)
        lattice(c, (x, top), (wide, 0), (0, wide), side, GREEN)
        if solid:
            lattice(c, (x, top), (wide, 0), deep, side, RED)
            lattice(c, (x + wide, top), deep, (0, wide), side, RED)
    for x, count, tens, made in (
            (155, "3 × 3", "10⁻³ × 10⁻³", "9 × 10⁻⁶ m²"),
            (425, "3 × 3 × 3", "10⁻³ × 10⁻³ × 10⁻³", "27 × 10⁻⁹ m³")):
        say(c, 396, count, 26, GREEN, x, 230)
        say(c, 446, tens, 24, RED, x, 240)
        say(c, 510, made, 27, BLUE, x, 230)
    rule(c, 552)
    c.text(300, 590, "27 is too big to go in front, so ÷ 10 and × 10.", 20, INK,
           500)
    c.text(300, 687, "Two directions for area. Three for volume.", 18, PAPER)
    c.text(300, 737, "9 × 10⁻⁶ m²     2.7 × 10⁻⁸ m³", 31, GOLD, 530, True)
    c.text(300, 799, "In mm: 3 × 3 = 9 and 3 × 3 × 3 = 27", 21, PAPER)
    assert (side ** 2, side ** 3, power) == (9, 27, -3)


def zoom(c):
    """The first fifth of the top line is the whole of the lower one."""
    values = [round(float(front) * 10 ** (power + 6))
              for front, power in numbers.TINY]
    assert values == [87, 130]                       # millionths
    left, wide = 76, 448
    c.box(left, 184, wide / 5, 44, MINT)
    for y, whole, names in ((206, 1000, ("0", "0.001")),
                            (430, 200, ("0", "0.0001", "0.0002"))):
        c.line(left, y, left + wide, y, BLUE, 2.8)
        for i in range(11):
            x = left + wide * i / 10
            c.line(x, y - 8, x, y + 8, BLUE, 2)
        for i, words in enumerate(names):
            c.text(left + wide * i / (len(names) - 1), y + (-38 if whole > 200
                                                           else 32),
                   words, 18, INK, 100)
        for value, colour in zip(values, (GREEN, RED)):
            c.circle(left + wide * value / whole, y, 6, colour, colour)
    for x, u in ((left, left), (left + wide / 5, left + wide)):
        c.line(x, 230, u, 330, "9dbdb6", 2)
        c.line(u, 330, u, 418, "9dbdb6", 2)
    c.text(420, 250, "5 times as wide", 19, BLUE, 180)
    for (front, power), value, colour, away in zip(
            numbers.TINY, values, (GREEN, RED), (-46, 46)):
        x = left + wide * value / 200
        c.line(x, 422, x, 388, colour, 2.4)
        say(c, 366, form(front, power), 21, colour, x + away, 130)
    say(c, 526, "0.000087", 27, GREEN, 190, 180)
    say(c, 526, "<", 27, INK)
    say(c, 526, "0.00013", 27, RED, 410, 180)
    c.text(300, 590, "− 4 is greater than − 5. Check the power first.", 20, INK,
           500)
    result(c, "1.3 × 10⁻⁴ is greater", "1.3 × 10⁻⁴ = 13 × 10⁻⁵, and 13 is more than 8.7.",
           "8.7 is bigger than 1.3, but its power is smaller.")


# ---- The fronts --------------------------------------------------------

def told(*lines, size=32):
    def draw(c):
        for i, line in enumerate(lines):
            c.text(300, 404 + 74 * (i - (len(lines) - 1) / 2), line, size, GOLD,
                   520, True)
    return draw


def quotient(c):
    one, two = (form(*part) for part in numbers.QUOTIENT)
    c.fraction(300, 404, one, two, 44, GOLD, 280)


ADDING = told("%s + %s" % tuple(form(*part) for part in numbers.SUM), size=44)
FRONTS = {
    "columns": ("6.38 × 100",), "whole_count": ("7060000",),
    "zero_count": ("0.000706",),
    "trade": (form(*numbers.TRADE), form("8.3", -4)),
    "ordinary": ADDING, "match_power": ADDING, "whole_index": quotient,
    "regroup": told("(%s) × (%s)" % tuple(form(*part)
                                          for part in numbers.PRODUCT), size=44),
    "zoom": tuple(form(*part) for part in numbers.TINY),
    "edge": told("A square and a cube", "both have sides of",
                 form(*numbers.EDGE) + " m.", size=36),
    "pulse": told("A pulse travels at", "3 × 10⁵ km per second.",
                  "It returns after %s seconds." % numbers.PULSE),
    "same_unit": told("A %s µm cell looks" % numbers.CELL[0],
                      "%s cm long." % numbers.CELL[1], size=36),
    "interval": told("A length L is", form(*numbers.LENGTH) + " m",
                     "to 2 significant figures.", size=36),
}
BACKS = {
    "columns": ("The digits move", columns),
    "whole_count": ("How many digits?", whole_count),
    "zero_count": ("How many zeros first?", zero_count),
    "trade": ("One goes down, one goes up", swap),
    "ordinary": ("Line up the places", ordinary),
    "regroup": ("Group the parts first", regroup),
    "whole_index": ("Take away a negative", whole_index),
    "match_power": ("Give them the same power", match_power),
    "pulse": ("There and back", pulse),
    "same_unit": ("Use the same unit first", same_unit),
    "interval": ("Halfway to the next mark", interval),
    "zoom": ("Zoom in near zero", zoom),
    "edge": ("Once for each direction", edge),
}
SECOND = {}
