"""Teaching cards in deck order. Multiple cards can accompany one ladder.

Role: contracts · Part of: questionbank/teaching_cards · Pure

Card keys are independent of ladder versions and saved review positions.
Only authored examples are registered. Empty selection means the whole deck.
"""
from fractions import Fraction

from .angle_cards import ANGLES
from .circle_cards import CIRCLES
from .fraction_cards import FRACTIONS
from .perimeter_cards import PERIMETER
from .power_cards import POWERS
from .proportion_cards import PROPORTION, RATES
from .quadratic_cards import QUADRATICS
from .ratio_cards import RATIO
from .statistics_cards import BOOK_CLUB, RACE_DAY, SPORTS_DAY
from .similar_cards import SIMILAR
from .teaching_card import Card, Mark
from .transform_cards import TRANSFORMATIONS
from .trig_cards import TRIGONOMETRY
from .vector_cards import VECTORS


NUMBER = (
    Card("primes", "factors.full", "Prime numbers",
         "Which, if any, are prime?\nHow do you know?",
         ("Is 87 prime", "87 is prime", "Is 89 prime")),
    Card("hcf", "factors.full", "HCF & LCM",
         "Find the HCF and LCM\nof these two numbers.", ("36 and 90",)),
    Card("add_fractions", "fractions.calculating", "Adding fractions",
         "What is the total?", ("3/5 + 1/4", "1/4 + 3/5")),
    Card("add_mixed", "fractions.calculating", "Adding mixed numbers",
         "Give your answer as a mixed number.",
         ("1 2/3 + 2 1/2", "2 1/2 + 1 2/3")),
    Card("multiply", "fractions.calculating", "Multiplying fractions",
         "Give your answer in its simplest form.", ("2/3 × 3/5", "3/5 × 2/3")),
    Card("divide", "fractions.calculating", "Dividing fractions",
         "Give your answer in its simplest form.", ("3/5 ÷ 2/3",)),
    Card("build", "percentages.full", "Percentage of an amount",
         "Work it out without a calculator.", ("35% of 60", "35% of £60")),
    Card("reverse", "percentages.full", "Reverse percentages",
         "What was the price before the sale?", ("30% off … £84",), 2),
    Card("change", "percentages.full", "Percentage change",
         "Will you finish where you started?\nWhat will you have?",
         ("£100. It rises by 50%, then falls by 50%",)),
    Card("interest", "percentages.full", "Simple or compound?",
         "How much with each type of interest?\nHow far apart are the two totals?",
         ("£160 at 50%", "50% a year")),
    Card("surds", "surds.full", "Surds", "Simplify fully.", ("√117",)),
    Card("rationalise", "surds.full", "A root on the bottom",
         "Simplify, so that there is\nno root on the bottom.", ("26/(√13)",), 2),
) + POWERS + FRACTIONS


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


GEOMETRY = (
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
) + ANGLES + CIRCLES + SIMILAR + PERIMETER + VECTORS

# Every kind of question that wants a rule from a sequence's terms.
NTH_FORMS = tuple("sequence.linear." + kind for kind in (
    "nth_term", "difference", "multiples", "offset", "rule_claim",
    "rule_from_two"))
PARALLEL_FORMS = tuple("algebra.straight_lines." + kind for kind in (
    "parallel_intercept", "parallel_point", "parallel_rearrange",
    "parallel_see", "parallel_identify", "review_parallel",
    "compare_parallel"))

