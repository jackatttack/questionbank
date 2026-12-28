"""Fractions cards: equal parts, wholes, the gap between, and what is left.

Role: present · Part of: worksheet_studio/teaching_cards

Every bar is one length for one whole, so parts can be compared by eye. The
two book cards use one bar for the book.
"""
from fractions import Fraction

from questionbank import fraction_cards as numbers

from .bar_kit import GREY, LEFT, WIDE, band, bar, drop, span, told
from .card_ink import BLUE, GOLD, GREEN, INK, PAPER, RED
from .card_kit import RULE, arrow, result
from .chart_kit import pointer


def say(c, y, words, size=24, colour=RED, x=300, room=520):
    c.text(x, y, words, size, colour, room, True)


# ---- Understanding -----------------------------------------------------

def strip(c, y, answer, high=90):
    widths, shaded = numbers.STRIP
    unit, ink = WIDE / sum(widths), BLUE if answer else PAPER
    at = 0
    for i, wide in enumerate(widths):
        if i in shaded:
            c.box(LEFT + unit * at, y, unit * wide, high,
                  "dcebe1" if answer else "6cc3ae")
        at += wide
    at = 0
    for wide in (0,) + widths:
        at += wide
        c.line(LEFT + unit * at, y, LEFT + unit * at, y + high, ink, 3.4)
    for row in (y, y + high):
        c.line(LEFT, row, LEFT + WIDE, row, ink, 3)
        for i in range(sum(widths) + 1):
            c.line(LEFT + unit * i, row - 9, LEFT + unit * i, row + 9, ink, 2)


def equal_units(c):
    widths, shaded = numbers.STRIP
    many, whole = sum(widths[i] for i in shaded), sum(widths)
    c.text(300, 148, "4 sections, but they are not the same size.", 21, INK, 500)
    strip(c, 200, True)
    arrow(c, 300, 316, 300, 372, RED)
    ends = bar(c, 400, [GREEN] * many + [GREY] * (whole - many),
               range(1, whole + 1), high=80)
    span(c, ends[0], ends[many], 480, "%d shaded" % many, GREEN, True)
    span(c, ends[many], ends[-1], 480, "%d not shaded" % (whole - many), GREY,
         True)
    say(c, 586, "Use the marks to make %d equal parts." % whole, 22)
    band(c, [(many, whole)], "2 out of 4 sections would be 1/2, which is too much.",
         "The parts have to be equal before you count them.")


def whole_groups(c):
    top, bottom = numbers.OVER
    wholes, rest = divmod(top, bottom)
    first = 1
    for row in range(wholes + 1):
        y, full = 158 + 130 * row, row < wholes
        many = bottom if full else rest
        colour = GREEN if full else RED
        bar(c, y, [colour] * many + [GREY] * (bottom - many),
            range(first, first + many), wide=360, high=84)
        first += many
        c.fraction(462, y + 42, many, bottom, 23, colour, 42)
        if full:
            c.text(516, y + 42, "= 1", 25, colour, 60, True)
    say(c, 560, "%d = %s + %d" % (top, " + ".join([str(bottom)] * wholes), rest),
        27, BLUE)
    say(c, 608, "%d ÷ %d = %d remainder %d" % (top, bottom, wholes, rest), 23)
    band(c, [str(wholes), (rest, bottom)],
         "%d × %d + %d = %d" % (wholes, bottom, rest, top),
         "5 fifths make one whole.")


