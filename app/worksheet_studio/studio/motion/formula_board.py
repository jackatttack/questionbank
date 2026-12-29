"""Changing the subject, with the same moves as an equation.

Role: clean · Part of: worksheet_studio/motion · Pure

Order of moves: TEACHING_METHODS.txt, under FORMULAE.
"""
from studio.card_ink import GREEN
from .board import CLEAR, Bar, Board, Drawing, Piece
from .moves import LINE


def finish(clip, factor, number, proof):
    """From y = 6x + 11: move the number, then put 6 under everything."""
    clip.pause("Move %s over" % number, 1300, ["n"])
    after = clip.equation({"y": "y", "n": "− "+number}, {"six": factor+"x"}, 262)
    clip.glide(after, "Move %s over" % number, {"n": 62}, hot=["n"])
    clip.pause("Move %s over" % number, 1500, ["n"])
    clip.pause("y − %s stays together" % number, 2200, cover=[["y", "n"]])
    # Open 6x into the 6 that moves and the x that stays.
    six = clip.row["six"]
    left = six.x - clip.wide(six)/2
    x = Piece("x", six.x + clip.wide(six)/2 - clip.wide(Piece("x", 0))/2)
    clip.row = {k: v for k, v in after.items() if k != "six"}
    clip.row.update(x=x, factor=Piece(factor, left + clip.wide(Piece(factor, 0))/2))
    clip.pause("Move %s over as a division" % factor, 1700, ["factor"], [["y", "n"]])
    middle = (after["y"].x-clip.wide(after["y"])/2 + after["n"].x+clip.wide(after["n"])/2)/2
    over = {"eq": after["eq"], "x": clip.beside(after["eq"], "x"),
            "y": after["y"]._replace(y=LINE-27), "n": after["n"]._replace(y=LINE-27),
            "bar": Bar(middle, LINE, 55), "factor": Piece(factor, middle, LINE+27)}
    clip.glide(over, "Move %s over as a division" % factor, {"factor": -58}, hot=["factor"],
               cover=[["y", "n"]])
    clip.pause("%s goes under all of y − %s" % (factor, number), 2600, ["factor"], [["y", "n"]])
    # Turn the equation round, with the equals sign held still.
    shift = over["eq"].x + (over["eq"].x-middle) + 8
    turned = {"eq": over["eq"], "x": Piece("x", over["eq"].x-(over["x"].x-over["eq"].x))}
    turned.update({k: over[k]._replace(x=over[k].x-middle+shift)
                   for k in ("y", "n", "bar", "factor")})
    clip.glide(turned, "Write x first", {"x": 86}, hot=["x"])
    clip.row["proof"] = Piece(proof, 300, 258, 18, GREEN)
    clip.pause("x is the subject", 4300, ["x"], [["y", "n"]])
    return clip


def change_subject(hand):
    """The same two moves, and 6 goes under all of y − 11."""
    clip = Board(hand)
    clip.row = clip.equation({"y": "y"}, {"six": "6x", "n": "+ 11"}, 262)
    clip.pause("We want x on its own", 2300)
    clip.pause("Which term moves first?", 2300)
    return finish(clip, "6", "11", "x = 2:  6 × 2 + 11 = 23  and  ( 23 − 11 ) ÷ 6 = 2")


def subject_bracket(hand):
    """Open the bracket first, then it is two moves again."""
    clip = Board(hand)
    clip.row = clip.equation({"y": "y"}, {"seven": "7", "open": "(", "x": "x", "four": "+ 4",
                                          "shut": ")"}, 262)
    clip.pause("We want x on its own", 2300)
    clip.pause("x is stuck in a bracket", 2100, cover=[["open", "x", "four", "shut"]])
    clip.expand([("seven", {"x": "six", "four": "n"})],
                clip.equation({"y": "y"}, {"six": "7x", "n": "+ 28"}, 262),
                "Expand first", "7 × x = 7x and 7 × 4 = 28")
    clip.pause("Now it is two moves", 2000)
    return finish(clip, "7", "28", "x = 2:  7 × ( 2 + 4 ) = 42  and  ( 42 − 28 ) ÷ 7 = 2")


