"""Perimeters unrolled into one straight line, so that every edge is counted once.

Role: clean · Part of: worksheet_studio/motion · Pure

Each shape is drawn to scale for the answer, but its lengths are only shown as
the question gives them. The pupil sees which edges are there before any algebra.
"""
from math import pi

from studio.card_ink import BLUE, FOREST, GREEN
from studio.card_kit import MINT, PEACH, RUST
from .board import Box, Dot, Drawing, Path, Piece, Stroke, between
from .figure import SIDE, begin, line, note, rim
from .outline import edge, lifted, sized, smaller, together, unbent
from .strip import brace, go, without, write


def segments(name, sizes, x, y, unit, high=34):
    """Boxes along a line. A size is a length, its label and its tint."""
    row = {}
    for i, (size, text, tint) in enumerate(sizes):
        row["%s%d" % (name, i)] = Box(x+size*unit/2, y, size*unit, high, tint)
        if text:
            row["%s%d_" % (name, i)] = Piece(text, x+size*unit/2, y, 22)
        x += size*unit
    return row


# ---- Straight edges ---------------------------------------------------------
def actual_width(hand):
    """The four sides make one line of 64. Take off the ones, and share the rest."""
    clip = begin(hand)
    unit, left, y = 8, 44, 262
    a, b, c, d = (216, 84), (384, 84), (384, 172), (216, 172)       # 21 by 11
    names = {"n1": Piece("2x + 3", 300, 66, 23, GREEN), "n2": Piece("x + 2", 424, 128, 23, RUST),
             "n3": Piece("2x + 3", 300, 194, 23, GREEN), "n4": Piece("x + 2", 176, 128, 23, RUST)}
    first = {**edge("e1", a, b, GREEN), **edge("e2", b, c, RUST), **edge("e3", d, c, GREEN),
             **edge("e4", a, d, RUST), **names}
    home, spot = (300, 128), (300, 190)
    large = sized(first, 1.8, home, spot)
    clip.row = without(large, "n2", "n3")
    clip.pause("The perimeter is 64. Find the top", 2400)
    go(clip, "Opposite sides are the same", {"n2": large["n2"], "n3": large["n3"]}, wait=1900,
       steps=5)
    smaller(clip, first, 1.8, home, spot, "Unroll the four sides into one line")
    xs = [left, left+21*unit, left+32*unit, left+53*unit]
    together(clip, [lambda t: lifted("e1", a, b, xs[0], y, t, GREEN), lambda t: lifted(
        "e2", b, c, xs[1], y, t, RUST), lambda t: lifted("e3", d, c, xs[2], y, t, GREEN),
        lambda t: lifted("e4", a, d, xs[3], y, t, RUST), lambda t: {
            n: p._replace(x=between(p.x, x+w*unit/2, t), y=between(p.y, y-24, t)) for (n,
                                                                                       p), x, w in zip(
                (("n1", names["n1"]), ("n2", names["n2"]), ("n3", names["n3"]),
                 ("n4", names["n4"])),
                xs, (21, 11, 21, 11))}], "Unroll the four sides into one line")
    whole = Box(left+32*unit, y, 64*unit, 0)
    go(clip, "All of it is 64", brace("all", whole, "64", False, FOREST, size=25), wait=1900,
       steps=6)
    ones = [(9, "x", MINT), (9, "x", MINT), (3, "3", PEACH), (9, "x", MINT), (2, "2", PEACH),
            (9, "x", MINT), (9, "x", MINT), (3, "3", PEACH), (9, "x", MINT), (2, "2", PEACH)]
    clip.row = {**without(clip.row, "e*", "n*"), **segments("s", ones, left, y-26, unit)}
    clip.pause("That's 6 lots of x, and 3 + 2 + 3 + 2", 2500)
    order = [0, 1, 3, 5, 6, 8, 2, 4, 7, 9]
    after, x = {}, left
    for i in order:
        size, text, tint = ones[i]
        after.update({"s%d" % i: Box(x+size*unit/2, y-26, size*unit, 34, tint), "s%d_" % i: Piece(
            text, x+size*unit/2, y-26, 22)})
        x += size*unit
    go(clip, "Put the same kind together", after, wait=1600, steps=12)
    go(clip, "6x + 10 = 64", write("a", "6x + 10 = 64", 90, FOREST, 32), wait=1800, steps=5)
    numbers = ["s%d" % i for i in (2, 4, 7, 9)]
    go(clip, "Take off the 10", {"all_": clip.row["all_"]._replace(text="54", x=left+27*unit),
       "all2": clip.row["all2"]._replace(x2=left+54*unit-2), "all3": clip.row["all3"]._replace(
           x1=left+54*unit-2, x2=left+54*unit-2), "b": Piece("6x = 54", 300, 136, 32)},
       [n+e for n in numbers for e in ("", "_")], wait=1700, steps=8)
    go(clip, "Share 54 between 6", {"c": Piece("x = 9", 300, 182, 34, RUST)}, wait=1800, steps=5,
       hot=["c"])
    clip.pause("x isn't the width. The top is 2x + 3", 2200)
    clip.row = without(clip.row, "s*", "all*", "a", "b")
    go(clip, "Put 9 back into 2x + 3", {**segments("w", [(9, "9", MINT), (9, "9", MINT), (
        3, "3", PEACH)], 216, 244, unit), "d": Piece("2 × 9 + 3 = 21", 300, 110, 34,
                                                     RUST)}, wait=2000,
       steps=6, hot=["d"])
    clip.finish("The width is 21 cm", "21 + 11 + 21 + 11 = 64", ["d"], y=300)
    return clip


