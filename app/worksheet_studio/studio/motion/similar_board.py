"""Similar shapes that really grow, turn over and land on one another.

Role: clean · Part of: worksheet_studio/motion · Pure

A shape is similar when one stretch takes it onto the other. So the small one
is moved onto the large one, and the sides that land together are the pairs.
"""
from math import cos, pi, sin

from studio.card_ink import BLUE, FOREST, GREEN
from studio.card_kit import MINT, PEACH, RUST
from .board import Box, Drawing, Path, Piece, Stroke, between
from .figure import (SIDE, Angle, begin, chevron, mirrored, mix, note, square)
from .solid import block, face
from .strip import go, without

def poly(name, points, colour=GREEN, tint=MINT, width=3):
    return {name: Path(tuple(points), colour, width, tint)}


def grown(points, centre, factor):
    return [(centre[0]+(x-centre[0])*factor, centre[1]+(y-centre[1])*factor) for x, y in points]


# ---- Lengths --------------------------------------------------------------
def there_back(hand):
    """Multiply to go to the large one. Divide to come back."""
    clip = begin(hand)
    unit = 6.6
    small, large = (40, 236), (166, 236)       # Bottom left corners

    def rectangle(name, at, wide, high, colour, tint):
        x, y = at
        return poly(name, ((x, y), (x+unit*wide, y), (x+unit*wide, y-unit*high), (x, y-unit*high)),
                    colour, tint)
    big = {**rectangle("b", large, 30, 20, FOREST, ""), "n30": Piece("30", 265, 258, 22),
           "n20": Piece("20", 150, 170, 22)}
    first = {**rectangle("s", small, 12, 8, GREEN, MINT), "n12": Piece("12", 80, 258, 22, GREEN),
             "x": Piece("x", 25, 210, 24, RUST)}
    clip.row = {**big, **first}
    clip.pause("They're similar. Find x", 2300)
    clip.pause("Which two sides match, and have numbers?", 2300)
    clip.pause("12 and 30 are both along the bottom", 2200, ["n30"], [["n12"]])

    def grow(t):
        k = between(1, 2.5, t)
        at = small[0]+(large[0]-small[0])*t, small[1]
        return {**rectangle("g", at, 12*k, 8*k, RUST, PEACH), "k": Piece(
            "× %.1f" % k, SIDE, 96, 32, RUST)}
    clip.drive(grow, "Stretch the small one until it fits", 17, wait=2000)
    go(clip, "It's 2.5 times as big", note("a", "30 ÷ 12 = 2.5", 146), wait=2200, steps=5)
    clip.pause("But x is on the small one", 2200, ["x"])

    def back(t):
        k = between(2.5, 1, t)
        at = large[0]+(small[0]-large[0])*t, small[1]
        return {**rectangle("g", at, 12*k, 8*k, RUST, PEACH), "k": Piece("÷ 2.5", SIDE, 96, 32,
                                                                       RUST)}
    clip.drive(back, "So go back. Divide by 2.5", 15, wait=1500)
    go(clip, "20 shrinks as well", {**note("ans", "20 ÷ 2.5 = 8", 204, RUST, 32), "x": Piece(
        "8", 25, 210, 24, RUST)}, wait=2200, steps=5, hot=["ans"])
    clip.finish("x is 8 cm", "8 × 2.5 = 20", ["ans"], y=250, x=SIDE)
    return clip


