"""Trigonometry: the cards, and the facts pages behind them.

Role: present · Part of: worksheet_studio/teaching_cards

Every number comes from questionbank/trig_cards.py, and every answer is worked
out from it here. In a right-angled triangle the opposite is red, the adjacent
is green and the hypotenuse is blue. Beyond right angles, a side and the angle
that faces it share a colour. The drawings are in trig_kit.py and shape_kit.py,
and the moves are in card_kit.py.
"""
from fractions import Fraction
from math import acos, asin, atan, cos, degrees, radians, sin, sqrt, tan

from questionbank import trig_cards as trig

from .card_ink import BLUE, GOLD, GREEN, INK, PAPER, RED
from .card_kit import MINT, Moves, moving, over, question_page, result
from .shape_kit import (
    closed, cuboid, right_angle, right_triangle, surd, surd_fraction,
    ticks)
from .trig_kit import (
    beside, corner, marked_triangle, same_sine, shared_height,
    two_angles, vee)

HALF = over("1", "2")


def sine(angle):
    return sin(radians(angle))


def cosine(angle):
    return cos(radians(angle))


def tangent(angle):
    return tan(radians(angle))


def places(value):
    """To one decimal place, as the ladders give it."""
    return "%.1f" % value


# ---- Right-angled triangles --------------------------------------------

def swap_sides_front(c):
    for i in range(2):
        marked_triangle(c, 180, 362 + i * 243, 240, 155, ("P", "Q", "R"),
                        top=i, dark=True)


def swap_sides_back(c):
    for i, (labels, colours, words) in enumerate((
            (("O", "A", "H"), (RED, GREEN, BLUE), "P is opposite"),
            (("A", "O", "H"), (GREEN, RED, BLUE), "Q is opposite"))):
        foot = 316 + i * 247
        marked_triangle(c, 130, foot, 239, 165, labels, top=i, colours=colours)
        c.text(472, foot - 82, words, 20, RED, bold=True)
    result(c, "R stays the hypotenuse", "It’s always across from the right angle.",
           "Opposite and adjacent swap places.")


def pick_ratio_back(c):
    marked_triangle(c, 164, 354, 285, 210, ("p", "q", "H"))
    c.text(92, 249, "O", 24, RED, bold=True)
    c.text(307, 423, "A", 24, GREEN, bold=True)
    for i, word in enumerate(("SOH", "CAH", "TOA")):
        x = 122 + i * 178
        if word == "TOA":
            c.box(x - 70, 488, 140, 90, MINT)
        c.text(x, 533, word, 32, GREEN if word == "TOA" else BLUE, bold=True)
    result(c, "tan θ = p/q", "The hypotenuse isn’t needed.",
           "Opposite and adjacent go together in TOA.")


def length_triangle(c, x, foot, high, under, dark=False):
    labels = ((trig.LENGTH, "", "x") if under else ("x", "", trig.LENGTH))
    marked_triangle(c, x, foot, high / tangent(trig.ANGLE), high,
                    tuple(map(str, labels)), "%d°" % trig.ANGLE, dark=dark)


def length_back(under):
    """x on the top moves one number. x underneath moves twice."""
    ratio, number = "sin %d°" % trig.ANGLE, str(trig.LENGTH)
    top, bottom = (number, "x") if under else ("x", number)

    def draw(c):
        length_triangle(c, 88, 292, 144, under)
        c.text(433, 177, "SOH", 27, GREEN, bold=True)
        m = Moves(c)
        m.row(254, [ratio, "=", over("O", "H")], 20, x=433)
        one = m.row(386, [ratio, "=", over(top, moving(bottom))], 23, eq=306)
        two = m.row(507, [moving(bottom), "×", moving(ratio) if under else ratio,
                          "=", top], 23, eq=386)
        m.bend(one[2].bottom[0].below, (356, 466), two[0].above)
        if under:
            last = m.row(590, ["x", "=", over(number, moving(ratio))], 19, eq=404)
            m.drop(two[2], last[2].bottom[0])
        else:
            m.row(590, ["x", "=", number, "×", ratio], 23)
        value = (trig.LENGTH / sine(trig.ANGLE) if under
                 else trig.LENGTH * sine(trig.ANGLE))
        result(c, "x = %s to 1 d.p." % places(value), "Is x %s than %s?" % (
            "longer" if under else "shorter", number),
               "The hypotenuse is the longest side.")
    return draw


