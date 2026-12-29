"""The Ratio teaching cards, and the numbers behind them.

Role: contracts · Part of: questionbank/teaching_cards · Pure

The numbers are here once, for the cards, the facts pages and the checks.
Some are linked on purpose:

    £120 in 3 : 5     a total, then one share, then a difference
    12 and 21         counters put in groups, then with more added
    8 and 16          the same start for three different changes
    2 : 5             two jars filled up level, then to another ratio

Change one number and look at every card that shares it. How a card is
described: teaching_card.py. What a mark can hold: ratio_givens.py.
"""

from math import isqrt

from .ratio_givens import facts
from .teaching_card import Card, Mark

# ---- Numbers (editable) ------------------------------------------------

BAG = (4, 9)                         # green and orange counters in one bag
GROUP, GROUPS = (4, 7), 3            # green and orange in a group, and how many
BOTTOMS = (2, 3), (4, 5)             # two fractions in a ratio
MONEY, SHARES = 120, (3, 5)          # pounds, and Ava : Ben
LETTERS, GAP = (4, 7), 57            # x : y, and y - x
GREEN_BLUE, BLUE_ORANGE = (3, 2), (3, 5)
MORE = 6                             # green counters added to the groups
START, FOUR = (8, 16), 4             # green and orange, and how many change
JARS = (2, 5)                        # A : B
FILL = 9                             # beads to make the jars equal
BEADS, AFTER = 8, (2, 3)             # or beads to make this ratio
MOVE, MOVED = (5, 3), 8              # A : B, and beads from A to B
TINS = ((1, 2), 6), ((3, 1), 8)      # blue : white, and litres
BRACKET = (7, 3, (2, 5))             # (x + 7) : 3x = 2 : 5
BUILD = (2, 5)                       # x : y, for (2x + y) over (x + 2y)
APART = (4, 3, 4)                    # 4x - 3y = 4y
SQUARES = (25, 49)                   # x² : y²
PAIRS, LIMIT = (4, 9), 36            # x : y, and both are less than this


# ---- What follows from them --------------------------------------------

