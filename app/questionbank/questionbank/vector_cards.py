"""Vector teaching cards: 8 for one ladder.

Role: content · Part of: questionbank/teaching_cards · Pure

The numbers are at the top, and studio/vector_cards.py draws every arrow from
them. join and turn_b share two arrows, and part and past share a ratio. A
vector letter is bold here, as it is in the ladder. The pen writes it underlined.
"""

from fractions import Fraction

from .teaching_card import Card, Mark

# ---- Numbers -----------------------------------------------------------

COLUMNS = (5, 1), (2, 3)         # a and b
AROUND = 3, 2                    # OA is 3a and OB is 2b. a and b are in every set
PARTS = 5, 2                     # AP : PB, and then AB : BC. 4 : 1 is in 61
SAME = 5, 3                      # OM : MA and ON : NB. 3 : 2 is in 141
STRAIGHT = Fraction(4, 7), Fraction(3, 7)    # OP. 3/5 and 2/5 are in 111
CROSSING = 3, 2                  # ON : NB. 1 : 3 is in Set A


def gives(kind, *numbers):
    return (Mark(((kind,) + numbers,)),)


def in_words(a, b):
    """The two columns as a question writes them, whichever is first."""
    one, two = ("[%d, %d]" % pair for pair in (a, b))
    return "%s … %s" % (one, two)


VECTORS = (
    Card("join", "vector.full", "Two vectors",
         "Find the column vector for 𝐚 + 𝐛.",
         (in_words(*COLUMNS) + " … 𝐚 + 𝐛",),
         marks=gives("columns", *sorted(COLUMNS))),
    Card("turn_b", "vector.full", "Two vectors",
         "Find the column vector for 𝐚 − 𝐛.",
         (in_words(*COLUMNS) + " … 𝐚 - 𝐛",),
         marks=gives("columns", *sorted(COLUMNS))),
    Card("via_o", "vector.full", "Three points",
         "Write the vector from A to B\nin terms of 𝐚 and 𝐛.",
         ("OA⃗ = %d𝐚 and OB⃗ = %d𝐛" % AROUND,),
         marks=gives("between", *("%d%s" % pair for pair in zip(AROUND, "ab")))),
    Card("part", "vector.full", "A point on AB",
         "Write the vector from O to P\nin terms of 𝐚 and 𝐛.",
         ("AP : PB = %d : %d … OP⃗" % PARTS,), marks=gives("divided", *PARTS)),
    Card("past", "vector.full", "A point past B",
         "Write the vector from O to C\nin terms of 𝐚 and 𝐛.",
         ("AB : BC = %d : %d … OC⃗" % PARTS,), marks=gives("beyond", *PARTS)),
    Card("multiple", "vector.full", "Two lines",
         "Prove that MN is parallel to AB.",
         ("OM : MA = %d : %d … parallel" % SAME,),
         marks=gives("same fraction", Fraction(SAME[0], sum(SAME)))),
    Card("shared", "vector.full", "Three points",
         "Prove that A, P and B are on\none straight line.",
         ("OP⃗ = %s𝐚 + %s𝐛" % STRAIGHT,), marks=gives("on the line", *STRAIGHT)),
    Card("crossing", "vector.full", "Where two lines cross",
         "Find the ratio OX : XM.",
         ("midpoint of AB … ON : NB = %d : %d" % CROSSING,),
         marks=gives("crossing", Fraction(1, 2),
                     Fraction(CROSSING[0], sum(CROSSING)))),
)