def whole_bracket(hand):
    """Lay the top part on the whole width. What isn't covered is the answer."""
    clip = begin(hand)
    unit, left = 16, 62                        # x is 9 of these
    top, step, foot = 90, 140, 216
    a, b = (left, top), (left+12*unit, top)
    m, q = (left+12*unit, step), (left+19*unit, step)
    c, d = (left+19*unit, foot), (left, foot)
    clip.row = {"shape": Path((a, b, m, q, c, d), FOREST, 3, MINT), "n1": Piece(
        "x + 3", left+6*unit, 68, 27, GREEN), "n2": Piece("2x + 1", left+9.5*unit, 238,
                                                          26), "n3": Piece(
            "?", left+15.5*unit, 119, 30, RUST)}
    clip.pause("Every corner is a right angle. Find the ?", 2600)
    go(clip, "The bottom is as wide as both top parts", {**edge("e2", d, c, FOREST), **edge(
        "e1", a, b, GREEN), **edge("e3", m, q, RUST)}, wait=2300, steps=7)
    y = 288
    go(clip, "Here's the bottom, cut into pieces", segments("w", [(9, "x", MINT), (9, "x", MINT), (
        1, "1", PEACH)], left, y, unit), start={}, wait=2100, steps=6)
    go(clip, "Lay the top part on it", {"e1": Stroke(left, y-24, left+12*unit, y-24, GREEN, 6),
       "n1": Piece("x + 3", left+6*unit, y+32, 22, GREEN)}, wait=2100, steps=13)
    clip.row = {**clip.row, "w1": Box(left+10.5*unit, y, 3*unit, 34, MINT), "w1_": Piece(
        "3", left+10.5*unit, y, 22), "r": Box(left+15*unit, y, 6*unit, 34, PEACH)}
    clip.pause("It covers one x, and 3 more", 2000)
    go(clip, "Take that away", {}, ["w0", "w0_", "w1", "w1_", "e1", "n1"], wait=1700, steps=6)
    clip.row = {**clip.row, "w2": clip.row["w2"]}
    clip.pause("What's left is x, take away 3, then add 1", 2600)
    clip.row = without(clip.row, "w2", "w2_", "r")
    clip.row.update(segments("k", [(7, "x − 2", PEACH)], left+12*unit, y, unit))
    clip.pause("− 3 + 1 = − 2", 2100)
    go(clip, "In algebra, take away the whole bracket",
       {"a": Piece("(2x + 1) − (x + 3)", 490, 88, 21)},
       wait=2300, steps=5)
    go(clip, "The minus goes to both parts", {"b": Piece("2x + 1 − x − 3", 490, 124, 22)},
       wait=2300,
       steps=5, hot=["b"])
    go(clip, "So the missing side is x − 2", {"n3": Piece("x − 2", left+15.5*unit, 119, 26, RUST),
       "d": Piece("x − 2", 490, 170, 31, RUST)}, wait=2100, steps=5, hot=["d"])
    clip.finish("The missing length is x − 2", "x + 3 + x − 2 = 2x + 1", ["d"], y=214, x=490)
    return clip