def subject_below(hand):
    """V has to come up before D can go down."""
    clip = Board(hand)
    under = clip.equation({"d": "D"}, {"m": "M"}, 280)
    x = under["m"].x + 6
    fraction = {"m": Piece("M", x, LINE-27), "bar": Bar(x, LINE, 28)}
    clip.row = {"eq": under["eq"], "d": under["d"], **fraction, "v": Piece("V", x, LINE+27)}
    clip.pause("We want V on its own", 2300)
    clip.pause("V is on the bottom. What moves first?", 2700, ["v"])
    clip.step("V moves up. It multiplies.", clip.equation({"d": "D", "v": "V"}, {"m": "M"}, 280),
              {"v": -52}, ["v"], wait=2200, steps=13)
    clip.pause("D is multiplying V", 2100, ["d"])
    after = {"eq": under["eq"], "v": clip.equation({"v": "V"}, {}, 280)["v"], **fraction,
             "d": Piece("D", x, LINE+27)}
    clip.step("D moves down. It divides.", after, {"d": -52}, ["d"], wait=2300, steps=13)
    clip.row["proof"] = Piece("M = 20, V = 4:  20 ÷ 4 = 5  and  20 ÷ 5 = 4", 300, 258, 18, GREEN)
    clip.pause("V up, then D down", 4300, ["v"], [["m"], ["d"]])
    return clip


def subject_twice(hand):
    """x is in two places, so pull it out and it appears once."""
    clip = Board(hand)
    clip.row = clip.equation({"ax": "ax"}, {"four": "4x", "nine": "+ 9"}, 330)
    clip.pause("We want x on its own", 2300)
    clip.pause("How many x's are there?", 2300)
    clip.step("Move 4x over", clip.equation({"ax": "ax", "four": "− 4x"}, {"nine": "9"}, 330),
              {"four": CLEAR}, ["four"])
    clip.pause("What is in both terms?", 2500, cover=[["ax"], ["four"]])
    # Open each term, so that both x's can be seen leaving.
    whole = dict(clip.row)

    def opened(term, letters):
        piece = whole[term]
        left = piece.x - clip.wide(piece)/2
        right = piece.x + clip.wide(piece)/2
        first, last = (Piece(t, 0) for t in letters)
        return (first._replace(x=left+clip.wide(first)/2), last._replace(x=right-clip.wide(last)/2))

    a, x1 = opened("ax", ("a", "x"))
    four, x2 = opened("four", ("− 4", "x"))
    clip.row = {"eq": whole["eq"], "nine": whole["nine"], "a": a, "x1": x1, "k": four, "x2": x2}
    line = clip.equation({"x": "x", "open": "(", "a": "a", "k": "− 4", "shut": ")"},
                         {"nine": "9"}, 330)
    landing = {**line, "x1": line["x"], "x2": line["x"]}
    del landing["x"]
    clip.pause("Pull x out of both", 1300, ["x1", "x2"])
    clip.glide(landing, "Pull x out of both", {"x1": 46, "x2": -46}, steps=13,
               hot=["x1", "x2"])
    clip.row = line                                 # The two x's have become one
    clip.pause("Pull x out of both", 1500, ["x"])
    clip.pause("x appears once", 2200, ["x"], [["open", "a", "k", "shut"]])
    # The whole bracket is multiplying x, so all of it goes underneath.
    after = {"eq": line["eq"], "x": clip.equation({"x": "x"}, {}, 330)["x"]}
    middle = line["nine"].x + 42
    after.update(nine=Piece("9", middle, LINE-27), bar=Bar(middle, LINE, 52),
                 **clip.line({"a": "a", "k": "− 4"}, middle, LINE+27))
    clip.step("Move the whole bracket over as a division", after, {"a": -44, "k": -44},
              ["a", "k"], wait=2300, steps=13)
    clip.row["proof"] = Piece("a = 7, x = 3:  7 × 3 = 21  and  4 × 3 + 9 = 21", 300, 258, 18, GREEN)
    clip.pause("Get the x's together, then take x out", 4300, ["x"], [["a", "k"]])
    return clip


def drawing(example, make, quote):
    return Drawing(example, make, 300, quote, "FORMULAE    /    MOVES")


STORIES = {
    "change_subject": drawing(("y = 6x + 11",), change_subject, "y = 6x + 11"),
    "subject_bracket": drawing(("y = 7(x + 4)",), subject_bracket, "y = 7(x + 4)"),
    "subject_below": drawing(("D = M/V",), subject_below, "Make V the subject"),
    "subject_twice": drawing(("ax = 4x + 9",), subject_twice, "ax = 4x + 9"),
}