def angle_pair(hand):
    """Turn the small one over, so that the marked corners are in the same place."""
    clip = begin(hand)
    unit = 5.6
    v, w = (44, 270), (212, 270)               # The right angles
    small = [v, (v[0]+17*unit, v[1]), (v[0], v[1]-10*unit)]     # corner, marked, other
    large = [w, (w[0], w[1]-34*unit), (w[0]+20*unit, w[1])]

    def mark(name, points, radius=24):
        at, marked, other = points
        return Angle(at, marked, other).draw(name, "", RUST, radius)

    def whole(name, points, colour, tint):
        return {**poly(name, points, colour, tint), **square(name+"q", *points, 10)}
    clip.row = {**whole("b", large, FOREST, ""), **mark("mb", large, 30),
                **whole("s", small, GREEN,
                                                                              MINT),
                **mark("ms", small), "n17": Piece("17", 92, 290, 21, GREEN), "n10": Piece(
                    "10", 27, 242, 21, GREEN), "n34": Piece("34", 194, 180, 21), "x": Piece(
                    "x", 268, 290, 24, RUST)}
    clip.pause("The marked angles are equal. Find x", 2700)
    clip.pause("Does 17 go with x? They're both along the bottom", 2500, ["n17", "x"])
    clip.pause("Look at the marked corners first", 2000)
    clip.row = without(clip.row, "n17", "n10")
    lean = (v[0]+100, v[1]-100)

    def flip(t):
        points = [mirrored(p, v, lean, t) for p in small]
        return {"s": Path(tuple(points), GREEN, 3, MINT), **{k: None for k in ("sq1", "sq2")},
                **(mark("ms", points) if t > .75 or t < .3 else {"ms": None})}
    clip.drive(flip, "Turn the small one over", 15)
    turned = [mirrored(p, v, lean, 1) for p in small]
    clip.row.update(square("sq", *turned, 10))
    go(clip,
       "Now both marks are at the top", {"n17": Piece("17", 27, 224, 21, GREEN), "n10": Piece(
        "10", 72, 290, 21, GREEN)}, wait=2300, steps=5)
    clip.row = without(clip.row, "sq1", "sq2")

    def grow(t):
        k = between(1, 2, t)
        at = mix(v, w, t)
        points = [(at[0]+(x-v[0])*k, at[1]+(y-v[1])*k) for x, y in turned]
        return {"g": Path(tuple(points), RUST, 3, PEACH)}
    clip.drive(grow, "Stretch it onto the large one", 15, wait=1500)
    go(clip, "17 landed on 34. That's × 2", note("a", "34 ÷ 17 = 2", 112, GREEN), wait=2400,
       steps=5)
    go(clip, "10 landed on x, so it's × 2 as well",
       {**note("ans", "x = 10 × 2 = 20", 164, RUST, 30),
       "x": Piece("20", 268, 290, 23, RUST)}, wait=2400, steps=5, hot=["ans"])
    clip.finish("x is 20 cm", "Match corners first", ["ans"], y=212, x=SIDE)
    return clip


# A triangle with AB 30, AC 27.5 and BC 24. D and E are 12/30 of the way down.
A, B, C = (176, 86), (51, 302.5), (251, 302.5)
D, E = mix(A, B, .4), mix(A, C, .4)


def nested():
    return {"abc": Path((A, B, C), FOREST, 3), "de": Stroke(*D, *E, FOREST, 3),
            **chevron("c1", D, E, .6), **chevron("c2", B, C, .55),
            "A": Piece("A", 176, 69, 20), "B": Piece("B", 36, 308, 20), "C": Piece("C", 267, 308,
                                                                                   20),
            "D": Piece("D", D[0]-14, D[1]-2, 20), "E": Piece("E", E[0]+14, E[1]-2, 20),
            "n12": Piece("12", 134, 120, 21, GREEN), "n18": Piece("18", 70, 225, 21), "n11": Piece(
                "11", 206, 120, 21, GREEN)}


def spread(clip, caption, steps=17):
    """The small triangle grows from A until D lands on B, and E on C."""
    clip.drive(lambda t: {"g": Path(tuple(grown((A, D, E), A, between(1, 2.5, t))), RUST, 3,
                                    PEACH)},
               caption, steps)


