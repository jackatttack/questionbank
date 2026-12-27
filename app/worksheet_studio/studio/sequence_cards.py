"""Sequence cards: line a sequence up with its multiples.

Role: present · Part of: worksheet_studio/teaching_cards

The picture the teacher picked: the multiples of the step on one row, the
sequence under them, and the same amount added every time.
"""
from .card_ink import INK, PAPER
from .card_kit import (
    FOREST, PEACH, RULE, RUST, Moves, moving, over, result, staying)

ACROSS = (214, 312, 410, 508)


def signed(number):
    return ("+ %d" if number > 0 else "− %d") % abs(number)


def plain(number):
    return str(number).replace("-", "− ")


def against(canvas, step, start, rule, check):
    """The multiples of a step above a sequence, and what is added each time."""
    c = Moves(canvas)
    extra, name = start - step, "%sn" % plain(step)
    canvas.text(92, 150, "n", 24, INK)
    c.maths(92, 232, name, 28)
    canvas.text(92, 392, "sequence", 18, FOREST, 120)
    for n, x in enumerate(ACROSS, 1):
        canvas.text(x, 150, str(n), 22, INK)
        top = c.row(232, [staying(plain(step * n), 76)], size=25, x=x)[0]
        low = c.row(392, [moving(str(start + step * (n - 1)), 76)], size=25,
                    x=x)[0]
        c.join(top, low)
        c.label(x - 31, 306, signed(extra), 19, 56)
    for a, b in zip(ACROSS, ACROSS[1:]):
        c.bend((a + 8, 424), ((a + b) / 2, 462), (b - 8, 424), "23566f", 2.4)
        canvas.text((a + b) / 2, 466, signed(step), 18, "23566f", 80, True)
    canvas.line(52, 506, 548, 506, RULE, 2)
    c.row(574, [staying(name), moving(signed(extra))], size=38, gap=.3)
    result(canvas, "%s %s" % (name, signed(extra)), check, rule)


def line_up(canvas):
    against(canvas, 11, 14, "It goes up in 11s, so start with 11n.",
            "n = 4:   11 × 4 + 3 = 47")


def falling(canvas):
    against(canvas, -8, 27, "It goes down in 8s, so start with − 8n.",
            "n = 4:   − 8 × 4 + 35 = 3        Also written 35 − 8n")


def is_term(canvas):
    c = Moves(canvas)
    for middle, wanted, left, answer in (
            (152, 50, 54, "6"), (448, 70, 74, "8.2...")):
        eq = middle + 22
        one = c.row(168, ["9n", moving("− 4"), "=", str(wanted)], size=25, eq=eq)
        two = c.row(276, ["9n", "=", str(wanted), moving("+ 4")], size=25,
                    eq=middle - 36)
        c.carry(one[1], two[3])
        three = c.row(362, [moving("9"), "n", "=", str(left)], size=25,
                      eq=middle, gap=.22)
        four = c.row(470, ["n", "=", over(str(left), moving("9"))], size=25,
                     eq=middle)
        c.drop(three[0], four[2].bottom[0])
        c.row(584, ["n", "=", answer], size=28, eq=middle)
    c.label(300, 226, "Move − 4 over", 14, 100)
    c.label(300, 420, "Move 9 over", 14, 100)
    canvas.line(300, 130, 300, 200, RULE, 2)
    canvas.line(300, 250, 300, 396, RULE, 2)
    canvas.line(300, 446, 300, 632, RULE, 2)
    canvas.text(300, 690, "n is a position: 1, 2, 3, 4, ...", 19, PAPER)
    canvas.text(152, 742, "50 is term 6", 27, "ffd79c", 270, True)
    canvas.text(448, 742, "70 is not a term", 27, "ffd79c", 270, True)
    canvas.text(152, 799, "9 × 6 − 4 = 50", 19, PAPER)
    canvas.text(448, 799, "Term 8 is 68. Term 9 is 77.", 19, PAPER, 270)


def second_difference(canvas):
    c = Moves(canvas)
    across = [176, 266, 356, 446, 536]
    rows = [[3 * n * n + 2 * n + 4 for n in range(1, 6)]]
    while len(rows) < 3:
        rows.append([b - a for a, b in zip(rows[-1], rows[-1][1:])])
    for i, (row, y) in enumerate(zip(rows, (142, 202, 262))):
        for j, value in enumerate(row):
            x = across[j] + 45 * i
            if i == 2:
                canvas.box(x - 32, y - 21, 64, 42, PEACH)
            canvas.text(x, y, ("+ %d" if i else "%d") % value, 25 - 2 * i,
                        RUST if i == 2 else FOREST, 80, True)
            if i:
                for way in (-1, 1):
                    canvas.line(x + 12 * way, y - 18, x + 28 * way, y - 38,
                                RULE, 2)
    canvas.text(82, 202, "steps", 17, INK, 100)
    c.label(82, 262, "steps of steps", 15, 120)
    c.label(300, 314, "Always 6. Half of 6 is 3, so start with 3n².", 18, 480)
    canvas.line(52, 344, 548, 344, RULE, 2)
    for y, name, function, tile in (
            (382, "sequence", lambda n: 3*n*n + 2*n + 4, None),
            (444, "take away 3n²", lambda n: 3*n*n, None),
            (516, "what is left", lambda n: 2*n + 4, moving)):
        canvas.text(82, y, name, 16, FOREST, 126)
        for n, x in enumerate(across, 1):
            if tile:
                c.row(y, [tile(str(function(n)), 62)], size=24, x=x)
            else:
                c.maths(x, y, str(function(n)), 24, 70)
    canvas.line(140, 476, 568, 476, INK, 2)
    c.label(300, 584, "6, 8, 10, 12, 14 is 2n + 4", 20, 480)
    result(canvas, "3n² + 2n + 4", "n = 5:   75 + 10 + 4 = 89",
           "Half of the second step goes with n².")


FRONTS = {
    "line_up": (("14,   25,   36,   47, ...",),),
    "falling": (("27,   19,   11,   3, ...",),),
    "is_term": (("nth term", "=", "9n − 4"),),
    "second_difference": (("9,   20,   37,   60,   89, ...",),),
}
BACKS = {
    "line_up": ("Compare it with 11n", line_up),
    "falling": ("Compare it with − 8n", falling),
    "is_term": ("Which n would give it?", is_term),
    "second_difference": ("The steps grow evenly", second_difference),
}
