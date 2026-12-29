"""Straight line cards: large graphs, with the numbers read off them.

Role: present · Part of: worksheet_studio/teaching_cards

The gradient always comes first. A point is then put into y = mx + c, and c is
found by making moves. Rust steps go across, then up. Mint is what stays.
"""
from fractions import Fraction

from .card_ink import GOLD, INK, PAPER
from .card_kit import (
    CHALK, FOREST, MINT, RULE, RUST, Moves, Plane, moving, over, result,
    staying)


def shade(canvas, plane, corners, colour=MINT):
    """A right-angled triangle at the origin, filled in one movement."""
    (wide, high), points = corners, []
    rows = int(plane.y(0) - plane.y(high)) // 2
    for i in range(rows + 1):
        y = plane.y(0) - 2 * i
        end = plane.x(0) + (plane.x(wide) - plane.x(0)) * (1 - i / rows)
        ends = [(plane.x(0), y), (end, y)]
        points += ends if i % 2 else ends[::-1]
    canvas.path(points, colour, 3)


# ---- Equations ---------------------------------------------------------

def gradient(canvas):
    c = Moves(canvas)
    p = Plane(canvas, 100, 122, (-5, 5), (-1, 8), 40)
    p.line(Fraction(3, 4), 4)
    p.steps((-4, 1), (4, 7), "", "6 up", size=20)
    canvas.text(p.x(2), p.y(1) + 17, "8 across", 20, RUST, 120)
    for x, y in ((-4, 1), (4, 7)):
        p.point(x, y)
    canvas.text(p.x(-4) - 24, p.y(1) - 24, "(− 4, 1)", 15, INK, 80)
    canvas.text(p.x(4) - 22, p.y(7) - 22, "(4, 7)", 15, INK, 80)
    c.row(566, ["gradient", "=", over(moving("6 up"), staying("8 across")),
                "=", over("3", "4")], size=23)
    result(canvas, "m = 3/4", "4 across and 3 up gives 3/4 too.",
           "Gradient is up ÷ across, going left to right.")


STEEP = dict(xs=(-1, 3), ys=(-4, 8))
STEEP_ENDS = (0, -3), (2, 7)


def how_steep_front(canvas):
    p = Plane(canvas, 146, 186, unit=(77, 34), ink=PAPER, rule="3f6d62", **STEEP)
    p.line(5, -3, GOLD, 4)
    for x, y in STEEP_ENDS:
        p.point(x, y, GOLD)


def how_steep(canvas):
    c = Moves(canvas)
    p = Plane(canvas, 176, 122, unit=(62, 32), **STEEP)
    p.line(5, -3)
    p.steps(*STEEP_ENDS, "", "10 up", size=20)
    canvas.text(p.x(1), p.y(-3) + 17, "2 across", 20, RUST, 120)
    for x, y in STEEP_ENDS:
        p.point(x, y)
    c.row(576, ["gradient", "=", over(moving("10 up"), staying("2 across")),
                "=", "5"], size=25)
    result(canvas, "Gradient = 5", "It goes up 5 for every 1 across.",
           "Pick two points. Then it's up ÷ across.")


GRAPH = dict(xs=(-2, 3), ys=(-5, 9), unit=(52, 29))


def read_line_front(canvas):
    p = Plane(canvas, 170, 206, ink=PAPER, rule="3f6d62", **GRAPH)
    p.line(5, -2, GOLD, 4)


def read_line(canvas):
    c = Moves(canvas)
    p = Plane(canvas, 66, 124, **GRAPH)
    p.line(5, -2)
    p.steps((0, -2), (1, 3), "", "5 up", size=17)
    canvas.text(p.x(0) + 46, p.y(-2) + 17, "1 across", 17, RUST, 90)
    p.point(0, -2, FOREST)
    p.point(1, 3)
    canvas.box(382, 180, 166, 122, "fbe5ce")
    canvas.text(465, 212, "5 up for each", 18, RUST, 150)
    canvas.text(465, 236, "1 across", 18, RUST, 150)
    canvas.text(465, 274, "m = 5", 26, RUST, 150, True)
    canvas.box(382, 356, 166, 122, MINT)
    canvas.text(465, 388, "crosses the", 18, FOREST, 150)
    canvas.text(465, 412, "y-axis at − 2", 18, FOREST, 150)
    canvas.text(465, 450, "c = − 2", 26, FOREST, 150, True)
    c.row(592, ["y", "=", moving("5"), "x", staying("− 2")], size=34, gap=.2)
    result(canvas, "y = 5x − 2", "x = 2:   5 × 2 − 2 = 8,   and (2, 8) is on it",
           "y = mx + c:   m is how steep,   c is where it starts")


