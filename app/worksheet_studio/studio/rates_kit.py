"""Rate pieces: labelled tiles, minutes, people, steps and two number lines.

Role: present · Part of: worksheet_studio/teaching_cards

Each one draws on a Canvas (card_ink.py), so it is real ink in GoodNotes and a
sharp picture in a PDF. See them all, with their names:

    RUN projects/questionbank/tools/card_kit.py

    tile           an amount with its unit, such as 100 g
    minutes        one column for each minute. More flow makes it taller, and
                   never wider, so that time keeps one scale
    people         threes, so that half of six is easy to see
    step           an arrow down, with what was done beside it
    twin_lines     two quantities that match, on two number lines
"""
from .card_ink import BLUE, GREEN, RED
from .chart_kit import number, pointer

TINT = {GREEN: "cceadf", RED: "ffddc4", BLUE: "dceaf1"}
SKIN = "f4b476"
JOINS = "88a6a3"         # between the two number lines


def tile(c, x, y, words, colour=GREEN, wide=76, high=54, size=19):
    """Centred on x, y."""
    c.box(x - wide / 2, y - high / 2, wide, high, TINT[colour])
    c.text(x, y, words, size, colour, wide - 7, True)


def minutes(c, x, y, many, words, layers=1, step=44):
    """x is the middle of the first column, and y the top of the lowest row."""
    for i in range(many):
        for level in range(layers):
            tile(c, x + step * i, y + 27 - 59 * level, words, GREEN, step - 4, 55, 18)


def people(c, x, y, threes):
    """x, y is the middle of the first group of three."""
    for group in range(threes):
        for i in (-1, 0, 1):
            at = x + group * 77 + i * 21
            c.circle(at, y - 9, 6, RED, SKIN)
            c.path([(at - 8, y + 11), (at - 8, y + 6), (at, y + 3), (at + 8, y + 6),
                    (at + 8, y + 11)], BLUE, 2)


def step(c, x, y, foot, words, away=43, size=18, room=72):
    pointer(c, x, y, x, foot)
    c.text(x + away, (y + foot) / 2, words, size, RED, room, True)


def twin_lines(c, y, names, units, parts, wanted, left=74, right=526, down=151):
    """0, one unit, two units and so on. The last number of the second line is
    left as a question. wanted joins the lines at those parts."""
    def at(part):
        return left + (right - left) * part / parts
    for i, (name, unit, colour) in enumerate(zip(names, units, (BLUE, GREEN))):
        row = y + down * i
        c.text(left + 16, row - 62, name, 19, colour, 150, True)
        c.line(left, row, right, row, colour, 3)
        for part in range(parts + 1):
            c.line(at(part), row - 12, at(part), row + 12, colour, 3)
            last = i and part == parts
            c.text(at(part), row + 40, "?" if last else number(unit * part), 21,
                   colour, 80, True)
    for part in wanted:
        c.line(at(part), y + 66, at(part), y + down - 20, JOINS, 2)
    return at
