"""Core Geometry teaching cards: Pythagoras, polygons, sectors, similarity and exact trig.

Role: content · Part of: questionbank/teaching_cards · Pure
"""
from fractions import Fraction

from .teaching_card import Card, Mark


# The angle at the centre. The drawing, its sum and the clash check all start
# from this one number. It is even, so that half of it is whole.
CENTRE_ANGLE = 164
RIM_ANGLE = CENTRE_ANGLE // 2
CENTRE_FORMS = ("geometry.circles.circle_centre",
                "geometry.circles.circle_claim")

# The other examples. Each drawing is made from its line here.
SQUARES = (30, 40, 50)       # drawn as 3, 4 and 5 small squares of 10 cm
POLYGON = 11                 # sides. See the note on its card
SECTOR = (108, 10)           # angle and radius
SCALE = 6                    # times as long
MISSING_SIDE = (11, 60, 61)  # the first is the one to find
ISOSCELES = (50, 65)         # the base, and each equal side
CUBOID = (20, 15, 60)        # along, back and up
TWO_POINTS = (-5, 2), (7, 18)            # 12 across and 16 up, so 20
VOLUME_EDGES = (5, 6)        # so the volumes are 125 and 216
PARTS = (5, 7)               # the top triangle's base, and the whole one's
METRES = "3.2"
REGULAR = 36                 # sides, so one full turn has 36 equal turns
INSIDE = 172                 # degrees
ARC_BACK = (80, 9)           # angle and radius. The angle is what to find
SEGMENT = (30, 12)           # angle and radius
# The longest side, and an angle of 60°. 14 or an equilateral triangle with
# sides of 14 is in 19 sets out of every 100. See teaching_plans.APPROVED.
EXACT_LENGTH = (14, 60)


def pi_times(number):
    return "π" if number == 1 else "%dπ" % number


SECTOR_AREA = SECTOR[1] ** 2 * SECTOR[0] // 360      # both in terms of π
SECTOR_ARC = 2 * SECTOR[1] * SECTOR[0] // 360


def interior_sum(sides):
    return (sides - 2) * 180