def two_points(canvas):
    c = Moves(canvas)
    p = Plane(canvas, 60, 122, (-1, 6), (-1, 15), (34, 18), (2, 5))
    p.line(5, -7)
    p.steps((2, 3), (4, 13), "", "10 up", size=16)
    canvas.text(p.x(3) + 14, p.y(3) + 16, "2 across", 16, RUST, 90)
    p.point(2, 3, name="(2, 3)", away=(-34, -6), size=15)
    p.point(4, 13, name="(4, 13)", away=(-38, -8), size=15)
    c.label(452, 150, "1.  Find m", 20, 200)
    c.row(236, ["m", "=", over(moving("10"), staying("2")), "=", "5"],
          size=24, x=452)
    c.label(452, 320, "2.  Put a point in", 20, 200)
    canvas.text(452, 356, "(2, 3):  x = 2,  y = 3", 18, INK, 200)
    canvas.line(52, 432, 548, 432, RULE, 2)
    c.row(466, ["y", "=", "5x", "+ c"], size=24, eq=230)
    one = c.row(520, ["3", "=", moving("5 × 2"), "+ c"], size=24, eq=230)
    two = c.row(610, ["3", moving("− 10"), "=", "c"], size=24, eq=230)
    c.carry(one[2], two[1])
    c.label(424, 562, "Move 10 over", 16, 140)
    c.row(610, ["c", "=", "− 7"], size=24, x=452)
    result(canvas, "y = 5x − 7", "The other point:   5 × 4 − 7 = 13",
           "Gradient first. Then either point finds c.")


def make_y(canvas):
    c = Moves(canvas)
    one = c.row(168, [moving("5x"), "+ 2y", "=", "14"], size=30, eq=300)
    two = c.row(284, [moving("2"), "y", "=", "14", moving("− 5x")], size=30,
                eq=250, gap=.24)
    c.carry(one[0], two[4])
    c.label(150, 226, "Move 5x over", 16, 150)
    three = c.row(434, ["y", "=", over(["14", "− 5x"], moving("2"))], size=30,
                  eq=284)
    c.drop(two[0], three[2].bottom[0])
    c.label(92, 400, "Move 2 over", 16, 130)
    c.label(92, 424, "as a division", 16, 130)
    c.label(504, 424, "2 goes under", 16, 150)
    c.label(504, 448, "both terms", 16, 150)
    c.row(580, ["y", "=", "7", moving("− 5/2"), "x"], size=34, eq=250,
          gap=.3)
    result(canvas, "m = − 5/2     c = 7", "x = 2:   10 + 2y = 14, so y = 2.   − 5 + 7 = 2",
           "Get y on its own, then read m and c.")


def parallel(canvas):
    c = Moves(canvas)
    p = Plane(canvas, 60, 122, (-5, 6), (-9, 11), (24, 15), (4, 10))
    p.line(3, 7)
    p.line(3, -7, RUST)
    p.point(4, 5)
    canvas.text(p.x(4) + 32, p.y(5) + 4, "(4, 5)", 14, RUST, 60)
    c.row(166, ["y", "=", staying("3"), "x + 7"], size=26, x=452, gap=.22)
    c.row(276, ["y", "=", staying("3"), "x", moving("+ c")], size=26, x=452,
          gap=.22)
    c.label(452, 222, "Same steepness", 17, 190)
    c.label(452, 330, "A new place to cross", 17, 190)
    canvas.line(52, 442, 548, 442, RULE, 2)
    canvas.text(120, 482, "Put (4, 5) in", 17, RUST, 140)
    one = c.row(482, ["5", "=", moving("3 × 4"), "+ c"], size=25, eq=280)
    two = c.row(584, ["5", moving("− 12"), "=", "c"], size=25, eq=280)
    c.carry(one[2], two[1])
    c.label(470, 534, "Move 12 over", 16, 140)
    c.row(584, ["c", "=", "− 7"], size=25, x=470)
    result(canvas, "y = 3x − 7", "x = 4:   3 × 4 − 7 = 5",
           "Parallel lines have the same m.")