def whole(hand):
    """18 isn't a side of either triangle. The whole side is 12 and 18 together."""
    clip = begin(hand)
    clip.row = nested()
    clip.pause("DE is parallel to BC. Find the whole of AC", 2800)
    go(clip, "There's a small triangle at the top", poly("s", (A, D, E)), wait=1900, steps=5)
    spread(clip, "Stretch it from A until it fits the big one")
    clip.pause("D landed on B, and E landed on C", 2300)
    clip.pause("So how far is it from A to B?", 2100)
    clip.pause("It isn't 18. That's only the bottom piece", 2300, ["n18"])
    go(clip, "A to B is the whole side", {**note("a", "12 + 18 = 30", 100, GREEN)}, wait=2300,
       steps=5,
       hot=["a"])
    go(clip, "12 has grown to 30", note("b", "30 ÷ 12 = 2.5", 146), wait=2200, steps=5)
    go(clip, "11 grows by the same amount", note("d", "11 × 2.5 = 27.5", 202, RUST, 30), wait=2300,
       steps=5, hot=["d"])
    clip.finish("AC is 27.5 cm", "27.5 ÷ 11 = 2.5 as well", ["d"], y=248, x=SIDE)
    return clip


def leftover(hand):
    """Stretching finds all of AC. EC is what is left when AE is taken off."""
    clip = begin(hand)
    clip.row = {**nested(), "ec": Stroke(*E, *C, RUST, 6)}
    clip.pause("This time, find only EC", 2600)
    clip.pause("EC isn't a side of either triangle", 2200)
    clip.row = without(clip.row, "ec")
    go(clip, "So find the whole of AC first", poly("s", (A, D, E)), wait=1700, steps=5)
    spread(clip, "Stretch the small triangle", 15)
    go(clip, "12 grows to 12 + 18 = 30", note("a", "30 ÷ 12 = 2.5", 86, GREEN), wait=2300, steps=5)
    go(clip, "So 11 grows to 27.5", note("b", "11 × 2.5 = 27.5", 124), wait=2200, steps=5)
    unit, x0, y = 7, 392, 176

    def bar(name, first, last, height, tint, text):
        middle = x0+unit*(first+last)/2
        return {name: Box(middle, height, unit*(last-first), 34, tint), name+"_": Piece(
            text, middle, height, 21)}
    whole_side = bar("w", 0, 27.5, y, MINT, "AC = 27.5")
    go(clip, "Here is the whole side", whole_side, wait=1700, steps=6)
    clip.row = {**without(clip.row, "w", "w_"), **bar("u", 0, 11, y, PEACH, "11"), **bar(
        "v", 11, 27.5, y, MINT, "?")}
    clip.pause("The top 11 is AE", 1800)
    away = bar("u", 0, 11, y+52, PEACH, "11")
    go(clip, "Take it away", away, wait=1300, steps=10)
    go(clip, "What's left is EC", {**bar("v", 11, 27.5, y, MINT, "16.5"), "ec": Stroke(
        *E, *C, RUST, 6), **note("d", "27.5 − 11 = 16.5", 274, RUST, 28)}, wait=2400, steps=6,
       hot=["d"])
    clip.finish("EC is 16.5 cm", "11 + 16.5 = 27.5", ["d"], y=314, x=SIDE)
    return clip


