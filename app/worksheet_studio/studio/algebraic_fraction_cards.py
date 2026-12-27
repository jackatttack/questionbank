"""Algebraic fraction cards: tiles over tiles.

Role: present · Part of: worksheet_studio/teaching_cards

A bracket is one tile, so it cancels whole or not at all. To add or take away,
each fraction gets the bottom that it is missing, on the top as well.
"""
from .card_ink import INK
from .card_kit import (
    FOREST, RULE, RUST, Moves, moving, over, result, staying, strike)


def cancel_factor(canvas):
    c = Moves(canvas)
    c.row(180, [over(["6x", "+ 54"], ["x", "+ 9"])], size=28, x=230)
    c.label(462, 178, "Factorise the top", 17, 160)
    two = c.row(334, [over([staying("6"), moving("( x + 9 )")],
                           moving("( x + 9 )"))], size=28, x=230)
    c.bend((230, 240), (230, 250), (230, 268), FOREST)
    c.row(334, ["=", "6"], size=28, x=370)
    strike(canvas, two[0].top[1], two[0].bottom[0])
    c.label(484, 334, "One whole bracket", 15, 140)
    c.label(484, 356, "over another", 15, 140)
    canvas.line(52, 424, 548, 424, RULE, 2)
    canvas.text(300, 456, "This one does not cancel", 19, RUST, 480, True)
    c.row(544, [over(["x", staying("+ 54")], ["x", staying("+ 9")])], size=26,
          x=170)
    canvas.text(410, 526, "x is added on here.", 18, INK, 260)
    canvas.text(410, 554, "Only things that", 18, INK, 260)
    canvas.text(410, 582, "multiply can cancel.", 18, INK, 260)
    result(canvas, "6", "x = 1:   60 ÷ 10 = 6        x cannot be − 9",
           "Factorise first. Cancel whole brackets.")


def cancel_quadratic(canvas):
    c = Moves(canvas)
    c.row(180, [over(["x²", "+ 11x", "+ 24"], ["x", "+ 3"])], size=28, x=236)
    c.label(480, 156, "times to 24", 17, 150)
    c.label(480, 182, "add to 11", 17, 150)
    canvas.text(480, 214, "3 and 8", 24, RUST, 150, True)
    two = c.row(390, [over([moving("( x + 3 )"), staying("( x + 8 )")],
                           moving("( x + 3 )"))], size=30, x=236)
    c.bend((236, 246), (236, 280), (236, 312), FOREST)
    strike(canvas, two[0].top[0], two[0].bottom[0])
    c.label(480, 382, "The same bracket,", 16, 150)
    c.label(480, 406, "top and bottom", 16, 150)
    c.bend((290, 458), (300, 500), (300, 534), FOREST)
    c.row(576, [staying("x + 8")], size=34)
    result(canvas, "x + 8", "x = 1:   36 ÷ 4 = 9,   and 1 + 8 = 9",
           "x cannot be − 3, because the bottom would be 0.")


def opposite(canvas):
    c = Moves(canvas)
    c.row(180, [over([staying("12"), moving("− x")],
                     [moving("x"), staying("− 12")])], size=30)
    c.label(484, 168, "Same pieces,", 17, 150)
    c.label(484, 192, "opposite signs", 17, 150)
    c.bend((300, 250), (300, 282), (300, 312), FOREST)
    c.label(424, 282, "Take − 1 out of the top", 16, 190)
    two = c.row(390, [over([moving("− 1"), staying("( x − 12 )")],
                           staying("( x − 12 )"))], size=30)
    strike(canvas, two[0].top[1], two[0].bottom[0])
    canvas.line(52, 478, 548, 478, RULE, 2)
    canvas.text(300, 516, "Expand to check", 17, INK, 480)
    c.row(576, [moving("− 1"), "( x − 12 )", "=", "− x + 12", "=", "12 − x"],
          size=25)
    result(canvas, "− 1", "x = 13:   − 1 ÷ 1 = − 1        x cannot be 12",
           "Backwards brackets cancel to − 1.")


def common_bottom(canvas):
    c = Moves(canvas)
    one = c.row(172, [over("4", "x"), "+", over("5", "( x + 2 )")], size=28,
                gap=.9)
    c.label(498, 160, "Neither bottom", 15, 130)
    c.label(498, 182, "has the other", 15, 130)
    two = c.row(330, [over(["4", moving("( x + 2 )")], ["x", moving("( x + 2 )")]),
                      "+", over(["5", moving("x")], ["( x + 2 )", moving("x")])],
                size=25, gap=.7)
    c.join(one[0], two[0], FOREST)
    c.join(one[2], two[2], FOREST)
    c.label(292, 238, "Give each the", 14, 100)
    c.label(292, 258, "bit it is missing", 14, 100)
    three = c.row(464, [over(["4( x + 2 )", "+ 5x"], "x( x + 2 )")], size=25)
    c.label(500, 452, "Same bottom,", 15, 130)
    c.label(500, 474, "so add the tops", 15, 130)
    c.row(580, [over("9x + 8", "x( x + 2 )")], size=27)
    c.label(500, 568, "4x + 8 + 5x", 16, 130)
    c.label(500, 590, "is 9x + 8", 16, 130)
    result(canvas, "(9x + 8) / x(x + 2)", "x = 1:   4 + 5/3 = 17/3,   and 17 ÷ ( 1 × 3 )",
           "Write both over x(x + 2), then add.")


def take_away(canvas):
    c = Moves(canvas)
    c.row(158, [over("8", "( x + 1 )"), "−", over("3", "( x + 2 )")],
                size=27, gap=.9)
    c.label(300, 222, "Write both over ( x + 1 )( x + 2 )", 17, 330)
    two = c.row(342, [over([staying("8"), "(", "x", "+ 2", ")", moving("− 3"),
                            "(", "x", "+ 1", ")"], "( x + 1 )( x + 2 )")],
                size=26)
    top = two[0].top
    c.hop(top[5], top[7], 12)
    c.hop(top[5], top[8], 26)
    canvas.line(52, 406, 548, 406, RULE, 2)
    canvas.text(120, 446, "The new top", 17, FOREST, 150)
    c.row(446, [staying("8x + 16"), moving("− 3x"), moving("− 3")], size=28,
          x=360)
    c.label(300, 500, "The minus reaches both parts:  − 3 × + 1 = − 3", 17, 480)
    c.row(574, [over("5x + 13", "( x + 1 )( x + 2 )")], size=27)
    result(canvas, "(5x + 13) / (x + 1)(x + 2)", "x = 1:   4 − 1 = 3,   and 18 ÷ 6 = 3",
           "Keep the bracket, so that the minus gets to all of it.")


FRONTS = {
    "cancel_factor": ((over("6x + 54", "x + 9"),),),
    "cancel_quadratic": ((over("x² + 11x + 24", "x + 3"),),),
    "opposite": ((over("12 − x", "x − 12"),),),
    "common_bottom": ((over("4", "x"), "+", over("5", "x + 2")),),
    "take_away": ((over("8", "x + 1"), "−", over("3", "x + 2")),),
}
BACKS = {
    "cancel_factor": ("Find the bracket first", cancel_factor),
    "cancel_quadratic": ("Make it two brackets", cancel_quadratic),
    "opposite": ("Turn one round", opposite),
    "common_bottom": ("Build one bottom", common_bottom),
    "take_away": ("Take away the whole top", take_away),
}
