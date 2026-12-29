"""Fractions, where bars are cut until every piece is the same size.

Role: present · Part of: worksheet_studio/motion · Pure

Use strip.py for the bars. A number is only written once the picture has
shown where it comes from.
"""
from math import cos, pi, sin

from studio.card_ink import BLUE, FOREST, GREEN, PAPER
from studio.card_kit import MINT, PEACH, RUST
from .board import Box, Dot, Piece, Stroke
from .strip import (LEFT, TINTS, WIDE, bar, begin, boxes, brace, cut, drawing, go, inside, joined,
                    lifted,
                    mixed, paint, sign, stack, without, write)


# ---- Calculating -------------------------------------------------------
def add_fractions(hand):
    clip = begin(hand)
    clip.row = {**stack("p", "3", "5", 150, 92, GREEN), **sign("plus", "+", 225, 92),
                **stack("q", "1", "4", 300, 92, RUST),
                **bar("a", 5, 186, "ggg"), **bar("b", 4, 256, "o")}
    clip.pause("3 fifths and 1 quarter", 1900)
    clip.pause("Are the pieces the same size?", 2300)
    cut(clip, "a", 4, "Cut every fifth into 4", 1300)
    clip.row.update(stack("p", "3 × 4", "5 × 4", 150, 92, GREEN))
    clip.pause("4 times as many pieces, top and bottom", 1900, ["pt", "pb"])
    clip.row.update(stack("p", "12", "20", 150, 92, GREEN))
    clip.pause("3 × 4 = 12 and 5 × 4 = 20", 1500, ["pt", "pb"])
    cut(clip, "b", 5, "Cut every quarter into 5", 1300)
    clip.row.update(stack("q", "1 × 5", "4 × 5", 300, 92, RUST))
    clip.pause("5 times as many pieces, top and bottom", 1700, ["qt", "qb"])
    clip.row.update(stack("q", "5", "20", 300, 92, RUST))
    clip.pause("1 × 5 = 5 and 4 × 5 = 20", 1500, ["qt", "qb"])
    clip.pause("Now every piece is one twentieth", 1900, ["pb", "qb"])
    # The five orange pieces join the twelve green ones.
    a = boxes(clip.row, "a")
    clip.row = lifted(clip.row, *("b%d" % i for i in range(5)))
    keep = without(clip.row, *("b%d" % i for i in range(5, 20)))
    clip.glide({**keep, **{"b%d" % i: a[12+i]._replace(colour=PEACH) for i in range(5)}},
               "Put them together", steps=12)
    go(clip, "12 + 5 = 17", {**sign("eq", "=", 375, 92), **stack("r", "17", "20", 450, 92),
                             **brace("all", a[0], "17 pieces out of 20", False, last=a[16])},
       wait=1900, hot=["rt"])
    clip.finish("Same size pieces, then add the tops", "4/9 can't be right. It is less than 3/5",
                ["rt", "rb"])
    return clip


