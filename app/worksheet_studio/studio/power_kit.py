"""Teaching pictures for powers and standard form, on Number's colours.

Role: present · Part of: worksheet_studio/teaching_cards

    tile          a number on its own patch. Green, or orange for a power
    lifted        a base with a longer index above it, such as x + 1 or -3/2
    digits        a tile for each digit, with a count above and the point
    places        digits under column headings, with the point standing still
    step          an arrow with what it does written beside it
    trade         two tiles, the number in front and its power of ten. step
                  goes between two of them

In front is always green and the power of ten is always orange, on every card.
"""
from .card_ink import BLUE, GREEN, INK, RED
from .card_kit import MINT, PEACH, arrow

EMPTY = "edf1f2"
GREY = "5a7281"


def tile(c, x, y, words, colour=GREEN, wide=63, high=61, size=26):
    c.box(x - wide / 2, y - high / 2, wide, high,
          PEACH if colour == RED else MINT)
    c.text(x, y, words, size, colour, wide - 8, True)


def lifted(c, x, y, base, index, size, colour):
    """index is words, or (sign, top, bottom) for a fraction. Centred on x."""
    small = size * .52
    first = c.measure(base, size)
    fraction = not isinstance(index, str)
    second = small * 1.75 if fraction else c.measure(index, small)
    left = x - (first + size * .16 + second) / 2
    c.text(left + first / 2, y, base, size, colour, first + 9, True)
    up, start = y - size * .62, left + first + size * .16
    if fraction:
        sign, top, bottom = index
        c.text(start + small * .3, up, sign, small, colour, small, True)
        c.fraction(start + small * 1.2, up, top, bottom, small * .85, colour,
                   small * .9)
    else:
        c.text(start + second / 2, up, index, small, colour, second + 9, True)
    return left, start, up


def step(c, x, y, end, words, colour=RED, away=34, size=21):
    """Down the page, or up it."""
    arrow(c, x, y, x, end, colour)
    c.text(x + away, (y + end) / 2, words, size, colour, 90, True)


def digits(c, y, number, count, first=GREEN, rest=GREEN, wide=59):
    """The first count digits are numbered. They are the colour first."""
    plain = number.replace(".", "")
    gap = wide + 9
    left = 300 - (len(plain) - 1) * gap / 2
    for i, digit in enumerate(plain):
        tile(c, left + i * gap, y, digit, first if i < count else rest, wide, 77,
             31)
        if i < count:
            c.text(left + i * gap, y - 63, i + 1, 18, RED, bold=True)
    if "." in number:
        at = left + (number.index(".") - .5) * gap
        c.circle(at, y + 24, 4.4, BLUE, BLUE)
    return [left + i * gap for i in range(len(plain))]


COLUMNS = "100", "10", "1", "0.1", "0.01"


def column(i):
    return 88 + 88 * i


def places(c, y, number, first):
    """first is the column that the first digit is in."""
    for i in range(len(COLUMNS)):
        here = i - first
        if 0 <= here < len(number):
            tile(c, column(i), y, number[here], RED if here else GREEN, 76, 70, 31)
        else:
            c.box(column(i) - 38, y - 35, 76, 70, EMPTY)
    c.circle(column(2) + 44, y + 21, 4.6, BLUE, BLUE)


def headings(c, y):
    for i, words in enumerate(COLUMNS):
        c.text(column(i), y, words, 18, GREY)


FRONT, POWER = 166, 434           # the two columns


def trade(c, y, front, power, wide=150, high=80, size=31, tiles=True):
    for x, words, colour in ((FRONT, front, GREEN), (POWER, power, RED)):
        if tiles:
            tile(c, x, y, words, colour, wide, high, size)
        else:
            c.text(x, y, words, size, colour, 220, True)
    c.text(300, y, "×", 26, INK, bold=True)