# Equations are solved one way: get x on its own by making moves. See
# equation_moves.py and docs/TEACHING_CARDS.txt before adding one.
ALGEBRA = (
    Card("two_moves", "linear.full", "Equations", "Solve for x.",
         ("4x + 19 = 43",)),
    Card("whole_term", "linear.full", "Two equations",
         "Solve both.\nWhat is different about them?",
         ("15 - 2x = 7", "2x - 15 = 7")),
    Card("both_sides", "linear.full", "Equations", "Solve for x.",
         ("5x = 2x + 36",)),
    Card("minus_bracket", "linear.full", "Brackets", "Solve for x.",
         ("20 - 3(x - 2) = 5",)),
    Card("two_fractions", "linear.full", "Fractions", "Solve for x.",
         ("x/3 + x/4 = 14",)),
    Card("change_subject", "formulae.full", "Changing the subject",
         "Make x the subject.", ("y = 6x + 11",)),
    Card("subject_bracket", "formulae.full", "A bracket in the way",
         "Make x the subject.", ("y = 7(x + 4)",)),
    Card("subject_below", "formulae.full", "A letter on the bottom",
         "Make V the subject.", ("D = M/V",)),
    Card("subject_twice", "formulae.full", "x appears twice",
         "Make x the subject.", ("ax = 4x + 9",)),
    Card("open_closed", "inequalities.full", "On a number line",
         "Show each one on a number line.", ("x > -9", "x ≤ 10")),
    Card("negative_x", "inequalities.full", "Inequalities",
         "Solve for x.", ("-6x < 30",)),
    Card("both_ends", "inequalities.full", "Double inequalities",
         "Solve for x.\nShow it on a number line.", ("5 < 2x + 9 ≤ 17",)),
    Card("below_zero", "inequalities.full", "Quadratic inequalities",
         "Solve for x.", ("x² + 2x - 15 < 0",)),
    Card("minus_outside", "expanding.full", "Expanding a bracket",
         "Expand.", ("-6(x - 7)",)),
    Card("two_brackets", "expanding.full", "Two brackets",
         "Expand and simplify.", ("(x + 2)(x + 12)",), 2),
    Card("two_numbers", "factorising.full", "Factorising a quadratic",
         "Factorise.", ("x² + 14x + 24",)),
    Card("eliminate", "simultaneous.linear", "Simultaneous equations",
         "Find x and y.", ("2x + 5y = 24 … 3x - 5y = 11",)),
    Card("make_match", "simultaneous.linear", "Simultaneous equations",
         "Find x and y.", ("3x + y = 21 … 5x + 3y = 43",)),
    # Sequences. A rule is often only in a table, so marks read those too.
    Card("line_up", "sequences.full", "A rule for a sequence",
         "Find the nth term.", ("14, 25, 36, 47",),
         marks=(Mark((("sequence", 14, 11),), NTH_FORMS),),
         near=(("sequence", 14, 11),)),
    Card("falling", "sequences.full", "Going down", "Find the nth term.",
         ("27, 19, 11, 3",), marks=(Mark((("sequence", 27, -8),)),)),
    Card("is_term", "sequences.full", "Is it in the sequence?",
         "Is 50 a term? Is 70 a term?", ("9n - 4 … 50", "9n - 4 … 70"),
         marks=(Mark((("sequence", 5, 9),),
                     ("sequence.linear.is_term",)),),
         near=(("sequence", 5, 9),)),
    Card("second_difference", "sequences.full", "Uneven steps",
         "Find the nth term.", ("9, 20, 37, 60, 89",),
         marks=(Mark((("quadratic sequence", 3, 2, 4),)),)),
    # Straight lines. ("line", m, c) is a line from its graph or its equation.
    Card("gradient", "straight_lines.equations", "Gradient",
         "How steep is the line\nthrough these two points?",
         ("(-4, 1) … (4, 7)",), marks=(Mark((("line", Fraction(3, 4), 4),)),)),
    Card("read_line", "straight_lines.equations", "The equation of a line",
         "Write the equation of this line.", ("y = 5x - 2",),
         marks=(Mark((("line", 5, -2),)),)),
    Card("two_points", "straight_lines.equations", "A line through two points",
         "Find the equation of the line.", ("(2, 3) … (4, 13)",),
         marks=(Mark((("line", 5, -7),)),)),
    Card("make_y", "straight_lines.equations", "Gradient and intercept",
         "What is the gradient?\nWhere does it cross the y-axis?",
         ("5x + 2y = 14",)),
    Card("parallel", "straight_lines.equations", "Parallel lines",
         "Find the equation of the line parallel\nto this one, through (4, 5).",
         ("parallel to y = 3x + 7", "parallel to y = 3x - 7"),
         marks=(Mark((("line", 3, 7),), PARALLEL_FORMS),
                Mark((("line", 3, -7),), PARALLEL_FORMS)),
         near=(("line", 3, 7), ("line", 3, -7))),
    Card("quarter_turn", "straight_lines.perpendicular", "Perpendicular lines",
         "What is the gradient of a line\nat right angles to it?",
         ("gradient 4/7", "gradient -4/7", "gradient 7/4", "gradient -7/4")),
    Card("bisector", "straight_lines.perpendicular", "Perpendicular bisector",
         "Find the equation of the\nperpendicular bisector of AB.",
         ("(1, 1) … (7, 5)", "(7, 5) … (1, 1)")),
    Card("meet", "straight_lines.perpendicular", "Two lines",
         "Where do these lines meet?", ("y = 5x - 3 … y = x + 5",
                                        "y = x + 5 … y = 5x - 3"),
         marks=(Mark((("line", 5, -3), ("line", 1, 5))),)),
    Card("axes", "straight_lines.perpendicular", "A line and the axes",
         "Where does it cross the axes?\nWhat area does it cut off?",
         ("3x + 5y = 30",)),
    # Algebraic fractions
    Card("cancel_factor", "algebraic_fractions.full", "Algebraic fractions",
         "Simplify fully.", ("(6x + 54)/(x + 9)",)),
    Card("cancel_quadratic", "algebraic_fractions.full", "A quadratic on top",
         "Simplify fully.", ("(x² + 11x + 24)/(x + 3)",)),
    Card("opposite", "algebraic_fractions.full", "Nearly the same",
         "Simplify fully.", ("(12 - x)/(x - 12)",)),
    Card("common_bottom", "algebraic_fractions.full", "Adding fractions",
         "Write as a single fraction.", ("4/x + 5/(x + 2)", "5/(x + 2) + 4/x")),
    Card("take_away", "algebraic_fractions.full", "Subtracting fractions",
         "Write as a single fraction.", ("8/(x + 1) - 3/(x + 2)",)),
    # Simplifying and substitution
    Card("like_terms", "simplifying.full", "Two letters", "Simplify.",
         ("9x + 2y - 4x + 6y",)),
    Card("powers", "simplifying.full", "x and x²", "Simplify.",
         ("2x² + 4x + x² + x",)),
    Card("add_or_times", "simplifying.full", "Adding or multiplying?",
         "Simplify each one.",
         ("4m + 3m", "3m + 4m", "4m × 3m", "3m × 4m")),
    Card("power_covers", "simplifying.full", "What is squared?",
         "Are these the same?", ("(4m)²", "4 × m²")),
    Card("hidden_times", "substitution.full", "Putting a number in",
         "n = 7. What is it worth?", ("n = 7 … 9n",)),
    Card("negative_in", "substitution.full", "A negative number",
         "x = − 4. What is it worth?", ("x = -4 … 7 - 3x",)),
    Card("square_first", "substitution.full", "Squaring a negative",
         "n = − 6. What is it worth?", ("n = -6 … 3n²",)),
    # Quadratics. Factorising rewrites. Solving finds x.
    Card("opposite_signs", "quadratics.factorising", "A minus at the end",
         "Factorise.", ("x² - 7x - 44",)),
    Card("arrangements", "quadratics.factorising", "A number in front of x²",
         "Factorise.", ("5x² + 17x + 6",)),
    Card("two_roots", "quadratics.solving", "A bracket squared",
         "Solve for x.", ("(x - 5)² = 64",)),
    Card("zero_product", "quadratics.solving", "Equal to zero",
         "Solve for x.", ("(x + 7)(x - 12) = 0", "(x - 12)(x + 7) = 0")),
    Card("zero_first", "quadratics.solving", "Quadratic equations",
         "Solve for x.", ("x² = 6x + 40",)),
) + QUADRATICS