def tan_triangle(c, x, foot, wide, dark=False):
    marked_triangle(c, x, foot, wide, wide * trig.OPPOSITE / trig.ADJACENT,
                    (str(trig.OPPOSITE), str(trig.ADJACENT), ""), dark=dark)


def inverse_tan_back(c):
    top, bottom = trig.OPPOSITE, trig.ADJACENT
    value = "%g" % (top / bottom)
    tan_triangle(c, 160, 325, 280)
    m = Moves(c)
    m.row(455, ["tan θ", "=", over(str(top), str(bottom)), "=", value], 25)
    c.text(300, 575, "θ = tan⁻¹(%s)" % value, 29, GREEN, bold=True)
    result(c, "θ = %s° to 1 d.p." % places(degrees(atan(top / bottom))),
           "%d is less than %d, so θ is below 45°." % (top, bottom),
           "Use inverse tan in degree mode.")


# ---- The sine rule -----------------------------------------------------

LEFT, RIGHT = trig.PAIRS
OTHER = degrees(asin(trig.TWO_SIDES[1] * sine(RIGHT) / trig.TWO_SIDES[0]))


def pair_front(labels, words, left=LEFT):
    def draw(c):
        two_angles(c, left, RIGHT, 575, 420, labels, words, dark=True, size=24)
    return draw


def two_places_back(c):
    """BC swings from C like a gate, and meets the line below twice."""
    angle, short, long = trig.TWO_PLACES
    unit, a = 22, (92, 392)
    across, up = (long * turn(radians(angle)) for turn in (cos, sin))
    reach = sqrt(short ** 2 - up ** 2)
    top = a[0] + across * unit, a[1] - up * unit
    near, far = (a[0] + (across + way * reach) * unit for way in (-1, 1))
    c.line(*a, 556, a[1], INK, 2.5)
    c.line(*a, *top, INK, 3)
    c.loose([(top[0] + short * unit * cos(radians(turn)),
              top[1] - short * unit * sin(radians(turn)))
             for turn in range(-145, -34, 3)], "9db3ad", 2)
    for x, colour, side in ((near, RED, -20), (far, GREEN, 22)):
        c.line(*top, x, a[1], colour, 4)
        c.circle(x, a[1], 6, colour, colour)
        c.text(x, a[1] + 24, "B", 22, colour, bold=True)
        c.text((x + top[0]) / 2 + side, (a[1] + top[1]) / 2 + (
            26 if side < 0 else -6), short, 22, colour, bold=True)
    c.text(a[0] - 6, a[1] + 24, "A", 22, INK, bold=True)
    c.text(top[0], top[1] - 22, "C", 22, INK, bold=True)
    c.text((a[0] + top[0]) / 2 - 24, (a[1] + top[1]) / 2 - 14, long, 22, INK)
    corner(c, a, 0, angle, 44, degrees_of(angle), INK, 17)
    c.text(300, 456, "BC can swing. It meets the line in two places.", 18, INK, 520)
    value = long * sin(radians(angle)) / short
    first = round(degrees(asin(value)), 1)
    c.text(300, 508, "sin(B) = %d × sin(%d°) ÷ %d = %.3f" % (
        long, angle, short, value), 21, BLUE, 540)
    c.text(150, 562, "B = %.1f°" % first, 26, GREEN, 250, True)
    c.text(424, 562, "B = 180° − %.1f° = %.1f°" % (first, 180 - first), 20, RED,
           310, True)
    c.text(300, 614, "Your calculator only gives you the first one.", 18, INK, 520)
    result(c, "%.1f° or %.1f°" % (first, 180 - first),
           "%d + %.1f is less than 180, so both of them fit." % (
               angle, 180 - first), "The two angles at B add up to 180°.")


def two_places_front(c):
    angle, short, long = trig.TWO_PLACES
    for y, words in ((284, "Angle A = %d°" % angle), (370, "AC = %d cm" % long),
                     (456, "BC = %d cm" % short)):
        c.text(300, y, words, 38, GOLD, bold=True)


def degrees_of(angle):
    return "%d°" % angle


def opposite_pairs_back(c):
    two_angles(c, LEFT, RIGHT, 355, 300, ("p", "q"),
               (degrees_of(LEFT), degrees_of(RIGHT)))
    for x, colour, letter, angle in ((165, GREEN, "p", LEFT),
                                     (435, RED, "q", RIGHT)):
        c.text(x, 428, "%s goes with %d°" % (letter, angle), 20, colour,
               bold=True)
        c.fraction(202 if letter == "p" else 398, 545, letter,
                   "sin %d°" % angle, 25, colour, 104)
    c.text(300, 545, "=", 25, INK)
    result(c, "Match opposite pairs", "The matching side never touches its angle.",
           "Each fraction belongs to one pair.")