# ---- Perpendicular lines -----------------------------------------------

def quarter_turn(canvas):
    c = Moves(canvas)
    p = Plane(canvas, 96, 122, (-5, 8), (-3, 8), 31, words=False)
    p.line(Fraction(4, 7), 0)
    p.line(Fraction(-7, 4), 0, RUST)
    p.steps((0, 0), (7, 4), "7", "4", CHALK, 22)
    canvas.line(p.x(0), p.y(0), p.x(0), p.y(7), RUST, 3)
    canvas.line(p.x(0), p.y(7), p.x(-4), p.y(7), RUST, 3)
    canvas.text(p.x(0) + 15, p.y(4.5), "7", 22, RUST)
    canvas.text(p.x(-2), p.y(7) - 16, "4", 22, RUST)
    p.corner((0, 0), (7, 4), (-4, 7))
    c.bend((p.x(5), p.y(4.4)), (p.x(3.6), p.y(7)), (p.x(.8), p.y(7)),
           INK, 2.4)
    canvas.text(p.x(6), p.y(6.4), "quarter turn", 16, INK, 120)
    row = c.row(558, [over(staying("4"), staying("7"))], size=27, x=128)
    two = c.row(558, [over(moving("7"), moving("4"))], size=27, x=300)
    three = c.row(558, ["−", over(moving("7"), moving("4"))], size=27, x=468)
    for a, b, words in ((row[0], two[0], "flip it"),
                        (two[0], three[0], "change the sign")):
        x, y = a.right[0] + 6, 558
        canvas.line(x, y, b.left[0] - 6, y, RUST, 3)
        for dy in (-8, 8):
            canvas.line(b.left[0] - 6, y, b.left[0] - 18, y + dy, RUST, 3)
        c.label((x + b.left[0]) / 2, y - 22, words, 14, 110)
    result(canvas, "m = − 7/4", "4/7 × − 7/4 = − 1",
           "Across and up swap over. One of them changes sign.")


def bisector(canvas):
    c = Moves(canvas)
    p = Plane(canvas, 52, 122, (0, 8), (0, 7), 38)
    canvas.line(p.x(1), p.y(1), p.x(7), p.y(5), CHALK, 3.6)
    p.line(Fraction(-3, 2), 9, RUST)
    p.point(1, 1, CHALK, "A", (-14, -12))
    p.point(7, 5, CHALK, "B", (14, -12))
    p.point(4, 3, RUST, "M", (0, 24))
    p.corner((4, 3), (7, 5), (2, 6))
    c.label(464, 146, "Halfway", 17, 180)
    canvas.text(464, 178, "M is (4, 3)", 23, FOREST, 180, True)
    canvas.text(464, 226, "A to B: 6 across, 4 up", 15, CHALK, 180)
    c.row(272, [over("4", "6"), "=", over("2", "3")], size=19, x=464)
    c.label(464, 317, "Flip it, change the sign", 15, 180)
    c.row(379, ["m", "=", "−", over(moving("3"), moving("2"))], size=19, x=464,
          gap=.3)
    canvas.line(52, 430, 548, 430, RULE, 2)
    c.label(112, 474, "Put M in", 17, 120)
    one = c.row(474, ["3", "=", moving("− 3/2 × 4"), "+ c"], size=24, eq=226)
    c.label(112, 530, "Move − 6 over", 16, 130)
    two = c.row(590, ["3", moving("+ 6"), "=", "c"], size=24, eq=296)
    c.carry(one[2], two[1])
    c.row(590, ["c", "=", "9"], size=24, x=470)
    result(canvas, "y = − 3/2 x + 9", "x = 4:   − 6 + 9 = 3",
           "Middle, turned gradient, then c.")


