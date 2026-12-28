"""The illustrated pages behind a facts card, drawn with the pen.

Role: present · Part of: worksheet_studio/facts

    faces(pages)        a goodink Page for each, to go in GoodNotes
    pictures(pages)     the same pages as SVG, to go in a PDF

pages come from questionbank/reference_pages.py. DRAWINGS has one function for
each key. They are built from the same kits as the teaching cards, so a page
looks like the cards of its topic, and its numbers come from the same place.
"""
from fractions import Fraction
from functools import lru_cache

from goodink import my_hand
from questionbank import reference_pages
from questionbank.teaching_cards import BAG, SPINS

from . import (
    book_club_cards, connected_cards, proportion_cards, race_day_cards,
    rates_cards, ratio_cards, sports_day_cards, square_cards, trig_cards)
from .card_ink import BLUE, GREEN, INK, PAPER, RED, Canvas
from .card_kit import arrow, result
from .chance_kit import (
    EMPTY, SOLID, blocks, counter_row, dial, out_of, tray, tries)

# ---- Numbers (editable) ------------------------------------------------

STRIP = "RRRRGGGBBB"         # ten equal sections, 4 of them red
TOTAL = 30                   # counters, of which the same share is red
SUCCESS = Fraction(1, 2)     # each time
ATTEMPTS = 3


# ---- Probability foundations -------------------------------------------

def what_is_left(c):
    red = STRIP.count("R")
    share = {letter: STRIP.count(letter) / len(STRIP) for letter in "RGB"}
    c.text(300, 150, "Ten equal sections on a spinner", 20, INK)
    blocks(c, 52, 196, [SOLID[letter] for letter in STRIP], 46, 59, 50, STRIP)
    for x, letter, name in ((150, "R", "Red"), (325, "G", "Green"),
                            (475, "B", "Blue")):
        c.text(x, 293, "%s   %s" % (name, share[letter]), 17, SOLID[letter],
               bold=True)
    c.text(300, 384, "What counts as “not red”?", 24, BLUE, bold=True)
    blocks(c, 52, 436, [EMPTY] * red + [GREEN] * (len(STRIP) - red), 46, 59, 50,
           STRIP)
    c.text(351, 547, "Green or blue", 19, GREEN)
    c.text(351, 596, "%s + %s = %.1f" % (share["G"], share["B"],
                                         share["G"] + share["B"]), 23, GREEN,
           bold=True)
    result(c, "P(not red) = 1 − %s = %.1f" % (share["R"], 1 - share["R"]),
           "Red and not red add up to 1.", "P(not A) = 1 − P(A)")


