"""Inequalities, moved like equations and then shown on a number line.

Role: clean · Part of: worksheet_studio/motion · Pure

Order of moves: TEACHING_METHODS.txt, under INEQUALITIES. A negative x term
moves over to become positive, so the sign never has to be turned round.
"""
from studio.card_ink import GREEN
from .board import CLEAR, Bar, Board, Drawing, Piece
from .moves import LINE
from .number_line import NumberLine

SAID = {">": lambda a, b: a > b, "≤": lambda a, b: a <= b}


def written(n):
    return str(n).replace("-", "− ")


def open_closed(hand):
    """Try numbers in turn. The end itself decides how its circle is drawn."""
    clip = Board(hand, 340)
    top, low = NumberLine("a", -12, -2, 142), NumberLine("b", 4, 14, 282)

    def statement(first, sign, end, y):
        return clip.line({"x": first, "sign": sign, "end": written(end)}, 300, y)

    def attempt(line, sign, end, value, kept, y):
        """Lift a number off the line into the place of x, and see if it works."""
        works = SAID[sign](value, end)
        text = written(value)
        ask = "Try %s" % text
        after = {**kept, **statement(text, sign, end, y)}
        after["x*"] = after.pop("x")
        label = kept[line.name+"n%d" % value]
        clip.row = {**kept, **statement("x", sign, end, y)}
        clip.pause(ask, 900, [line.name+"n%d" % value])
        clip.glide(after, ask, {"x*": 0}, {"x*": label}, 8, ["x*"])
        said = "%s %s %s is %s" % (text, sign, written(end), str(works).lower())
        clip.pause(said, 1700, ["x*"])
        return works, said

    def settle(kept, new, caption, wait):
        """Draw the result on the line, with the numbers still above it."""
        tried = {k: clip.row[k] for k in ("x*", "sign", "end")}
        clip.glide({**kept, **tried, **new}, caption, steps=5, hot=["x*"])
        clip.pause(caption, wait, ["x*"])
        return {**kept, **new}

    def spread(kept, line, end, way, ask, caption, wait):
        """The arrow runs out from its circle, and x takes its place again."""
        clip.glide({**kept, **ask, **line.onwards(end, way)}, caption, steps=9)
        clip.glide({**clip.row, **line.arrow(way)}, caption, steps=3)
        clip.pause(caption, wait)
        return dict(clip.row)

    kept = top.pieces()
    ask = statement("x", ">", -9, 84)
    clip.row = {**kept, **ask}
    clip.pause("Which numbers work?", 2300, cover=[["x", "sign", "end"]])
    works, said = attempt(top, ">", -9, -6, kept, 84)
    kept = settle(kept, top.dot(-6, GREEN), said, 700)
    attempt(top, ">", -9, -11, kept, 84)
    works, said = attempt(top, ">", -9, -9, kept, 84)
    kept = settle(kept, top.ring(-9, works), "− 9 is not included, so leave the circle open", 2100)
    kept = spread({k: v for k, v in kept.items() if "try" not in k}, top, -9, 1, ask,
                  "Everything above − 9 works", 1900)
    # The first answer keeps its own names while the second is worked out.
    for name in ask:
        kept["done."+name] = kept.pop(name)
    kept.update(low.pieces())
    ask = statement("x", "≤", 10, 224)
    clip.row = {**kept, **ask}
    clip.pause("Will this circle be open or filled in?", 2500, cover=[["x", "sign", "end"]])
    works, said = attempt(low, "≤", 10, 10, kept, 224)
    kept = settle(kept, low.ring(10, works), "10 is included, so fill the circle in", 2100)
    spread(kept, low, 10, -1, ask, "Everything below 10 works too", 1500)
    clip.pause("Open for < and >.  Filled in for ≤ and ≥.", 4300)
    return clip