def notch(hand):
    """Push the bottom of the gap up to the top. Only its two sides are extra."""
    clip = begin(hand)
    unit, left, top = 13.4, 52, 96
    foot, deep = top+13*unit, top+5*unit
    p = [(left, top), (left+7*unit, top), (left+7*unit, deep), (left+16*unit, deep), (
        left+16*unit, top), (left+23*unit, top), (left+23*unit, foot), (left, foot)]
    shape = {"shape": Path(tuple(p), FOREST, 3, MINT)}
    names = {"n7": Piece("7", left+3.5*unit, top-18, 23),
             "m7": Piece("7", left+19.5*unit, top-18, 23),
             "nx": Piece("x", left+8.3*unit, top+2.5*unit, 25, RUST), "n13": Piece(
                 "13", left-24, top+6.5*unit, 23), "n23": Piece("23", left+11.5*unit, foot+22, 23)}
    clip.row = {**shape, **names}
    clip.pause("The perimeter is 82. Find x", 2300)
    clip.pause("What does the cut-out do to the perimeter?", 2300)
    gap = edge("g", p[2], p[3], GREEN)
    go(clip, "Pick up the bottom of the gap", gap, wait=1500, steps=5)
    go(clip, "Slide it up to the top", {**edge("g", p[1], p[4], GREEN)}, wait=1800, steps=12)
    outer = {**edge("o1", p[0], p[1], GREEN), **edge("o2", p[4], p[5], GREEN), **edge(
        "o3", p[5], p[6], GREEN), **edge("o4", p[7], p[6], GREEN), **edge("o5", p[0], p[7], GREEN)}
    go(clip, "Now it goes all round a 23 by 13 rectangle", outer, wait=2400, steps=8)
    go(clip, "23 + 13 + 23 + 13 = 72", note("a", "rectangle 72", 108, GREEN), wait=2300, steps=5)
    extra = {**edge("x1", p[1], p[2], RUST), **edge("x2", p[4], p[3], RUST), "ny": Piece(
        "x", left+14.7*unit, top+2.5*unit, 25, RUST)}
    go(clip, "Only these two sides are left over", extra, wait=2300, steps=6)

    def carry(t):
        return {**lifted("y1", p[1], p[2], 410, 172, t, RUST),
                **lifted("y2", p[4], p[3], 410+5*unit+20,
                                                                       172, t, RUST)}
    clip.drive(carry, "They make up the rest of the 82", 12, wait=900)
    go(clip, "They make up the rest of the 82", {**note("b", "82 − 72 = 10", 144), "l1": Piece(
        "x", 410+2.5*unit, 192, 22, RUST), "l2": Piece("x", 430+7.5*unit, 192, 22,
                                                       RUST)}, wait=2200,
       steps=5)
    go(clip, "Two of them make 10", note("d", "x = 10 ÷ 2 = 5", 238, RUST, 28), wait=2100, steps=5,
       hot=["d"])
    clip.finish("x is 5 cm", "72 + 5 + 5 = 82", ["d"], y=278, x=SIDE)
    return clip


# ---- Curved edges -------------------------------------------------------------
def semi(hand):
    """Half a circumference, and then the straight edge that closes the shape."""
    clip = begin(hand)
    r, o = 100, (160, 184)
    left, right = (o[0]-r, o[1]), (o[0]+r, o[1])
    half = {"half": Path((*rim("r", o, 180, -180, r)["r"].points,), FOREST, 3, MINT)}
    clip.row = {**half, **line("rad", o, (o[0], o[1]-r)), "c": Dot(*o, FOREST, 9, 9), "n": Piece(
        "3x", o[0]+22, o[1]-50, 28)}
    clip.pause("The radius is 3x. Find the perimeter", 2500)
    ghost = {"low": rim("r", o, 180, 180, r)["r"]._replace(dash=7)}
    go(clip, "Start with the whole circle", ghost, wait=1700, steps=8)
    go(clip, "2 × π × 3x = 6πx", note("a", "whole circle 6πx", 88), wait=2200, steps=5)
    arc = {"arc": rim("r", o, 180, -180, r, GREEN, 6)["r"]}
    go(clip, "We only have half of it", {**arc, **note("b", "curve 3πx", 126, GREEN)}, ["low"],
       wait=2200,
       steps=8, hot=["b"])
    clip.pause("Is that the whole perimeter?", 2200)
    clip.pause("No. It would still be open at the bottom", 2200)
    go(clip, "Close it with the straight edge", {**edge("base", left, right, RUST), "m": Piece(
        "3x", o[0]-50, o[1]+22, 25, RUST), "k": Piece("3x", o[0]+50, o[1]+22, 25,
                                                      RUST)}, wait=2100,
       steps=9)
    go(clip, "That's two radii, 6x", note("d", "straight edge 6x", 164, RUST), wait=2100, steps=5)
    x, y = 43, 270
    together(clip, [lambda t: unbent("arc", o, r, x, y, t, GREEN), lambda t: lifted(
        "base", left, right, x+pi*r, y, t, RUST)], "Unroll both edges into one line", 17, 900)
    go(clip, "Now it's one length", {"u1": Piece("3πx", x+pi*r/2, y-22, 24, GREEN), "u2": Piece(
        "6x", x+pi*r+r, y-22, 24, RUST), "sum": Piece("3πx + 6x", 300, 306, 33, RUST)}, ["m", "k"],
       wait=2200, steps=6, hot=["sum"])
    clip.finish("The perimeter is 3πx + 6x", "or 3x(π + 2)", ["sum"], y=307, x=470)
    return clip