def lift_out(c, unknown, factor, top, bottom):
    """unknown/factor = top/bottom, then factor moves up to the other side."""
    m = Moves(c)
    one = m.row(425, [over(unknown, moving(factor)), "=", over(top, bottom)], 22)
    two = m.row(570, [unknown, "=", moving(factor), "×", over(top, bottom)], 22)
    m.bend(one[0].bottom[0].below, (one[0].x - 6, 528), two[2].above)


def sine_side_back(c):
    two_angles(c, LEFT, RIGHT, 326, 285, (str(trig.SIDE), "x"),
               (degrees_of(LEFT), degrees_of(RIGHT)))
    lift_out(c, "x", "sin %d°" % RIGHT, str(trig.SIDE), "sin %d°" % LEFT)
    result(c, "x = %s cm to 1 d.p." % places(
        trig.SIDE * sine(RIGHT) / sine(LEFT)),
           "The larger angle faces the longer side.",
           "Move the whole sine factor up.")


def sine_angle_back(c):
    known, side = trig.TWO_SIDES
    two_angles(c, OTHER, RIGHT, 326, 300, (str(side), str(known)),
               ("x", degrees_of(RIGHT)))
    lift_out(c, "sin x", str(side), "sin %d°" % RIGHT, str(known))
    result(c, "x = %s° to 1 d.p." % places(OTHER),
           "%d is shorter than %d, so x is below %d°." % (side, known, RIGHT),
           "Use inverse sine in degree mode.")


# ---- The cosine rule and area ------------------------------------------

LONG, SHORT = trig.ARMS
WIDE = degrees(acos(Fraction(LONG ** 2 + SHORT ** 2 - trig.ACROSS ** 2,
                             2 * LONG * SHORT)))


def arms_front(labels, words, angle=trig.OPENING, foot=510, scale=23):
    def draw(c):
        vee(c, angle, trig.ARMS, labels, words, foot, scale, dark=True, size=24)
    return draw


def two_arms_back(c):
    vee(c, trig.OPENING, trig.ARMS, ("b", "c", "a"), "A", 345, 21)
    c.text(300, 462, "b and c meet at A.", 26, GREEN)
    c.text(300, 552, "a sits across from A.", 26, RED)
    result(c, "a² = b² + c² − 2bc cos A", "If A is 90°, the last term is zero.",
           "Two arms and the angle between them")


def across_side_back(c):
    angle = trig.OPENING
    squares, term = LONG ** 2 + SHORT ** 2, 2 * LONG * SHORT * cosine(angle)
    left = round(squares - term)
    vee(c, angle, trig.ARMS, map(str, (LONG, SHORT, "x")), degrees_of(angle), 322,
        20)
    c.text(300, 430, "x² = %d² + %d² − 2 × %d × %d × cos %d°" % (
        LONG, SHORT, LONG, SHORT, angle), 21, BLUE)
    c.text(300, 507, "x² = %d − %d = %d" % (squares, round(term), left), 23, GREEN)
    c.text(258, 586, "x =", 25, RED, bold=True)
    surd(c, 332, 586, "√%d" % left, 25, RED, True)
    result(c, "x = %s cm to 1 d.p." % places(sqrt(left)),
           "It lies between %d − %d and %d + %d." % (LONG, SHORT, LONG, SHORT),
           "%d is the square of the length." % left)


def across_angle_back(c):
    vee(c, WIDE, trig.ARMS, map(str, trig.ARMS + (trig.ACROSS,)), "x", 322, 19)
    m = Moves(c)
    m.row(450, ["cos x", "=", over("%d² + %d² − %d²" % (LONG, SHORT, trig.ACROSS),
                                   "2 × %d × %d" % (LONG, SHORT))], 22)
    m.row(577, ["cos x", "=", over(
        "−%d" % (trig.ACROSS ** 2 - LONG ** 2 - SHORT ** 2),
        str(2 * LONG * SHORT))], 22)
    result(c, "x = %s° to 1 d.p." % places(WIDE),
           "Negative cosine means an obtuse angle.",
           "Use inverse cosine in degree mode.")


