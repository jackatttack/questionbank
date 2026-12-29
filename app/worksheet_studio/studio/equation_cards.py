"""More equation cards: what a fraction covers, and what an answer means.

Role: present · Part of: worksheet_studio/teaching_cards

These follow the moves in algebra_cards.py. A bottom moves over as a
multiplication, and the whole top keeps a bracket when it is multiplied. Green
tiles hold what a bottom covers. The peach tile is still the piece that moves.
"""
from .card_ink import GOLD, INK
from .card_kit import (
    FOREST, RULE, RUST, Moves, moving, over, result, staying)


def over_to(c, bottom, end):
    """A bottom moves over, round the end of the line above it, to where it
    multiplies. It lands from above, clear of the maths in between."""
    c.bend(bottom.right, (end.x, bottom.y), end.above)


# ---- 1. What the line covers -------------------------------------------

def bar_covers_front(canvas):
    c = Moves(canvas, GOLD)
    c.row(280, [over("x", "5"), "+ 4", "=", "10"], size=46, eq=330)
    c.row(488, [over("x + 4", "5"), "=", "10"], size=46, eq=330)


def bar_covers(canvas):
    c = Moves(canvas)
    canvas.line(300, 140, 300, 632, RULE, 2)
    left, right, size = 172, 462, 25
    c.label(150, 146, "Only x is over 5", 17, 220, FOREST)
    c.label(450, 146, "All of x + 4 is over 5", 17, 230, FOREST)

    one = c.row(222, [over(staying("x"), "5"), moving("+ 4"), "=", "10"],
                size=size, eq=left)
    two = c.row(368, [over(staying("x"), moving("5")), "=", "10", moving("− 4")],
                size=size, eq=left)
    c.carry(one[1], two[3])
    c.label(74, 296, "Move 4 over", 15, 110)
    three = c.row(502, [staying("x"), "=", "6", "×", moving("5")],
                  size=size, eq=left)
    over_to(c, two[0].bottom[0], three[4])
    c.label(74, 452, "Move 5 over", 15, 110)
    c.row(590, ["x", "=", "30"], size=34, eq=left)

    one = c.row(222, [over(staying("x + 4"), moving("5")), "=", "10"],
                size=size, eq=right)
    two = c.row(368, [staying("x"), moving("+ 4"), "=", "10", "×", moving("5")],
                size=size, eq=right)
    over_to(c, one[0].bottom[0], two[5])
    c.label(372, 316, "Move 5 over", 15, 110)
    three = c.row(502, ["x", "=", "50", moving("− 4")], size=size, eq=right)
    c.carry(two[1], three[3])
    c.label(370, 452, "Move 4 over", 15, 110)
    c.row(590, ["x", "=", "46"], size=34, eq=right)
    result(canvas, "x = 30     x = 46", "30 ÷ 5 + 4 = 10        50 ÷ 5 = 10",
           "Look at what the line covers before you move anything.")


# ---- 2. A bottom on each side ------------------------------------------

def both_bottoms_front(canvas):
    Moves(canvas, GOLD).row(384, [over("x + 2", "3"), "=", over("x + 10", "5")],
                            size=52)


def both_bottoms(canvas):
    c, eq = Moves(canvas), 290
    one = c.row(186, [over(staying("x + 2"), "3"), "=",
                      over(staying("x + 10"), moving("5"))], size=27, eq=eq)
    two = c.row(324, [over([moving("5"), "( x + 2 )"], moving("3")), "=",
                      "x + 10"], size=27, eq=eq)
    c.bend((one[2].bottom[0].x - 22, one[2].bottom[0].y + 12), (250, 246),
           two[0].top[0].above)
    c.label(500, 262, "Move 5 over.", 16, 150)
    c.label(500, 284, "It multiplies.", 16, 150)
    three = c.row(442, ["5", "( x + 2 )", "=", moving("3"), "( x + 10 )"],
                  size=27, eq=eq)
    c.bend((two[0].bottom[0].x + 22, two[0].bottom[0].y + 8), (300, 372),
           three[3].above)
    c.label(500, 372, "Move 3 over.", 16, 150)
    c.label(500, 394, "It multiplies.", 16, 150)
    c.row(516, ["5x + 10", "=", "3x + 30"], size=27, eq=eq)
    c.label(500, 508, "Expand", 16, 150)
    c.row(566, ["2x", "=", "20"], size=27, eq=eq)
    c.label(500, 550, "Move 10 over", 16, 160)
    c.label(500, 572, "Move 3x over", 16, 150)
    c.row(616, ["x", "=", "10"], size=30, eq=eq)
    c.label(500, 616, "Move 2 over", 16, 150)
    result(canvas, "x = 10", "12 ÷ 3 = 4        20 ÷ 5 = 4",
           "The whole top gets multiplied, so give it a bracket.")


