"""Quadratic equations, where one line splits into two.

Role: clean · Part of: worksheet_studio/motion · Pure

Both answers are worked out side by side with the same move, so neither one
is forgotten. Order of moves: TEACHING_METHODS.txt.
"""
from .board import Board, Drawing, Piece, track

# ---- Settings (editable) ---------------------------------------------
TOP, LOW = 88, 196          # The line that splits, and the two it becomes.
LEFT, RIGHT, OR = 135, 438, 286      # The two equals signs, and the word between.


def two(clip, terms, ends):
    """x − 5 = 8 on the left, and x − 5 = − 8 on the right."""
    return {k: p for name, eq, term, end in zip("lr", (LEFT, RIGHT), terms, ends)
            for k, p in track(name, clip.equation({"x": "x", "n": term}, {"end": end},
                                                  eq, LOW)).items()}


def both(clip, top, terms, ends, caption, answers, checks):
    """Move the number over in both equations, then finish both."""
    moved = [("+ " if t[0] == "−" else "− ") + t[2:] for t in terms]
    row = {k: p for name, eq, term, end in zip("lr", (LEFT, RIGHT), moved, ends)
           for k, p in track(name, clip.equation({"x": "x"}, {"end": end, "n": term},
                                                 eq, LOW)).items()}
    middle = {"or": Piece("or", OR, LOW, 26)}
    clip.step(caption, {**top, **row, **middle}, {"l.n": -46, "r.n": -46}, ["l.n", "r.n"],
              wait=1500)
    after = {k: p for name, eq, answer in zip("lr", (LEFT, RIGHT), answers)
             for k, p in track(name, clip.equation({"x": "x"}, {"answer": answer},
                                                   eq, LOW)).items()}
    said = " and ".join("%s %s = %s" % (e, m, a) for e, m, a in zip(ends, moved, answers))
    clip.pinch({n+".answer": [n+".end", n+".n"] for n in "lr"}, {**top, **after, **middle}, said)
    clip.pause(said, 1900, ["l.answer", "r.answer"])
    clip.finish("Two answers", checks, ["l.answer", "r.answer"])
    return clip


def two_roots(hand):
    """Both 8 and − 8 square to 64, so the bracket could be either."""
    clip = Board(hand)
    clip.row = clip.line({"open": "(", "x": "x", "five": "− 5", "shut": ")²", "eq": "=",
                          "n": "64"}, 300, TOP)
    top = dict(clip.row)
    bracket = [["open", "x", "five", "shut"]]
    clip.pause("What squares to make 64?", 2700, ["n"], bracket)
    clip.pause("8 × 8 = 64 and − 8 × − 8 = 64", 2500, ["n"])
    clip.pause("So what could the bracket be?", 2300, cover=bracket)
    after = {**top, **two(clip, ("− 5", "− 5"), ("8", "− 8")), "or": Piece("or", OR, LOW, 26)}
    start = {}
    for name in "lr":
        start.update({name+".x": top["x"], name+".n": top["five"], name+".eq": top["eq"],
                      name+".end": top["n"]})
    clip.glide(after, "It could be 8, or it could be − 8", start=start, steps=13,
               hot=["l.end", "r.end"])
    clip.pause("It could be 8, or it could be − 8", 2300, ["l.end", "r.end"])
    return both(clip, top, ("− 5", "− 5"), ("8", "− 8"), "Move 5 over in both", ("13", "− 3"),
                "( 13 − 5 )² = 64  and  ( − 3 − 5 )² = 64")


def split_zero(clip, terms, answers, checks, before=()):
    """Two brackets make 0, so each one gets its own equation."""
    top = dict(clip.row)
    clip.pause("They multiply to make 0", 2300, cover=[["o1", "x1", "n1", "s1"],
                                                       ["o2", "x2", "n2", "s2"]])
    clip.pause("So one of the brackets must be 0", 2500, ["zero"])
    after = {**top, **two(clip, terms, ("0", "0")), "or": Piece("or", OR, LOW, 26)}
    start = {}
    for name, i in (("l", "1"), ("r", "2")):
        start.update({name+".x": top["x"+i], name+".n": top["n"+i], name+".eq": top["eq"],
                      name+".end": top["zero"]})
    clip.glide(after, "Either one could be 0", start=start, steps=13,
               cover=[["l.x", "l.n"], ["r.x", "r.n"]])
    clip.pause("Either one could be 0", 2100, cover=[["l.x", "l.n"], ["r.x", "r.n"]])
    return both(clip, top, terms, ("0", "0"), "Move each number over", answers,
                checks)


def brackets(clip, first, second):
    return clip.line({"o1": "(", "x1": "x", "n1": first, "s1": ")", "o2": "(", "x2": "x",
                      "n2": second, "s2": ")", "eq": "=", "zero": "0"}, 300, TOP)


def zero_product(hand):
    clip = Board(hand)
    clip.row = brackets(clip, "+ 7", "− 12")
    return split_zero(clip, ("+ 7", "− 12"), ("− 7", "12"),
                      "( − 7 + 7 ) × ( − 7 − 12 ) = 0  and  ( 12 + 7 ) × ( 12 − 12 ) = 0")


def zero_first(hand):
    """Everything comes to one side, so that the brackets can make 0."""
    clip = Board(hand)
    clip.row = clip.equation({"sq": "x²"}, {"six": "6x", "forty": "+ 40"}, 260, TOP)
    clip.pause("We need 0 on one side", 2500, cover=[["six", "forty"]])
    clip.step("Move 6x over", clip.equation({"sq": "x²", "six": "− 6x"}, {"forty": "40"},
                                            300, TOP), {"six": -44}, ["six"], before=1100, wait=900)
    clip.step("Move 40 over", clip.equation({"sq": "x²", "six": "− 6x", "forty": "− 40"},
                                            {"zero": "0"}, 380, TOP), {"forty": -44}, ["forty"],
              before=1100, wait=1500)
    clip.pause("Now it can go into brackets", 1900)
    said = "− 10 × 4 = − 40 and − 10 + 4 = − 6"
    clip.pause(said, 2500, ["six", "forty"])
    after = brackets(clip, "− 10", "+ 4")
    clip.glide(after, said, steps=9)
    return split_zero(clip, ("− 10", "+ 4"), ("10", "− 4"),
                      "10² = 60 + 40  and  ( − 4 )² = − 24 + 40")


def drawing(example, make, quote):
    return Drawing(example, make, 300, quote, "QUADRATIC EQUATIONS    /    MOVES")


STORIES = {
    "two_roots": drawing(("(x - 5)² = 64",), two_roots, "(x − 5)² = 64"),
    "zero_product": drawing(("(x + 7)(x - 12) = 0", "(x - 12)(x + 7) = 0"), zero_product,
                            "(x + 7)(x − 12) = 0"),
    "zero_first": drawing(("x² = 6x + 40",), zero_first, "x² = 6x + 40"),
}