def cross(hand):
    """Half a turn takes the top triangle onto the bottom one, and then it grows."""
    clip = begin(hand)
    o = (186, 172)
    a, b = (o[0]-55.4, o[1]-70.9), (o[0]+93.1, o[1]-70.9)
    c, d = grown((b, a), o, -1.5)
    clip.row = {"ab": Stroke(*a, *b, FOREST, 3), "cd": Stroke(*c, *d, FOREST, 3), "ad": Stroke(
        *a, *d, FOREST, 3), "bc": Stroke(*b, *c, FOREST, 3), **chevron("p", a, b, .5), **chevron(
        "q", c, d, .5), "A": Piece("A", a[0]-13, a[1]-8, 20), "B": Piece("B", b[0]+13, b[1]-8, 20),
        "C": Piece("C", c[0]-13, c[1]+9, 20), "D": Piece("D", d[0]+13, d[1]+9, 20), "O": Piece(
            "O", o[0]+21, o[1]+2, 19), "n10": Piece("10", 143, 144, 21, GREEN), "n13": Piece(
                "13", 248, 149, 21, GREEN), "n15": Piece("15", 244, 222, 21), "x": Piece(
                    "x", 100, 212, 24, RUST)}
    clip.pause("AB is parallel to CD. Find x", 2600)
    go(clip, "Pick up the top triangle", poly("t", (o, a, b)), wait=1500, steps=5)

    def turn(t):
        k, s = cos(pi*t), sin(pi*t)
        points = [(o[0]+(x-o[0])*k-(y-o[1])*s, o[1]+(x-o[0])*s+(y-o[1])*k) for x, y in (o, a, b)]
        return {"g": Path(tuple(points), RUST, 3, PEACH)}
    clip.drive(turn, "Turn it half way round O", 18, wait=1500)
    clip.pause("It fits into the corner of the bottom one", 2100)
    half = grown((o, a, b), o, -1)
    clip.drive(lambda t: {"g": Path(tuple(grown(half, o, between(1, 1.5, t))), RUST, 3, PEACH)},
               "Now stretch it until it fits", 13, wait=1500)
    clip.pause("A went to D. So 10 goes with 15", 2400, ["n15"], [["n10"]])
    go(clip, "How much did it grow?", note("a", "15 ÷ 10 = 1.5", 122, GREEN), wait=2200, steps=5)
    clip.pause("B went to C. So 13 goes with x", 2300, ["x"], [["n13"]])
    go(clip,
       "13 grows by the same amount", {**note("b", "13 × 1.5 = 19.5", 176, RUST, 30), "x": Piece(
        "19.5", 92, 212, 22, RUST)}, wait=2300, steps=5, hot=["b"])
    clip.finish("x is 19.5 cm", "Each side matches one on the same line", ["b"], y=318, x=300)
    return clip


# ---- Areas and volumes -------------------------------------------------------
def scale(hand):
    """6 along, then 6 rows, then 6 layers. Each direction multiplies by 6 again."""
    clip = begin(hand)
    unit, at = 27, (66, 318)
    clip.row = block("k", at, 1, 1, 1, unit, PEACH, PEACH, PEACH)
    clip.pause("Make every length 6 times as long", 2500)
    clip.pause("How many times bigger are the area and volume?", 2600)

    def grow(size, said, wait=0):
        clip.row = {**{k: v for k, v in clip.row.items() if not k.startswith("k")}, **block(
            "k", at, *size, unit, PEACH if size[1] == 1 else MINT, PEACH if size[1] == 1 and size[
                2] == 1 else MINT)}
        clip.pause(said, wait)
    for i in range(2, 7):
        grow((i, 1, 1), "6 times as long", 260 if i < 6 else 900)
    go(clip, "The length is 6 times as long", note("a", "Length × 6", 96, GREEN), wait=1900,
       steps=5)
    for j in range(2, 7):
        grow((6, j, 1), "6 times as high too", 260 if j < 6 else 900)
    front = {k: v for k, v in clip.row.items()}
    clip.row = {**front, "kfront": clip.row["kfront"]._replace(fill=PEACH)}
    clip.pause("Look at the front. 6 rows of 6", 2200)
    go(clip, "6 × 6 squares. The area is 36 times as big", note("b", "Area × 36", 146, RUST),
       wait=2500,
       steps=5, hot=["b"])
    clip.pause("Every face has grown like that", 1900)
    for k in range(2, 7):
        grow((6, 6, k), "And 6 times as deep", 320 if k < 6 else 900)
    clip.pause("6 layers, with 36 cubes in each", 2300)
    go(clip, "6 × 6 × 6 cubes. The volume is 216 times", note("d", "Volume × 216", 196, RUST),
       wait=2600,
       steps=5, hot=["d"])
    clip.finish("Area × 36. Volume × 216", "6 × 6 = 36", ["b", "d"], y=244, x=SIDE)
    return clip