def vee_height_back(c):
    angle = trig.OPENING
    vee(c, angle, trig.ARMS, (str(LONG), str(SHORT), ""), degrees_of(angle), 338,
        21, height="h")
    c.text(300, 450, "h = %d × sin %d°" % (SHORT, angle), 24, RED, bold=True)
    Moves(c).row(561, ["Area", "=", HALF, "×", str(LONG), "×", str(SHORT), "×",
                       "sin %d°" % angle], 22, gap=.34)
    result(c, "%s cm² to 1 d.p." % places(LONG * SHORT * sine(angle) / 2),
           "It must be less than half of %d × %d." % (LONG, SHORT),
           "Use the angle between the two sides.")


def twins(c, foot, scale, gap, dark=False):
    """One above the other, on the same scale and with the same base."""
    for i, angle in enumerate(trig.TWINS):
        # There is no room for 150° inside, so it goes below the corner.
        wide = angle > 90
        a, *_ = vee(c, angle, trig.ARMS, (str(LONG), str(SHORT), ""),
                    "" if wide else degrees_of(angle),
                    foot + i * gap, scale, dark=dark, size=21, mark=26,
                    height="" if dark else str(trig.TWIN_HEIGHT),
                    colours=(GREEN, RED, GREEN))
        if wide:
            c.text(a[0], a[1] + 24, degrees_of(angle), 17,
                   PAPER if dark else GREEN, bold=True)


def twin_heights_back(c):
    twins(c, 231, 18, 157)
    one, two = trig.TWINS
    c.text(300, 474, "%d sin %d° = %d sin %d° = %d" % (
        SHORT, one, SHORT, two, trig.TWIN_HEIGHT), 23, RED, bold=True)
    Moves(c).row(570, ["Area", "=", HALF, "×", str(LONG), "×",
                       str(trig.TWIN_HEIGHT)], 23, gap=.34)
    result(c, "Both areas are %d cm²" % trig.TWIN_AREA,
           "The second height falls outside the triangle.",
           "Same base. Same perpendicular height.")


def keep_half_back(c):
    angle, area = trig.TWINS[0], str(trig.TWIN_AREA)
    factor = "%g" % (LONG / 4)
    vee(c, angle, trig.ARMS, (str(LONG), "x", ""), degrees_of(angle), 242, 22)
    m = Moves(c)
    m.row(361, [HALF, "×", str(LONG), "×", "x", "×", "sin %d°" % angle, "=",
                area], 21, gap=.34)
    one = m.row(466, [moving(factor), "x", "=", area], 25, eq=288)
    two = m.row(578, ["x", "=", over(area, moving(factor))], 22, eq=384)
    m.drop(one[0], two[2].bottom[0])
    result(c, "x = %g cm" % (trig.TWIN_AREA / (LONG / 4)),
           "Check   half of %d × %d × 0.5 is %s." % (LONG, SHORT, area),
           "Move the whole factor underneath.")


# ---- Connected triangles -----------------------------------------------

def height_picture(c, foot, high, height="", dark=False):
    base, longest, angle = trig.SHARED
    return shared_height(c, base, longest, angle, foot, high, (
        str(base), str(longest), "x", degrees_of(angle)), height, dark=dark)


def pass_height_back(c):
    base, longest, angle = trig.SHARED
    height = trig.HEIGHT
    height_picture(c, 360, 217, "h")
    c.text(300, 442, "h² = %d² − %d² = %d" % (longest, base, height ** 2), 22, BLUE)
    c.text(300, 505, "h = %d" % height, 24, RED, bold=True)
    Moves(c).row(582, ["tan %d°" % angle, "=", over("x", str(height))], 22)
    value = height * tangent(angle)
    result(c, "x = %s cm to 1 d.p." % places(value),
           "%d° is less than 45°, so x is less than %d." % (angle, height),
           "x = %d × tan %d°" % (height, angle))


def isosceles(c, foot, high, dark=False):
    ink = PAPER if dark else BLUE
    half = high * tangent(trig.APEX / 2)
    left, right, top = (300 - half, foot), (300 + half, foot), (300, foot - high)
    closed(c, [left, right, top], ink)
    for end in (left, right):
        ticks(c, top, end, ink)
        beside(c, top, end, str(trig.EQUAL), (300, foot), ink, 22, 14)
    return left, right, top