def add_mixed(hand):
    clip = begin(hand)
    unit, y = 84, 168
    # Wholes and parts of a whole, with a gap after each whole.
    a = {"a0": Box(82, y, unit, 40, MINT)}
    for i in range(3):
        a["a%d" % (i+1)] = Box(134+unit*(i+.5)/3, y, unit/3, 40, MINT)
    b = {"b%d" % i: Box(334+94*i, y, unit, 40, PEACH) for i in range(2)}
    for i in range(2):
        b["b%d" % (i+2)] = Box(480+unit*(i+.5)/2, y, unit/2, 40, PEACH)
    a["a3"], b["b3"] = a["a3"]._replace(colour=PAPER), b["b3"]._replace(colour=PAPER)
    clip.row = {**mixed("p", "1", "2", "3", 146, 96, GREEN), **sign("plus", "+", 256, 96),
                **mixed("q", "2", "1", "2", 440, 96, RUST), **a, **b}
    clip.pause("1 and 2 thirds, add 2 and a half", 2300)
    cut(clip, "a", [3, 1, 1, 1], "Cut the whole into thirds", 900)
    clip.row = {**without(clip.row, "p*"), **stack("p", "5", "3", 130, 96, GREEN)}
    clip.pause("That makes 5 thirds", 1500, ["pt"])
    cut(clip, "b", [2, 2, 1, 1], "Cut these into halves", 900)
    clip.row = {**without(clip.row, "q*"), **stack("q", "5", "2", 430, 96, RUST)}
    clip.pause("That makes 5 halves", 1500, ["qt"])
    clip.pause("What size piece fits both?", 2300, ["pb", "qb"])
    cut(clip, "a", 2, "Cut the thirds in 2", 300)
    clip.row.update(stack("p", "10", "6", 130, 96, GREEN))
    clip.pause("5 × 2 = 10 and 3 × 2 = 6", 1600, ["pt", "pb"])
    cut(clip, "b", 3, "Cut the halves in 3", 300)
    clip.row.update(stack("q", "15", "6", 430, 96, RUST))
    clip.pause("5 × 3 = 15 and 2 × 3 = 6", 1600, ["qt", "qb"])
    # Pack 25 sixths into wholes.
    small, places = unit/6, []
    for whole in range(5):
        places += [Box(70+94*whole+small*(i+.5), 226, small, 40) for i in range(6)]
    have = ["a%d" % i for i in range(10)] + ["b%d" % i for i in range(15)]
    keep = without(clip.row, *("a%d" % i for i in (10, 11)), *("b%d" % i for i in (15, 16, 17)))
    line = {**stack("p", "10", "6", 100, 96, GREEN), **sign("plus", "+", 160, 96),
            **stack("q", "15", "6", 220, 96, RUST)}
    clip.glide({**keep, **line,
                **{n: p._replace(colour=clip.row[n].colour) for n, p in zip(have, places)}},
               "Pack them into wholes, 6 at a time", steps=13)
    clip.pause("Pack them into wholes, 6 at a time", 1300)
    empty = {"e%d" % i: p._replace(colour=PAPER) for i, p in enumerate(places[25:])}
    go(clip, "25 sixths fill 4 wholes, and 1 is left over",
       {**empty, **sign("eq", "=", 280, 96), **stack("r", "25", "6", 340, 96),
        **sign("eq2", "=", 400, 96), **mixed("s", "4", "1", "6", 480, 96)}, wait=2300, hot=["rt"])
    clip.finish("Make both top heavy, then match the bottoms", "4 × 6 + 1 = 25",
                ["sw", "st", "sb"])
    return clip


