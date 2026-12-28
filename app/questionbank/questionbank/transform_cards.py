"""Transformations teaching cards: 17 for four ladders.

Role: content · Part of: questionbank/teaching_cards · Pure

The numbers are at the top. studio/transform_cards.py works every image out
from them with transform_work.py, so a drawing cannot disagree with its card.
The three scale cards have one triangle, and only the scale factor changes.
Marks read the shape from the grid and the move from the words:
transform_givens.py.
"""

from fractions import Fraction

from . import transform_work as work
from .teaching_card import Card, Mark

# ---- Numbers -----------------------------------------------------------
# A shape is its corners in order, and the first is always A.

SLIDE = ((-5, -3), (-2, -3), (-5, -1)), (7, 5)
HINGE = ((-5, -1), (0, -2), (0, 3)), ("x", 0)
FOLD = ((-4, 2), (-1, 2), (-4, -2)), ("x", 1)
HIDDEN = (-2, 4), (4, -2)                    # A and its image
TRACE = ((4, 0), (2, 0), (4, 2)), (0, 0)     # A at (-4, 0) turns in 39 sets
TURN = ((-2, 3), (-4, 1), (-2, 1)), (-2, -1)
JOINS = ((2, -2), (2, 4)), ((1, 3), (-3, 3))      # A and A′, B and B′
HALF = (-4, 3), (5, -2)
SCALE = ((1, 2), (2, -2), (0, -2)), (-1, 0)
FACTORS = 2, -2, Fraction(-1, 2)
EXTEND = ((-3, 1), (-3, -1), (-2, -1)), (-6, 0), 3
ORDER = (2, 2), (3, 0)
GAP = (-5, 1), -3, 2                         # x = -2 then 2 is in 38 sets
MEET = (-5, 3), -3, 1                        # x = -2 then y = 1 is in 72
UNDO = (-2, 2), (5, 0), 2
PASS = ((-4, 1), (-2, 1), (-4, 3)), (0, 0), (2, -6)


# ---- What would repeat them --------------------------------------------

def plain(value):
    return int(value) if value == int(value) else Fraction(value)


def corners(shape):
    return tuple(sorted(tuple(map(plain, p)) for p in shape))


def done(shape, move, image=None):
    """The same move for the shape, or for A alone. Or the shape and its image."""
    marks = (Mark((("done", corners(shape), move),)),
             Mark((("done", shape[0], move),)))
    return marks + ((Mark((("onto", corners(shape), corners(image)),)),)
                    if image else ())


def pair(p, q):
    return ("pair",) + tuple(sorted((p, q)))


def moves(*steps, turned_round=False):
    """For any shape. turned_round is for two that give one answer either way."""
    return tuple(Mark((("moves",) + order,)) for order in (
        (steps, steps[::-1]) if turned_round else (steps,)))


def enlarged(factor):
    shape, centre = SCALE
    return done(shape, ("grow", centre, factor),
                work.grow(shape, centre, factor))


MOVES = (
    Card("slide", "transformation.moves", "A translation",
         "Translate the triangle\n7 right and 5 up.",
         ("(-5, -3) … [7, 5]",),
         marks=done(SLIDE[0], ("slide", *SLIDE[1]), work.slide(*SLIDE))),
    Card("hinge", "transformation.moves", "A reflection",
         "Reflect the triangle in the y-axis.\nWhich corners do not move?",
         ("(-5, -1) … y-axis",),
         marks=done(HINGE[0], ("mirror", *HINGE[1]), work.flip(*HINGE))),
    Card("fold", "transformation.moves", "A reflection",
         "Reflect the triangle in the line x = 1.",
         ("(-4, 2) … line x = 1",),
         marks=done(FOLD[0], ("mirror", *FOLD[1]), work.flip(*FOLD))),
    Card("hidden_fold", "transformation.moves", "A missing mirror",
         "A was reflected to A′.\nFind the equation of the mirror line.",
         ("(-2, 4) was reflected to … (4, -2)",),
         marks=(Mark((pair(*HIDDEN),)),)),
)

