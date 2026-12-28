"""Indices and Standard form teaching cards: 19 for four ladders.

Role: content · Part of: questionbank/teaching_cards · Pure

The numbers are at the top, and studio/power_cards.py and standard_cards.py
draw from them. The first adding card and the last share one sum, on purpose:
it is written out first, and the same power comes 14 stages later. Every
question in these ladders is in words, so shows lists each way of asking it.
"""

from .teaching_card import Card

RAISED = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")

# ---- Numbers -----------------------------------------------------------
# Kept as text, so that 5.4 is never 5.4000000000000004. A pair is what is in
# front, then the power of ten.

# The ladder never uses p. The same two indices come with a, b, x or y in 132
# sets, and every pair small enough to lay out in tiles is as common.
COPIES = 3, 2                    # p³ × p² beside (p³)²
DOWN = 7, -2
FLIP = 100, 3, 2                 # to the power of -3/2. 36 is asked in 156
SAME_BASE = 4, 1, 256            # 4 to the power of x + 1 is 256
COLUMNS = "638"                  # 6.38 × 100
WHOLE = "7.06", 6
SMALL = "7.06", -4
TRADE = "83", -5
SUM = ("5.4", 5), ("2.7", 4)
PRODUCT = ("6", 4), ("8", 3)
QUOTIENT = ("9.6", -4), ("3", -7)
PULSE = "4.8"                    # seconds, there and back
CELL = "6", "4.8"                # micrometres long, and cm in the picture
LENGTH = "6.8", -3               # metres, to 2 significant figures
TURNED = 5, 8                    # 5/8 to the power of -2
COVERED = 5, 3                   # 5x³ beside (5x)³
TINY = ("8.7", -5), ("1.3", -4)
EDGE = "3", -3                   # metres


def raised(power):
    return str(power).translate(RAISED)


def form(front, power):
    """5.4 × 10⁵"""
    return "%s × 10%s" % (front, raised(power))


def both_ways(one, sign, two):
    return "%s %s %s" % (one, sign, two), "%s %s %s" % (two, sign, one)


def inside(pair):
    return "(%s)" % form(*pair)


INDICES = (
    Card("groups", "indices.full", "Two powers", "Simplify each expression.",
         ("p³ × p²", "p² × p³", "(p³)²")),
    Card("down", "indices.full", "Negative powers", "Write this as a fraction.",
         ("7⁻²", "power of 7. … 1/49")),
    Card("read_flip", "indices.full", "A fractional index",
         "Work out the exact value.", ("100^(-3/2)",)),
    Card("same_base", "indices.full", "An equation", "Find x.",
         ("4^(x + 1) = 256",)),
)

WRITING = (
    Card("columns", "standard_form.writing", "A decimal", "Work out the value.",
         ("6.38 × 100", "6.38 × 10²", "6.38 × □ = 638", "Use 6.38 to",
          "6.38,  63.8,  638", "638 ÷ 100")),
    Card("whole_count", "standard_form.writing", "A large number",
         "Write this in standard form.", ("7060000", form(*WHOLE))),
    Card("zero_count", "standard_form.writing", "A small number",
         "Write this in standard form.", ("0.000706", form(*SMALL))),
    Card("trade", "standard_form.writing", "Same value?",
         "Are these equal?\nWhich is in standard form?",
         (form(*TRADE), form("8.3", -4) + " = …", "0.00083")),
)

ADDING = both_ways(form(*SUM[0]), "+", form(*SUM[1]))

CALCULATING = (
    Card("ordinary", "standard_form.calculating", "Adding in standard form",
         "Give your answer in standard form.", ADDING),
    Card("regroup", "standard_form.calculating", "A product",
         "Give your answer in standard form.",
         both_ways(inside(PRODUCT[0]), "×", inside(PRODUCT[1]))),
    Card("whole_index", "standard_form.calculating", "A quotient",
         "Give your answer in standard form.",
         tuple(sign.join(map(inside, QUOTIENT)) for sign in ("/", " ÷ "))),
    Card("match_power", "standard_form.calculating", "Adding in standard form",
         "Give your answer in standard form.", ADDING),
)

PROBLEMS = (
    Card("pulse", "standard_form.problems", "A radar pulse",
         "How far away is the target?", ("returns after %s seconds" % PULSE,)),
    Card("same_unit", "standard_form.problems", "Under the microscope",
         "Find the magnification.",
         ("%s µm cell appears %s cm long" % CELL,)),
    Card("interval", "standard_form.problems", "A rounded length",
         "Write the error interval for L.",
         ("bound … " + form(*LENGTH) + " m",
          "is " + form(*LENGTH) + " m … error interval")),
)

# The kit's second study. They are after the rest, so that no number changes.
MORE = (
    Card("fraction_turn", "indices.full", "A negative index",
         "Give your answer as a fraction.", ("(5/8)⁻²", "(8/5)²")),
    Card("cover", "indices.full", "Spot the difference",
         "Write each one as a multiplication.\nThen simplify it.",
         ("(5x)³",)),
    Card("zoom", "standard_form.writing", "Two tiny numbers",
         "Which is greater? Explain.",
         both_ways(form(*TINY[0]), " □ ", form(*TINY[1]))),
    Card("edge", "standard_form.problems", "A square and a cube",
         "Find the area and the volume.\nGive both in standard form.",
         ("sides of " + form(*EDGE) + " m", "edges of " + form(*EDGE) + " m")),
)

POWERS = INDICES + WRITING + CALCULATING + PROBLEMS + MORE
