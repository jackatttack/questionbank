"""Perimeter teaching cards: 6 for one ladder.

Role: content · Part of: questionbank/teaching_cards · Pure

The numbers are at the top, and studio/perimeter_cards.py draws every edge from
them, at its real size. A length such as (2, 3) is 2x + 3. semi and joined have
the same half circle on them. Marks read perimeter_givens.py.
"""

from .perimeter_givens import written
from .teaching_card import Card, Mark

# ---- Numbers, in cm. (2, 3) is 2x + 3 ----------------------------------

BOX = (2, 3), (1, 2), 64                 # its sides and perimeter, so x is 9
STEP = (2, 1), (1, 3)                    # all of the width, and the top part
STEP_X = 9                               # only for how long to draw it
CUT_OUT = (7, 9, 7), 13, 82              # along the top, height and perimeter
EQUAL = ((2, -1), 9), ((1, 6), 12)       # so x is 10, and both are 56
RADIUS = 3                               # 3x. A radius of x is in every set
JOINED = 11, 40, 9                       # the straight side, then 40 + 9π


def side(length):
    return written(*length)


def gives(kind, *labels):
    return (Mark(((kind,) + labels,)),)


PERIMETER = (
    Card("actual_width", "perimeter.linear", "A rectangle",
         "The perimeter is %d cm. Lengths are in cm.\n"
         "Find the width across the top." % BOX[2],
         ("%s by %s … perimeter" % (side(BOX[0]), side(BOX[1])),),
         marks=gives("rectangle", *sorted((side(BOX[0]), side(BOX[1]))))),
    Card("whole_bracket", "perimeter.linear", "A missing side",
         "Every corner is a right angle.\nFind the missing length in terms of x.",
         ("(%s) - (%s)" % (side(STEP[0]), side(STEP[1])),),
         marks=gives("corner", side(STEP[0]), side(STEP[1]))),
    Card("notch", "perimeter.linear", "A cut-out",
         "The perimeter is %d cm. Lengths are in cm.\n"
         "Every corner is a right angle. Find x." % CUT_OUT[2],
         ("%d by %d … depth x" % (sum(CUT_OUT[0]), CUT_OUT[1]),),
         marks=gives("cut-out", str(sum(CUT_OUT[0])), str(CUT_OUT[1]), "x")),
    Card("equal_edges", "perimeter.linear", "Two rectangles",
         "The perimeters are equal. Lengths are in cm.\n"
         "Find x and the perimeter.",
         ("%s by %d … %s by %d" % (side(EQUAL[0][0]), EQUAL[0][1],
                                   side(EQUAL[1][0]), EQUAL[1][1]),),
         marks=gives("equal", *sorted(tuple(sorted((side(wide), str(high))))
                                      for wide, high in EQUAL))),
    Card("semi", "perimeter.linear", "A semicircle",
         "The radius is %dx cm.\nFind the perimeter in terms of x." % RADIUS,
         ("semicircle … radius %dx" % RADIUS,),
         marks=gives("half circle", "%dx" % RADIUS)),
    Card("joined", "perimeter.linear", "A rounded end",
         "The perimeter is %d + %dπ cm. Lengths are in cm.\nFind x." % JOINED[1:],
         ("rounded end … radius %dx … %d cm" % (RADIUS, JOINED[0]),),
         marks=gives("rounded end", str(JOINED[0]), "%dx" % RADIUS)),
)