# ---- Probability -------------------------------------------------------

COUNTERS = "BRBBGBBBB"       # 7 blue of 9. 5 of 8 is asked in 31 of 599 sets
GAMES = (Fraction(3, 5), Fraction(1, 5))     # the chance of winning each game
BAG = (4, 5)                 # red and blue. The reference pages use it too
SPINS = ("ABCR", 20, 7)      # sections, spins, and one result that could happen
COIN_TESTS = ((6, 8), (60, 80))
TOSSES = 3
PICK = "probability.foundations."
TREE = "probability.trees.tree"
PAIR = ("independent",) + tuple(sorted(GAMES))

PROBABILITY = (
    Card("one_counter", "probability.foundations", "One counter",
         "Pick one counter at random.\nWhat is the probability it is blue?",
         ("%d blue and" % COUNTERS.count("B"),),
         marks=(Mark((("pick", COUNTERS.count("B"), len(COUNTERS)),)),),
         near=(("bag", "blue", COUNTERS.count("B"), len(COUNTERS)),)),
    Card("fair_spinner", "probability.foundations", "A fair spinner",
         "The four sections are equal. In %d spins,\nhow many reds would you "
         "expect?" % SPINS[1],
         ("probability 0.25 … %d spins" % SPINS[1],),
         marks=(Mark((("trials", SPINS[1]), ("one trial", Fraction(1, 4)))),
                Mark((("trials", SPINS[1]), ("sections", 4)),))),
    Card("testing_coin", "probability.foundations", "Testing a coin",
         "Two people test the same coin.\nWhich result would you trust more?",
         tuple("%d heads from %d" % test for test in COIN_TESTS),
         marks=tuple(Mark((("sample",) + test,)) for test in COIN_TESTS),
         near=(("relative frequency", Fraction(3, 4)),)),
    # The next two are the same games on purpose. Stage 13 is between them.
    Card("exactly_one", "probability.trees", "Two games",
         "What is the probability you win\nexactly one game?",
         ("6/10 then 2/10 … exactly one win", "2/10 then 6/10 … exactly one win"),
         marks=(Mark((PAIR,), (TREE + "12", TREE + "13")),), near=(PAIR,)),
    Card("at_least_one", "probability.trees", "Two games",
         "What is the probability you win\nat least one game?",
         ("6/10 then 2/10 … at least one win", "2/10 then 6/10 … at least one win"),
         marks=(Mark((PAIR,), (TREE + "14", TREE + "15")),), near=(PAIR,)),
    Card("two_draws", "probability.trees", "Two draws",
         "Pick two at random without replacement.\nWhat is the chance both are "
         "red?", ("%d red and %d blue counters" % BAG,),
         marks=(Mark((("red and blue",) + BAG,)),)),
    Card("three_tosses", "probability.trees", "Three tosses",
         "What is the probability of getting\nexactly two heads?",
         ("coin three times", "three independent tosses")),
)


