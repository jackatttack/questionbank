"""Ratio pieces: piles of money, tiles and counters in fours.

Role: present · Part of: worksheet_studio/teaching_cards

Each one draws on a Canvas (card_ink.py), so it is real ink in GoodNotes and a
sharp picture in a PDF. See them all, with their names:

    RUN projects/questionbank/tools/card_kit.py

    money          piles of coins, one for each part of a ratio. Any may be lit
    tiles          the same piles as tiles, for when one pile is called k
    row_of         counters in one row
    fours          counters in twos and twos, so that a four is easy to see

A row of piles starts at x and goes right. Piles, tiles and counters all keep
one step between them, so that two rows line up and a difference can be seen.
"""
from .card_ink import GREEN, RED
from .chart_kit import dots

LIGHT = {GREEN: "c6eddb", RED: "ffd5b3"}     # behind a lit pile, and a tile
PALE = {GREEN: "effbf4", RED: "fff6ea"}      # inside a coin
GONE = "cfb8a6"                              # the rim of a counter taken out


def money(c, x, y, many, colour, lit=(), step=78):
    """x, y is the middle of the first pile. lit has the places to shade."""
    for i in range(many):
        at = x + i * step
        if i in lit:
            c.box(at - 32, y - 34, 64, 68, LIGHT[colour])
        for down in (13, 2, -9):
            c.circle(at, y + down, 19, colour, PALE[colour], 2.6)
        c.text(at, y - 9, "£", 17, colour, 29, True)


def tiles(c, x, y, many, colour, words="k", step=64, high=62, size=21):
    """x is the middle of the first tile."""
    for i in range(many):
        at = x + i * step
        c.box(at - step * .44, y - high / 2, step * .88, high, LIGHT[colour])
        if words:
            c.text(at, y, words, size, colour, step * .8, True)


def row_of(c, x, y, many, colour, step=40, radius=17):
    dots(c, x, y, [colour] * many, many, step, radius)


def fours(c, x, y, many, colour, step=78, gone=False):
    """Stacks of four. A negative step goes left. gone leaves empty rims."""
    for i in range(many):
        for u in (-13, 13):
            for v in (-13, 13):
                at = x + i * step + u, y + v
                if gone:
                    c.circle(*at, 10, GONE, width=1.3)
                else:
                    c.circle(*at, 11, colour, colour)