def part_and_whole(c):
    share = STRIP.count("R") / len(STRIP)
    red = round(share * TOTAL)
    c.text(300, 157, "A counter is picked at random. P(red) = %s" % share, 19)
    row = "R" * (red // 3) + "B" * (10 - red // 3)
    counter_row(c, 75, 233, row * 3, 10)
    c.text(151, 391, "%d red" % red, 20, RED, bold=True)
    c.text(402, 391, "%d blue" % (TOTAL - red), 20, BLUE, bold=True)
    for y, words, line, colour in (
            (500, "Find the part", "%s × %d = %d" % (share, TOTAL, red), RED),
            (583, "Find the total", "%d ÷ %s = %d" % (red, share, TOTAL), BLUE)):
        c.text(120, y, words, 18, colour, bold=True)
        c.text(386, y, line, 26, colour, bold=True)
    result(c, "Total = part ÷ probability",
           "Check   %d out of %d is %d%%." % (red, TOTAL, 100 * share),
           "Part = probability × total")


def prediction(c):
    sections, spins, seen = SPINS
    share = Fraction(1, len(sections))
    expected = share * spins
    dial(c, 141, 236, 92, sections, "R")
    c.text(393, 173, "Equally likely sections", 20, BLUE)
    c.fraction(390, 240, "red sections", "all sections", 17, INK, 148)
    c.text(514, 240, "= %s" % share, 18, RED)
    c.text(391, 312, "P(not red) = 1 − %s = %s" % (share, 1 - share), 17, GREEN)
    for y, words, line, how, count in (
            (376, "Expected number", "%s × %d = %s" % (share, spins, expected),
             "probability × trials", int(expected)),
            (518, "Relative frequency", "%d ÷ %d = %s" % (
                seen, spins, seen / spins), "reds observed ÷ trials", seen)):
        c.text(171, y, words, 20, BLUE, bold=True)
        c.text(445, y, line, 20, RED, bold=True)
        c.text(300, y + 36, how, 16, GREEN)
        blocks(c, 51, y + 59, out_of(count, spins))
    result(c, "%s expected. %d observed." % (expected, seen),
           "Would another %d spins give the same result?" % spins,
           "Each block stands for one spin.")


# ---- Probability trees -------------------------------------------------

def does_it_go_back(c):
    red, blue = BAG
    c.text(300, 146, "%d red, %d blue. Your first random pick was red." % BAG, 18)
    for y, words, gone in ((292, "Put it back", ()),
                           (519, "Leave it out", (red - 1,))):
        c.text(210, y - 92, words, 20, BLUE, bold=True)
        tray(c, 210, y, "R" * red + "B" * blue, 1.12, gone=gone, letter=14)
        c.text(481, y - 55, "P(red next)", 16, RED)
        c.fraction(481, y + 10, red - len(gone), red + blue - len(gone), 28, RED,
                   54)
    result(c, "Same bag or one fewer?",
           "Count what is in the bag before the next draw.",
           "The five blue counters stay put.")


def one_of_each(c):
    red, blue = BAG
    every = red + blue
    top, bottom = red * blue, every * (every - 1)
    c.text(300, 146, "Draw twice at random without replacement.", 18)
    c.text(300, 194, "%d red and %d blue counters" % BAG, 20, BLUE, bold=True)
    for y, order in ((296, "RB"), (498, "BR")):
        for i, letter in enumerate(order):
            x, colour = 95 + i * 182, SOLID[letter]
            c.circle(x, y, 33, colour, colour)
            c.text(x, y, letter, 22, PAPER, bold=True)
            c.fraction(x, y + 78, red if letter == "R" else blue, every - i, 18,
                       colour, 33)
        arrow(c, 140, y, 230, y, GREEN)
        c.text(185, y - 31, "then", 15, GREEN)
        c.text(185, y + 78, "×", 24, GREEN)
        c.text(388, y + 78, "=", 23, INK)
        c.fraction(476, y + 78, top, bottom, 20, GREEN, 51)
    c.text(476, 472, "OR", 21, RED, bold=True)
    result(c, "%d/%d + %d/%d = %s" % (top, bottom, top, bottom,
                                      Fraction(2 * top, bottom)),
           "Check   the two orders have equal chances.",
           "Multiply along each route. Add the two orders.")


def first_success(c):
    miss = 1 - SUCCESS
    none = miss ** ATTEMPTS
    c.text(300, 150, "Up to three independent tries. P(success) = %s" % SUCCESS,
           18)
    tries(c, 86, 424, ATTEMPTS, SUCCESS)
    c.text(300, 526, "Only one route has no successes.", 20, RED, bold=True)
    c.text(300, 585, " × ".join([str(miss)] * ATTEMPTS) + " = %s" % none, 24, RED)
    ways = [miss ** i * SUCCESS for i in range(ATTEMPTS)]
    result(c, "1 − %s = %s" % (none, 1 - none),
           "Check   %s = %s" % (" + ".join(map(str, ways)), sum(ways)),
           "P(at least one success) = 1 − P(none)")


DRAWINGS = {
    "what_is_left": what_is_left, "part_and_whole": part_and_whole,
    "prediction": prediction, "does_it_go_back": does_it_go_back,
    "one_of_each": one_of_each, "first_success": first_success,
    # These pages are drawn beside the cards that they go with.
    **race_day_cards.PAGES, **sports_day_cards.PAGES, **book_club_cards.PAGES,
    **trig_cards.PAGES, **ratio_cards.PAGES,
    **rates_cards.PAGES, **proportion_cards.PAGES,
    **square_cards.PAGES, **connected_cards.PAGES,
}


# ---- Pages -------------------------------------------------------------

def render(page, hand=None):
    """A Canvas, with the page's place among its ladder's own."""
    mine = reference_pages.pages_for(page.ladder)
    canvas = Canvas(hand or my_hand())
    family = page.family or page.ladder.split(".")[0].upper()
    canvas.text(154, 35, family + "    /    FACTS", 9, BLUE, 242)
    if page.tier == reference_pages.HIGHER:
        canvas.text(476, 35, "HIGHER", 10, RED)
    canvas.text(550, 35, "%d of %d" % (mine.index(page) + 1, len(mine)), 10, BLUE)
    canvas.text(300, 83, page.heading, 34, BLUE, bold=True)
    DRAWINGS[page.key](canvas)
    return canvas


def faces(pages, hand=None):
    return [render(page, hand).page for page in pages]


@lru_cache(maxsize=None)
def drawing(page):
    return render(page).svg()


def pictures(pages):
    """Kept, so that a second PDF does not draw them again."""
    return [drawing(page) for page in pages]
