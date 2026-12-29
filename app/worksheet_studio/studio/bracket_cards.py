"""Bracket cards: expanding, then factorising as the way back.

Role: present · Part of: worksheet_studio/teaching_cards

Two brackets are taught two ways, back to back: split the first bracket, or
fill in a grid. Factorising looks for two numbers.
"""
from .card_ink import GOLD, INK, PAPER
from .card_kit import (
    MINT, PEACH, RULE, SKY, Moves, grid, moving, other, result, staying)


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


# ---- 3. More to multiply -----------------------------------------------

def products(c, outside, rows, eq=300):
    """Each product on a line of its own, as minus_outside has them."""
    for y, second, answer in rows:
        c.row(y, [moving(outside), "×", second, "=", staying(answer, 110)],
              size=30, eq=eq)


def letter_outside(canvas):
    c = Moves(canvas)
    one = c.row(222, [moving("4x"), "(", "2x", "+ 9", ")"], size=42, gap=.26)
    c.hop(one[0], one[2], 22)
    c.hop(one[0], one[3], 44)
    canvas.line(52, 296, 548, 296, RULE, 2)
    products(c, "4x", ((366, "2x", "8x²"), (458, "9", "+ 36x")))
    c.label(500, 354, "4 × 2 = 8", 17, 130)
    c.label(500, 380, "x × x = x²", 17, 130)
    c.label(500, 446, "4 × 9 = 36", 17, 130)
    c.label(500, 472, "keep the x", 17, 130)
    c.row(570, ["8x²", "+ 36x"], size=38)
    result(canvas, "8x² + 36x", "x = 1:   4 × 11 = 44,   and 8 + 36 = 44",
           "x² and x are different, so stop here.")


def take_bracket(canvas):
    c = Moves(canvas)
    c.row(150, ["8x", "−", "( 3x − 11 )"], size=36, gap=.3)
    c.label(300, 198, "A minus outside means − 1 times the bracket", 18, 480)
    one = c.row(286, ["8x", moving("− 1"), "(", "3x", "− 11", ")"], size=36,
                gap=.26)
    c.hop(one[1], one[3], 14)
    c.hop(one[1], one[4], 32)
    canvas.line(52, 332, 548, 332, RULE, 2)
    products(c, "− 1", ((382, "3x", "− 3x"), (450, "− 11", "+ 11")))
    c.label(506, 440, "Two minuses", 16, 130)
    c.label(506, 462, "make a plus", 16, 130)
    c.row(530, ["8x", staying("− 3x"), staying("+ 11")], size=32, gap=.4)
    c.row(602, ["5x", "+ 11"], size=38)
    result(canvas, "5x + 11", "x = 1:   8 − ( − 8 ) = 16,   and 5 + 11 = 16",
           "Both signs in the bracket change, not just the first.")


def square_bracket(canvas):
    c = Moves(canvas)
    c.row(150, ["( x + 9 )²", "=", "( x + 9 )", "( x + 9 )"], size=30, gap=.4)
    grid(canvas, 196, 232, ["x", "+ 9"], ["x", "+ 9"],
         [["x²", "+ 9x"], ["+ 9x", "+ 81"]], 130, 112, 32,
         colours=[[MINT, PEACH], [PEACH, MINT]])
    c.label(300, 482, "x² + 81 misses the two 9x boxes", 18, 440)
    c.row(536, ["x²", moving("+ 9x + 9x"), "+ 81"], size=30)
    c.row(604, ["x²", "+ 18x", "+ 81"], size=36)
    result(canvas, "x² + 18x + 81", "x = 1:   10² = 100,   and 1 + 18 + 81 = 100",
           "Write the bracket out twice, then expand.")


def six_boxes(canvas):
    c = Moves(canvas)
    canvas.text(300, 138, "Three terms along the top, two down the side.", 17,
                INK, 480)
    grid(canvas, 126, 226, ["x²", "+ 2x", "+ 5"], ["x", "+ 6"],
         [["x³", "+ 2x²", "+ 5x"], ["+ 6x²", "+ 12x", "+ 30"]], 132, 96, 28,
         colours=[[MINT, PEACH, SKY], [PEACH, SKY, MINT]])
    c.label(300, 452, "Matching terms are on a diagonal", 18, 440)
    c.row(500, [moving("2x² + 6x²"), "=", "8x²"], size=26, x=170, gap=.35)
    c.row(500, [other("5x + 12x"), "=", "17x"], size=26, x=434, gap=.35)
    canvas.line(52, 540, 548, 540, RULE, 2)
    c.row(592, ["x³", "+ 8x²", "+ 17x", "+ 30"], size=34)
    result(canvas, "x³ + 8x² + 17x + 30",
           "x = 1:   8 × 7 = 56,   and 1 + 8 + 17 + 30 = 56",
           "3 terms × 2 terms is 6 boxes. Count them.")


# ---- 4. The way back ---------------------------------------------------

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


FRONTS = {"square_bracket": (("( x + 9 )²",),),
          "six_boxes": (("( x² + 2x + 5 )", "( x + 6 )"),)}

BACKS = {
    "minus_outside": ("The minus goes in with it", minus_outside),
    "letter_outside": ("Times the numbers, then the letters", letter_outside),
    "take_bracket": ("Take away all of it", take_bracket),
    "square_bracket": ("Write it out twice", square_bracket),
    "six_boxes": ("A bigger grid", six_boxes),
    "two_brackets": ("Split the first bracket", split_first),
    "two_numbers": ("Find the two numbers", two_numbers),
}
SECOND = {"two_brackets": ("Or fill in a grid", fill_a_grid)}