def back_to_length(hand):
    """The cubes give the length. The length gives the squares on a face."""
    clip = begin(hand)
    unit = 20
    one, two = (28, 242), (196, 242)
    small, large = block("s", one, 5, 5, 5, unit, lines=False), block("l", two, 6, 6, 6, unit,
                                                                  lines=False)
    clip.row = {**small, **large, "v1": Piece("125", one[0]+50, 268, 26), "v2": Piece(
        "216", two[0]+60, 268, 26), "vt": Piece("Volumes", 456, 82, 20), "vr": Piece(
            "125 : 216", 456, 112, 27)}
    clip.pause("These are the volumes. Find the ratio of the areas", 2900)
    clip.pause("Can you go straight from volume to area?", 2300)
    clip.pause("No. Find the lengths first", 1900)
    go(clip, "How many little cubes go along each edge?",
       {**block("s", one, 5, 5, 5, unit), **block(
        "l", two, 6, 6, 6, unit)}, wait=2500, steps=6)
    go(clip, "5 × 5 × 5 = 125", {"e1": Piece("5", one[0]+50, 268, 28, RUST)}, ["v1"], wait=2000,
       steps=5, hot=["e1"])
    go(clip, "6 × 6 × 6 = 216", {"e2": Piece("6", two[0]+60, 268, 28, RUST)}, ["v2"], wait=2000,
       steps=5, hot=["e2"])
    go(clip, "Those are the lengths", {"lt": Piece("Lengths", 456, 162, 20), "lr": Piece(
        "5 : 6", 456, 192, 27, RUST)}, wait=2100, steps=5)
    clip.row = {**clip.row, "sfront": clip.row["sfront"]._replace(fill=PEACH), "lfront": clip.row[
        "lfront"]._replace(fill=PEACH)}
    clip.pause("Now look at one face of each", 2100)
    keep = {k: v for k, v in clip.row.items() if k[0] not in "sl" or k in ("lt", "lr")}
    clip.row = {**{k: v for k, v in keep.items()}, **block("s", one, 5, 5, 5, unit, PEACH),
                **block(
        "l", two, 6, 6, 6, unit, PEACH)}
    after = {**keep, **face("fs", one, 5, 5, unit), **face("fl", two, 6, 6, unit)}
    clip.row = after
    clip.pause("Take that face off each one", 1700)
    go(clip,
       "Count the squares", {"e1": Piece("5 × 5 = 25", one[0]+50, 268, 24, RUST), "e2": Piece(
        "6 × 6 = 36", two[0]+60, 268, 24, RUST)}, wait=2400, steps=5)
    go(clip, "Both have 6 faces, so the ratio is the same", {"at": Piece("Areas", 456, 240, 20),
       "ar": Piece("25 : 36", 456, 274, 29, RUST)}, wait=2500, steps=5, hot=["ar"])
    clip.finish("The ratio of the areas is 25 : 36", "Volume to length, then length to area",
                ["ar"],
                y=322)
    return clip


