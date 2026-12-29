"""Factorising cards: a bracket put back, one step harder each time.

Role: present · Part of: worksheet_studio/teaching_cards

Green is what the terms share, and it goes outside. Peach is what is left, and
it goes inside. Every answer is checked by expanding. two_numbers, the first
quadratic, is in bracket_cards.py. opposite_signs is in quadratic_cards.py.
"""
from .card_ink import INK
from .card_kit import FOREST, RULE, Moves, moving, result, staying


def shared(canvas, first, second, outside, inside):
    """Two terms split up, and what they share taken outside a bracket.

    first and second are (the term, what is shared, what is left)."""
    c = Moves(canvas)
    c.row(168, [first[0], second[0]], size=42, gap=.4)
    canvas.line(52, 224, 548, 224, RULE, 2)
    rows = []
    for y, (term, both, left) in ((292, first), (374, second)):
        rows.append(c.row(y, [term, "=", staying(both, 84), "×",
                              moving(left, 84)], size=32, eq=218))
    c.label(rows[0][2].x, 246, "in both", 16, 120, FOREST)
    c.label(rows[0][4].x, 246, "left over", 16, 120)
    end = c.row(540, [staying(outside), "(", *(moving(part) for part in inside),
                      ")"], size=42, gap=.24)
    c.bend((rows[1][2].x - 8, rows[1][2].below[1]), (rows[1][2].x - 40, 460),
           end[0].above, "174e42")
    c.bend((rows[1][4].x, rows[1][4].below[1]), (rows[1][4].x + 6, 460),
           (end[3].x, end[3].above[1]))
    c.label(134, 478, "goes outside", 16, 150, FOREST)
    c.label(500, 478, "goes inside", 16, 150)


# ---- 1. Common factors -------------------------------------------------

def take_out(canvas):
    shared(canvas, ("8x", "4", "2x"), ("+ 28", "4", "+ 7"), "4", ("2x", "+ 7"))
    result(canvas, "4( 2x + 7 )", "Expand it:   4 × 2x + 4 × 7 = 8x + 28",
           "4 is the biggest number that goes into both.")


def take_out_x(canvas):
    shared(canvas, ("14x²", "7x", "2x"), ("+ 21x", "7x", "+ 3"), "7x",
           ("2x", "+ 3"))
    result(canvas, "7x( 2x + 3 )", "Expand it:   7x × 2x + 7x × 3 = 14x² + 21x",
           "Take out the biggest number, and every x they share.")


# ---- 2. No x term ------------------------------------------------------

def no_middle(canvas):
    c = Moves(canvas)
    c.row(158, ["x²", "− 900"], size=38, gap=.4)
    c.row(238, ["x²", moving("+ 0x"), staying("− 900")], size=38, gap=.4)
    c.label(516, 238, "No x's, so 0x", 16, 130)
    canvas.line(52, 292, 548, 292, RULE, 2)
    canvas.text(300, 328, "Times to − 900 and add to 0", 21, INK, 480)
    c.row(388, ["30", "×", "− 30", "=", staying("− 900")], size=29, eq=330)
    c.row(454, ["30", "+", "− 30", "=", moving("0")], size=29, eq=330)
    c.row(556, ["(", "x", moving("+ 30"), ")", "(", "x", moving("− 30"), ")"],
          size=36, gap=.22)
    c.label(300, 616, "Same number, one plus and one minus", 17, 440)
    result(canvas, "( x + 30 )( x − 30 )",
           "Expand it:   x² − 30x + 30x − 900.   The x's cancel.",
           "A square take away a square always works like this.")


# ---- 3. A number in front ----------------------------------------------

def split_middle(canvas):
    c = Moves(canvas)
    c.row(150, [staying("2x²"), moving("+ 13x"), staying("+ 15")], size=34)
    canvas.text(300, 206, "2 × 15 = 30.   Times to 30 and add to 13:", 19, INK,
                500)
    c.row(250, ["3", "×", "10", "= 30"], size=25, x=180, gap=.3)
    c.row(250, ["3", "+", "10", "= 13"], size=25, x=420, gap=.3)
    canvas.line(52, 288, 548, 288, RULE, 2)
    c.label(300, 316, "Split 13x into 10x and 3x", 17, 440)
    top = c.row(364, ["2x²", moving("+ 10x"), moving("+ 3x"), "+ 15"], size=31,
                gap=.45)
    canvas.line(300, 338, 300, 392, RULE, 2)
    low = c.row(474, ["2x", staying("( x + 5 )"), "+ 3", staying("( x + 5 )")],
                size=31, gap=.3)
    c.bend(((top[0].x + top[1].x) / 2, 398), (186, 420),
           ((low[0].x + low[1].x) / 2, 438))
    c.bend(((top[2].x + top[3].x) / 2, 398), (414, 420),
           ((low[2].x + low[3].x) / 2, 438))
    c.label(300, 422, "Factorise each half", 15, 150)
    canvas.text(300, 528, "The same bracket twice, so take it out.", 18, FOREST,
                480)
    c.row(588, [staying("( x + 5 )"), "(", "2x", "+ 3", ")"], size=36, gap=.22)
    result(canvas, "( x + 5 )( 2x + 3 )", "Expand it:   2x² + 3x + 10x + 15",
           "If the two brackets don't match, check your pair.")


FRONTS = {}
BACKS = {
    "take_out": ("What goes into both?", take_out),
    "take_out_x": ("Numbers and letters", take_out_x),
    "no_middle": ("Put in 0x", no_middle),
    "split_middle": ("Split the middle", split_middle),
}
