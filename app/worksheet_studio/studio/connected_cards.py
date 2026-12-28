"""Connected quadratics cards: a border, the most area, a line, a missing a.

Role: present · Part of: worksheet_studio/teaching_cards

Each one draws the situation first, then the equation that says it.
"""
from questionbank import quadratic_cards as numbers

from .card_ink import GOLD, INK
from .card_kit import (
    CHALK, FOREST, MINT, PEACH, RULE, RUST, Moves, bracket, moving, over, result,
    staying)
from .curve_kit import Window
from .shape_kit import closed

FAINT = "a9c2b8"


def told(*lines, size=33):
    """A front with sentences, not an equation."""
    def draw(canvas):
        for i, line in enumerate(lines):
            canvas.text(300, 400 + 74 * (i - (len(lines) - 1) / 2), line, size,
                        GOLD, 500, True)
    return draw


def photo_frame(canvas):
    c = Moves(canvas)
    left, top, wide, high, edge = 128, 182, 312, 186, 32
    canvas.box(left, top, wide + 2 * edge, high + 2 * edge, PEACH)
    canvas.box(left + edge, top + edge, wide, high, MINT)
    for x, y, far, tall in ((left, top, wide + 2 * edge, high + 2 * edge),
                            (left + edge, top + edge, wide, high)):
        closed(canvas, [(x, y), (x + far, y), (x + far, y + tall), (x, y + tall)],
               FOREST, 2)
    middle, half = left + edge + wide / 2, top + edge + high / 2
    canvas.text(middle, top + edge + high - 20, "13", 23, FOREST, 60, True)
    canvas.text(left + edge + 22, half, "8", 23, FOREST, 60, True)
    canvas.text(middle, half, "photo", 21, FOREST, 120)
    for x, y in ((left + edge / 2, half), (left + wide + edge * 1.5, half),
                 (middle, top + edge / 2), (middle, top + high + edge * 1.5)):
        canvas.text(x, y, "x", 21, RUST, 30, True)
    bracket(canvas, left, left + wide + 2 * edge, top - 14, CHALK)
    canvas.text(middle, top - 32, "13 + 2x", 21, CHALK, 200, True)
    side = left - 14
    for y in (top, top + high + 2 * edge):
        canvas.line(side, y, side + 8, y, CHALK)
    canvas.line(side, top, side, top + high + 2 * edge, CHALK)
    canvas.text(side - 45, half, "8 + 2x", 21, CHALK, 82, True)
    c.row(476, ["( 13 + 2x )( 8 + 2x )", "=", "204"], size=24, eq=370)
    c.row(520, ["4x² + 42x + 104", "=", "204"], size=24, eq=370)
    c.row(564, ["2x² + 21x − 50", "=", "0"], size=24, eq=370)
    c.label(510, 543, "− 204, then ÷ 2", 15, 130)
    c.row(610, [staying("( x − 2 )"), "( 2x + 25 )", "=", "0"], size=24, eq=370,
          gap=.2)
    result(canvas, "The border is 2 cm wide", "17 × 12 = 204",
           "x = − 12.5 works too, but a width cannot be negative.")


def largest_area(canvas):
    c = Moves(canvas)
    half = numbers.PERIMETER // 2
    x, y, wide, high = 176, 176, 248, 92
    canvas.box(x, y, wide, high, MINT)
    closed(canvas, [(x, y), (x + wide, y), (x + wide, y + high), (x, y + high)],
           FOREST, 2)
    canvas.text(x - 22, y + high / 2, "x", 24, RUST, 40, True)
    canvas.text(x + wide / 2, y - 19, "40 − x", 24, CHALK, 120, True)
    canvas.text(x + wide / 2, y + high / 2, "x( 40 − x )", 24, FOREST, 220, True)
    c.label(300, 292, "Two sides that touch add up to half of 80.", 18, 440)
    w = Window(canvas, 120, 322, (0, half), (0, 440), (9, .33), every=None,
               grid=None)
    w.curve((-1, half, 0), FOREST, 4)
    # Three rectangles with the same perimeter, all to one scale.
    for side in (8, 20, 32):
        across, up, foot = side * 2.1, (half - side) * 2.1, w.y(0)
        x, best = w.x(side) - across / 2, side == 20
        canvas.box(x, foot - up, across, up, PEACH if best else MINT)
        closed(canvas, [(x, foot - up), (x + across, foot - up),
                        (x + across, foot), (x, foot)],
               RUST if best else FOREST, 2)
        away = {8: (32, -up / 2), 20: (0, -up / 2), 32: (-14, -up - 17)}[side]
        canvas.text(w.x(side) + away[0], foot + away[1], str(side * (half - side)),
                    17, RUST if best else FOREST, 40, True)
    w.dot(20, 400)
    canvas.text(w.left - 28, w.top + 12, "area", 15, INK, 60)
    canvas.text(w.right + 13, w.y(0), "x", 15, INK)
    canvas.text(w.x(20), w.y(0) + 17, "20", 17, RUST, 40, True)
    c.row(528, ["40x − x²", "=", "−( x² − 40x )"], size=24, eq=270)
    c.row(592, ["A", "=", moving("−( x − 20 )²"), "+ 400"], size=27, eq=200)
    result(canvas, "400 cm²", "Sides 20 and 20:   4 × 20 = 80",
           "The square takes nothing away when x = 20.")