def top_triangle(hand):
    """All the little triangles are the same, so the areas can be counted."""
    clip = begin(hand)
    wide, high, top, middle = 37, 32, 62, 162

    def little(row, i):
        """Counting from the left. Even ones point up and odd ones point down."""
        left = middle-wide*(row+1)/2+wide*i/2
        upper, lower = top+high*row, top+high*(row+1)
        if i % 2:
            return (left, upper), (left+wide, upper), (left+wide/2, lower)
        return (left, lower), (left+wide, lower), (left+wide/2, upper)
    tiles = {"t%d.%d" % (r, i): little(r, i) for r in range(7) for i in range(2*r+1)}
    ends = [(middle, top), (middle-3.5*wide, top+7*high), (middle+3.5*wide, top+7*high)]
    cut = [(middle-2.5*wide, top+5*high), (middle+2.5*wide, top+5*high)]
    band = Path((cut[0], cut[1], ends[2], ends[1]), RUST, 3, PEACH)
    clip.row = {"whole": Path(tuple(ends), FOREST, 3), "band": band, "n5": Piece(
        "5", middle, top+5*high-15, 22), "n7": Piece("7", middle, top+7*high+18, 22)}
    clip.pause("What fraction of the triangle is orange?", 2700)
    clip.pause("Is it 2 out of 7?", 2100)

    def painted(tint):
        return {k: Path(p, FOREST, 1.5, tint(int(k[1]))) for k, p in tiles.items()}
    clip.row = without(clip.row, "n5", "band")
    go(clip, "Fill it with equal triangles, 7 along the bottom", painted(lambda r: MINT if r < 5
                                                                    else PEACH), wait=2500, steps=8)
    counts, total = {}, 0
    for r in range(7):
        total += 2*r+1
        counts["c%d" % r] = Piece(str(2*r+1), middle+wide*(r+1)/2+20, top+high*(r+.5), 18,
                                  RUST if r > 4 else GREEN)
        clip.row.update({"c%d" % r: counts["c%d" % r]})
        clip.pause("Count each row", 420)
    clip.pause("1 + 3 + 5 + 7 + 9 + 11 + 13 = 49", 2300)
    go(clip, "That's 7 × 7 in the whole triangle", note("a", "7² = 49", 96, FOREST, 30), wait=2200,
       steps=5)
    go(clip, "The top one is 5 along the bottom", note("b", "5² = 25", 142, GREEN, 30), wait=2200,
       steps=5)
    clip.row = without(clip.row, "whole", *("c%d" % r for r in range(5)))
    gone = {k: Path(tuple((x+0, y-0) for x, y in p.points), GREEN, 1.5, "") for k, p in
            clip.row.items() if k[0] == "t" and k[1] in "01234"}
    go(clip, "Take away the top one", {"outline": Path((ends[0], *cut), GREEN, 2, "", True, 1, 7)},
       list(gone), wait=1700, steps=9)
    go(clip, "What's left is the orange part", note("d", "49 − 25 = 24", 190, RUST, 30), wait=2300,
       steps=5, hot=["d"])
    clip.finish("The orange part is 24/49", "11 + 13 = 24", ["d"], y=236, x=SIDE)
    return clip