def more_marks(c):
    low, high, bottom = numbers.BETWEEN
    double = 2 * bottom
    at = lambda value, parts: LEFT + WIDE * value / parts
    for y, parts in ((276, bottom), (470, double)):
        c.line(LEFT, y, LEFT + WIDE, y, BLUE, 2.8)
        for i in range(parts + 1):
            tall = 9 if parts == double and i % 2 else 14
            c.line(at(i, parts), y - tall, at(i, parts), y + tall,
                   RED if tall == 9 else BLUE, 2)
        for value, words in ((0, "0"), (parts, "1")):
            c.text(at(value, parts), y + 36, words, 20, INK, bold=True)
    c.text(300, 150, "Keep the line the same. Put a mark halfway in every gap.",
           20, INK, 520)
    for value in (low, high):
        x = at(value, bottom)
        c.fraction(x, 216, value, bottom, 21, GREEN, 30)
        drop(c, x, 296, 450)
        c.circle(x, 276, 6, GREEN, GREEN)
        c.circle(x, 470, 6, GREEN, GREEN)
        c.fraction(x, 538, 2 * value, double, 19, GREEN, 34)
    middle = low + high
    x = at(middle, double)
    c.circle(x, 470, 7, RED, RED)
    pointer(c, x, 392, x, 456, RED)
    c.fraction(x, 354, middle, double, 20, RED, 34)
    c.text(300, 612, "%d is between %d and %d." % (middle, 2 * low, 2 * high), 21,
           INK)
    half = Fraction(middle, double)
    band(c, [(middle, double), "=", (half.numerator, half.denominator)],
         "This is only one answer. There are always more.",
         "No room? Split every part in two.")


def gap(c):
    full, parts, litres = numbers.TANK
    empty = parts - full
    each = litres // empty
    colours = [GREEN] * full + [RED] * empty
    ends = bar(c, 208, colours, high=78)
    span(c, ends[0], ends[full], 208, "already in the tank", GREEN)
    span(c, ends[full], ends[-1], 208, "%d litres" % litres, RED)
    say(c, 338, "The empty part is %d eighths." % empty, 22, INK)
    say(c, 386, "%d ÷ %d = %d litres in each part" % (litres, empty, each), 25)
    ends = bar(c, 438, colours, [each] * parts, high=78, size=25)
    span(c, ends[0], ends[-1], 516, "8 parts of %d litres" % each, BLUE, True)
    say(c, 604, "%d × %d = %d" % (parts, each, parts * each), 27, BLUE)
    result(c, "%d litres" % (parts * each),
           "%d in the tank already, and %d + %d = %d" % (
               full * each, full * each, litres, parts * each),
           "Which parts are the %d litres?" % litres)


# ---- Problems ----------------------------------------------------------

def book_parts():
    """Of every 20 parts: Monday, Tuesday and still to read."""
    monday, share = numbers.BOOK
    tuesday = (1 - monday) * share
    left = 1 - monday - tuesday
    parts = [int(part * 20) for part in (monday, tuesday, left)]
    assert sum(parts) == 20
    return parts


def pages(c):
    monday, tuesday, left = book_parts()
    ends = bar(c, 196, [GREEN] * 2 + [GREY] * 3, high=66)
    change = ends[2]
    span(c, ends[0], change, 196, "Monday", GREEN)
    span(c, change, ends[-1], 196, "left after Monday", GREY)
    bar(c, 356, [GREEN] * 2, wide=change - LEFT, high=66)
    after = bar(c, 356, [RED] + [GREY] * 3, x=change, wide=LEFT + WIDE - change,
                high=66)
    drop(c, change, 266, 306)
    drop(c, LEFT + WIDE, 266, 352)
    span(c, after[0], after[1], 356, "Tuesday", RED, room=62)
    ends = bar(c, 482, [GREEN] * monday + [RED] * tuesday + [GREY] * left,
               high=50)
    drop(c, after[1], 422, 482)
    for start, end, many, colour in (
            (0, monday, monday, GREEN), (monday, monday + tuesday, tuesday, RED),
            (monday + tuesday, 20, left, GREY)):
        span(c, ends[start], ends[end], 532, str(many), colour, True, 24, 60)
    say(c, 612, "20 equal parts:  %d + %d + %d" % (monday, tuesday, left), 21, INK)
    band(c, [(left, 20)], "3/4 of 3/5 is 9/20.",
         "The quarter is only of what was left.")