def meet(canvas):
    c = Moves(canvas)
    p = Plane(canvas, 60, 124, (-2, 5), (-4, 11), (34, 24), (1, 2))
    p.line(5, -3)
    p.line(1, 5, FOREST)
    p.point(2, 7)
    c.label(p.x(3.8), p.y(5.2), "same x,", 15, 90)
    c.label(p.x(3.8), p.y(4.3), "same y", 15, 90)
    canvas.text(p.x(4), p.y(10.4), "y = 5x − 3", 14, CHALK, 90)
    canvas.text(p.x(3.95), p.y(7.5), "y = x + 5", 14, FOREST, 90)
    x = 436
    c.label(x, 146, "Both equal y, so", 17, 200)
    one = c.row(194, ["5x", moving("− 3"), "=", moving("x"), "+ 5"], size=22,
                x=x)
    two = c.row(306, ["5x", moving("− x"), "=", "5", moving("+ 3")], size=22,
                x=x)
    c.carry(one[1], two[4])
    c.carry(one[3], two[1])
    c.label(x, 356, "Two moves at once", 16, 200)
    three = c.row(410, [moving("4"), "x", "=", "8"], size=24, eq=x - 34,
                  gap=.22)
    four = c.row(536, ["x", "=", over("8", moving("4")), "=", "2"], size=24,
                 eq=x)
    c.drop(three[0], four[2].bottom[0])
    canvas.text(166, 540, "Then y = 2 + 5 = 7", 21, FOREST, 230, True)
    result(canvas, "They meet at (2, 7)", "5 × 2 − 3 = 7,   and 2 + 5 = 7",
           "Where lines cross, one x gives the same y on both.")


def axes(canvas):
    c = Moves(canvas)
    p = Plane(canvas, 80, 126, (-1, 11), (-1, 7), 37, words=False)
    shade(canvas, p, (10, 6))
    canvas.line(p.x(0), p.y(0), p.x(10), p.y(0), INK, 2.2)
    canvas.line(p.x(0), p.y(0), p.x(0), p.y(6), INK, 2.2)
    p.line(Fraction(-3, 5), 6)
    p.point(10, 0)
    p.point(0, 6, FOREST)
    canvas.text(p.x(10) - 4, p.y(0) + 24, "(10, 0)", 17, RUST, 90)
    canvas.text(p.x(0) + 40, p.y(6) - 12, "(0, 6)", 17, FOREST, 90)
    canvas.text(p.x(3.1), p.y(1.9), "10 × 6 ÷ 2", 21, FOREST, 200, True)
    for x, word, given, first, second, tile in (
            (160, "On the x-axis, y = 0", "3x + 5 × 0 = 30", "3x", "x = 10", moving),
            (440, "On the y-axis, x = 0", "3 × 0 + 5y = 30", "5y", "y = 6", staying)):
        canvas.text(x, 464, word, 18, RUST if tile is moving else FOREST, 240)
        c.maths(x, 504, given, 22, 240)
        c.maths(x, 544, first + " = 30", 22, 200)
        c.row(596, [tile(second)], size=26, x=x)
    canvas.line(300, 446, 300, 628, RULE, 2)
    result(canvas, "(10, 0)   (0, 6)   area 30", "3 × 10 = 30   and   5 × 6 = 30",
           "On an axis, the other letter is 0.")


FRONTS = {
    "gradient": (("( − 4, 1 )",), ("( 4, 7 )",)),
    "two_points": (("( 2, 3 )",), ("( 4, 13 )",)),
    "make_y": (("5x", "+ 2y", "=", "14"),),
    "parallel": (("y", "=", "3x + 7"),),
    "quarter_turn": (("gradient", over("4", "7")),),
    "bisector": (("A ( 1, 1 )",), ("B ( 7, 5 )",)),
    "meet": (("y", "=", "5x − 3"), ("y", "=", "x + 5")),
    "axes": (("3x", "+ 5y", "=", "30"),),
}
GIVEN = {"how_steep": how_steep_front, "read_line": read_line_front}
BACKS = {
    "how_steep": ("How far up for each 1 across?", how_steep),
    "gradient": ("How far up for how far across?", gradient),
    "read_line": ("Read it off the graph", read_line),
    "two_points": ("Find m, then find c", two_points),
    "make_y": ("Get y on its own", make_y),
    "parallel": ("What stays? What changes?", parallel),
    "quarter_turn": ("Turn the triangle", quarter_turn),
    "bisector": ("Middle, turn, then c", bisector),
    "meet": ("The same y at the same x", meet),
    "axes": ("Put 0 in for the other letter", axes),
}
