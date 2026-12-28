"""Similar lengths teaching cards: 5 for one ladder.

Role: content · Part of: questionbank/teaching_cards · Pure

The numbers are at the top, and studio/similar_cards.py draws every side from
them. whole and leftover are one triangle, so they share CUT. The second starts
where the first ends. Marks read similar_givens.py.
"""

from .teaching_card import Card, Mark

# ---- Numbers, in cm ----------------------------------------------------

BOXES = 12, 30, 20               # the two widths, and the large height
TURNED = 17, 34, 10              # two matching sides, then the small short one
CUT = 12, 18, 11                 # AD, DB and AE. 8 and 12 are in 31 sets
CROSSING = 10, 15, 13            # AO, OD and BO


def gives(kind, *numbers):
    return (Mark(((kind,) + numbers,)),)


SIMILAR = (
    Card("there_back", "similarity.lengths", "Two similar rectangles",
         "All lengths are in cm. Find x.",
         ("%d cm … %d cm … matching side … %d cm" % BOXES,),
         marks=gives("matching", *BOXES[:2])),
    Card("angle_pair", "similarity.lengths", "Two similar triangles",
         "The marked angles are equal.\nAll lengths are in cm. Find x.",
         ("sides of %d cm and %d cm … %d cm" % TURNED,),
         marks=gives("turned", *TURNED[:2])),
    Card("whole", "similarity.lengths", "Parallel lines",
         "DE is parallel to BC. All lengths are in cm.\nFind the length of AC.",
         ("AD = %d cm, DB = %d cm and AE = %d cm" % CUT,),
         marks=gives("cut side", *CUT[:2])),
    Card("leftover", "similarity.lengths", "Parallel lines",
         "DE is parallel to BC. All lengths are in cm.\nFind the length of EC.",
         ("AD = %d cm, DB = %d cm and AE = %d cm" % CUT,),
         marks=gives("cut side", *CUT[:2])),
    Card("cross", "similarity.lengths", "Crossing lines",
         "AB is parallel to CD. AD and BC are straight.\n"
         "All lengths are in cm. Find x.",
         ("AO = %d cm, OD = %d cm and BO = %d cm" % CROSSING,),
         marks=gives("crossing", *CROSSING[:2])),
)