def close(c):
    """How far below 1 comes first, and then the same bottom. He says both."""
    (a, b), (d, e) = numbers.CLOSE
    c.text(300, 146, "How far is each one below 1?", 21, INK, 500)
    for y, top, bottom in ((176, a, b), (296, d, e)):
        c.fraction(82, y + 32, top, bottom, 23, GREEN, 42)
        ends = bar(c, y, [GREEN] * top + [RED], x=136, wide=340, high=64)
        c.text(ends[-1] + 18, y + 32, "1", 24, INK, bold=True)
        c.text((ends[-2] + ends[-1]) / 2, y + 84, "1/%d" % bottom, 21, RED, 60,
               True)
    say(c, 424, "1/%d is smaller than 1/%d, so %d/%d is nearer to 1." % (
        e, b, d, e), 22)
    c.line(52, 458, 548, 458, RULE, 2)
    c.text(300, 488, "Or give them the same bottom, %d × %d = %d." % (b, e, b * e),
           21, INK, 520)
    for x, top, bottom, times in ((165, a, b, e), (435, d, e, b)):
        c.fraction(x - 52, 562, top, bottom, 24, BLUE, 42)
        c.text(x, 562, "=", 26, INK, bold=True)
        c.fraction(x + 58, 562, top * times, b * e, 24, BLUE, 62)
    assert d * b - a * e == 1
    band(c, [(d, e), "is larger"], "%d/%d is less than %d/%d." % (
        a * e, b * e, d * b, b * e), "The one nearer to 1 is larger.")


def book_back(c):
    left = numbers.UNREAD
    share = left // 3
    after = share * 4
    fifth = after // 3
    whole = fifth * 5
    change = LEFT + WIDE * 2 / 5
    ends = bar(c, 204, [RED] + [GREY] * 3, [share] * 4, x=change,
               wide=LEFT + WIDE - change, high=70)
    span(c, ends[1], ends[-1], 204, "%d pages still to read" % left, GREY)
    c.text(150, 220, "Tuesday was", 19, RED, 180, True)
    c.text(150, 250, "one of 4 parts", 19, RED, 180, True)
    say(c, 312, "%d ÷ 3 = %d     %d × 4 = %d" % (left, share, share, after), 25)
    for x in (change, LEFT + WIDE):
        drop(c, x, 334, 408)
    ends = bar(c, 428, [GREEN] * 2 + [GREY] * 3, [fifth] * 5, high=70, size=25)
    span(c, ends[2], ends[-1], 428, "%d left after Monday" % after, GREY)
    span(c, ends[0], ends[2], 498, "Monday", GREEN, True)
    say(c, 590, "%d ÷ 3 = %d     %d × 5 = %d" % (after, fifth, fifth, whole), 25,
        GREEN)
    result(c, "%d pages" % whole, "%d on Monday, %d on Tuesday, %d to read" % (
        2 * fifth, share, left), "Undo Tuesday first, then Monday.")
    assert whole * Fraction(9, 20) == left


# ---- The fronts --------------------------------------------------------

def two(c, first, second):
    for x, pair in ((174, first), (426, second)):
        c.fraction(x, 404, *pair, 52, GOLD, 92)
    c.text(300, 404, "and", 30, PAPER)


LOW, HIGH, NINTHS = numbers.BETWEEN
FRONTS = {
    "equal_units": lambda c: strip(c, 350, False, 100),
    "whole_groups": lambda c: c.fraction(300, 404, *numbers.OVER, 64, GOLD, 110),
    "more_marks": lambda c: two(c, (LOW, NINTHS), (HIGH, NINTHS)),
    "gap": told("A tank is five eighths full.",
                "It takes %d more litres to fill it." % numbers.TANK[2]),
    "pages": told("On Monday I read two fifths of a book.",
                  "On Tuesday I read a quarter", "of the pages that were left."),
    "close": lambda c: two(c, *numbers.CLOSE),
    "book_back": told("I read two fifths of a book on Monday.",
                      "I read a quarter of what was left on Tuesday.",
                      "I still have %d pages to read." % numbers.UNREAD),
}
BACKS = {
    "equal_units": ("Make the parts equal", equal_units),
    "whole_groups": ("Make as many wholes as you can", whole_groups),
    "more_marks": ("Split every part in two", more_marks),
    "gap": ("The litres are the empty part", gap),
    "pages": ("A quarter of what is left", pages),
    "close": ("Which is nearer to 1?", close),
    "book_back": ("Work back from the end", book_back),
}
SECOND = {}
