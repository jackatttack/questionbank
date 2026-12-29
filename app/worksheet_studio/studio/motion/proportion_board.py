"""Find k from one pair of values, then use the rule for another.

Role: clean · Part of: worksheet_studio/motion · Pure

All six rules share one story. Only what happens to x, and whether it
multiplies or divides, is different.
"""
from fractions import Fraction
from typing import NamedTuple

from studio.card_ink import BLUE, GREEN
from .board import Bar, Board, Drawing, Piece

# ---- Settings (editable) ---------------------------------------------
TOP, WORK = 104, 206        # Heights of the rule and of the line being worked on.
RULE, GIVEN = 165, 430      # Centres of the rule and of the values beside it.
SHAPES = {"x": "%s", "x²": "%s²", "√x": "√%s"}     # What the rule does to x


class Rule(NamedTuple):
    shape: str          # A key of SHAPES
    inverse: bool
    first: tuple        # The pair of values in the question
    k: str
    then: str           # The new x
    answer: str
    change: str         # What to notice at the end


def number(text):
    return Fraction(text)


def changed(shape, text):
    """What x becomes. Every value here has an exact square and root."""
    n = int(text)
    if shape == "√x":
        root = round(n**.5)
        if root*root != n:
            raise ValueError("Choose a square number")
        return str(root)
    return str(n*n) if shape == "x²" else text