STATISTICS = RACE_DAY + SPORTS_DAY + BOOK_CLUB
CARDS = (NUMBER + GEOMETRY + ALGEBRA + PROBABILITY + STATISTICS + TRIGONOMETRY
         + RATIO + RATES + PROPORTION + TRANSFORMATIONS)
GROUPS = {"number": NUMBER, "geometry": GEOMETRY, "algebra": ALGEBRA,
          "probability": PROBABILITY, "statistics": STATISTICS,
          "trigonometry": TRIGONOMETRY, "ratio": RATIO,
          "rates": RATES, "proportion": RATES + PROPORTION,
          "transformations": TRANSFORMATIONS,
          "race": RACE_DAY, "sports": SPORTS_DAY, "books": BOOK_CLUB,
          "all": CARDS}
BY_KEY = {card.key: card for card in CARDS}


def faces(key):
    """The pages of a card, in order. A second method has a page too."""
    card = BY_KEY.get(key)
    return ("front", "back") + (("second",) if card and card.ways > 1 else ())


def for_ladder(key):
    return tuple(card for card in CARDS if card.ladder == key)


def select(keys=()):
    """Accept card keys or ladder keys. Preserve deck order without repeats."""
    wanted = set(keys)
    for group, members in GROUPS.items():
        if group in wanted:
            wanted.remove(group)
            wanted.update(c.key for c in members)
    unknown = wanted - {c.key for c in CARDS} - {c.ladder for c in CARDS}
    if unknown:
        raise ValueError("Unknown teaching card or ladder: " + ", ".join(sorted(unknown)))
    return tuple(c for c in CARDS if not wanted or c.key in wanted or c.ladder in wanted)


def interest_blocks(start=160, rate=Fraction(1, 2), years=4):
    """One row per year including year zero. Principal first, then each gain."""
    simple = compound = (start,)
    yield simple, compound
    for _ in range(years):
        simple += (start * rate,)
        compound += (sum(compound) * rate,)
        yield simple, compound
