"""Algebra teaching cards. Every equation is solved by making moves.

Role: present · Part of: worksheet_studio/teaching_cards

The teacher's method, and the only one to draw here:

    a term moves over the equals sign and changes sign
    combine what is left
    the number in front of x moves over as a division
    fractions are cleared first, one bottom at a time, to get one line

The peach tile is always the piece that moves, and mint tiles stay. Moves has
the shared pictures (card_kit.py), so a new card is mostly rows of tiles. The
words match questionbank/equation_moves.py, which prints the worked answers.
The equation cards are here. Each other topic has a file of its own, listed in
TOPICS.
"""
from . import algebraic_fraction_cards, bracket_cards, connected_cards
from . import curve_cards, equation_cards, factor_cards, formulae_cards
from . import inequality_cards, line_cards
from . import quadratic_cards, root_cards, sequence_cards, simultaneous_cards
from . import square_cards, term_cards
from .card_ink import FOREST, GOLD, PAPER
from .card_kit import RULE, RUST, Moves, result


# ---- The front ---------------------------------------------------------

def front(canvas, card):
    canvas.text(300, 130, card.title, 38, PAPER, bold=True)
    card_given(canvas, card)
    canvas.line(56, 640, 544, 640, "ffac62", 3)
    for i, words in enumerate(card.question.splitlines()):
        canvas.text(300, 712 + 42 * i, words, 21, PAPER)


def card_given(canvas, card):
    """What the question gives, in the middle of the page."""
    if card.key == "two_fractions":
        canvas.fraction(176, 400, "x", 3, 46, GOLD, 70)
        canvas.text(246, 400, "+", 42, GOLD, bold=True)
        canvas.fraction(316, 400, "x", 4, 46, GOLD, 70)
        canvas.text(436, 400, "= 14", 46, GOLD, 150, True)
    elif card.key in GIVEN:                  # what is given is a graph
        GIVEN[card.key](canvas)
    elif card.key in FRONTS:
        for i, parts in enumerate(FRONTS[card.key]):
            Moves(canvas, GOLD).row(400 + 110 * i, parts,
                                    size=fits(canvas, parts))
    else:
        lines = [line for words in card.shows for line in words.split(" … ")]
        top = 400 - 55 * (len(lines) - 1)
        for i, equation in enumerate(lines):
            canvas.text(300, top + 110 * i, equation.replace("-", "−"), 52,
                        GOLD, 505, True)


def fits(canvas, parts, size=52, widest=520):
    """As large as a front allows."""
    moves = Moves(canvas, GOLD)
    while size > 24 and sum(moves.room(part, size) for part in parts) + (
            size * .5 * (len(parts) - 1)) > widest:
        size -= 2
    return size


# ---- 1. Two steps ------------------------------------------------------

def two_moves(canvas):
    c = Moves(canvas)
    c.maths(133, 172, "4x")
    c.tile(228, 172, "+ 19", moving=True)
    c.equals(310, 172)
    c.maths(390, 172, "43")
    c.swoop(228, 208, 492, 262)
    c.label(120, 238, "Move 19 over")
    c.maths(228, 300, "4x")
    c.equals(310, 300)
    c.maths(390, 300, "43")
    c.tile(492, 300, "− 19", moving=True)
    canvas.line(52, 362, 548, 362, RULE, 2)
    c.divide(420, 130, "4", "24")
    c.label(92, 520, "Move 4 over", room=120)
    c.label(92, 544, "as a division", room=120)
    result(canvas, "x = 6", "4 × 6 + 19 = 43",
           "Moving over:   + becomes −   and   × becomes ÷")


# ---- 2. A sign belongs to its term -------------------------------------

def whole_term(canvas):
    c = Moves(canvas)
    sides = (
        (0, "15", "− 2x", True, "− 15", "− 2x", "− 2", "− 8"),
        (296, "2x", "− 15", False, "+ 15", "2x", "2", "22"))
    for shift, one, two, first, moved, left, number, total in sides:
        c.tile(shift + 53, 180, one, 56, first, 23, 48)
        c.tile(shift + 120, 180, two, 66, not first, 23, 48)
        c.equals(shift + 172, 180, 23)
        c.maths(shift + 202, 180, "7", 23)
        c.swoop(shift + (53 if first else 120), 211, shift + 252, 262)
        c.label(shift + 72, 250, "Move %s over" % ("15" if first else "− 15"), 14, 110)
        c.tile(shift + 120, 294, left, 66, False, 23, 48)
        c.equals(shift + 172, 294, 23)
        c.maths(shift + 202, 294, "7", 23)
        c.tile(shift + 252, 294, moved, 62, True, 23, 48)
        c.divide(400, 140, number, total, tile_x=shift + 82, eq=shift + 172,
                 right=shift + 238, size=23, wide=50, high=48)
        c.label(shift + 62, 612, "Move %s over" % number, 14, 110)
    canvas.line(300, 150, 300, 630, RULE, 2)
    canvas.text(300, 688, "The whole piece moves over, then its sign changes.",
           18, PAPER)
    canvas.text(152, 737, "x = 4", 31, GOLD, bold=True)
    canvas.text(448, 737, "x = 11", 31, GOLD, bold=True)
    canvas.text(152, 799, "15 − 2 × 4 = 7", 20, PAPER)
    canvas.text(448, 799, "2 × 11 − 15 = 7", 20, PAPER)


# ---- 3. The unknown on both sides --------------------------------------

