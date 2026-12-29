"""Pythagoras and exact trigonometry cards.

Role: present · Part of: worksheet_studio/teaching_cards

Every number comes from teaching_cards.py. The longest side is red and the
length that carries over to a second triangle keeps its colour.
"""
from math import isqrt, sqrt

from questionbank.teaching_cards import (
    CUBOID, EXACT_LENGTH, ISOSCELES, MISSING_SIDE, TWO_POINTS)
from .card_ink import BLUE, GOLD, GREEN, INK, PAPER, RED
from .card_kit import MINT, PEACH, SKY, Moves, arrow, moving, over, result
from .shape_kit import (
    arc, area_square, closed, cuboid, join, point, right_angle,
    right_triangle, surd, surd_fraction, ticks)

PALE = "9db5bd"          # lines that are only there to place the others
FAINT = "88aec1"         # the same, on a blue front


# ---- 1. A shorter side -------------------------------------------------

def missing_side_front(c):
    known, longest = MISSING_SIDE[1:]
    right_triangle(c, 90, 442, 420, 77, ("x", "%d cm" % known,
                   "%d cm" % longest), (PAPER, PAPER, PAPER), 24, PAPER)


def missing_side(c):
    wanted, known, longest = MISSING_SIDE
    right_triangle(c, 100, 252, 420, 77, ("x", known, longest))
    c.text(300, 352, "x² = %d² − %d²" % (longest, known), 31, BLUE, bold=True)
    scale = 122 / longest
    for x, side, colour, shade in ((117, longest, RED, PEACH),
                                   (304, known, BLUE, SKY),
                                   (486, wanted, GREEN, MINT)):
        area_square(c, x, 500, side * scale, colour, shade, side * side,
                    foot=600)
    for x, sign in ((211, "−"), (407, "=")):
        c.text(x, 500, sign, 30, INK)
    result(c, "x = %d cm" % wanted,
           "%d² + %d² = %d²" % (wanted, known, longest),
           "Take the square root of %d." % wanted**2)


# ---- 2. Half of an isosceles triangle ----------------------------------

def sketch_distance_front(c):
    for y, (x, up) in zip((328, 456), TWO_POINTS):
        c.text(300, y, ("( %d, %d )" % (x, up)).replace("-", "− "), 50, GOLD,
               bold=True)


def sketch_distance(c):
    (a, b), (u, v) = TWO_POINTS
    across, up = u - a, v - b
    long = isqrt(across ** 2 + up ** 2)
    foot, unit = (166, 470), 20
    end = foot[0] + across * unit, foot[1]
    top = end[0], foot[1] - up * unit
    for start, stop, colour in ((foot, end, GREEN), (end, top, RED),
                                (foot, top, BLUE)):
        c.line(*start, *stop, colour, 4)
    right_angle(c, end, foot, top)
    for point_ in (foot, top):
        c.circle(*point_, 7, BLUE, BLUE)
    c.text(94, 482, "( − 5, 2 )", 20, INK)
    c.text(476, 144, "( 7, 18 )", 20, INK)
    c.text(286, 498, "7 − ( − 5 ) = %d" % across, 21, GREEN, 210, True)
    c.text(486, 312, "18 − 2 = %d" % up, 21, RED, 170, True)
    c.text(250, 296, "?", 32, BLUE, bold=True)
    c.text(300, 564, "%d² + %d² = %d + %d = %d" % (
        across, up, across ** 2, up ** 2, long ** 2), 25, BLUE, 540, True)
    c.text(300, 614, "%d² = %d" % (long, long ** 2), 25, BLUE, 540, True)
    result(c, "Distance = %d" % long, "Count from − 5 to 7. It's %d across." % across,
           "A quick sketch is enough. You don't need a grid.")


def half_isosceles_front(c):
    base, side = ISOSCELES
    top, left, right = (300, 206), (150, 566), (450, 566)
    closed(c, [left, top, right], PAPER)
    for x, corner in ((179, left), (421, right)):
        ticks(c, corner, top, GOLD, size=24)
        c.text(x, 376, side, 25, GOLD, bold=True)
    c.text(300, 600, base, 25, GOLD, bold=True)


