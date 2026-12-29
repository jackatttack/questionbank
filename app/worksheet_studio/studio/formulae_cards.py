"""Formulae cards. Changing the subject is the same moves as an equation.

Role: present · Part of: worksheet_studio/teaching_cards

Letters move exactly as numbers do. Expand a bracket first. A bottom moves up
to the other side, then what is left in the way moves down.
"""
from .card_ink import GOLD, PAPER
from .card_kit import RULE, Moves, moving, over


def foot(canvas, rule, answer, check):
    """The band, when the answer has a fraction in it."""
    canvas.text(300, 682, rule, 17, PAPER, 545)
    Moves(canvas, GOLD).row(743, answer, size=25)
    canvas.text(300, 810, check, 17, PAPER, 545)


# ---- 1. Two moves ------------------------------------------------------

def change_subject(canvas):
    c = Moves(canvas)
    one = c.row(172, ["y", "=", "6x", moving("+ 11")], eq=300)
    two = c.row(292, ["y", moving("− 11"), "=", "6x"], eq=300)
    c.carry(one[3], two[1])
    c.label(474, 236, "Move 11 over")
    canvas.line(52, 350, 548, 350, RULE, 2)
    three = c.row(406, ["y − 11", "=", moving("6"), "x"], eq=300)
    four = c.row(546, [over("y − 11", moving("6")), "=", "x"], eq=236)
    c.drop(three[2], four[0].bottom[0])
    c.label(474, 510, "Move 6 over")
    c.label(474, 534, "as a division")
    foot(canvas, "6 goes under everything on the other side.",
         ["x", "=", over("y − 11", "6")],
         "Try x = 2:   y = 6 × 2 + 11 = 23,   and (23 − 11) ÷ 6 = 2")


# ---- 2. A bracket ------------------------------------------------------

def subject_bracket(canvas):
    c = Moves(canvas)
    one = c.row(190, ["y", "=", moving("7"), "(", "x", "+ 4", ")"], eq=250,
                gap=.28)
    c.hop(one[2], one[4], 18)
    c.hop(one[2], one[5], 34)
    c.label(500, 190, "Expand", room=110)
    two = c.row(290, ["y", "=", "7x", moving("+ 28")], eq=250)
    three = c.row(400, ["y", moving("− 28"), "=", moving("7"), "x"], eq=250)
    c.carry(two[3], three[1])
    c.label(474, 345, "Move 28 over")
    four = c.row(536, [over("y − 28", moving("7")), "=", "x"], eq=186)
    c.drop(three[3], four[0].bottom[0])
    c.label(450, 500, "Move 7 over")
    c.label(450, 524, "as a division")
    foot(canvas, "Expand first, then make your moves.",
         ["x", "=", over("y − 28", "7")],
         "It is the same as y ÷ 7 − 4, because 28 ÷ 7 = 4.")


# ---- 3. The subject on the bottom --------------------------------------

def subject_below(canvas):
    c = Moves(canvas)
    one = c.row(196, ["D", "=", over("M", moving("V"))], eq=300)
    two = c.row(334, ["D", moving("V"), "=", "M"], eq=300)
    (x, y), (u, v) = one[2].bottom[0].below, two[1].above
    c.bend((x, y), (x - 6, v - 14), (u + 16, v + 2))
    c.label(484, 262, "V moves up", 18)
    canvas.line(52, 386, 548, 386, RULE, 2)
    three = c.row(436, [moving("D"), "V", "=", "M"], eq=300)
    four = c.row(556, ["V", "=", over("M", moving("D"))], eq=300)
    c.drop(three[0], four[2].bottom[0])
    c.label(120, 540, "D moves down", 18)
    foot(canvas, "Moving over turns ÷ into ×, and × into ÷.",
         ["V", "=", over("M", "D")],
         "Try M = 20 and V = 4:   D = 5,   and 20 ÷ 5 = 4")


# ---- 4. The subject twice ----------------------------------------------

def subject_twice(canvas):
    c = Moves(canvas)
    one = c.row(166, ["ax", "=", moving("4x"), "+ 9"], eq=300)
    two = c.row(278, ["ax", moving("− 4x"), "=", "9"], eq=300)
    c.carry(one[2], two[1])
    c.label(476, 222, "Move 4x over")
    three = c.row(396, ["x", moving("( a − 4 )"), "=", "9"], eq=300)
    c.join(two[0], three[0])
    c.join(two[1], three[1])
    c.label(476, 326, "Factorise")
    c.label(476, 350, "x appears once")
    four = c.row(536, ["x", "=", over("9", moving("a − 4"))], eq=300)
    c.drop(three[1], four[2].bottom[0])
    c.label(118, 520, "Move the bracket")
    c.label(118, 544, "over as a division")
    foot(canvas, "Get the x's together, then take x out.",
         ["x", "=", over("9", "a − 4")],
         "Try a = 7:   x = 9 ÷ 3 = 3,   and 7 × 3 = 4 × 3 + 9")


# ---- 5. The subject on the top and the bottom --------------------------

def top_and_bottom(canvas):
    c, size, eq = Moves(canvas), 25, 290
    one = c.row(170, ["y", "=", over("x + 4", moving("x − 6"))], size=size, eq=eq)
    two = c.row(270, ["y", moving("( x − 6 )"), "=", "x + 4"], size=size, eq=eq)
    c.bend(one[2].bottom[0].below, (eq - 10, 236), two[1].above)
    c.label(496, 224, "Move x − 6 up", 16, 170)
    three = c.row(350, ["yx", moving("− 6y"), "=", moving("x"), "+ 4"], size=size,
                  eq=eq)
    c.label(496, 310, "Expand", 16)
    four = c.row(440, ["yx", moving("− x"), "=", "4", moving("+ 6y")], size=size,
                 eq=eq)
    c.carry(three[1], four[4])
    c.carry(three[3], four[1])
    c.label(500, 392, "Get the x's together", 16, 180)
    five = c.row(516, ["x", moving("( y − 1 )"), "=", "4 + 6y"], size=size, eq=eq)
    c.label(496, 480, "Factorise", 16)
    six = c.row(596, ["x", "=", over("4 + 6y", moving("y − 1"))], size=22, eq=eq)
    c.drop(five[1], six[2].bottom[0])
    c.label(112, 580, "Move the bracket", 15)
    c.label(112, 602, "over as a division", 15)
    foot(canvas, "x is in two places, so get it to appear once.",
         ["x", "=", over("6y + 4", "y − 1")],
         "Try x = 8:   y = 12 ÷ 2 = 6,   and 40 ÷ 5 = 8")


FRONTS = {
    "subject_below": [["D", "=", over("M", "V")]],
    "top_and_bottom": [["y", "=", over("x + 4", "x − 6")]],
}

BACKS = {
    "change_subject": ("The same two moves", change_subject),
    "subject_bracket": ("Expand, then make your moves", subject_bracket),
    "subject_below": ("V up, then D down", subject_below),
    "subject_twice": ("Get x to appear once", subject_twice),
    "top_and_bottom": ("Up, together, then factorise", top_and_bottom),
}