def halve_apex_front(c):
    left, right, top = isosceles(c, 580, 330, True)
    corner(c, top, -90 - trig.APEX / 2, trig.APEX, 48, degrees_of(trig.APEX),
           PAPER, 19)
    c.text(300, 616, "x", 24, PAPER, bold=True)


def halve_apex_back(c):
    half = trig.APEX // 2
    foot = (300, 362)
    left, right, top = isosceles(c, foot[1], 222)
    c.line(*top, *foot, RED, 3)
    right_angle(c, foot, right, top, RED)
    corner(c, top, -90, half, 46, degrees_of(half), RED, 16)
    c.text((foot[0] + right[0]) / 2, foot[1] + 28, "x/2", 21, GREEN, bold=True)
    Moves(c).row(471, [over("x", "2"), "=", str(trig.EQUAL), "×",
                       "sin %d°" % half], 23)
    c.text(300, 578, "x = 2 × %d × sin %d°" % (trig.EQUAL, half), 24, GREEN,
           bold=True)
    result(c, "x = %s cm to 1 d.p." % places(2 * trig.EQUAL * sine(half)),
           "Use the full calculator value before doubling.",
           "Both halves have equal bases.")


def box(c, x, foot, size, dark=False):
    """The cuboid, drawn to scale along and up. Its depth goes back at a slant."""
    ink = PAPER if dark else BLUE
    along, back, up = trig.BOX
    at = cuboid(c, x, foot, along * size, up * size,
                (back * size * .62, -back * size * .4), ink)
    for letter, dx, dy in (("A", -18, 12), ("C", 21, 3), ("G", 21, -7)):
        c.text(at[letter][0] + dx, at[letter][1] + dy, letter, 20, ink, bold=True)
    c.text((at["A"][0] + at["B"][0]) / 2, foot + 24, str(along), 20, ink, bold=True)
    beside(c, at["B"], at["C"], str(back), at["D"], ink, 20)
    beside(c, at["C"], at["G"], str(up), at["D"], ink, 20)
    c.line(*at["A"], *at["G"], GOLD if dark else GREEN, 4)
    return at


def floor_angle_back(c):
    along, back, up = trig.BOX
    at = box(c, 146, 367, 12.3)
    c.line(*at["A"], *at["C"], RED, 4)
    c.text(300, 442, "AC² = %d² + %d² = %d" % (along, back, trig.FLOOR ** 2), 22,
           RED)
    marked_triangle(c, 118, 594, 160, 160 * up / trig.FLOOR,
                    (str(up), str(trig.FLOOR), ""), size=18,
                    colours=(BLUE, RED, GREEN))
    Moves(c).row(545, ["tan θ", "=", over(str(up), str(trig.FLOOR))], 24, x=440)
    result(c, "Angle CAG = %s° to 1 d.p." % places(
        degrees(atan(up / trig.FLOOR))),
           "The diagonal AC lies flat on the floor.",
           "Use inverse tan with the height and the floor diagonal.")


# ---- Facts pages -------------------------------------------------------

def soh_cah_toa(c):
    marked_triangle(c, 153, 352, 275, 202, ("O", "A", "H"), size=24)
    m = Moves(c)
    for i, (word, name, top, bottom) in enumerate((
            ("SOH", "sin", "O", "H"), ("CAH", "cos", "A", "H"),
            ("TOA", "tan", "O", "A"))):
        x = 114 + 186 * i
        c.text(x, 463, word, 25, BLUE, bold=True)
        m.row(555, [name + " θ", "=", over(top, bottom)], 22, x=x)
    result(c, "Pick the two sides you need", "H is across from the right angle.",
           "O is opposite θ. A touches θ and is not H.")


def where_is_x(c):
    ratio, number = "sin %d°" % trig.ANGLE, str(trig.LENGTH)
    m = Moves(c)
    for i, (words, top, bottom) in enumerate((("On top", "x", number),
                                              ("Underneath", number, "x"))):
        x = 157 + 286 * i
        c.text(x, 167, words, 24, GREEN, bold=True)
        m.row(273, [ratio, "=", over(top, bottom)], 23, x=x)
        m.row(417, [bottom, "×", ratio, "=", top], 21, x=x)
        m.row(553, ["x", "=", over(number, ratio)] if i else
              ["x", "=", number, "×", ratio], 21, x=x)
    c.line(300, 150, 300, 618, "b9d3c9", 2)
    value = trig.LENGTH * sine(trig.ANGLE), trig.LENGTH / sine(trig.ANGLE)
    result(c, "%s     or     %s" % tuple(map(places, value)),
           "Check which side must be longest.",
           "Same angle. Same number. Different positions.")