def half_isosceles(c):
    base, side = ISOSCELES
    half = base // 2
    height = isqrt(side**2 - half**2)
    top, foot, left, right = (143, 148), (143, 412), (33, 412), (253, 412)
    join(c, [top, left, foot], PALE, 3)
    c.line(*top, *foot, GREEN, 3)
    c.line(*top, *right, RED, 3)
    c.line(*foot, *right, BLUE, 3)
    right_angle(c, foot, top, right)
    for x, end in ((88, left), (198, right)):
        ticks(c, foot, end, BLUE, size=15)
        c.text(x, 441, half, 18, BLUE)
    c.text(226, 272, side, 18, RED, bold=True)
    c.text(121, 293, "h", 18, GREEN, bold=True)
    arrow(c, 268, 310, 360, 310)
    right_triangle(c, 414, 412, 110, 264, ("h", half, side))
    c.text(300, 500, "Halve the base. Keep the whole sloping side.", 18, INK)
    c.text(300, 582, "h² = %d² − %d² = %d" % (side, half, height**2), 26, BLUE,
           bold=True)
    result(c, "h = %d cm" % height, "%d² + %d² = %d²" % (half, height, side),
           "%d ÷ 2 = %d cm" % (base, half))


# ---- 3. Across a cuboid ------------------------------------------------

def box(c, y, front=False, floor=True):
    along, back, up = CUBOID
    dark = PAPER if front else BLUE
    at = cuboid(c, 176, y, 180, 216, pale=FAINT if front else PALE)
    join(c, [at["A"], at["B"], at["C"], at["G"]], dark, 3)
    if floor:
        c.line(*at["A"], *at["C"], GREEN, 4)
    c.line(*at["A"], *at["G"], GOLD if front else RED, 3)
    for x, v, text in ((264, y + 23, along), (416, y - 12, back),
                       (456, y - 160, up)):
        c.text(x, v, text, 19, dark, bold=True)
    c.text(154, y + 2, "A", 19, dark)
    c.text(450, y - 279, "G", 19, dark)


def two_triangles(c):
    along, back, up = CUBOID
    floor = isqrt(along**2 + back**2)
    across = isqrt(floor**2 + up**2)
    box(c, 412)
    c.text(250, 374, floor, 18, GREEN, bold=True)
    right_triangle(c, 95, 588, 136, 102, (back, along, floor),
                   (BLUE, BLUE, GREEN))
    right_triangle(c, 415, 592, 60, 144, (up, floor, across),
                   (BLUE, GREEN, RED))
    arrow(c, 266, 548, 362, 548, GREEN)
    c.text(312, 526, "Use %d again" % floor, 14, GREEN)
    result(c, "AG = %d cm" % across, "%d² + %d² = %d = %d²" % (
        floor, up, across**2, across), "%d² + %d² = %d = %d²" % (
        along, back, floor**2, floor))


def one_line(c):
    along, back, up = CUBOID
    total = along**2 + back**2 + up**2
    box(c, 424, floor=False)
    c.text(300, 512, "Diagonal² = length² + width² + height²", 20, BLUE,
           bold=True)
    c.text(300, 584, "AG² = %d² + %d² + %d²" % CUBOID, 27, RED, bold=True)
    result(c, "AG = %d cm" % isqrt(total), "Same diagonal. Same answer.",
           "%d + %d + %d = %d" % (*(edge**2 for edge in CUBOID), total))


# ---- 4. Half of a square -----------------------------------------------

def half_square(c):
    left, right, top, foot = 72, 304, 152, 384
    closed(c, [(left, top), (right, top), (right, foot), (left, foot)], BLUE)
    c.line(left, top, right, foot, GREEN, 3)
    right_angle(c, (left, foot), (left, top), (right, foot))
    arc(c, left, top, 46, 270, 45, RED)
    arc(c, right, foot, 46, 135, 45, RED)
    c.text(105, 232, "45°", 17, RED)
    c.text(224, 354, "45°", 17, RED)
    c.text(46, 268, 1, 22, BLUE)
    c.text(188, 409, 1, 22, BLUE)
    surd(c, 222, 234, "√2", 23, GREEN)
    c.text(456, 172, "Diagonal²", 19, GREEN, bold=True)
    c.text(456, 212, "1² + 1² = 2", 19, INK)
    c.text(456, 268, "sin 45° and cos 45°", 19, RED, 220, True)
    surd_fraction(c, 456, 326, 1, "√2", 19, INK)
    c.text(456, 392, "tan 45° = 1 ÷ 1", 19, RED, 220, True)
    c.line(52, 442, 548, 442, "cbd8ce", 2)
    c.text(300, 474, "Multiply top and bottom by the same root.", 18, INK)
    for x, top_line, bottom, colour in (
            (153, 1, "√2", BLUE), (300, "√2", "√2", RED),
            (447, "√2", 2, GREEN)):
        surd_fraction(c, x, 563, top_line, bottom, 22, colour)
    c.text(227, 563, "×", 23, INK)
    c.text(374, 563, "=", 23, INK)
    c.text(262, 723, "sin 45° = cos 45° =", 26, GOLD, 330, True)
    surd_fraction(c, 430, 723, "√2", 2, 22, GOLD)
    c.text(300, 799, "tan 45° = 1", 23, PAPER)


