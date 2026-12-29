"""Angles and Bearings teaching cards: 17 for five ladders.

Role: content · Part of: questionbank/teaching_cards · Pure

The numbers are at the top, and studio/angle_cards.py and bearing_cards.py
draw every ray and arc from them. families and inside are one drawing with a
different angle asked for, so they share PARALLEL. Marks read the angle that is
given, and which one is wanted, from the drawing itself: angle_givens.py.
"""

from .teaching_card import Card, Mark

# ---- Numbers, in degrees -----------------------------------------------

ON_A_LINE = 49, 64               # one each side of the angle to find
CROSSING = 33                    # 57 is across from x in 54 sets
PARALLEL = 31                    # 60 is found this way in 95
TRACKS = 53, 72
APEX = 100                       # 72 is in 82
FAR = 43, 66
BEND = 34, 39
TOP = 51, 68
DIAGONAL = 36                    # 37 is in 33
MATCHING = (3, 6), (4, -15)      # 3x + 6 and 4x - 15, so x is 21
TOGETHER = (2, 6), (3, 24)       # 2x + 6 and 3x + 24, so x is 30
WEST = 61                        # 36 is in 46
RETURN = 59
CORNER = 52, 126                 # A to B, then B to C
BOAT = 16, 60                    # km, and its bearing

PARALLEL_FORMS = tuple("geometry.angles." + kind for kind in (
    "parallel_find", "parallel_reason", "parallel_review"))
ALTERNATE = PARALLEL_FORMS + ("geometry.angles.alternate",)
INSIDE = PARALLEL_FORMS + ("geometry.angles.co_interior",)


def in_x(times, more):
    return "%dx %s %d" % (times, "-" if more < 0 else "+", abs(more))


def pair(expressions):
    """Two angles in x, whichever is named first."""
    one, two = (in_x(*part) for part in expressions)
    return ("%s and %s" % (one, two), "%s and %s" % (two, one)), (
        Mark((("expressions",) + tuple(sorted((one, two))),)),)


def gives(kind, *numbers, forms=()):
    return Mark(((kind,) + numbers,), forms)


FOUNDATIONS = (
    Card("one_total", "angles.foundations", "Three angles", "Find x.",
         ("%d° and %d° … straight line" % ON_A_LINE,),
         marks=(gives("on a line", *ON_A_LINE),)),
    Card("across", "angles.foundations", "Two straight lines",
         "Find x. Give a reason.",
         ("crossing is %d°. Find the opposite" % CROSSING,),
         marks=(gives("opposite", CROSSING),),
         near=(("beside", CROSSING),)),
)

PARALLEL_LINES = (
    Card("families", "angles.parallel", "Parallel lines",
         "Find x and the other six angles.",
         ("transversal … U1 = %d°" % PARALLEL,),
         marks=(gives("every angle", PARALLEL),
                gives("alternate", PARALLEL, forms=ALTERNATE)),
         near=(("alternate", PARALLEL), ("corresponding", PARALLEL))),
    Card("inside", "angles.parallel", "Parallel lines",
         "Find x. Give a reason.",
         ("Co-interior angles are x and %d°" % PARALLEL,),
         marks=(gives("co-interior", PARALLEL, forms=INSIDE),),
         near=(("co-interior", PARALLEL),)),
    Card("two_tracks", "angles.parallel", "Two crossing lines",
         "Find x and y.\nAre they equal?",
         ("base angles %d° and %d°" % TRACKS,),
         marks=(gives("two crossing lines", *TRACKS),)),
    Card("sum_first", "angles.parallel", "Parallel lines",
         "Find x and both marked angles.", pair(TOGETHER)[0],
         marks=pair(TOGETHER)[1]),
)

TRIANGLES = (
    Card("share_base", "angles.triangles", "Isosceles triangle", "Find x.",
         ("apex angle %d°" % APEX, "apex angle A = %d°" % APEX),
         marks=(gives("apex", APEX),)),
    Card("outside", "angles.triangles", "An extended side", "Find x.",
         ("remote … %d° and %d°" % FAR,), marks=(gives("far angles", *FAR),)),
)

CONNECTED_ANGLES = (
    Card("top_line", "angles.connected", "Between two lines",
         "Find all three angles below the top line.\nGive reasons.",
         ("base angles %d° and %d°" % TOP,),
         marks=(gives("triangle between", *TOP),)),
    Card("bend", "angles.connected", "Between parallel lines",
         "Find x. Give reasons.", ("bend … %d° and %d°" % BEND,),
         marks=(gives("bend", *BEND),)),
    Card("half_diagonals", "angles.connected", "A rectangle",
         "The diagonals meet at O.\nFind x. Give reasons.",
         ("rectangle … angle BAC = %d°" % DIAGONAL,),
         marks=(gives("rectangle diagonals", DIAGONAL),)),
    Card("equate", "angles.connected", "Two straight lines",
         "Find x and both marked angles.", pair(MATCHING)[0],
         marks=pair(MATCHING)[1]),
)

BEARINGS = (
    Card("stand_here", "bearings.full", "Where are you?",
         "Where do you draw north?",
         ("bearing of the boat from the lighthouse",)),
    Card("long_turn", "bearings.full", "A journey",
         "What is the bearing of B from A?", ("%d° west of north" % WEST,),
         marks=(gives("west of north", WEST),)),
    Card("return_trip", "bearings.full", "The return journey",
         "What is the bearing of A from B?",
         ("bearing of %03d° from A" % RETURN,
          "bearing of B from A is %03d°" % RETURN),
         marks=(gives("bearing", RETURN),),
         near=(("bearing", RETURN + 180),)),
    Card("journey_corner", "bearings.full", "Two journeys",
         "Find angle ABC, marked x.",
         ("bearing of %03d° … bearing of %03d°" % CORNER,),
         marks=(gives("two legs", *CORNER),)),
    Card("components", "bearings.full", "A boat journey",
         "How far east and how far north?\nGive distances to the nearest 0.1 km.",
         ("%d km on a bearing of %03d°" % BOAT,),
         marks=(gives("one leg", *BOAT),)),
)

ANGLES = (FOUNDATIONS + PARALLEL_LINES + TRIANGLES + CONNECTED_ANGLES + BEARINGS)