def both_angles(c):
    """Suppose sin x is a half. A third angle has to fit as well."""
    angle = 30
    fits, blocks = 24, 48
    assert 180 - angle + fits < 180 < 180 - angle + blocks
    c.text(300, 145, "Suppose sin x = 0.5.", 24, GREEN, bold=True)
    same_sine(c, 300, 385, 172, angle)
    c.text(300, 437, "Same height. Same sine.", 22, RED, bold=True)
    c.text(300, 512, "With another angle of %d°   both fit." % fits, 20, GREEN)
    c.text(300, 584, "With another angle of %d°   only %d° fits." % (
        blocks, angle), 20, BLUE)
    result(c, "Check x and 180° − x", "At 90° the two answers are the same.",
           "The angles must leave room for a third.")


def width_of_v(c):
    for i, (angle, sign) in enumerate(((60, "<"), (90, "="), (120, ">"))):
        foot = 247 + 165 * i
        vee(c, angle, (12, 8.6), ("", "", ""), "", foot, 11.6, x=255, mark=24)
        c.text(83, foot - 40, degrees_of(angle), 22, BLUE, bold=True)
        c.text(468, foot - 44, "a² %s b² + c²" % sign, 22, RED, bold=True)
    result(c, "Wider V, longer side across", "At 90° you get Pythagoras.",
           "Keep the two arms b and c fixed.")


def same_vee(c):
    vee(c, trig.OPENING, trig.ARMS, ("a", "b", "c"), "C", 322, 20)
    c.text(300, 412, "Side across", 20, RED, bold=True)
    c.text(300, 458, "c² = a² + b² − 2ab cos C", 25, BLUE, bold=True)
    c.text(300, 526, "Area", 20, GREEN, bold=True)
    Moves(c).row(587, [HALF, "×", "a", "×", "b", "×", "sin C"], 22, gap=.34)
    result(c, "Side uses cos. Area uses sin.", "At 90° the area is half of a × b.",
           "Both use the angle between the arms.")


def first_triangle(c):
    height_picture(c, 355, 212, "h")
    for y, colour, one, two in (
            (451, BLUE, "Left", "Two lengths → Pythagoras"),
            (520, RED, "Middle", "Pass the height across"),
            (589, GREEN, "Right", "Angle and length → tangent")):
        c.text(114, y, one, 21, colour, bold=True)
        c.text(372, y, two, 21, colour)
    result(c, "Keep the full value of h", "Round only the final answer.",
           "One side can play two different roles.")


def two_to_remember(c):
    """Half of an equilateral triangle, then half of a square."""
    right_triangle(c, 103, 378, 122, 122 * sqrt(3), ("", "1", "2"),
                   (GREEN, BLUE, RED), 22)
    surd(c, 63, 275, "√3", 22, GREEN, True)
    right_triangle(c, 347, 378, 172, 172, ("1", "1", ""), (GREEN, BLUE, RED), 22)
    surd(c, 461, 271, "√2", 22, RED, True)
    for at, start, sweep in (((225, 378), 120, 60), ((103, 378 - 122 * sqrt(3)),
                             -90, 30), ((519, 378), 135, 45),
                             ((347, 206), -90, 45)):
        corner(c, at, start, sweep, 27, degrees_of(sweep), INK, 16)
    c.text(300, 480, "Half an equilateral triangle. Half a square.", 21, BLUE)
    c.text(300, 566, "Use Pythagoras for the missing sides.", 21, GREEN)
    result(c, "Label the angles before the sides", "The longest side is opposite "
           "90°.", "In the first triangle the shortest side faces 30°.")


# As the ladder first finds them. Two of them have another form, just below.
EXACT = (("sin", GREEN, ("0", "1/2", "1/√2", "√3/2", "1")),
         ("cos", RED, ("1", "√3/2", "1/√2", "1/2", "0")),
         ("tan", BLUE, ("0", "1/√3", "1", "√3", "undefined")))
SAME = (("1/√2", "√2/2"), ("1/√3", "√3/3"))