# ---- 5. An exact length ------------------------------------------------

def slope(c, x, y, wide, front=False):
    longest, angle = EXACT_LENGTH
    dark = PAPER if front else BLUE
    high = wide * sqrt(3)                    # the angle is 60°
    closed(c, [(x, y - high), (x, y), (x + wide, y)], dark)
    right_angle(c, (x, y), (x, y - high), (x + wide, y), dark)
    arc(c, x + wide, y, wide * .27, 180 - angle, angle, dark)
    c.text(x + wide * .56, y - wide * .2, "%d°" % angle, 19 if front else 16, dark)
    c.text(x - 26, y - high / 2, "x", 25, GOLD if front else GREEN, bold=True)
    c.text(x + wide * .5 + 32, y - high / 2 - 14, longest, 25,
           GOLD if front else RED, bold=True)


def exact_length_front(c):
    slope(c, 196, 580, 220, True)


def exact_length(c):
    longest, angle = EXACT_LENGTH
    slope(c, 92, 396, 140)
    m = Moves(c, BLUE)
    one = m.row(196, ["sin %d°" % angle, "=", over("x", moving(longest_text()))],
                25, eq=446)
    two = m.row(356, [moving(longest_text()), "×", "sin %d°" % angle, "=", "x"],
                23, eq=508)
    m.bend(one[2].bottom[0].below, (500, 306), two[0].above)
    c.text(374, 286, "Move %d up" % longest, 16, RED, 120)
    c.line(52, 444, 548, 444, "cbd8ce", 2)
    c.text(300, 478, "Now put in the exact value.", 19, INK)
    c.text(236, 566, "x = %d ×" % longest, 28, BLUE, bold=True)
    surd_fraction(c, 350, 566, "√3", 2, 24, GREEN)
    c.text(300, 687, "Half of %d is %d." % (longest, longest // 2), 18, PAPER)
    surd(c, 300, 738, "x = %d√3" % (longest // 2), 34, GOLD, True)
    c.text(300, 799, "x is shorter than %d, as it should be." % longest, 20,
           PAPER)


def longest_text():
    return str(EXACT_LENGTH[0])


# ---- 6. Turning a radius. Optional -------------------------------------

def turning_radius(c):
    x, y, radius, angle = 130, 452, 290, 38
    arc(c, x, y, radius, 0, 90, BLUE, 2)
    c.line(x, y, x, y - radius, BLUE, 2)
    c.line(x, y, x + radius, y, BLUE, 2)
    u, v = point(x, y, radius, angle)
    c.line(x, y, u, v, BLUE, 3)
    c.line(x, y, u, y, GREEN, 5)
    c.line(u, y, u, v, RED, 5)
    arc(c, x, y, 55, 0, angle, BLUE, 2)
    c.text(206, 428, "θ", 19, BLUE)
    c.text(230, 342, 1, 21, BLUE)
    c.text(246, 482, "cos θ  across", 20, GREEN, bold=True)
    c.text(482, 372, "sin θ  up", 20, RED, 120, True)
    c.text(x, y - radius - 18, "90°", 17, BLUE)
    c.text(x + radius + 26, y, "0°", 17, BLUE)
    c.line(52, 514, 548, 514, "cbd8ce", 2)
    for at, words, cosine, sine in ((548, "At 0°", 1, 0), (596, "At 90°", 0, 1)):
        c.text(130, at, words, 20, BLUE, bold=True)
        c.text(300, at, "cos = %d" % cosine, 20, GREEN, bold=True)
        c.text(460, at, "sin = %d" % sine, 20, RED, bold=True)
    result(c, "tan 90° is undefined", "You cannot divide 1 by 0.",
           "tan θ = sin θ ÷ cos θ")


FRONTS = {
    "missing_side": missing_side_front,
    "sketch_distance": sketch_distance_front,
    "half_isosceles": half_isosceles_front,
    "across_cuboid": lambda c: box(c, 552, True, False),
    "half_square": ("45°",),
    "exact_length": exact_length_front,
    "turning_radius": ("0° to 90°",),
}
BACKS = {
    "missing_side": ("Subtract the squares", missing_side),
    "sketch_distance": ("Make a right-angled triangle", sketch_distance),
    "half_isosceles": ("Which length is halved?", half_isosceles),
    "across_cuboid": ("Find the floor diagonal", two_triangles),
    "half_square": ("Half a unit square", half_square),
    "exact_length": ("Move the %d across" % EXACT_LENGTH[0], exact_length),
    "turning_radius": ("Across and up", turning_radius),
}
SECOND = {"across_cuboid": ("Three edges in one line", one_line)}