def joined(hand):
    """Trace the outside. The line where the two shapes meet isn't on it."""
    clip = begin(hand, 400)
    one = 23/3                                 # One centimetre, when x is 3
    r, o, high = 9*one, (110, 156), 11*one
    a, b = (o[0]-r, o[1]), (o[0]+r, o[1])
    c, d = (b[0], b[1]+high), (a[0], a[1]+high)
    first = {"shape": Path((*rim("r", o, 180, -180, r)["r"].points, c, d), FOREST, 3, MINT),
             "in": Stroke(*a, *b, FOREST, 3, 1, 7),
        "rad": Stroke(*o, o[0], o[1]-r, FOREST, 2), "n3": Piece("3x", o[0]+18, o[1]-34,
                                                                22), "n11": Piece(
            "11", 22, o[1]+high/2, 22)}
    home, spot = o, (200, 214)
    clip.row = {**sized(first, 1.45, home, spot), **note("p", "40 + 9π", 84, FOREST, 32)}
    clip.pause("The perimeter is 40 + 9π. Find x", 2500)
    clip.pause("Is the dashed line part of the perimeter?", 2300)
    clip.pause("No. It's inside. Trace the outside only", 2200)
    smaller(clip, first, 1.45, home, spot, "No. It's inside. Trace the outside only")
    rim_ = {"arc": rim("r", o, 180, -180, r, GREEN, 6)["r"], **edge("s1", b, c, RUST), **edge(
        "s2", d, c, FOREST), **edge("s3", a, d, RUST)}
    go(clip, "A curve and three straight edges", rim_, wait=2000, steps=10)
    y, x = 292, 50
    ends = [x, x+pi*r, x+pi*r+2*r, x+pi*r+2*r+high]
    together(clip, [lambda t: unbent("arc", o, r, ends[0], y, t, GREEN), lambda t: lifted(
        "s2", d, c, ends[1], y, t, FOREST), lambda t: lifted("s1", b, c, ends[2], y, t, RUST),
        lambda t: lifted("s3", a, d, ends[3], y, t, RUST)], "Unroll them into one line", 17, 700)
    tags = {"t1": Piece("3πx", ends[0]+pi*r/2, y-22, 23, GREEN),
            "t2": Piece("6x", ends[1]+r, y-22, 23),
            "t3": Piece("11", ends[2]+high/2, y-22, 23, RUST), "t4": Piece("11", ends[3]+high/2,
                                                                           y-22,
                                                                          23, RUST)}
    go(clip, "Half the circumference is 3πx", tags, wait=2300, steps=5, hot=["t1"])
    # The same length again, cut up as the question gives it.
    y2 = y+46
    given = {"g1": Stroke(ends[0], y2, ends[1], y2, GREEN, 6),
             "g2": Stroke(ends[1], y2, ends[3]+high, y2,
                                                                          RUST, 6),
             "h1": Piece("9π", ends[0]+pi*r/2, y2+22, 23, GREEN), "h2": Piece("40",
                                                                              (ends[1]+ends[3]+high)/2,
                                                                           y2+22, 23, RUST)}
    go(clip, "Here's 40 + 9π underneath", given, wait=2300, steps=8)
    go(clip,
       "Take off the two 11s", {"g2": Stroke(ends[1], y2, ends[2], y2, FOREST, 6), "h2": Piece(
        "18", ends[1]+r, y2+22, 23)}, ["s1", "s3", "t3", "t4"], wait=2100, steps=8)
    go(clip, "6x lines up with 18, so x is 3", note("d", "6x = 18, x = 3", 146, RUST, 28),
       wait=2400, steps=5,
       hot=["d"])
    go(clip, "3πx lines up with 9π. That gives 3 as well",
       note("e", "3πx = 9π, x = 3", 190, GREEN, 24),
       wait=2400, steps=5)
    clip.finish("x is 3", "18 + 11 + 11 = 40", ["d"], y=234, x=SIDE)
    return clip


def round_it(example, make, title, height=345):
    return Drawing(example, make, height, "", "PERIMETER", title, BLUE)


STORIES = {
    "actual_width": round_it(("2x + 3 by x + 2 … perimeter",), actual_width, "Unroll the sides"),
    "whole_bracket": round_it(("(2x + 1) - (x + 3)",), whole_bracket, "Lay one on the other"),
    "notch": round_it(("23 by 13 … depth x",), notch, "Slide the edge up"),
    "semi": round_it(("semicircle … radius 3x",), semi, "Unroll the curve"),
    "joined": round_it(("rounded end … radius 3x … 11 cm",), joined, "Trace the outside", 400),
}