def square_units(hand):
    """100 along, then 100 rows, then 100 layers."""
    clip = begin(hand)
    size, x0, foot = 170, 74, 284
    square_ = Path(((x0, foot), (x0+size, foot), (x0+size, foot-size), (x0, foot-size)), FOREST, 3,
                   MINT)
    clip.row = {"sq": square_, "m1": Piece("1 m", x0+size/2, 304, 21), "m2": Piece(
        "1 m", 44, foot-size/2, 21)}
    clip.pause("This is 1 square metre. How many cm² is that?", 2900)
    clip.pause("There are 100 cm in 1 m. So is it 100?", 2400)
    step = size/20
    first = {"u%d" % i: Stroke(x0+step*i, foot, x0+step*i, foot-step, RUST, 1.5) for i in range(1,
                                                                                                20)}
    row_ = Path(((x0, foot), (x0+size, foot), (x0+size, foot-step), (x0, foot-step)), RUST, 3,
                PEACH)
    go(clip, "100 of them only make the bottom row", {"row": row_, **first, "m1": Piece(
        "100 cm", x0+size/2, 304, 21, RUST), "tag": Piece("The lines are 5 cm apart",
                                                          x0+size/2, 328, 16)}, wait=2600, steps=8)

    def rows(t):
        high = step+(size-step)*t
        marks = {"h%d" % j: Stroke(x0, foot-step*j, x0+size, foot-step*j, RUST,
                                   1.5) for j in range(
            1, 20) if step*j < high-1}
        return {"row": Path(((x0, foot), (x0+size, foot), (x0+size, foot-high), (x0, foot-high)),
                            RUST,
                            3, PEACH), **marks, **{k: v._replace(y2=foot-high) for k,
                                                   v in first.items()}}
    clip.drive(rows, "You need 100 rows", 13, wait=1200)
    clip.row["m2"] = Piece("100 cm", 37, foot-size/2, 18, RUST)
    go(clip, "100 rows of 100", note("a", "1 m² = 10 000 cm²", 88, GREEN), wait=2500, steps=5)
    go(clip, "So for 3.2 square metres", note("b", "3.2 × 10 000 = 32 000", 126, RUST), wait=2700,
       steps=5, hot=["b"])
    clip.row = without(clip.row, "u*", "h*", "sq", "row", "tag")
    clip.row["f"] = row_._replace(points=square_.points)
    clip.pause("What about 1 cubic metre?", 2200)
    slant = (66, -48)

    def deep(t):
        dx, dy = slant[0]*t, slant[1]*t
        (a, b, c, d) = square_.points
        back = [(p[0]+dx, p[1]+dy) for p in (b, c, d)]
        return {"top": Path((d, c, back[1], back[2]), RUST, 3, PEACH), "side": Path(
            (b, back[0], back[1], c), RUST, 3, PEACH), **{"l%d" % i: Stroke(
                b[0]+dx*i/10, b[1]+dy*i/10, c[0]+dx*i/10, c[1]+dy*i/10, RUST, 1.5) for i in range(1, 10)},
            **{"o%d" % i: Stroke(d[0]+dx*i/10, d[1]+dy*i/10, c[0]+dx*i/10, c[1]+dy*i/10, RUST, 1.5)
               for i in range(1, 10)}}
    clip.drive(deep, "It goes back 100 cm as well", 13, wait=1700)
    go(clip, "100 layers of 100 × 100", note("d", "1 m³ = 1 000 000 cm³", 196, GREEN), wait=2600,
       steps=5)
    go(clip, "So for 3.2 cubic metres", note("e", "3.2 × 1 000 000", 232, RUST), wait=2100,
       steps=5)
    go(clip, "That's 3 200 000 cm³", note("g", "= 3 200 000", 266, RUST, 28), wait=2400, steps=5,
       hot=["g"])
    clip.finish("Area × 100 twice. Volume × 100 three times", "", ["b", "g"])
    return clip


def alike(example, make, title, heading="SIMILAR SHAPES", height=345):
    return Drawing(example, make, height, "", heading, title, BLUE)


TWELVE = ("AD = 12 cm, DB = 18 cm and AE = 11 cm",)
STORIES = {
    "there_back": alike(("12 cm … 30 cm … matching side … 20 cm",), there_back,
                        "Stretch it, then go back"),
    "angle_pair": alike(("sides of 17 cm and 34 cm … 10 cm",), angle_pair, "Turn it over"),
    "whole": alike(TWELVE, whole, "Stretch it from A"),
    "leftover": alike(TWELVE, leftover, "Take off the top"),
    "cross": alike(("AO = 10 cm, OD = 15 cm and BO = 13 cm",), cross, "Half a turn"),
    "scale": alike(("multiplied by 6", "scale factor 6", "6 times as long"), scale, "Build it up",
                   "LENGTH, AREA AND VOLUME"),
    "back_to_length": alike(("125 : 216", "216 : 125", "25 : 36", "36 : 25"), back_to_length,
                            "Count along an edge", "LENGTH, AREA AND VOLUME"),
    "top_triangle": alike(("5 : 7", "7 : 5"), top_triangle, "Count the triangles",
                          "LENGTH, AREA AND VOLUME"),
    "square_units": alike(("3.2 m²", "3.2 m³", "32,000 cm²", "32000 cm²", "3,200,000 cm³",
                           "3200000 cm³"), square_units, "Rows, then layers", "CHANGING UNITS"),
}