def exact_table(c):
    for i, angle in enumerate((0, 30, 45, 60, 90)):
        c.text(148 + i * 94, 157, degrees_of(angle), 20, BLUE, bold=True)
    for i, (name, colour, row) in enumerate(EXACT):
        y = 236 + i * 107
        c.text(58, y, name, 22, colour, bold=True)
        for j, value in enumerate(row):
            x = 148 + j * 94
            top, slash, bottom = value.partition("/")
            if slash:
                surd_fraction(c, x, y, top, bottom, 21, colour)
            elif "√" in value:
                surd(c, x, y, value, 23, colour)
            else:
                c.text(x, y, value, 23, colour, 80)
    c.line(38, 512, 562, 512, "b9d3c9", 2)
    for x, pair in zip((165, 435), SAME):
        for side, value in zip((-52, 52), pair):
            surd_fraction(c, x + side, 580, *value.split("/"), 21, INK)
        c.text(x, 580, "=", 23, INK)
    result(c, "tan θ = sin θ ÷ cos θ", "cos 90° = 0, so tan 90° is undefined.",
           "Read the sine row backwards to get cosine.")


# ---- Which goes where --------------------------------------------------

FRONTS = {
    "swap_sides": swap_sides_front,
    "pick_ratio": lambda c: marked_triangle(
        c, 122, 545, 365, 274, ("p", "q", ""), size=25, dark=True),
    "length_top": lambda c: length_triangle(c, 122, 545, 266, False, True),
    "length_under": lambda c: length_triangle(c, 122, 545, 266, True, True),
    "inverse_tan": lambda c: tan_triangle(c, 118, 535, 372, True),
    "opposite_pairs": pair_front(("p", "q"), (degrees_of(LEFT),
                                              degrees_of(RIGHT))),
    "sine_side": pair_front((str(trig.SIDE), "x"), (degrees_of(LEFT),
                                                    degrees_of(RIGHT))),
    "two_places": two_places_front,
    "sine_angle": pair_front((str(trig.TWO_SIDES[1]), str(trig.TWO_SIDES[0])),
                             ("x", degrees_of(RIGHT)), OTHER),
    "two_arms": arms_front(("b", "c", "a"), "A"),
    "across_side": arms_front((str(LONG), str(SHORT), "x"),
                              degrees_of(trig.OPENING)),
    "across_angle": arms_front(tuple(map(str, trig.ARMS + (trig.ACROSS,))), "x",
                               WIDE, 520, 21),
    "vee_height": arms_front((str(LONG), str(SHORT), ""),
                             degrees_of(trig.OPENING)),
    "twin_heights": lambda c: twins(c, 312, 20, 226, True),
    "keep_half": arms_front((str(LONG), "x", ""), degrees_of(trig.TWINS[0]),
                            trig.TWINS[0], 470, 25),
    "pass_height": lambda c: height_picture(c, 575, 345, dark=True),
    "halve_apex": halve_apex_front,
    "floor_angle": lambda c: box(c, 90, 580, 18, True),
}
BACKS = {
    "swap_sides": ("Move the angle. Swap the labels.", swap_sides_back),
    "pick_ratio": ("Which two sides have you got?", pick_ratio_back),
    "length_top": ("Move the %d up" % trig.LENGTH, length_back(False)),
    "length_under": ("Move x up first", length_back(True)),
    "inverse_tan": ("Go back from the ratio", inverse_tan_back),
    "opposite_pairs": ("Look across the triangle", opposite_pairs_back),
    "sine_side": ("Put the sides on top", sine_side_back),
    "two_places": ("Two triangles fit", two_places_back),
    "sine_angle": ("Put the sines on top", sine_angle_back),
    "two_arms": ("Find the two arms", two_arms_back),
    "across_side": ("Remember the square root", across_side_back),
    "across_angle": ("Subtract the square of the side across", across_angle_back),
    "vee_height": ("Where is the height?", vee_height_back),
    "twin_heights": ("The height stays the same", twin_heights_back),
    "keep_half": ("Keep the half", keep_half_back),
    "pass_height": ("Use the same height twice", pass_height_back),
    "halve_apex": ("Find half the base, then double", halve_apex_back),
    "floor_angle": ("Find the shadow on the floor", floor_angle_back),
}
SECOND = {}
PAGES = {
    "soh_cah_toa": soh_cah_toa, "where_is_x": where_is_x,
    "both_angles": both_angles, "width_of_v": width_of_v, "same_vee": same_vee,
    "first_triangle": first_triangle, "two_to_remember": two_to_remember,
    "exact_table": exact_table,
}


def front(canvas, card):
    question_page(canvas, card, FRONTS[card.key])
