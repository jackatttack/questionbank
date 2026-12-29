"""Simplifying and substitution cards: terms as shapes and tiles.

Role: present · Part of: worksheet_studio/teaching_cards

x is green and a second kind of term is blue, on every card. x² is a square
and x is a strip, so they cannot be put in one pile. A number that is put in
for a letter is peach, and a negative one keeps its brackets.
"""
from .card_ink import INK
from .card_kit import (
    CHALK, FOREST, MINT, PEACH, RULE, RUST, SKY, Moves, bracket, moving, other,
    over, result, staying, strike)


def block(canvas, x, y, wide, high, colour, text="", ink=FOREST, size=19):
    """One term as a shape: a square for x², a strip for x."""
    canvas.box(x, y, wide, high, colour)
    for a, b, u, v in ((x, y, x + wide, y), (x, y + high, x + wide, y + high),
                       (x, y, x, y + high), (x + wide, y, x + wide, y + high)):
        canvas.line(a, b, u, v, ink, 1.6)
    if text:
        canvas.text(x + wide / 2, y + high / 2, text, size, ink, wide - 4, True)


# ---- Simplifying -------------------------------------------------------

def like_terms(canvas):
    c = Moves(canvas)
    one = c.row(172, [staying("9x"), other("+ 2y"), staying("− 4x"),
                      other("+ 6y")], size=33, gap=.5)
    left = c.row(352, [staying("9x"), staying("− 4x")], size=31, x=160, gap=.3)
    right = c.row(352, [other("+ 2y"), other("+ 6y")], size=31, x=440, gap=.3)
    for a, b, ink in ((one[0], left[0], FOREST), (one[2], left[1], FOREST),
                      (one[1], right[0], CHALK), (one[3], right[1], CHALK)):
        c.join(a, b, ink)
    c.label(300, 436, "Each sign goes with", 17, 230)
    c.label(300, 460, "the term after it", 17, 230)
    for x, text, tile, ink in ((160, "5x", staying, FOREST),
                               (440, "+ 8y", other, CHALK)):
        c.bend((x, 392), (x, 450), (x, 508), ink)
        c.row(552, [tile(text)], size=40, x=x)
    result(canvas, "5x + 8y", "x = 1, y = 1:   9 + 2 − 4 + 6 = 13,   and 5 + 8 = 13",
           "Different letters stay apart.")


def powers(canvas):
    side, thin, top = 74, 22, 162
    c = Moves(canvas)

    def shapes(x, y, squares, strips):
        for i in range(squares):
            block(canvas, x + (side + 7) * i, y, side, side, MINT, "x²")
        x += (side + 7) * squares
        for i in range(strips):
            block(canvas, x + (thin + 6) * i, y, thin, side, SKY, "x", CHALK, 14)

    for x, words, count, kind in ((130, "2x²", 2, 0), (276, "+ 4x", 4, 1),
                                  (397, "+ x²", 1, 0), (478, "+ x", 1, 1)):
        wide = count * (thin + 6) if kind else count * (side + 7)
        shapes(x - wide / 2 + 3, top, 0 if kind else count, count if kind else 0)
        c.maths(x, top + 104, words, 23, 110)
    canvas.line(52, 306, 548, 306, RULE, 2)
    c.label(300, 340, "Put the same shapes together", 19, 440)
    shapes(66, 386, 3, 0)
    shapes(372, 386, 0, 5)
    c.row(516, [staying("3x²")], size=36, x=184)
    c.row(516, [other("+ 5x")], size=36, x=440)
    canvas.text(184, 584, "x² is a square", 18, FOREST, 200)
    canvas.text(440, 584, "x is a strip", 18, CHALK, 200)
    result(canvas, "3x² + 5x", "x = 2:   8 + 8 + 4 + 2 = 22,   and 12 + 10 = 22",
           "x² and x are different shapes, so they stay apart.")