TURNS = (
    Card("trace_arrow", "transformation.turn", "A quarter turn",
         "Turn the triangle 90° clockwise\nabout O.",
         ("(4, 0) … 90° clockwise about (0, 0)",),
         marks=(Mark((("pin and shape", TRACE[1], corners(TRACE[0])),)),
                *done(TRACE[0], ("turn", TRACE[1], 3), work.spin(*TRACE, 3)))),
    Card("turn_pin", "transformation.turn", "A different centre",
         "Rotate the triangle 90° clockwise\nabout O.",
         ("(-2, 3) … 90° clockwise about (-2, -1)",),
         marks=done(TURN[0], ("turn", TURN[1], 3), work.spin(*TURN, 3))),
    Card("two_joins", "transformation.turn", "A missing centre",
         "A rotation takes AB to A′B′.\nFind the centre.",
         ("(2, -2) … (2, 4) … (1, 3) … (-3, 3)",),
         marks=(Mark(tuple(pair(*join) for join in JOINS)),)),
    Card("half_pin", "transformation.turn", "A half turn",
         "A half turn takes A to A′.\nFind the centre.",
         ("half turn … (-4, 3) … (5, -2)",),
         marks=(Mark((pair(*HALF),)),)),
)


def scale_card(key, factor, words):
    return Card(key, "transformation.scale", "An enlargement",
                "Enlarge the triangle with centre O\nand scale factor %s." % words,
                ("(1, 2) … centre (-1, 0) and scale factor "
                 + words.replace("−", "-"),),
                marks=enlarged(factor))


SCALES = (
    scale_card("twice", FACTORS[0], "2"),
    Card("extend", "transformation.scale", "A missing centre",
         "The small triangle was enlarged.\nFind the centre and the scale factor.",
         ("(-3, 1) … (3, 3) … (-3, -1) … (3, -3)",),
         marks=(Mark((pair((-3, 1), (3, 3)), pair((-3, -1), (3, -3)))),)),
    scale_card("reverse_ray", FACTORS[1], "−2"),
    scale_card("reverse_half", FACTORS[2], "−1/2"),
)

COMBINED = (
    Card("order", "transformation.combine", "Does the order matter?",
         "Move P 3 right, then reflect it in the y-axis.\nNow try the other order.",
         ("(2, 2) … [3, 0] … y-axis",),
         marks=tuple(Mark((("done", ORDER[0]) + steps,)) for steps in (
             (("slide", *ORDER[1]), ("mirror", "x", 0)),
             (("mirror", "x", 0), ("slide", *ORDER[1]))))),
    Card("mirror_gap", "transformation.combine", "Two mirrors",
         "Reflect A in x = −3, then in x = 2.\n"
         "Which single transformation does the same?",
         ("line x = -3, then in the line x = 2",),
         marks=moves(("mirror", "x", GAP[1]), ("mirror", "x", GAP[2])),
         near=(("moves", ("mirror", "x", GAP[2]), ("mirror", "x", GAP[1])),)),
    Card("mirrors_meet", "transformation.combine", "Two mirrors that meet",
         "Reflect A in x = −3, then in y = 1.\n"
         "Which single transformation does the same?",
         ("line x = -3, then in the line y = 1",),
         marks=moves(("mirror", "x", MEET[1]), ("mirror", "y", MEET[2]),
                     turned_round=True)),
    Card("last_first", "transformation.combine", "Where did P start?",
         "P moves 5 right. Then it is enlarged with centre\n"
         "(0, 0) and scale factor 2. It ends at P″. Find P.",
         ("[5, 0], then enlarged with centre (0, 0) and scale factor 2",),
         marks=moves(("slide", *UNDO[1]), ("grow", (0, 0), UNDO[2]))),
    Card("pass_on", "transformation.combine", "Two moves",
         "Rotate the triangle 90° clockwise about O.\n"
         "Then move the image 2 right and 6 down.",
         ("(-4, 1) … 90° clockwise about (0, 0), then translate the image "
          "by [2, -6]",),
         marks=(Mark((("done", corners(PASS[0]), ("turn", PASS[1], 3),
                       ("slide", *PASS[2])),)),)),
)

TRANSFORMATIONS = MOVES + TURNS + SCALES + COMBINED