def both_sides(canvas):
    c = Moves(canvas)
    c.maths(228, 172, "5x")
    c.equals(310, 172)
    c.tile(390, 172, "2x", 74, True)
    c.maths(478, 172, "+ 36")
    c.swoop(390, 208, 228, 262)
    c.label(118, 226, "Move 2x over")
    c.maths(133, 300, "5x")
    c.tile(228, 300, "− 2x", 96, True)
    c.equals(310, 300)
    c.maths(390, 300, "36")
    canvas.line(52, 362, 548, 362, RULE, 2)
    c.divide(420, 130, "3", "36")
    c.label(492, 420, "Combine", room=120)
    c.label(92, 520, "Move 3 over", room=120)
    c.label(92, 544, "as a division", room=120)
    result(canvas, "x = 12", "5 × 12 = 60        2 × 12 + 36 = 60",
           "2x moves over as − 2x.")


# ---- 4. Subtracting a bracket ------------------------------------------

def minus_bracket(canvas):
    c = Moves(canvas)

    def over(x, u, y, top):
        """A curve over the line, from the multiplier to a term."""
        points = [(x + (u - x) * t, y - top * 4 * t * (1 - t))
                  for t in [i / 40 for i in range(41)]]
        canvas.path(points, RUST, 3)
        for dx in (-10, 9):
            canvas.line(u, y, u + dx, y - 12, RUST, 3)

    y = 208
    c.maths(72, y, "20", 25)
    c.tile(140, y, "− 3", 66, True, 25, 46)
    canvas.text(186, y, "(", 30, FOREST)
    c.tile(222, y, "x", 50, False, 25, 46)
    c.tile(292, y, "− 2", 66, False, 25, 46)
    canvas.text(338, y, ")", 30, FOREST)
    c.equals(372, y, 25)
    c.maths(420, y, "5", 25)
    over(144, 220, y - 31, 22)
    over(136, 294, y - 31, 48)
    c.label(505, y, "Expand", 15, 120)

    y = 276
    c.maths(118, y, "20", 25)
    c.tile(208, y, "− 3x", 82, True, 25, 46)
    c.tile(304, y, "+ 6", 66, True, 25, 46)
    c.equals(372, y, 25)
    c.maths(420, y, "5", 25)
    c.label(505, y, "− 3 × − 2 = + 6", 15, 130)

    y = 342
    c.tile(208, y, "26", 60, True, 25, 46)
    c.maths(304, y, "− 3x", 25)
    c.equals(372, y, 25)
    c.maths(420, y, "5", 25)
    c.label(505, y, "Combine", 15, 120)
    c.swoop(208, y + 28, 500, y + 60)
    c.label(118, y + 48, "Move 26 over", 15, 130)
    y = 428
    c.maths(304, y, "− 3x", 25)
    c.equals(372, y, 25)
    c.maths(420, y, "5", 25)
    c.tile(500, y, "− 26", 76, True, 25, 46)
    c.divide(494, 92, "− 3", "− 21", tile_x=262, eq=372, right=454,
             size=25, wide=60, high=46)
    c.label(130, 556, "Move − 3 over", 15, 130)
    c.label(130, 580, "as a division", 15, 130)
    result(canvas, "x = 7", "20 − 3 × (7 − 2) = 20 − 15 = 5",
           "− 3 multiplies everything in the bracket.")


# ---- 5. Two fractions --------------------------------------------------

def two_fractions(canvas):
    c = Moves(canvas)
    one, plus, two, eq, right = 130, 180, 230, 310, 390

    def row(y, first, second, total, clear=None):
        """Terms are words, or (top, bottom). clear is the bottom to go next."""
        for x, term in ((one, first), (two, second)):
            if type(term) is tuple:
                top, bottom = term
                c.maths(x, y - 23, top, 24)
                canvas.line(x - 27, y, x + 27, y, FOREST, 2.6)
                if bottom == clear:
                    c.tile(x, y + 27, bottom, 38, True, 24, 38)
                else:
                    c.maths(x, y + 25, bottom, 24)
            else:
                c.maths(x, y, term, 27)
        c.maths(plus, y, "+", 25)
        c.equals(eq, y, 27)
        c.maths(right, y, total, 27)

    def every_term(y, number):
        for x in (one, two, right):
            c.label(x, y, "× " + number, 18, 60)
        c.label(500, y - 12, "Multiply", 16, 120)
        c.label(500, y + 12, "through by " + number, 16, 120)

    row(168, ("x", "3"), ("x", "4"), "14", "4")
    every_term(234, "4")
    row(292, ("4x", "3"), "x", "56", "3")
    every_term(357, "3")
    row(400, "4x", "3x", "168")
    c.label(500, 400, "One line", 16, 120)
    c.divide(470, 108, "7", "168", high=48, size=27)
    c.label(500, 470, "Combine", 16, 120)
    c.label(92, 566, "Move 7 over", room=120)
    c.label(92, 590, "as a division", room=120)
    result(canvas, "x = 24", "24 ÷ 3 + 24 ÷ 4 = 8 + 6 = 14",
           "Multiply every term, on both sides.")


BACKS = {
    "two_moves": ("Two moves to free x", two_moves),
    "whole_term": ("The sign moves with its term", whole_term),
    "both_sides": ("Get the x's together", both_sides),
    "minus_bracket": ("Expand, then make your moves", minus_bracket),
    "two_fractions": ("Get it on one line", two_fractions),
}

TOPICS = (equation_cards, factor_cards, formulae_cards, inequality_cards, bracket_cards, simultaneous_cards,
          sequence_cards, line_cards, algebraic_fraction_cards, term_cards,
          quadratic_cards, square_cards, curve_cards, root_cards,
          connected_cards)
FRONTS, SECOND, GIVEN = {}, {}, {}
for topic in TOPICS:
    BACKS.update(topic.BACKS)
    FRONTS.update(topic.FRONTS)
    SECOND.update(getattr(topic, "SECOND", {}))
    GIVEN.update(getattr(topic, "GIVEN", {}))