def both_coordinates(canvas):
    c = Moves(canvas)
    w = Window(canvas, 66, 138, (-2, 6), (-2, 17), (29, 17), every=(1, 5))
    w.curve(numbers.CROSSED[0], FOREST, 3.8)
    w.line(*numbers.CROSSED[1], colour=CHALK)
    w.name_axes()
    for x, y in ((-1, 3), (5, 15)):
        w.drop(x, y)
    w.dot(-1, 3)
    w.dot(5, 15)
    canvas.text(w.x(5) - 50, w.y(15) - 6, "( 5, 15 )", 16, RUST, 90, True)
    canvas.text(w.x(-1) + 52, w.y(3) - 1, "( − 1, 3 )", 16, RUST, 90, True)
    c.label(446, 142, "Same x, same y", 20, 220)
    one = c.row(192, ["x² − 2x", "=", moving("2x"), moving("+ 5")], size=21, x=440)
    two = c.row(284, ["x² − 2x", moving("− 2x"), moving("− 5"), "=", "0"],
                size=19, x=440, gap=.3)
    c.carry(one[2], two[1])
    c.carry(one[3], two[2])
    c.row(346, ["x² − 4x − 5", "=", "0"], size=22, x=446)
    c.row(400, ["( x − 5 )( x + 1 )", "=", "0"], size=22, x=446)
    c.row(448, ["x = 5", "or", "x = − 1"], size=22, x=446, gap=.6)
    canvas.line(52, 508, 548, 508, RULE, 2)
    canvas.text(300, 534, "Now find y. Put each x into the line, y = 2x + 5.", 19,
                CHALK, 500)
    c.row(590, ["2 × 5 + 5", "=", moving("15")], size=23, x=160)
    c.row(590, ["2 × ( − 1 ) + 5", "=", moving("3")], size=23, x=430)
    result(canvas, "( − 1, 3 )   and   ( 5, 15 )",
           "On the curve:   1 + 2 = 3   and   25 − 10 = 15",
           "x is only half of the answer.")


def pin_the_curve(canvas):
    c = Moves(canvas)
    w = Window(canvas, 72, 142, (-4, 7), (-40, 14), (24, 5.6), every=None,
               grid=None)
    for a, colour, width in ((1, FAINT, 3), (2, FAINT, 3), (3, FOREST, 4)):
        w.curve((a, -3 * a, -10 * a), colour, width)
    w.name_axes()
    w.dot(-2, 0, "− 2", (-27, -14), FOREST, 18)
    w.dot(5, 0, "5", (22, -14), FOREST, 18)
    w.dot(0, -30, "− 30", (-31, 4), RUST, 18)
    for y, words in ((180, "Many curves have"), (206, "roots − 2 and 5."),
                     (250, "Only one goes"), (276, "through the dot.")):
        canvas.text(456, y, words, 20, INK if y < 240 else RUST, 230)
    c.row(352, ["y", "=", moving("a"), "( x + 2 )( x − 5 )"], size=20, x=446,
          gap=.2)
    c.label(454, 398, "Put in x = 0 and y = − 30", 17, 230)
    canvas.line(52, 466, 548, 466, RULE, 2)
    c.row(500, ["− 30", "=", "a × 2 × ( − 5 )"], size=23, x=160)
    one = c.row(500, ["− 30", "=", moving("− 10"), "a"], size=24, x=418, gap=.25)
    two = c.row(592, [over("− 30", moving("− 10")), "=", "a"], size=23, x=306)
    c.bend(one[2].below, (one[2].x - 6, 618), two[0].bottom[0].right)
    c.label(522, 566, "Move − 10 over", 16, 130)
    c.label(522, 588, "as a division", 16, 130)
    c.row(592, ["a", "=", moving("3")], size=26, x=130)
    result(canvas, "y = 3( x + 2 )( x − 5 )", "x = 0:   3 × 2 × ( − 5 ) = − 30",
           "Roots give the brackets. One more point gives a.")


# ---- Behind the facts card ---------------------------------------------

def three_ways_in(canvas):
    """One curve. Each way of writing it gives a different point."""
    w = Window(canvas, 78, 138, (-9, 1), (-6, 24), (44, 9.4), every=None,
               grid=(1, 3))
    w.curve(numbers.SHARED, FOREST, 4)
    w.name_axes()
    w.dot(0, 21, "( 0, 21 )", (-58, -4), INK, 18)
    w.dot(-7, 0, "− 7", (27, -17), CHALK, 18)
    w.dot(-3, 0, "− 3", (-27, -17), CHALK, 18)
    w.dot(-5, -4, "( − 5, − 4 )", (0, 21), RUST, 18)
    for y, form, gives, colour in (
            (488, "( x + 7 )( x + 3 )", "roots − 7 and − 3", CHALK),
            (538, "( x + 5 )² − 4", "minimum ( − 5, − 4 )", RUST),
            (588, "x² + 10x + 21", "y-intercept ( 0, 21 )", INK)):
        canvas.text(164, y, form, 25, colour, 250, True)
        canvas.text(424, y, gives, 21, colour, 250)
    result(canvas, "What do you need to read?",
           "At x = 0, only the 21 is left.",
           "Three ways to write the same curve")


PAGES = {"three_ways_in": three_ways_in}
FRONTS = {
    "both_coordinates": (("y", "=", "x² − 2x"), ("y", "=", "2x + 5")),
}
GIVEN = {
    "photo_frame": told("A photo is 13 cm by 8 cm.",
                        "A border goes all the way round.",
                        "The total area is %d cm²." % numbers.PHOTO[1], size=31),
    "largest_area": told("Its perimeter is", "%d cm." % numbers.PERIMETER, size=46),
    "pin_the_curve": told("The roots are − 2 and 5.",
                          "It goes through ( 0, − 30 ).", size=34),
}
BACKS = {
    "photo_frame": ("The border is on both ends", photo_frame),
    "largest_area": ("A square has the most area", largest_area),
    "both_coordinates": ("Same x, then find y", both_coordinates),
    "pin_the_curve": ("Which one hits the dot?", pin_the_curve),
}