def negative_x(hand):
    """Send − 6x over. Then it is a division by a positive number."""
    clip = Board(hand)

    def row(left, right, eq=300, sign="<"):
        return clip.equation(left, right, eq, sign=sign)

    clip.row = row({"six": "− 6x"}, {"n": "30"}, 270)
    clip.pause("We want x on its own", 2000)
    clip.pause("How can we make the x term positive?", 2500, ["six"])
    clip.step("Move − 6x over", row({"zero": "0"}, {"n": "30", "six": "+ 6x"}, 270),
              {"six": CLEAR}, ["six"])
    clip.step("Move 30 over", row({"n": "− 30"}, {"six": "6x"}, 270), {"n": CLEAR}, ["n"])
    clip.pause("The sign has not turned round", 2000, cover=[["eq"]])
    # 6x becomes two pieces, exactly where it was written.
    now = clip.row
    x = now["six"].x + clip.wide(now["six"])/2 - clip.wide(Piece("x", 0))/2
    six = now["six"].x - clip.wide(now["six"])/2 + clip.wide(Piece("6", 0))/2
    clip.row = {"eq": now["eq"], "n": now["n"], "six": Piece("6", six), "x": Piece("x", x)}
    over = now["n"].x
    after = {"eq": now["eq"], "n": Piece("− 30", over, LINE-27), "bar": Bar(over, LINE, 40),
             "six": Piece("6", over, LINE+27), "x": row({}, {"x": "x"}, 270)["x"]}
    clip.step("Move 6 over as a division", after, {"six": -44}, ["six"], steps=12)
    said = "− 30 ÷ 6 = − 5"
    clip.pinch({"n5": ["n", "bar", "six"]}, row({"n5": "− 5"}, {"x": "x"}, 270), said)
    clip.pause(said, 1500, ["n5"])
    clip.step("Read it from x", row({"x": "x"}, {"n5": "− 5"}, 270, ">"),
              {"x": 44, "n5": -44}, ["x"], before=1500, wait=600, steps=12)
    clip.row["proof"] = Piece("x = 0:  0 < 30 is true.     x = − 6:  36 < 30 is false.",
                              300, 258, 18, GREEN)
    clip.pause("x is more than − 5", 4200, ["x"], [["eq", "n5"]])
    return clip


def both_ends(hand):
    """One move, made at both ends, and the answer lands on the number line."""
    clip = Board(hand, 330)
    y = 128

    def row(low, middle, high):
        texts = {**low, "l.eq": "<", **middle, "r.eq": "≤", **high}
        return clip.line(texts, 300, y, close=("x",))

    clip.row = row({"a": "5"}, {"two": "2", "x": "x", "nine": "+ 9"}, {"b": "17"})
    clip.pause("We want x on its own in the middle", 2300, cover=[["two", "x", "nine"]])
    clip.pause("Which one moves first?", 2300)
    nine = clip.row.pop("nine")
    clip.row.update({"l.nine": nine, "r.nine": nine})
    clip.step("Move 9 to both ends at once",
              row({"a": "5", "l.nine": "− 9"}, {"two": "2", "x": "x"},
                  {"b": "17", "r.nine": "− 9"}),
              {"l.nine": CLEAR, "r.nine": CLEAR}, ["l.nine", "r.nine"], steps=12, wait=1700)
    said = "5 − 9 = − 4 and 17 − 9 = 8"
    clip.pinch({"low": ["a", "l.nine"], "high": ["b", "r.nine"]},
               row({"low": "− 4"}, {"two": "2", "x": "x"}, {"high": "8"}), said)
    clip.pause(said, 1700, ["low", "high"])
    two = clip.row.pop("two")
    clip.row.update({"l.two": two, "r.two": two})
    after = row({"low": "− 4"}, {"x": "x"}, {"high": "8"})
    for name, half, shift in (("low", 26, -10), ("high", 18, 10)):
        at = after[name].x + shift
        after[name] = after[name]._replace(x=at, y=y-27)
        after[name[0]+".bar"] = Bar(at, y, half)
        after[{"low": "l", "high": "r"}[name]+".two"] = Piece("2", at, y+27)
    clip.step("Move 2 to both ends, as a division", after, {"l.two": -40, "r.two": -40},
              ["l.two", "r.two"], steps=12, wait=1700)
    said = "− 4 ÷ 2 = − 2 and 8 ÷ 2 = 4"
    clip.pinch({"a": ["low", "l.bar", "l.two"], "b": ["high", "h.bar", "r.two"]},
               row({"a": "− 2"}, {"x": "x"}, {"b": "4"}), said)
    clip.pause(said, 1700, ["a", "b"])
    line = NumberLine("n", -4, 6, 246)
    clip.row = {**clip.row, **line.pieces()}
    clip.pause("Which end is included?", 2500, ["l.eq", "r.eq"])
    clip.glide({**clip.row, **line.ring(-2, False, "low"), **line.ring(4, True, "high")},
               "Open for <.  Filled in for ≤.", steps=6, hot=["l.eq", "r.eq"])
    clip.pause("Open for <.  Filled in for ≤.", 1900, ["l.eq", "r.eq"])
    clip.glide({**clip.row, **line.between(-2, 4)}, "x is anywhere in between")
    clip.row["proof"] = Piece("Try x = 0:  5 < 9 ≤ 17 is true.", 300, 306, 18, GREEN)
    clip.pause("x is anywhere in between", 4000, ["x"])
    return clip


def drawing(example, make, height, quote):
    return Drawing(example, make, height, quote, "INEQUALITIES    /    MOVES")


STORIES = {
    "open_closed": drawing(("x > -9", "x ≤ 10"), open_closed, 340, "")._replace(
        heading="INEQUALITIES    /    ON A NUMBER LINE", title="Try some numbers"),
    "negative_x": drawing(("-6x < 30",), negative_x, 300, "-6x < 30"),
    "both_ends": drawing(("5 < 2x + 9 ≤ 17",), both_ends, 330, "5 < 2x + 9 ≤ 17"),
}
