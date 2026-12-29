"""Probability teaching cards: foundations and trees.

Role: content · Part of: questionbank/teaching_cards · Pure
"""
from fractions import Fraction

from .teaching_card import Card, Mark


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