def multiply(hand):
    clip = begin(hand)
    x, y, wide, high = 48, 84, 50, 62

    def cell(i, j, tint):
        return Box(x+wide*(i+.5), y+high*(j+.5), wide, high, TINTS[tint])

    first = {**stack("p", "2", "3", 345, 108, RUST), **sign("by", "×", 390, 108),
             **stack("q", "3", "5", 435, 108, GREEN)}
    clip.row = {**first, "w": Box(x+wide*2.5, y+high*1.5, wide*5, high*3, PAPER)}
    clip.pause("What is two thirds of three fifths?", 2500)
    columns = {"k%d" % i: Box(x+wide*(i+.5), y+high*1.5, wide, high*3, PAPER)
               for i in range(5)}
    marks = {"m%d" % i: Stroke(x+wide*i, y-6, x+wide*i, y+3*high+6, RUST, 3) for i in range(1, 5)}
    go(clip, "Cut it into 5 columns", marks, wait=700, steps=7)
    clip.row = {**first, **columns}
    for i in range(3):
        clip.row["k%d" % i] = columns["k%d" % i]._replace(colour=MINT)
    clip.pause("3 of the 5 columns are green", 1900, ["qt", "qb"])
    marks = {"m%d" % i: Stroke(x-6, y+high*i, x+5*wide+6, y+high*i, RUST, 3) for i in (1, 2)}
    go(clip, "Cut it into 3 rows", marks, wait=700, steps=7)
    clip.row = {**first, **{"c%d%d" % (i, j): cell(i, j, "g" if i < 3 else ".")
                            for j in range(3) for i in range(5)}}
    clip.pause("Now take 2 of the 3 rows of green", 1900, ["pt", "pb"])
    count = 0
    for j in range(2):
        for i in range(3):
            count += 1
            clip.row["c%d%d" % (i, j)] = cell(i, j, "o")
            clip.row["n%d%d" % (i, j)] = Piece(str(count), *cell(i, j, "o")[:2], 23, RUST)
            clip.pause("Now take 2 of the 3 rows of green", 260)
    clip.row.update(sign("eq", "=", 482, 108), **stack("r", "6", "15", 535, 108))
    clip.pause("6 pieces out of 15", 1900, ["rt", "rb"])
    clip.pause("2 × 3 = 6 and 3 × 5 = 15", 2300, ["pt", "qt", "rt"])
    for i in range(3):
        clip.row["c%d2" % i] = cell(i, 2, ".")
    clip.pause("Can we fill whole columns?", 1700)
    # The third column drops into the gaps under the first two.
    clip.row.update(z0=cell(2, 0, "."), z1=cell(2, 1, "."))
    moving = {k: clip.row.pop(k) for k in ("c20", "c21", "n20", "n21")}
    clip.row.update(moving)
    landing = {}
    for old, new in (("20", (0, 2)), ("21", (1, 2))):
        landing["c"+old] = cell(*new, "o")
        landing["n"+old] = moving["n"+old]._replace(x=cell(*new, "o").x, y=cell(*new, "o").y)
    go(clip, "Move these 2 down", landing, wait=900, steps=12)
    go(clip, "They fill 2 of the 5 columns", {**stack("s", "6", "15", 390, 222),
                                              **sign("eq2", "=", 440, 222),
                                              **stack("u", "2", "5", 490, 222)},
       start={"st": clip.row["rt"], "sb": clip.row["rb"]}, wait=1500, hot=["ut", "ub"])
    clip.finish("Top × top and bottom × bottom", "6 ÷ 3 = 2  and  15 ÷ 3 = 5", ["ut", "ub"])
    return clip


def divide(hand):
    clip = begin(hand)
    y = 98
    clip.row = {**stack("p", "3", "5", 140, y, GREEN), **sign("by", "÷", 215, y),
                **stack("q", "2", "3", 290, y, RUST)}
    clip.pause("Only the second one is going to flip", 2300, ["qt", "qb"])
    top, low = clip.row["qt"], clip.row["qb"]
    reach = low.y - y

    def flip(t):
        a = pi*t
        return {"qt": top._replace(x=290+34*sin(a), y=y-reach*cos(a)),
                "qb": low._replace(x=290-34*sin(a), y=y+reach*cos(a)),
                "by": Piece("×" if t > .5 else "÷", 215, y, 30)}
    clip.drive(flip, "Flip it, and ÷ turns into ×", 13, hot=["qt", "qb"], wait=1900)
    clip.row.update(sign("eq", "=", 365, y))
    go(clip, "Top × top and bottom × bottom",
       stack("r", "9", "10", 440, y), wait=1100)
    clip.pause("3 × 3 = 9 and 5 × 2 = 10", 2100, ["rt", "rb"])
    # Why it works: both amounts in fifteenths.
    go(clip, "But why does that work?", {**bar("a", 5, 196, "ggg"), **bar("b", 3, 262, "oo")},
       wait=1700)
    clip.pause("How much of the orange would the green fill?", 2300)
    cut(clip, "a", 3, "Cut both into fifteenths", 300)
    cut(clip, "b", 5, "Cut both into fifteenths", 900)
    a, b = boxes(clip.row, "a"), boxes(clip.row, "b")
    clip.row.update(inside(clip.row, "a", map(str, range(1, 10)), colour=GREEN))
    clip.row.update(inside(clip.row, "b", map(str, range(1, 11)), colour=RUST))
    clip.pause("9 green pieces, and 10 orange ones", 2300)
    names = ["a%d" % i for i in range(9)] + ["a_%d" % i for i in range(9)]
    moved = {n: clip.row[n]._replace(y=262) for n in names}
    keep = without(clip.row, *names, *("a%d" % i for i in range(9, 15)),
                   *("b_%d" % i for i in range(9)))
    clip.row = {**keep, **{n: clip.row[n] for n in names},
                **{"a%d" % i: a[i] for i in range(9, 15)}}
    clip.glide({**keep, **moved}, "They fill 9 of the 10", steps=11)
    clip.pause("They fill 9 of the 10", 1700, ["rt", "rb"])
    clip.finish("Flip the second, then multiply",
                "9 × 2 = 18  and  10 × 3 = 30  and  18 ÷ 30 = 3 ÷ 5",
                ["rt", "rb"])
    return clip