def proportion(hand, rule):
    if number(rule.k) != (number(rule.first[1]) * int(changed(rule.shape, rule.first[0]))
                          if rule.inverse else
                          number(rule.first[1]) / int(changed(rule.shape, rule.first[0]))):
        raise ValueError("Check k")
    clip = Board(hand, 320)

    def line(name, y, k, x, eq, height):
        """y = kx or y = k/x, with whatever stands in each place."""
        if not rule.inverse:
            right = {"k": k, "x": x} if x[-1] in "x²" and x[0] in "x√" else \
                    {"k": k, "times": "×", "x": x}
            row = clip.equation({"y": y}, right, eq, height)
            if "times" not in right:
                a, b = row["k"], row["x"]
                row["x"] = b._replace(x=a.x + clip.wide(a)/2 + clip.wide(b)/2 + 3)
            else:
                for n in ("times", "x"):
                    row[n] = row[n]._replace(x=row[n].x - 5*(1 + (n == "x")))
        else:
            row = clip.equation({"y": y}, {}, eq, height)
            half = max(clip.wide(Piece(k, 0)), clip.wide(Piece(x, 0)))/2 + 9
            middle = eq + 22 + half
            row.update(k=Piece(k, middle, height-27), bar=Bar(middle, height, half),
                       x=Piece(x, middle, height + (32 if "√" in x else 27)))
        return {name+n: p for n, p in row.items()}

    def values(x, y=""):
        texts = {"gx1": "x =", "gx": x, **({"gy1": "    y =", "gy": y} if y else {})}
        row = clip.line({k: v.strip() for k, v in texts.items()}, GIVEN, TOP, 9, size=28)
        for name in ("gy1", "gy"):
            if name in row:
                row[name] = row[name]._replace(x=row[name].x+16)
        return {k: p._replace(x=p.x-8) for k, p in row.items()} if y else row

    def simplify(name, text, keep=()):
        """Square it or take its root before anything else happens."""
        plain = changed(rule.shape, text)
        old = clip.row[name]
        if old.text == plain:
            return
        said = "%s = %s" % (old.text, plain)
        clip.pinch({name+"+": [name]}, {**{k: v for k, v in clip.row.items() if k != name},
                                        name+"+": old._replace(text=plain)}, said)
        clip.row[name] = clip.row.pop(name+"+")
        clip.pause(said, 1500, [name])

    x, y = rule.first
    top = line("t.", "y", "k", rule.shape, RULE, TOP)
    shape = SHAPES[rule.shape]
    clip.row = {**top, **values(x, y)}
    words = {"x": "x", "x²": "x²", "√x": "the square root of x"}[rule.shape]
    clip.pause("y is %s proportional to %s" % ("inversely" if rule.inverse else "directly",
                                              words), 2500, cover=[] if rule.inverse else
               [["t.y", "t.eq", "t.k", "t.x"]])
    clip.pause("What is k?", 1900, ["t.k"])

    # The two values we know go into their places.
    work = line("", y, "k", shape % x, 300, WORK)
    said = "Put in x = %s" % x
    clip.step(said, {**clip.row, **{k: p for k, p in work.items() if k != "y"}}, {"x": 0},
              ["gx", "x"], start={"x": clip.row["gx"]}, before=900, wait=500, steps=9)
    said = "Put in y = %s" % y
    clip.step(said, {**clip.row, "y": work["y"]}, {"y": 0}, ["gy", "y"],
              start={"y": clip.row["gy"]}, before=700, wait=1300, steps=9)
    simplify("x", x)

    # One move leaves k on its own.
    plain, still = changed(rule.shape, x), {k: v for k, v in clip.row.items() if "." in k}
    eq = clip.row["eq"]
    if rule.inverse:
        after = clip.equation({"y": y, "times": "×", "x": plain}, {"k": "k"}, 300, WORK)
        caption, arc = "%s moves up. It multiplies." % plain, -46
        group, sum_ = ["y", "times", "x"], "%s × %s = %s" % (y, plain, rule.k)
    else:
        after = clip.equation({}, {"k": "k"}, 300, WORK)
        middle = eq.x - 52
        after.update(y=Piece(y, middle, WORK-27), bar=Bar(middle, WORK, 31),
                     x=Piece(plain, middle, WORK+27))
        caption, arc = "Move %s over as a division" % plain, -40
        group, sum_ = ["y", "bar", "x"], "%s ÷ %s = %s" % (y, plain, rule.k)
    clip.step(caption, {**still, **after}, {"x": arc}, ["x"], before=1100, wait=1100, steps=12)
    after = {**still, **clip.equation({"found": rule.k}, {"k": "k"}, 300, WORK)}
    clip.pinch({"found": group}, after, sum_)
    clip.pause("k is %s" % rule.k, 1500, ["found"])

    # k is the same for every pair, so it goes back into the rule.
    top = line("t.", "y", rule.k, rule.shape, RULE, TOP)
    top["t.found"] = top.pop("t.k")
    caption = "Put %s where k was" % rule.k
    clip.glide(top, caption, {"t.found": 0}, {"t.found": clip.row["found"]},
               hot=["t.found"])
    clip.pause("This rule works for every x", 2300, ["t.found"])
    clip.row = {**clip.row, **values(rule.then)}
    clip.pause("Now x = %s" % rule.then, 1900, ["gx"])
    work = line("", "y", rule.k, shape % rule.then, 300, WORK)
    clip.glide({**clip.row, **work}, "Put %s where x was" % rule.then, {"x": 0},
               {"x": clip.row["gx"]}, hot=["gx", "x"])
    clip.pause("Put %s where x was" % rule.then, 1300, ["x"])
    simplify("x", rule.then)
    plain = changed(rule.shape, rule.then)
    said = "%s %s %s = %s" % (rule.k, "÷" if rule.inverse else "×", plain, rule.answer)
    still = {k: v for k, v in clip.row.items() if k[0] in "tg" and k != "times"}
    clip.pinch({"answer": ["k", "bar" if rule.inverse else "times", "x"]},
               {**still, **clip.equation({"y": "y"}, {"answer": rule.answer}, 300, WORK)}, said)
    clip.pause(said, 1500, ["answer"])
    clip.row["note"] = Piece(rule.change, 300, 284, 20, GREEN)
    clip.pause("y = %s" % rule.answer, 4000, ["answer"])
    return clip


RULES = {
    "direct_rule": Rule("x", False, ("2", "14"), "7", "4", "28", "x doubled.  y doubled."),
    "inverse_rule": Rule("x", True, ("2", "14"), "28", "4", "7", "x doubled.  y halved."),
    "square_rule": Rule("x²", False, ("2", "14"), "3.5", "4", "56",
                        "x doubled.  y is 4 times as large."),
    "inverse_square": Rule("x²", True, ("2", "14"), "56", "4", "3.5",
                           "x doubled.  y is a quarter of what it was."),
    "root_rule": Rule("√x", False, ("4", "14"), "7", "16", "28",
                      "x is 4 times as large.  y doubled."),
    "inverse_root": Rule("√x", True, ("4", "14"), "28", "16", "7",
                         "x is 4 times as large.  y halved."),
}


def drawing(key):
    rule = RULES[key]
    words = {"x": "x", "x²": "x²", "√x": "the square root of x"}[rule.shape]
    example = "%s proportional to %s. When x = %s, y = %s" % (
        "inversely" if rule.inverse else "directly", words, *rule.first)
    return Drawing((example,), lambda hand: proportion(hand, rule), 320, "",
                   "PROPORTION", "Find k, then use it", BLUE)


STORIES = {key: drawing(key) for key in RULES}
