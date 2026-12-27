"""Probability cards: the pairs that go in a lesson.

Role: present · Part of: worksheet_studio/teaching_cards

Every number comes from teaching_cards.py, and every sum is worked out from it.
Red counters are red and wanted results are green. A front shows what is given
and nothing else. The pages for reference are in reference_drawings.py.
"""
from fractions import Fraction
from itertools import product

from questionbank.probability_trees import picture
from questionbank.teaching_cards import (
    BAG, COIN_TESTS, COUNTERS, GAMES, SPINS, TOSSES)
from .card_ink import BLUE, GOLD, GREEN, INK, PAPER, RED
from .card_kit import arrow, question_page, result
from .chance_kit import (
    blocks, dial, history, out_of, tray, tree, trial_dots)
from .chance_kit import product as along


# ---- One counter -------------------------------------------------------

def counter_front(c):
    c.box(34, 247, 532, 270, PAPER)
    tray(c, 300, 382, COUNTERS, 1.7)


def counter_back(c):
    blue, every = COUNTERS.count("B"), len(COUNTERS)
    tray(c, 300, 292, COUNTERS, 1.7, wanted="B")
    c.text(300, 461, "Three colours. Are they equally likely?", 19, BLUE)
    c.fraction(215, 549, "blue counters", "all counters", 21, GREEN, 176)
    c.text(340, 549, "=", 23, INK)
    c.fraction(401, 549, blue, every, 23, GREEN, 50)
    result(c, "P(blue) = %d/%d" % (blue, every),
           "The other %d out of %d are red or green." % (every - blue, every),
           "Each counter has the same chance.")


# ---- Two games ---------------------------------------------------------

def games_front(c):
    c.text(300, 238, "You play two independent games.", 20, PAPER)
    for x, name, chance in ((172, "First game", GAMES[0]),
                            (428, "Second game", GAMES[1])):
        c.text(x, 328, name, 22, PAPER)
        c.fraction(x, 424, chance.numerator, chance.denominator, 36, GOLD, 65)
    c.text(300, 559, "These are your chances of winning.", 19, PAPER)


def games_tree(routes):
    first, second = GAMES
    return picture({
        "W": str(first), "M": str(1 - first),
        "WW": str(second), "WM": str(1 - second),
        "MW": str(second), "MM": str(1 - second)}, routes)


def games(routes, check, rule):
    def draw(c):
        figure = games_tree(routes)
        c.text(190, 158, "W = win       M = miss", 17, BLUE)
        tree(c, figure, 42, 392)
        parts = [along(figure, route)[1] for route in routes]
        result(c, " + ".join(map(str, parts)) + " = %s" % sum(parts), check, rule)
    return draw


# ---- Two draws ---------------------------------------------------------

def draws_front(c):
    red, blue = BAG
    c.text(300, 343, "%d red counters" % red, 35, GOLD, bold=True)
    c.text(300, 460, "%d blue counters" % blue, 35, PAPER, bold=True)


def draws_back(c):
    red, blue = BAG
    items, every = "R" * red + "B" * blue, red + blue
    for y, words, gone in ((245, "First draw", ()),
                           (510, "If the first was red", (red - 1,))):
        c.text(210, y - 105, words, 19, BLUE)
        tray(c, 210, y, items, 1.12, gone=gone, letter=14)
        c.fraction(477, y, red - len(gone), every - len(gone), 31, RED, 57)
    arrow(c, 260, 323, 260, 373)
    c.text(430, 354, "One red out of the bag", 16, RED)
    chance = Fraction(red, every) * Fraction(red - 1, every - 1)
    result(c, "%d/%d × %d/%d = %s" % (red, every, red - 1, every - 1, chance),
           "There are still five blue counters.", "Red first AND red second")


# ---- What to expect ----------------------------------------------------

def spinner_front(c):
    c.circle(300, 402, 155, PAPER, PAPER)
    dial(c, 300, 402, 151, SPINS[0], "R")


def spinner_back(c):
    sections, spins, seen = SPINS
    expected = spins // len(sections)
    dial(c, 128, 239, 85, sections, "R")
    c.text(390, 208, "One red section out of four", 18, BLUE)
    c.text(390, 274, "1/%d × %d = %d" % (len(sections), spins, expected), 28,
           RED, bold=True)
    for y, count, words in ((397, expected, "Expected"),
                            (540, seen, "One possible result")):
        c.text(222, y - 40, words, 19, BLUE)
        c.text(493, y - 40, count, 24, RED, bold=True)
        blocks(c, 51, y, out_of(count, spins))
    result(c, "Expected reds = %d" % expected, "Could you get fewer than five?",
           "Probability × number of spins")


# ---- More evidence -----------------------------------------------------

def coin_back(c):
    for y, (heads, tosses) in zip((205, 328), COIN_TESTS):
        rows = tosses // 8
        middle = y + (rows - 1) * 14.5
        trial_dots(c, 79, y, heads, tosses)
        c.fraction(391, middle, heads, tosses, 23, GREEN, 51)
        c.text(494, middle, "= %s" % (heads / tosses), 22, BLUE)
    c.text(199, 266, "Filled dots are heads.", 16, GREEN)
    result(c, "Trust the %d tosses more" % COIN_TESTS[1][1],
           "One toss matters more in a sample of eight.",
           "Relative frequency = heads ÷ tosses")


# ---- Three tosses. Optional --------------------------------------------

def tosses_back(c):
    every = ["".join(row) for row in product("HT", repeat=TOSSES)]
    wanted = [row for row in every if row.count("H") == 2]
    for i, row in enumerate(every):
        history(c, 78 + 275 * (i // 4), 212 + 107 * (i % 4), row,
                wanted=row in wanted)
    result(c, "P(exactly two heads) = %d/%d" % (len(wanted), len(every)),
           "All eight orders are equally likely.",
           "One tail can come first, second or last.")


FRONTS = {
    "one_counter": counter_front, "exactly_one": games_front,
    "at_least_one": games_front, "two_draws": draws_front,
    "fair_spinner": spinner_front,
    "testing_coin": tuple("%d heads in %d tosses" % test for test in COIN_TESTS),
    "three_tosses": ("A fair coin", "Three independent tosses"),
}
BACKS = {
    "one_counter": ("Count the counters", counter_back),
    "exactly_one": ("Exactly one win", games(
        ["WM", "MW"], "Two wins would be one too many.",
        "Win one and miss the other.")),
    "at_least_one": ("At least one win", games(
        ["WW", "WM", "MW"], "Only two misses are left out.",
        "Two wins count too.")),
    "two_draws": ("One red has gone", draws_back),
    "fair_spinner": ("Would %d reds surprise you?" % SPINS[2], spinner_back),
    "testing_coin": ("Same share. More evidence.", coin_back),
    "three_tosses": ("Where can the tail go?", tosses_back),
}
SECOND = {}


def front(c, card):
    question_page(c, card, FRONTS[card.key])