# ---- 3. From a story to an equation ------------------------------------

def call_it_x_front(canvas):
    for y, words in ((270, "Ava has 12 more"), (326, "marbles than Tom."),
                     (434, "They have 54 marbles"), (490, "altogether.")):
        canvas.text(300, y, words, 40, GOLD, 520, True)


def call_it_x(canvas):
    c = Moves(canvas)
    for y, name, tile, why in (
            (168, "Tom", staying("x", 130), "We don't know, so call it x"),
            (242, "Ava", moving("x + 12", 130), "12 more than Tom")):
        canvas.text(92, y, name, 28, INK, 100, True)
        c.row(y, [tile], size=30, x=224)
        c.label(436, y, why, 17, 250)
    canvas.line(52, 292, 548, 292, RULE, 2)
    canvas.text(100, 346, "Together", 28, INK, 130, True)
    c.row(346, [staying("x"), "+", moving("x + 12"), "=", "54"], size=30, eq=420)
    c.row(422, ["2x", "+ 12", "=", "54"], size=30, eq=420)
    c.row(488, ["2x", "=", "42"], size=30, eq=420)
    c.row(554, ["x", "=", "21"], size=30, eq=420)
    c.label(150, 422, "Combine", 17, 180)
    c.label(150, 488, "Move 12 over", 17, 180)
    c.label(150, 554, "Move 2 over", 17, 180)
    canvas.text(300, 614, "x is how many Tom has, so Ava has  21 + 12 = 33",
                20, FOREST, 520, True)
    result(canvas, "Ava has 33", "21 + 33 = 54",
           "Go back and read who the question asks about.")


# ---- 4. When x disappears ----------------------------------------------

def x_goes(canvas):
    c = Moves(canvas)
    canvas.line(300, 140, 300, 632, RULE, 2)
    for middle, number, said, means, test in (
            (150, "12", "Always true", "Every x works", "x = 1:   15 = 15"),
            (450, "17", "Never true", "No x works", "x = 1:   15 is not 20")):
        eq = middle + 4
        c.row(176, ["3( x + 4 )", "=", "3x", "+ " + number], size=22, eq=eq + 6)
        c.label(middle, 226, "Expand", 16, 200)
        one = c.row(276, ["3x", "+ 12", "=", moving("3x"), "+ " + number],
                    size=22, eq=eq)
        two = c.row(388, ["3x", moving("− 3x"), "+ 12", "=", number],
                    size=22, eq=eq + 40)
        c.carry(one[3], two[1])
        c.label(middle + 78, 340, "Move 3x over", 15, 110)
        c.row(462, ["12", "=", number], size=36, eq=eq)
        canvas.text(middle, 530, said, 24, RUST, 270, True)
        canvas.text(middle, 576, means, 27, FOREST, 270, True)
        canvas.text(middle, 620, test, 17, INK, 270)
    result(canvas, "Infinitely many      No solutions",
           "Try any number for x and see.",
           "The x's cancel. Read what is left.")


# ---- 5. x on the bottom ------------------------------------------------

def x_below_front(canvas):
    Moves(canvas, GOLD).row(384, [over("45", "x + 1"), "=", "5"], size=56)


def x_below(canvas):
    c, eq = Moves(canvas), 270
    one = c.row(192, [over("45", moving("x + 1")), "=", "5"], size=32, eq=eq)
    two = c.row(346, ["45", "=", "5", moving("( x + 1 )")], size=32, eq=eq)
    over_to(c, one[0].bottom[0], two[3])
    c.label(488, 236, "Move the bottom over.", 17, 200)
    c.label(488, 260, "It multiplies.", 17, 200)
    three = c.row(426, ["45", "=", "5x", moving("+ 5")], size=32, eq=eq)
    c.label(484, 426, "Expand", 17, 150)
    four = c.row(522, ["45", moving("− 5"), "=", "5x"], size=32, eq=eq)
    c.carry(three[3], four[1])
    c.label(484, 478, "Move 5 over", 17, 150)
    c.row(602, ["8", "=", "x"], size=36, eq=eq)
    c.label(484, 602, "40 ÷ 5 = 8", 17, 150)
    result(canvas, "x = 8", "45 ÷ ( 8 + 1 ) = 45 ÷ 9 = 5",
           "You can't divide by 0, so here x can't be − 1.")


FRONTS = {}
GIVEN = {"bar_covers": bar_covers_front, "both_bottoms": both_bottoms_front,
         "call_it_x": call_it_x_front, "x_below": x_below_front}
BACKS = {
    "bar_covers": ("What does the line cover?", bar_covers),
    "both_bottoms": ("Move one bottom, then the other", both_bottoms),
    "call_it_x": ("Call one of them x", call_it_x),
    "x_goes": ("Read what is left", x_goes),
    "x_below": ("Get x off the bottom", x_below),
}