# ---- Understanding -----------------------------------------------------
def equal_units(hand):
    clip = begin(hand, 320)
    y, unit = 140, WIDE/10
    clip.row = bar("a", [1, 2, 3, 4], y, "gg", high=62)
    clip.pause("2 of the 4 parts are shaded", 2300)
    clip.row.update(write("ask", "Is it 2 out of 4?", 218))
    clip.pause("Are the parts equal?", 2300, ["ask"])
    del clip.row["ask"]
    # The smallest part is the measure. It walks along and leaves a cut behind it.
    joins = (1, 3, 6)
    for i in range(1, 10):
        if i not in joins:
            clip.row["m%d" % i] = Stroke(LEFT+unit*i, y-37, LEFT+unit*i, y+37, RUST, 3, 0)

    def walk(t):
        at = 9*t
        row = {"tile": Box(LEFT+unit*(at+.5), y+66, unit, 40, PEACH)}
        for i in range(1, 10):
            if i not in joins:
                row["m%d" % i] = clip.row["m%d" % i]._replace(done=min(1, max(0, at-i+1)))
        return row
    clip.row.update(walk(0))
    clip.pause("Use the smallest part to measure", 1700)
    clip.drive(walk, "How many of these fit along it?", 20, wait=500)
    clip.row = bar("a", 10, y, "ggg", high=62)
    clip.pause("Now there are 10 equal parts", 1700)
    for i in range(10):
        clip.row["a_%d" % i] = Piece(str(i+1), *clip.row["a%d" % i][:2], 21,
                                     GREEN if i < 3 else FOREST)
        clip.pause("Count them", 200)
    a = boxes(clip.row, "a")
    go(clip, "3 of the 10 are shaded", {**brace("s", a[0], "3 shaded", False, last=a[2]),
                                        **stack("r", "3", "10", 300, 230)}, wait=1900, hot=["rt"])
    clip.finish("Make the parts equal before you count", "3/10 is less than half. 2/4 is half",
                ["rt", "rb"], y=302)
    return clip


def gap(hand):
    clip = begin(hand)
    y = 130
    clip.row = bar("a", 8, y, "ggggg", high=54)
    a = boxes(clip.row, "a")
    clip.row.update(brace("in", a[0], "5 eighths full", last=a[4]))
    clip.pause("The tank is 5 eighths full", 2100)
    clip.row.update(brace("out", a[5], "27 litres", colour=RUST, last=a[7]))
    clip.pause("27 more litres fill the rest", 1900, ["out_"])
    clip.pause("Which parts are the 27 litres?", 2300)
    clip.row.update(paint(clip.row, "a", "gggggooo"))
    clip.pause("The 3 empty parts", 1700)
    start = {"a_%d" % i: clip.row["out_"] for i in (5, 6, 7)}
    go(clip, "Share 27 between 3 parts", inside(clip.row, "a", ["9"]*3, 5, RUST, 25),
       start=start, wait=900, hot=list(start))
    clip.row.update(write("n1", "27 ÷ 3 = 9", 200, RUST))
    clip.pause("So one part is 9 litres", 1900, ["n1"])
    start = {"a_%d" % i: clip.row["a_5"] for i in range(5)}
    go(clip, "Every part is the same size", inside(clip.row, "a", ["9"]*5, 0, GREEN, 25),
       start=start, wait=1700, hot=list(start))
    clip.row.update(write("n2", "8 × 9 = 72", 236), **write("answer", "72 litres", 277, RUST, 30))
    clip.finish("The 27 is only the empty part", "45 + 27 = 72", ["answer"], y=318)
    return clip


