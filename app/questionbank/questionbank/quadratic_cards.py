"""Quadratics teaching cards: completing the square, graphs, formula, connected.

Role: content · Part of: questionbank/teaching_cards · Pure

The numbers are at the top. studio/square_cards.py, curve_cards.py,
root_cards.py and connected_cards.py draw them. One curve, (x + 5)² - 4, runs
through three Square cards and one Graphs card. No card needs another.

Marks read a quadratic in any form it is written or drawn: quadratic_givens.py.
"""

from .teaching_card import Card, Mark

# ---- Numbers (a, b, c) -------------------------------------------------

SHARED = (1, 10, 21)             # (x + 5)² - 4, and (x + 7)(x + 3)
SIGNED = (1, -12, 41)            # (x - 6)² + 5
SCALED = (2, 20, 41)             # 2(x + 5)² - 9
PLOTTED = (1, 0, -10)            # stages 6 to 13 use every x² - 1 to x² - 9
LEVEL = (1, -8, 10), 3           # at 1 and 7. No whole number roots to give away
DOWNWARD = (-1, -1, 12)          # -(x + 4)(x - 3)
SIGNS = (3, -8, -2)
ENTRIES = (2, -9, 4)             # 4 and 1/2
REARRANGED = (3, -8, 1)          # given as 3x² + 1 = 8x
SURD = (2, -6, 1)                # (3 ± √7)/2
COUNTED = tuple((1, 8, c) for c in (13, 16, 19))
PHOTO = (13, 8), 204             # a border of 2
PERIMETER = 80                   # 36 is in 48 sets, and so is every 4n to 60
CROSSED = (1, -2, 0), (2, 5)     # at (-1, 3) and (5, 15)
ROOTS = (-2, 5), -30             # and the output when x = 0, so a is 3

WHOLE_TASK = tuple("algebra.complete_square." + kind for kind in (
    "monic", "monic_error", "adjust", "optimise", "solve", "no_solution"))


def curve(rule, *forms):
    return Mark((("quadratic",) + rule,), forms)


def equation(rule):
    return Mark((("quadratic equation",) + rule,))


SQUARE = (
    Card("corner_gap", "quadratics.square", "Complete the square",
         "Write it in the form (x + a)² + b.", ("x² + 10x + 21",),
         marks=(curve(SHARED),)),
    Card("signed_corner", "quadratics.square", "Complete the square",
         "Write it in the form (x + a)² + b.", ("x² - 12x + 41",),
         marks=(curve(SIGNED, *WHOLE_TASK),),
         near=(("quadratic",) + SIGNED,)),
    Card("two_corners", "quadratics.square", "A number in front of x²",
         "Write it in the form 2(x + a)² + b.", ("2x² + 20x + 41",),
         marks=(curve(SCALED),)),
    # Stage 20 is the first to ask for coordinates, so this asks for neither.
    Card("lowest_value", "quadratics.square", "The lowest value",
         "What is the lowest value of y?\nWhich value of x gives it?",
         ("y = (x + 5)² - 4",), marks=(curve(SHARED),)),
    Card("two_steps", "quadratics.square", "Solve the equation",
         "Find both values of x.", ("(x + 5)² - 4 = 0", "(x + 5)² = 4"),
         marks=(equation(SHARED),)),
)

GRAPHS = (
    Card("smooth_plot", "quadratics.graphs", "Drawing a curve",
         "Work out y for each whole number x\nfrom − 3 to 3. Draw the graph.",
         ("y = x² - 10",), marks=(curve(PLOTTED),)),
    Card("read_across", "quadratics.graphs", "Reading a graph",
         "This is the graph of y = x² − 8x + 10.\nWhere is y = 3?",
         ("x² - 8x + 10 = 3",), marks=(curve(LEVEL[0]),)),
    Card("three_anchors", "quadratics.graphs", "Sketching a graph",
         "Sketch this graph.\nLabel where it meets the axes.",
         ("y = -(x + 4)(x - 3)",), marks=(curve(DOWNWARD),)),
    Card("halfway_roots", "quadratics.graphs", "A quadratic graph",
         "Find the roots and the turning point.", ("y = (x + 7)(x + 3)",),
         marks=(curve(SHARED),)),
)

FORMULA = (
    Card("sign_slots", "quadratics.formula", "The quadratic formula",
         "Substitute into the formula.\nDo not work it out.",
         ("3x² - 8x - 2 = 0",), marks=(equation(SIGNS),)),
    Card("two_entries", "quadratics.formula", "The quadratic formula",
         "Solve using the quadratic formula.", ("2x² - 9x + 4 = 0",),
         marks=(equation(ENTRIES),)),
    Card("zero_then_read", "quadratics.formula", "Quadratic equations",
         "Solve for x.\nGive your answers to two decimal places.",
         ("3x² + 1 = 8x",), marks=(equation(REARRANGED),)),
    Card("keep_root", "quadratics.formula", "Exact answers",
         "Solve for x.\nGive exact answers.", ("2x² - 6x + 1 = 0",),
         marks=(equation(SURD),)),
    Card("count_crossings", "quadratics.formula", "Three equations",
         "How many real solutions does each one have?",
         tuple("x² + 8x + %d = 0" % rule[2] for rule in COUNTED),
         marks=tuple(map(equation, COUNTED))),
)

CONNECTED = (
    Card("photo_frame", "quadratics.connected", "A picture frame",
         "How wide is the border?", ("photograph is 13 cm by 8 cm",),
         marks=(Mark((("border",) + tuple(sorted(PHOTO[0])),)),)),
    Card("largest_area", "quadratics.connected", "A rectangle",
         "What is its greatest possible area?",
         ("perimeter of %d cm" % PERIMETER,),
         marks=(Mark((("rectangle perimeter", PERIMETER),)),
                curve((-1, PERIMETER // 2, 0)))),
    # Another curve and line can lead to the same equation. That is reported.
    Card("both_coordinates", "quadratics.connected", "A curve and a line",
         "Where do they meet?",
         ("y = x² - 2x … y = 2x + 5", "y = 2x + 5 … y = x² - 2x"),
         marks=(Mark((("quadratic",) + CROSSED[0], ("line",) + CROSSED[1])),),
         near=(("meets", 1, -4, -5),)),
    Card("pin_the_curve", "quadratics.connected", "Find the equation",
         "What is the equation of this curve?",
         ("roots -2 and 5 … (0, -30)",),
         marks=(Mark((("roots",) + ROOTS[0],)), curve((3, -9, -30)))),
)

QUADRATICS = SQUARE + GRAPHS + FORMULA + CONNECTED