AMOUNTS = tuple(part * GROUPS for part in GROUP)
PILES = {"total": sum(SHARES), "one": SHARES[0], "extra": SHARES[1] - SHARES[0]}
ONE_PILE = {name: MONEY // many for name, many in PILES.items()}
K = GAP // (LETTERS[1] - LETTERS[0])
SIDES = tuple(map(isqrt, SQUARES))
assert all(ONE_PILE[name] * many == MONEY for name, many in PILES.items())
assert K * (LETTERS[1] - LETTERS[0]) == GAP
assert tuple(side ** 2 for side in SIDES) == SQUARES


def like(**model):
    """A mark for any question that gives these numbers, either way round."""
    return Mark(tuple(facts({"ratio_model": model})))


def changed(before, more):
    return like(task="change", base=before, k=1, changes=more)


def shared(kind, indices):
    return like(task="share", parts=SHARES, known={
        "kind": kind, "indices": indices, "value": str(MONEY)})


SHARING, PROBLEMS = "ratio.sharing", "ratio.problems"
WHOLE = ("number.ratio_fraction.part_whole", "number.ratio_fraction.from_fraction")
# Any question that simplifies the same numbers. A missing number, in a stage
# that is over by then, and the form 1 : n are different questions.
TOGETHER = tuple("ratio." + kind for kind in (
    "simplify.integers", "simplify.highest_factor", "simplify.error",
    "simplify.equivalent_check", "notation.equivalent_groups"))
NEW_RATIO = "What is the new ratio of green to orange?"
AT_FIRST = "How many beads were in each jar at first?"

RATIO = (
    Card("counters_whole", SHARING, "A bag of counters",
         "What fraction of the counters are green?", ("4 green and 9 orange",),
         marks=(like(task="part_whole", parts=BAG)._replace(forms=WHOLE),),
         near=(("whole",) + BAG,)),
    Card("same_groups", SHARING, "Simplify the ratio",
         "Write green : orange in its simplest form.",
         ("Simplify 12 : 21", "Simplify 21 : 12", "12 green and 21 orange"),
         marks=(like(task="simplify", given=AMOUNTS)._replace(forms=TOGETHER),),
         near=(("simplify",) + AMOUNTS,)),
    Card("no_bottoms", SHARING, "Fractions in a ratio",
         "Simplify the ratio.", ("2/3 : 4/5", "4/5 : 2/3")),
    Card("share_total", SHARING, "Sharing money",
         "How much does each person get?",
         ("Share £120 in the ratio 3 : 5.", "Share £120 in the ratio 5 : 3."),
         marks=(shared("total", (0, 1)),)),
    Card("share_one", SHARING, "Sharing money", "How much does Ben get?",
         ("ratio 3 : 5. Ava gets £120",), marks=(shared("shares", (0,)),)),
    Card("share_extra", SHARING, "Sharing money",
         "How much does each person get?", ("3 : 5 … £120 more",),
         marks=(shared("difference", (0, 1)),)),
    Card("pile_k", SHARING, "Two numbers", "Find x and y.",
         ("x : y = 4 : 7 … y − x = 57",),
         marks=(like(task="pile_k", parts=LETTERS,
                     known={"kind": "difference", "value": str(GAP)}),)),
    Card("match_blues", SHARING, "Three colours", "Find green : blue : orange.",
         ("green : blue = 3 : 2 … blue : orange = 3 : 5",),
         marks=(like(task="combine", left=GREEN_BLUE, right=BLUE_ORANGE),)),
    Card("add_green", SHARING, "More counters", NEW_RATIO,
         ("12 green and 21 orange",), marks=(changed(AMOUNTS, (MORE, 0)),)),

    # The same counters, changed in three ways. Kept for revision.
    Card("green_in", SHARING, "Two colours", NEW_RATIO,
         ("8 green and 16 orange",), marks=(changed(START, (FOUR, 0)),)),
    Card("orange_out", SHARING, "Two colours", NEW_RATIO,
         ("8 green and 16 orange",), marks=(changed(START, (0, -FOUR)),)),
    Card("orange_flip", SHARING, "Two colours", NEW_RATIO,
         ("8 green and 16 orange",), marks=(changed(START, (FOUR, -FOUR)),)),

    Card("level_jars", PROBLEMS, "Two jars", AT_FIRST, ("2 : 5. Add 9 beads",),
         marks=(changed((6, 15), (FILL, 0)),)),
    Card("one_jar", PROBLEMS, "Two jars", AT_FIRST, ("2 : 5. Add 8 beads",),
         marks=(changed((12, 30), (BEADS, 0)),)),
    Card("move_beads", PROBLEMS, "Moving beads", AT_FIRST,
         ("5 : 3. Move 8 beads",), marks=(changed((20, 12), (-MOVED, MOVED)),)),
    Card("mix_paint", PROBLEMS, "Mixing paint",
         "Mix both tins. What is the new ratio?",
         ("1 : 2 … 3 : 1 … 6 litres of A are mixed with 8 litres of B",),
         marks=(like(task="mixture", first=TINS[0][0], first_volume=TINS[0][1],
                     second=TINS[1][0], second_volume=TINS[1][1]),)),
    Card("keep_bracket", PROBLEMS, "Find x", "What is the value of x?",
         ("(x + 7) : 3x = 2 : 5",),
         marks=(like(task="linear_parts", first=(1, BRACKET[0]),
                     second=(BRACKET[1], 0), ratio=BRACKET[2]),)),
    Card("build_fraction", PROBLEMS, "Two numbers",
         "Find the value of the fraction.",
         ("x : y = 2 : 5. Find the value of (2x + y)/(x + 2y)",),
         marks=(like(task="evaluate", ratio=BUILD, top=((2, 1, 0), (1, 0, 1)),
                     bottom=((1, 1, 0), (2, 0, 1))),)),
    Card("letters_apart", PROBLEMS, "Find the ratio",
         "What is x : y in its simplest form?", ("4x − 3y = 4y",),
         marks=(like(task="hidden", kind="equation", left=(APART[0], -APART[1]),
                     right=(0, APART[2])),)),
    Card("area_to_length", PROBLEMS, "Find the ratio", "Find x : y.",
         ("x² : y² = 25 : 49",), marks=(like(task="power", n=2, given=SQUARES),)),
    Card("all_pairs", PROBLEMS, "How many pairs?",
         "Find every possible pair (x, y).", ("4 : 9 … less than 36",),
         marks=(like(task="every", ratio=PAIRS, bound=LIMIT, offset=0),)),
)