def line_marks(count, y, colour=FOREST, name="t", size=10, skip=()):
    return {"%s%d" % (name, i): Stroke(LEFT+WIDE*i/count, y-size, LEFT+WIDE*i/count, y+size,
                                       colour, 2.5)
            for i in range(count+1) if i not in skip}


def more_marks(hand):
    clip = begin(hand)
    y = 200

    def at(top, bottom):
        return LEFT + WIDE*top/bottom
    clip.row = {"line": Stroke(LEFT, y, LEFT+WIDE, y, FOREST, 3), **line_marks(9, y),
                "zero": Piece("0", LEFT, y+30, 23), "one": Piece("1", LEFT+WIDE, y+30, 23),
                "d4": Dot(at(4, 9), y, GREEN, 15, 15), "d5": Dot(at(5, 9), y, GREEN, 15, 15),
                **stack("p", "4", "9", at(4, 9)-12, 128, GREEN, 27),
                **stack("q", "5", "9", at(5, 9)+12, 128, GREEN, 27)}
    clip.pause("9 equal parts from 0 to 1", 2100)
    clip.pause("Is there anything between them?", 2500, ["pt", "qt"])
    go(clip, "Put a new mark halfway along every part",
       line_marks(18, y, RUST, "h", 8, range(0, 19, 2)), wait=1500, steps=9)
    clip.pause("Now there are 18 parts, not 9", 2100)
    clip.row.update(stack("p", "8", "18", at(4, 9)-14, 128, GREEN, 27))
    clip.pause("4 × 2 = 8 and 9 × 2 = 18", 2100, ["pt", "pb"])
    clip.row.update(stack("q", "10", "18", at(5, 9)+14, 128, GREEN, 27))
    clip.pause("5 × 2 = 10 and 9 × 2 = 18", 2100, ["qt", "qb"])
    clip.pause("What comes between 8 and 10?", 2300, ["pt", "qt"])
    x = at(9, 18)
    go(clip, "9 comes between 8 and 10",
       {"d9": Dot(x, y, RUST, 17, 17), **stack("r", "9", "18", x, 262, RUST, 29)}, wait=2100,
       hot=["rt", "rb"])
    clip.row = {**clip.row, **stack("r", "9", "18", x, 262, RUST, 29),
                **sign("eq", "=", x+48, 262), **stack("s", "1", "2", x+94, 262, RUST, 29)}
    clip.finish("No room? Split every part in two", "8 < 9 < 10. There are always more to find",
                ["st", "sb"], y=326)
    return clip