def add_or_times(canvas):
    unit = 56
    c = Moves(canvas)
    c.maths(76, 176, "4m + 3m", 25, 120)
    for i in range(7):
        block(canvas, 150 + unit * i, 160, unit, 32, MINT, "m", FOREST, 17)
    canvas.line(150 + unit * 4, 152, 150 + unit * 4, 200, RUST, 3.4)
    bracket(canvas, 150, 150 + unit * 7, 212, RUST, -8)
    c.label(150 + unit * 3.5, 234, "Laid end to end:  7 lots of m", 18, 330)
    canvas.line(52, 268, 548, 268, RULE, 2)
    c.maths(90, 306, "4m × 3m", 25, 130)
    x, y, side = 190, 334, 74
    for i in range(3):
        for j in range(4):
            block(canvas, x + side * j, y + side * i, side, side, PEACH, "m²",
                  RUST, 20)
    for j in range(4):
        canvas.text(x + side * (j + .5), y - 15, "m", 19, FOREST, 40, True)
    for i in range(3):
        canvas.text(x - 17, y + side * (i + .5), "m", 19, FOREST, 40, True)
    c.label(300, 590, "A rectangle:  4 × 3 = 12 squares, each m²", 18, 440)
    result(canvas, "7m          12m²", "m = 2:   8 + 6 = 14        8 × 6 = 48",
           "Adding counts them. Multiplying makes an area.")