GEOMETRY_CORE = (
    Card("squares", "pythagoras.full", "Right-angled triangles",
         "These are the two shorter sides.\nHow long is the third side?",
         ("%d² + %d²" % SQUARES[:2], "sides %d, %d and %d" % SQUARES),
         marks=(Mark((("shorter sides",) + SQUARES[:2],)),),
         near=(("right triangle",) + SQUARES,)),
    # Its key is from when it was a hexagon. Keys never change. 11 sides is
    # the only polygon that Set A leaves alone and no set asks for the sum of.
    Card("hexagon", "angles.polygons", "Interior angles",
         "What do the interior angles add up to?",
         ("sum of the interior angles of a %d-sided polygon" % POLYGON,
          "sum to %d°" % interior_sum(POLYGON)),
         marks=(Mark((("polygon", POLYGON),), (
             "geometry.angles.poly_sum", "geometry.angles.poly_irregular",
             "geometry.angles.poly_reg_int")),),
         near=(("polygon", POLYGON),),
         backwards=("geometry.angles.poly_sides_sum",
                    "Stage 14 gives a total and asks how many sides. It uses "
                    "every polygon that can be drawn, so no other choice "
                    "avoids it.")),
    Card("centre", "circle.theorems", "Circle theorems",
         "O is the centre. Find angle ACB.",
         ("angle AOB is %d°" % CENTRE_ANGLE,
          "angle ACB is %d°" % RIM_ANGLE),
         marks=(Mark((("angle at centre", "%d°" % CENTRE_ANGLE),), CENTRE_FORMS),
                Mark((("angle on circle", "%d°" % RIM_ANGLE),), CENTRE_FORMS)),
         near=(("angle", "%d°" % CENTRE_ANGLE), ("angle", "%d°" % RIM_ANGLE))),
    Card("sector", "area.circles", "Sectors",
         "Find the exact area and arc length.",
         tuple("%s and an %s" % (given, size) for given in
               ("radius of %d cm" % SECTOR[1], "angle of %d°" % SECTOR[0])
               for size in ("arc of %s cm" % pi_times(SECTOR_ARC),
                            "area of %s cm²" % pi_times(SECTOR_AREA))),
         marks=(Mark((("sector",) + SECTOR,)),
                Mark((("sector angle", SECTOR[0]),),
                     ("geometry.circle_area.fraction",))),
         near=(("sector angle", SECTOR[0]),)),
    Card("scale", "similarity.volumes", "Similar shapes",
         "All lengths are made %d times as long. What\nhappens to surface area and volume?" % SCALE,
         ("multiplied by %d" % SCALE, "scale factor %d" % SCALE,
          "%d times as long" % SCALE),
         marks=(Mark((("length scale", SCALE),)),),
         near=(("length scale", SCALE),)),
    Card("exact", "trigonometry.exact", "Exact trig values",
         "Find both values without a calculator.",
         ("sin(30°)", "sin(60°)", "sin(θ) = 1/2", "sin(θ) = √3/2"),
         marks=(Mark((("blank row", "sin(θ)"),)),),
         recall="These two values are facts to remember, so the ladder asks "
                "for them again on purpose. The card comes after the student "
                "has worked them out."),
    Card("missing_side", "pythagoras.full", "Right-angled triangles",
         "Find the missing length.\nGive your answer in centimetres.",
         ("%d² − %d²" % MISSING_SIDE[:0:-1],
          "sides %d, %d and %d" % MISSING_SIDE),
         marks=(Mark((("right triangle",) + MISSING_SIDE,)),)),
    Card("half_isosceles", "pythagoras.full", "Isosceles triangles",
         "Find the height of this triangle.\nAll lengths are in centimetres.",
         ("%d² − %d²" % (ISOSCELES[1], ISOSCELES[0] // 2),),
         marks=(Mark((("right triangle", ISOSCELES[0] // 2, 60,
                       ISOSCELES[1]),)),)),
    Card("sketch_distance", "pythagoras.full", "Two points",
         "How far apart are they?",
         ("(−5, 2) and (7, 18)", "(-5, 2) and (7, 18)"),
         marks=(Mark((("right triangle", 12, 16, 20),),
                     ("geometry.pythagoras.distance",)),)),
    Card("across_cuboid", "pythagoras.full", "Across a cuboid",
         "Find the distance from A to G.\nAll lengths are in centimetres.",
         ("%d² + %d² + %d²" % CUBOID,), 2,
         marks=(Mark((("cuboid",) + tuple(sorted(CUBOID)),)),),
         near=(("right triangle", 15, 20, 25),)),
    Card("back_to_length", "similarity.volumes", "Similar solids",
         "Find the ratio of their surface areas.\nGive the smaller one first.",
         tuple("%d : %d" % (a**power, b**power) for power in (3, 2)
               for a, b in (VOLUME_EDGES, VOLUME_EDGES[::-1])), 2,
         marks=(Mark((("length scale", Fraction(*VOLUME_EDGES[::-1])),)),
                Mark((("length scale", Fraction(*VOLUME_EDGES)),)))),
    Card("top_triangle", "similarity.volumes", "Similar triangles",
         "The horizontal lines are parallel.\nWhat fraction of the whole triangle is shaded?",
         ("%d : %d" % PARTS, "%d : %d" % PARTS[::-1]),
         marks=(Mark((("length scale", Fraction(*PARTS[::-1])),)),
                Mark((("length scale", Fraction(*PARTS)),)))),
    Card("square_units", "similarity.volumes", "Changing units",
         "Write the area in cm².\nWrite the volume in cm³.",
         ("%s m²" % METRES, "%s m³" % METRES, "32,000 cm²", "32000 cm²",
          "3,200,000 cm³", "3200000 cm³")),
    Card("regular_turn", "angles.polygons", "Regular polygons",
         "Find one exterior angle\nand one interior angle.",
         ("exterior angle of 10°", "interior angle of 170°"),
         marks=(Mark((("polygon", REGULAR),)),)),
    Card("sides_from_inside", "angles.polygons", "Regular polygons",
         "How many sides does this polygon have?",
         ("interior angle of %d°" % INSIDE,
          "exterior angle of %d°" % (180 - INSIDE)),
         marks=(Mark((("polygon", 360 // (180 - INSIDE)),)),)),
    Card("shared_side", "angles.polygons", "Sharing a side",
         "A square and a regular pentagon share a side.\nFind the angle marked x.",
         ("square and a regular pentagon", "regular pentagon and a square"),
         marks=(Mark((("polygon", 4), ("polygon", 5)),
                     ("geometry.angles.poly_gap",)),)),
    # The other way round, 80° and 4π cm to the radius, is reported by near.
    Card("arc_backwards", "area.circles", "Circles and sectors",
         "Find the angle at the centre.\nGive your answer in degrees.",
         ("radius of %d cm and an arc of %s cm" % (
             ARC_BACK[1], pi_times(2 * ARC_BACK[1] * ARC_BACK[0] // 360)),),
         near=(("sector",) + ARC_BACK, ("arc and angle", 4, ARC_BACK[0]))),
    Card("segment", "area.circles", "Circle segments",
         "Find the exact area of the shaded segment.\nBoth radii are %d cm." % SEGMENT[1],
         ("angle of %d° and a radius of %d cm" % SEGMENT,
          "radius of %d cm and an angle of %d°" % SEGMENT[::-1]),
         marks=(Mark((("segment",) + SEGMENT,)), Mark((("sector",) + SEGMENT,)))),
    Card("half_square", "trigonometry.exact", "Exact values",
         "Find sin 45°, cos 45° and tan 45°\nwithout a calculator.",
         ("sin(45°)", "cos(45°)", "tan(45°)", "denominator of 1/√2"),
         recall="These three values are facts to remember, so the ladder asks "
                "for them again on purpose. The card comes after the student "
                "has worked them out."),
    Card("exact_length", "trigonometry.exact", "Exact lengths",
         "Find x exactly.\nGive your answer as a surd.",
         ("equilateral triangle has sides of %d cm" % EXACT_LENGTH[0],),
         marks=(Mark((("hypotenuse",) + EXACT_LENGTH,)),)),
    Card("turning_radius", "trigonometry.exact", "Turning a radius",
         "What happens to sine and cosine?\nWhy is tan 90° undefined?",
         ("tan(90°)",),
         recall="tan 90° has no value, and there is no other angle to use "
                "instead. The card comes straight after the student finds it."),
)