def whole_groups(hand):
    clip = begin(hand, 320)
    y, small = 130, 32
    start = 300 - 6*small
    clip.row = {"a%d" % i: Box(start+small*(i+.5), y, small, 54, MINT) for i in range(12)}
    clip.row.update(stack("p", "12", "5", 130, 246))
    clip.pause("12 fifths", 1900, ["pt"])
    clip.pause("How many fifths make a whole?", 2300, ["pb"])
    left = 40

    def place(i):
        return Box(left + i//5*180 + small*(i % 5+.5), y, small, 54, MINT if i < 10 else PEACH)
    row = dict(clip.row)
    for group, said in ((0, "5 fifths make 1 whole"), (1, "5 more make another"),
                        (2, "2 fifths are left over")):
        names = range(group*5, min(12, group*5+5))
        for i in names:
            row["a%d" % i] = place(i)
        for i in range(group*5+5, 12):       # The rest wait clear of the group
            row["a%d" % i] = clip.row["a%d" % i]._replace(x=left+(group+1)*180+small*(i-group*5-4.5))
        clip.glide(row, said, steps=10)
        a = clip.row["a%d" % (group*5)]
        b = clip.row["a%d" % names[-1]]
        clip.row.update(brace("g%d" % group, a, "1" if group < 2 else "2 fifths", False,
                              RUST if group == 2 else GREEN, b))
        clip.pause(said, 1500, ["g%d_" % group])
        row = dict(clip.row)
    empty = {"e%d" % i: place(12+i)._replace(colour=PAPER) for i in range(3)}
    go(clip, "Not enough for another whole", empty, wait=1700)
    go(clip, "2 wholes and 2 fifths", {**sign("eq", "=", 195, 246),
                                       **mixed("r", "2", "2", "5", 290, 246, RUST)},
       wait=1500, hot=["rw", "rt", "rb"])
    clip.finish("Make as many wholes as you can", "2 × 5 + 2 = 12", ["rw", "rt", "rb"], y=246,
                x=460)
    return clip


# ---- Problems ----------------------------------------------------------
def close(hand):
    clip = begin(hand)
    clip.row = {**bar("a", 10, 100, "ggggggggg", 110, 42),
                **bar("b", 11, 176, "g"*10, 110, 420/11),
                **stack("p", "9", "10", 66, 100, size=22), **stack("q", "10", "11", 66, 176,
                                                                   size=22)}
    clip.pause("Which one is larger?", 2500)
    clip.row.update(paint(clip.row, "a", "g"*9+"o"), **paint(clip.row, "b", "g"*10+"o"))
    clip.pause("How far is each one below 1?", 2300)
    a, b = clip.row["a9"], clip.row["b10"]
    # Look closer at the two missing pieces, both three times as large.
    big = {"u": Box(150+63, 254, 126, 40, PEACH),
           "v": Box(150+126*10/22, 298, 126*10/11, 40, PEACH)}
    clip.row.update(u=a, v=b)
    clip.glide({**clip.row, **big}, "Look closer at what is missing", steps=12)
    clip.row.update(u_=Piece("1/10", 213, 254, 21, RUST),
                    v_=Piece("1/11", big["v"].x, 298, 21, RUST),
                    edge=Stroke(276, 228, 276, 322, FOREST, 2, 1, 6))
    clip.pause("Which gap is smaller?", 2500, ["u_", "v_"])
    clip.row.update(write("n1", "1/11 is smaller", 276, RUST, 24, 420))
    clip.pause("More cuts make smaller pieces", 2300, ["n1"])
    clip.row.update(write("n1", "So 10/11 is nearer to 1", 266, FOREST, 22, 425))
    clip.finish("10/11 is larger", "99/110 < 100/110", ["qt", "qb"], y=304, x=425)
    return clip


def pages(hand):
    clip = begin(hand)
    y = 140
    clip.row = bar("a", 1, y, high=54)
    clip.pause("This is the whole book", 1500)
    cut(clip, "a", 5, "Monday was 2 fifths", 500)
    clip.row.update(paint(clip.row, "a", "gg..."))
    a = boxes(clip.row, "a")
    clip.row.update(brace("mon", a[0], "Monday", last=a[1]))
    clip.pause("Monday was 2 fifths", 1900)
    clip.row.update(brace("left", a[2], "what was left", colour=FOREST, last=a[4]))
    clip.pause("Tuesday was a quarter. A quarter of what?", 2700, ["left_"])
    rest = joined(clip.row, "a", 2, 4)
    clip.row = {**without(clip.row, "a3", "a4"), "a2": rest}
    clip.pause("Only of what was left", 1500, ["left_"])
    cut(clip, "a", [1, 1, 4], "Cut that part into 4", 700)
    clip.row.update(paint(clip.row, "a", "ggo..."))
    clip.row.update(brace("tue", clip.row["a2"], "Tuesday", False, RUST))
    clip.pause("Take one of them", 1900, ["tue_"])
    clip.pause("What fraction is still white?", 1900)
    clip.pause("The pieces aren't the same size yet", 1900)
    cut(clip, "a", [4, 4, 3, 3, 3, 3], "Cut them until they match", 1300,
        gone=["left1", "left2", "left3", "left_"])
    a = boxes(clip.row, "a")
    clip.row = without(clip.row, "tue*", "mon*")
    clip.row.update(brace("mon", a[0], "8", False, last=a[7], size=25))
    clip.row.update(brace("tue", a[8], "3", False, RUST, a[10], 25))
    clip.row.update(brace("wed", a[11], "9", False, FOREST, a[19], 25))
    clip.pause("Now count them. 20 equal pieces", 2300, ["wed_"])
    clip.row.update(stack("r", "9", "20", 300, 260, RUST))
    clip.finish("9 of the 20 are still to read", "8 + 3 + 9 = 20", ["rt", "rb"], y=322)
    return clip


def book_back(hand):
    clip = begin(hand)
    y = 134
    clip.row = bar("a", [4, 4, 3, 3, 3, 3], y, "ggo", high=54)
    a = boxes(clip.row, "a")
    clip.row.update(brace("mon", a[0], "Monday", last=a[1]))
    clip.row.update(brace("tue", a[2], "Tuesday", colour=RUST))
    clip.row.update(brace("rest", a[3], "81 pages", False, FOREST, a[5]))
    clip.pause("2 fifths, then a quarter of what was left", 2700)
    clip.pause("81 pages are still to read", 1900, ["rest_"])
    clip.pause("How many parts is that?", 1900)
    start = {"a_%d" % i: clip.row["rest_"] for i in (3, 4, 5)}
    go(clip, "81 ÷ 3 = 27", inside(clip.row, "a", ["27"]*3, 3), ["rest*"], start, 1500,
       list(start))
    go(clip, "Tuesday is the same size", inside(clip.row, "a", ["27"], 2, RUST),
       start={"a_2": clip.row["a_3"]}, wait=1500, hot=["a_2"])
    clip.row.update(brace("day", a[2], "4 × 27 = 108", False, FOREST, a[5]))
    clip.pause("So 108 were left after Monday", 2100, ["day_"])
    # The same 108 pages, seen as three fifths.
    whole = joined(clip.row, "a", 2, 5)._replace(colour=PAPER)
    clip.row = {**without(clip.row, "a3", "a4", "a5", "a_*", "tue*"), "a2": whole}
    clip.pause("108 is the other 3 fifths", 1900, ["day_"])
    cut(clip, "a", [1, 1, 3], "108 is the other 3 fifths", 500)
    start = {"a_%d" % i: clip.row["day_"] for i in (2, 3, 4)}
    clip.row["day_"] = clip.row["day_"]._replace(text="108")
    go(clip, "108 ÷ 3 = 36", inside(clip.row, "a", ["36"]*3, 2, size=25), start=start, wait=1500,
       hot=list(start))
    start = {"a_%d" % i: clip.row["a_2"] for i in (0, 1)}
    go(clip, "Monday's fifths are 36 each", inside(clip.row, "a", ["36"]*2, 0, GREEN, 25),
       start=start, wait=1500, hot=list(start))
    clip.row.update(write("n1", "5 × 36 = 180", 238),
                    **write("answer", "180 pages", 280, RUST, 30))
    clip.finish("Undo Tuesday first, then Monday", "72 + 27 + 81 = 180", ["answer"], y=320)
    return clip


def fractions(example, make, title="Watch the pieces", height=345):
    return drawing(example, make, "FRACTIONS", title, BLUE, height)


STORIES = {
    "add_fractions": fractions(("3/5 + 1/4", "1/4 + 3/5"), add_fractions),
    "add_mixed": fractions(("1 2/3 + 2 1/2", "2 1/2 + 1 2/3"), add_mixed),
    "multiply": fractions(("2/3 × 3/5", "3/5 × 2/3"), multiply),
    "divide": fractions(("3/5 ÷ 2/3",), divide),
    "equal_units": fractions(("strip … 1, 2, 3 and 4 units",), equal_units, height=320),
    "gap": fractions(("tank is 5/8 full. It needs another 27 litres",), gap, "Watch the tank"),
    "more_marks": fractions(("between 4/9 and 5/9", "between 5/9 and 4/9"), more_marks,
                            "Watch the gaps"),
    "whole_groups": fractions(("12/5", "2 2/5"), whole_groups, height=320),
    "close": fractions(("9/10 □ 10/11", "10/11 □ 9/10"), close, "Watch the gaps"),
    "pages": fractions(("2/5 … 1/4 of the remaining pages",), pages, "Watch the book"),
    "book_back": fractions(("2/5 … 1/4 … 81",), book_back, "Watch the book"),
}
