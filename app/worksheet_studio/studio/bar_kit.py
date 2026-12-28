"""Bars for fractions and shares, drawn to scale.

Role: present · Part of: worksheet_studio/teaching_cards

    bar          equal parts in a row, each with its own colour and words
    span         a bracket over or under some of them, with its name
    drop         a pale line, where the same place comes again lower down
    band         a fraction as the answer, with its rule and its check
    told         a front with sentences on it

LEFT and WIDE are the bar for one whole on every card, so that a bar half as
long is worth half as much. Green is what is kept or known first, orange is
the next share, and grey is the part that nobody is talking about yet.
"""
from .card_ink import BLUE, GOLD, GREEN, MINT, PAPER, RED
from .card_kit import PEACH, bracket
from .curve_kit import dashed

GREY = "5a7281"
PALE = {GREEN: MINT, RED: PEACH, GREY: "edf1f2"}
LEFT, WIDE = 60, 480


def bar(c, y, colours, words=(), x=LEFT, wide=WIDE, high=74, size=22):
    """One colour for each part. Gives back where each part ends."""
    each = wide / len(colours)
    for i, colour in enumerate(colours):
        c.box(x + each * i, y, each, high, PALE[colour])
        if i < len(words) and words[i] != "":
            c.text(x + each * (i + .5), y + high / 2, words[i], size, colour,
                   each - 5, True)
    ends = [x + each * i for i in range(len(colours) + 1)]
    for end in ends:
        c.line(end, y, end, y + high, BLUE, 2)
    for row in (y, y + high):
        c.line(x, row, x + wide, row, BLUE, 2)
    return ends


def span(c, left, right, y, words, colour=BLUE, under=False, size=21, room=None):
    """y is the edge of the bar that it is measuring."""
    line = y + 15 if under else y - 15
    bracket(c, left + 2, right - 2, line, colour, -9 if under else 9)
    c.text((left + right) / 2, line + (21 if under else -21), words, size, colour,
           room or max(right - left, 120), True)


def drop(c, x, start, end):
    dashed(c, x, start, x, end, "a9bcc2", 1.8)


def band(c, answer, check, rule):
    """answer is a list of words and (top, bottom) pairs, in a row."""
    c.text(300, 677, rule, 18, PAPER, 540)
    rooms = [c.measure(part, 34) + 26 if isinstance(part, str)
             else 24 * max(len(str(end)) for end in part) + 34 for part in answer]
    at = 300 - sum(rooms) / 2
    for part, room in zip(answer, rooms):
        if isinstance(part, str):
            c.text(at + room / 2, 740, part, 34, GOLD, room, True)
        else:
            c.fraction(at + room / 2, 740, *part, 24, GOLD, room - 16)
        at += room
    c.text(300, 808, check, 20, PAPER, 540)


def told(*lines, most=32):
    """Every line is as large as the longest one can be."""
    def draw(c):
        size = min(most, *(most * 505 / c.measure(line, most) for line in lines))
        for i, line in enumerate(lines):
            c.text(300, 404 + 74 * (i - (len(lines) - 1) / 2), line, size, GOLD,
                   520, True)
    return draw
