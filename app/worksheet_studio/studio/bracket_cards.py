"""Bracket cards: expanding, then factorising as the way back.

Role: present · Part of: worksheet_studio/teaching_cards

Two brackets are taught two ways, back to back: split the first bracket, or
fill in a grid. Factorising looks for two numbers.
"""
from .card_ink import GOLD, INK, PAPER
from .card_kit import MINT, PEACH, RULE, Moves, grid, moving, result, staying


# ---- 1. A minus outside ------------------------------------------------

def minus_outside(canvas):
    c = Moves(canvas)
    one = c.row(232, [moving("− 6"), "(", "x", "− 7", ")"], size=40, gap=.26)
    c.hop(one[0], one[2], 22)
    c.hop(one[0], one[3], 44)
    canvas.line(52, 306, 548, 306, RULE, 2)
    for y, second, answer in ((372, "x", "− 6x"), (460, "− 7", "+ 42")):
        c.row(y, [moving("− 6"), "×", second, "=", staying(answer, 96)],
              size=30, eq=290)
    c.label(498, 450, "Two minuses", 16, 130)
    c.label(498, 472, "make a plus", 16, 130)
    c.row(570, ["− 6x", "+ 42"], size=36)
    result(canvas, "− 6x + 42", "x = 10:   − 6 × 3 = − 18,   and − 60 + 42 = − 18",
           "− 6 multiplies everything in the bracket.")


# ---- 2. Two brackets ---------------------------------------------------

def split_first(canvas):
    c = Moves(canvas)
    one = c.row(172, ["(", staying("x"), moving("+ 2"), ")", "( x + 12 )"],
                size=32, gap=.26)
    two = c.row(300, [staying("x"), "( x + 12 )", moving("+ 2"),
                      "( x + 12 )"], size=30, gap=.3)
    c.join(one[1], two[0], "174e42")
    c.join(one[2], two[2])
    c.label(478, 238, "Split the first bracket", 15, 170)
    canvas.line(52, 362, 548, 362, RULE, 2)
    three = c.row(434, [staying("x² + 12x"), moving("+ 2x + 24")], size=32,
                  gap=.7)
    c.join(two[1], three[0], "174e42")
    c.join(two[3], three[1])
    c.label(542, 424, "Expand", 16, 100)
    c.label(542, 446, "each one", 16, 100)
    canvas.text(300, 508, "12x + 2x = 14x", 20, INK)
    c.row(578, ["x²", "+ 14x", "+ 24"], size=36)
    result(canvas, "x² + 14x + 24", "x = 1:   3 × 13 = 39,   and 1 + 14 + 24 = 39",
           "x takes the whole bracket. So does 2.")


def fill_a_grid(canvas):
    c = Moves(canvas)
    canvas.text(300, 138, "One bracket along the top, one down the side.", 17)
    spots = grid(canvas, 164, 226, ["x", "+ 12"], ["x", "+ 2"],
                 [["x²", "+ 12x"], ["+ 2x", "+ 24"]], 156, 118, 34,
                 colours=[[MINT, PEACH], [PEACH, MINT]])
    both = c.row(548, ["x²", moving("+ 12x + 2x"), "+ 24"], size=30)
    c.bend((spots[2].x, spots[2].y + 65), (spots[2].x, 510),
           (both[1].x - 34, both[1].above[1]))
    c.bend(spots[1].right, (spots[1].right[0] + 78, 500),
           (both[1].right[0], both[1].y - 14))
    canvas.text(300, 612, "Add the matching pair.", 17, INK)
    canvas.text(300, 690, "Every box is a times. Nothing gets missed.", 18, PAPER)
    canvas.text(300, 754, "Same answer:   x² + 14x + 24", 28, GOLD, bold=True)


# ---- 3. The way back ---------------------------------------------------

def two_numbers(canvas):
    c = Moves(canvas)
    c.row(158, ["x²", moving("+ 14x"), staying("+ 24")], size=34)
    c.label(300, 214, "add to 14", 17, 130)
    canvas.text(430, 214, "times to 24", 17, "174e42", 130)
    for i, (a, b) in enumerate(((1, 24), (2, 12), (3, 8), (4, 6))):
        y, found = 282 + 62 * i, a + b == 14
        if found:
            canvas.box(92, y - 27, 416, 54, PEACH)
        c.maths(190, y, "%d × %d = 24" % (a, b), 25, 170)
        canvas.text(390, y, "%d + %d = %d" % (a, b, a + b), 25,
                    "a54930" if found else "174e42", 180, True)
    canvas.line(52, 508, 548, 508, RULE, 2)
    c.row(568, ["(", "x", moving("+ 2"), ")", "(", "x", moving("+ 12"), ")"],
          size=34, gap=.22)
    result(canvas, "( x + 2 )( x + 12 )", "Expand it: x² + 12x + 2x + 24",
           "List the pairs, so that you never have to guess.")


FRONTS = {}

BACKS = {
    "minus_outside": ("The minus goes in with it", minus_outside),
    "two_brackets": ("Split the first bracket", split_first),
    "two_numbers": ("Find the two numbers", two_numbers),
}
SECOND = {"two_brackets": ("Or fill in a grid", fill_a_grid)}