def power_covers(canvas):
    side = 58
    c = Moves(canvas)
    c.maths(150, 154, "4m²", 34, 130)
    c.maths(428, 154, "( 4m )²", 34, 160)
    for i in range(4):
        x, y = 78 + 78 * (i % 2), 262 + 78 * (i // 2)
        block(canvas, x, y, side, side, MINT, "m²", FOREST, 18)
    c.label(150, 206, "4 lots of m²", 18, 180)
    x, y = 312, 262
    for i in range(16):
        block(canvas, x + side * (i % 4), y + side * (i // 4), side, side,
              PEACH, "m²", RUST, 18)
    c.label(428, 206, "a square, 4m each way", 18, 230)
    bracket(canvas, x, x + side * 4, 246, RUST, 8)
    canvas.text(150, 440, "only m is squared", 17, FOREST, 180)
    canvas.line(270, 132, 270, 632, RULE, 2)
    c.row(560, ["4", "×", "m × m"], size=24, x=150)
    c.row(560, [moving("4m"), "×", moving("4m")], size=27, x=428)
    c.maths(428, 612, "4 × 4 = 16", 21, 200)
    result(canvas, "4m²  is not  16m²", "m = 2:   4 × 4 = 16        8 × 8 = 64",
           "A power belongs to what it touches.")


def divide_terms(canvas):
    c = Moves(canvas)
    c.row(182, ["44mn", "÷", "11n", "=", over("44mn", "11n")], size=30, gap=.45)
    c.bend((416, 240), (350, 286), (260, 316), FOREST)
    c.label(166, 278, "Split into factors", 17, 200)
    two = c.row(394, [over([staying("4"), moving("11"), staying("m"), moving("n")],
                           [moving("11"), moving("n")])], size=30, x=240)
    strike(canvas, two[0].top[1], two[0].bottom[0])
    strike(canvas, two[0].top[3], two[0].bottom[1])
    c.label(480, 380, "Strike out what", 16, 150)
    c.label(480, 404, "matches, top", 16, 150)
    c.label(480, 428, "and bottom", 16, 150)
    c.bend((240, 468), (270, 504), (300, 532), FOREST)
    c.row(576, [staying("4m")], size=40)
    result(canvas, "4m", "m = 2, n = 5:   440 ÷ 55 = 8,   and 4 × 2 = 8",
           "Write as a fraction, then cancel matching factors.")


# ---- Substitution ------------------------------------------------------

def hidden_times(canvas):
    c = Moves(canvas)
    wide, left = 46, 72
    c.label(300, 142, "9n means 9 lots of n", 20, 440)
    for y, text, colour, ink in ((178, "n", MINT, FOREST),
                                 (282, "7", PEACH, RUST)):
        for i in range(9):
            block(canvas, left + 51 * i, y, wide, wide, colour, text, ink, 22)
    c.bend((300, 232), (300, 250), (300, 272))
    c.label(410, 252, "each n is worth 7", 16, 180)
    canvas.line(52, 368, 548, 368, RULE, 2)
    c.row(436, [staying("9"), "×", moving("7"), "=", "63"], size=40, gap=.4)
    canvas.text(196, 552, "Not", 21, INK, 80)
    spot = c.row(552, [staying("97")], size=30, x=284)[0]
    strike(canvas, spot)
    canvas.text(434, 552, "The × is hidden.", 19, RUST, 190)
    result(canvas, "9n = 63", "7 + 7 + 7 + 7 + 7 + 7 + 7 + 7 + 7 = 63",
           "A number next to a letter multiplies it.")


def two_negatives(canvas):
    c, x = Moves(canvas), 180
    c.row(176, ["− 2x"], size=34, x=x)
    c.label(432, 176, "There's a hidden ×", 18, 240, FOREST)
    c.row(258, ["− 2", "×", "x"], size=34, x=x)
    c.row(344, ["− 2", "×", moving("( − 7 )")], size=34, x=x)
    c.label(432, 344, "Put − 7 in a bracket", 18, 240)
    canvas.line(52, 402, 548, 402, RULE, 2)
    for x, tint, ink, line, answer, why in (
            (160, MINT, FOREST, "− 2 × ( − 7 )", "= 14",
             ("Both negative", "It's positive")),
            (440, PEACH, RUST, "2 × ( − 7 )", "= − 14",
             ("Only one negative", "It's negative"))):
        canvas.box(x - 122, 428, 244, 194, tint)
        canvas.text(x, 462, line, 25, ink, 228, True)
        canvas.text(x, 514, answer, 32, ink, 228, True)
        for i, words in enumerate(why):
            canvas.text(x, 564 + 30 * i, words, 18, INK, 228)
    result(canvas, "− 2x = 14", "Two 7s are 14. Then think about the sign.",
           "Signs the same, positive. Signs different, negative.")


def negative_in(canvas):
    c = Moves(canvas)
    one = c.row(170, ["7", "− 3", staying("x")], size=42, gap=.3)
    two = c.row(306, ["7", "− 3", "×", moving("( − 4 )")], size=40, gap=.3)
    c.join(one[2], two[3])
    c.label(478, 226, "Put it in brackets", 17, 170)
    canvas.line(52, 366, 548, 366, RULE, 2)
    c.row(424, [moving("− 3"), "×", moving("( − 4 )"), "=", moving("+ 12")],
          size=30)
    c.label(300, 478, "Two minuses make a plus", 18, 400)
    c.row(562, ["7", moving("+ 12"), "=", "19"], size=40, gap=.35)
    result(canvas, "7 − 3x = 19", "Taking away three − 4s puts 12 on.",
           "Multiply first. The brackets keep the minus safe.")


def square_first(canvas):
    c = Moves(canvas)
    one = c.row(166, ["3", staying("n²")], size=44, gap=.12)
    two = c.row(296, ["3", "×", moving("( − 6 )"), moving("( − 6 )")], size=36,
                gap=.34)
    for spot in two[2:]:
        c.join(one[1], spot)
    c.label(104, 210, "Two copies of n,", 17, 160)
    c.label(104, 234, "and one 3", 17, 160)
    canvas.line(52, 360, 548, 360, RULE, 2)
    c.label(300, 392, "Square first", 19, 300)
    c.row(442, [moving("( − 6 )"), "×", moving("( − 6 )"), "=", staying("36")],
          size=30)
    c.row(560, ["3", "×", staying("36"), "=", "108"], size=38, gap=.4)
    result(canvas, "3n² = 108", "A minus times a minus is a plus.",
           "The ² touches n, so only n is squared.")


FRONTS = {
    "like_terms": (("9x", "+ 2y", "− 4x", "+ 6y"),),
    "powers": (("2x²", "+ 4x", "+ x²", "+ x"),),
    "add_or_times": (("4m", "+ 3m"), ("4m", "×", "3m")),
    "power_covers": (("4m²",), ("( 4m )²",)),
    "divide_terms": (("44mn", "÷", "11n"),),
    "hidden_times": (("9n",),),
    "negative_in": (("7", "− 3x"),),
    "square_first": (("3n²",),),
}
BACKS = {
    "like_terms": ("Sort them by letter", like_terms),
    "powers": ("Sort them by shape", powers),
    "add_or_times": ("A length or an area?", add_or_times),
    "power_covers": ("What does the ² touch?", power_covers),
    "divide_terms": ("Write it as a fraction", divide_terms),
    "hidden_times": ("There is a × hiding", hidden_times),
    "two_negatives": ("Put the negative in a bracket", two_negatives),
    "negative_in": ("The brackets go in with it", negative_in),
    "square_first": ("Only n is squared", square_first),
}
