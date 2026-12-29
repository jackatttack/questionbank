"""The Trigonometry teaching cards, and the numbers behind them.

Role: contracts · Part of: questionbank/teaching_cards · Pure

The numbers are here once, for the cards, the facts pages and the checks.
Some are linked on purpose:

    37° and 19     x on the top of the fraction, then underneath
    8 and 17       the same two arms for a side, an angle, an area, a turned
                   triangle and a missing side
    13 over 20     an angle in a flat triangle, then the angle in a cuboid

Change one number and look at every card that shares it. How a card is
described: teaching_card.py. What a mark can hold: trig_givens.py.
"""

from fractions import Fraction
from math import isqrt

from .teaching_card import Card, Mark

# ---- Numbers (editable) ------------------------------------------------

ANGLE, LENGTH = 37, 19               # sin 37° = x/19, then sin 37° = 19/x
OPPOSITE, ADJACENT = 13, 20          # tan θ = 13/20
PAIRS = (42, 68)                     # two angles of a triangle, in degrees
SIDE = 11                            # opposite the first of them, in cm
TWO_SIDES = (14, 9)                  # 14 is opposite 68°, and 9 is not
ARMS = (17, 8)                       # along the bottom, then the other, in cm
OPENING = 60                         # degrees between them
TWO_PLACES = (40, 9, 12)             # angle A, then BC, then AC. BC can swing
ACROSS = 22                          # the third side, for finding an angle
TWINS = (30, 150)                    # two openings with the same height
SHARED = (16, 34, 32)                # a base, its longest side, and the angle
#                                      at the top of the other triangle
APEX, EQUAL = 54, 17                 # an isosceles triangle
BOX = (16, 12, 13)                   # along, back and up. All in cm


# ---- What follows from them --------------------------------------------

HEIGHT = isqrt(SHARED[1] ** 2 - SHARED[0] ** 2)       # both triangles share it
FLOOR = isqrt(BOX[0] ** 2 + BOX[1] ** 2)              # corner to corner
TWIN_HEIGHT = ARMS[1] // 2                            # sin 30° is a half
TWIN_AREA = ARMS[0] * TWIN_HEIGHT // 2
assert HEIGHT ** 2 + SHARED[0] ** 2 == SHARED[1] ** 2
assert FLOOR ** 2 == BOX[0] ** 2 + BOX[1] ** 2
assert Fraction(BOX[2], FLOOR) == Fraction(OPPOSITE, ADJACENT)
assert 4 * TWIN_AREA == ARMS[0] * ARMS[1]


def arms(angle):
    return Mark((("arms", angle) + tuple(sorted(ARMS)),))


RIGHT, SINE, COSINE, AREA, CONNECTED = (
    "trigonometry." + name for name in (
        "right", "sine", "cosine", "area", "connected"))
ONE_PLACE = "Give your answer to one decimal place."

TRIGONOMETRY = (
    Card("swap_sides", RIGHT, "Two marked angles",
         "Which side is opposite θ each time?\nWhich side stays the "
         "hypotenuse?", ("Label P, Q and R",)),
    Card("pick_ratio", RIGHT, "Choosing a ratio",
         "Which ratio connects p and q?\nWrite the equation.",
         ("connects p and q",)),
    Card("length_top", RIGHT, "Find the length", "Find x to one decimal place.",
         ("sin(37°) = x/19",),
         marks=(Mark((("ratio", "sin", ANGLE, "x", LENGTH),)),)),
    Card("length_under", RIGHT, "Find the length",
         "Find x to one decimal place.", ("sin(37°) = 19/x",),
         marks=(Mark((("ratio", "sin", ANGLE, LENGTH, "x"),)),)),
    Card("inverse_tan", RIGHT, "Find the angle", "Find θ to one decimal place.",
         ("tan(θ) = 13/20", "tan(θ) = 0.65"),
         marks=(Mark((("inverse", "tan", Fraction(OPPOSITE, ADJACENT)),)),)),

    Card("opposite_pairs", SINE, "Opposite pairs",
         "Which angle goes with p?\nWhich goes with q?",
         ("p/sin(42°) = q/sin(68°)",)),
    Card("sine_side", SINE, "The sine rule",
         "Find x in centimetres.\n" + ONE_PLACE, ("x/sin(68°) = 11/sin(42°)",),
         marks=(Mark((("two angles and a side", PAIRS[0], SIDE, PAIRS[1]),)),)),
    Card("sine_angle", SINE, "The sine rule",
         "Find angle x. Lengths are in cm.\n" + ONE_PLACE,
         ("sin(x)/9 = sin(68°)/14",),
         marks=(Mark((("two sides and an angle", PAIRS[1]) + TWO_SIDES,)),)),
    Card("two_places", SINE, "Two sides and an angle",
         "Find every possible size of angle B.\n" + ONE_PLACE,
         ("angle A = 40°, AC = 12 cm and BC = 9 cm",),
         marks=(Mark((("two sides and an angle",) + TWO_PLACES,)),)),

    Card("two_arms", COSINE, "The cosine rule",
         "Write a formula for a².\nUse the letters shown.",
         ("Write a formula for a²",)),
    Card("across_side", COSINE, "The cosine rule",
         "Find x in centimetres.\n" + ONE_PLACE,
         ("17² + 8² − 2 × 17 × 8 × cos(60°)",), marks=(arms(OPENING),)),
    Card("across_angle", COSINE, "The cosine rule",
         "Find angle x. Lengths are in cm.\n" + ONE_PLACE,
         ("(17² + 8² − 22²)/(2 × 17 × 8)",),
         marks=(Mark((("three sides",) + tuple(sorted(ARMS + (ACROSS,))),)),)),

    Card("vee_height", AREA, "Area of a triangle",
         "Find the area in square centimetres.\n" + ONE_PLACE,
         ("17 × 8 × sin(60°)",), marks=(arms(OPENING),)),
    Card("twin_heights", AREA, "Two triangles",
         "Both have sides of 17 cm and 8 cm.\nWhich has the greater area?",
         ("17 × 8 × sin(30°)",), marks=tuple(map(arms, TWINS))),
    Card("keep_half", AREA, "A missing side",
         "The area is %d cm².\nFind x in centimetres." % TWIN_AREA,
         ("34 = ½ × 17 × x",),
         marks=(Mark((("area and arm", TWIN_AREA, ARMS[0], TWINS[0]),)),)),

    Card("pass_height", CONNECTED, "Two triangles",
         "Lengths are in cm. Find x.\n" + ONE_PLACE, ("h² = 34² − 16²",),
         marks=(Mark((("two sides and an angle", 90, SHARED[1], SHARED[0]),)),)),
    Card("halve_apex", CONNECTED, "An isosceles triangle",
         "Find the base x in centimetres.\n" + ONE_PLACE, ("17 × sin(27°)",),
         marks=(Mark((("arms", APEX, EQUAL, EQUAL),)),)),
    Card("floor_angle", CONNECTED, "Across a cuboid",
         "Find the angle between AG and the floor.\nAll lengths are in cm. "
         "Give the angle to 1 d.p.", ("tan(CAG) = 13/20",),
         marks=(Mark((("cuboid",) + tuple(sorted(BOX)),)),)),
)
