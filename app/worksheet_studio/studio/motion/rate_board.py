"""Rates and proportion, where one part is found and then used again.

Role: present · Part of: worksheet_studio/motion · Pure

Each story shows what one of something is worth before it scales up. The two
amounts always change together, so they are always moved together.
"""
from studio.card_ink import BLUE, FOREST, GREEN
from studio.card_kit import MINT, PEACH, RUST
from .board import Bar, Box, Dot, Path, Piece, Stroke
from .grid import Grid
from .strip import (LEFT, WIDE, bar, begin, boxes, brace, cut, drawing, go, inside, joined,
                    without, write)


def arrow(name, x, top, foot, colour=RUST):
    """An arrow that points down."""
    return {name: Stroke(x, top, x, foot, colour, 3),
            name+"a": Stroke(x, foot, x-7, foot-9, colour, 3),
            name+"b": Stroke(x, foot, x+7, foot-9, colour, 3)}


# ---- Find one, then use it --------------------------------------------
def one_minute(hand):
    clip = begin(hand)
    x, unit, y = 83, 62, 124
    clip.row = bar("a", [3], y, "g", x, unit)
    clip.row.update(inside(clip.row, "a", ["15 litres"], size=24))
    clip.row.update(brace("time", clip.row["a0"], "3 minutes"))
    clip.pause("15 litres in 3 minutes", 2100)
    clip.pause("How much in 7 minutes?", 2300)
    cut(clip, "a", 3, "Find 1 minute first", 700, ["a_0"])
    clip.row.update(inside(clip.row, "a", ["5"]*3, size=25))
    clip.pause("15 ÷ 3 = 5", 2100, ["a_0"])
    clip.row = without(clip.row, "time*")
    clip.row.update({"m%d" % i: Piece("1 min", x+unit*(i+.5), y+42, 18) for i in range(3)})
    clip.pause("Every minute gives 5 litres", 1900, ["a_0", "a_1", "a_2"])
    source = clip.row["a2"], clip.row["a_2"]
    for i in range(3, 7):
        at = x+unit*(i+.5)
        go(clip, "Keep going until there are 7", {
            "a%d" % i: Box(at, y, unit, 46, PEACH), "a_%d" % i: Piece("5", at, y, 25, RUST),
            "m%d" % i: Piece("1 min", at, y+42, 18)},
           start={"a%d" % i: source[0], "a_%d" % i: source[1]}, wait=250, steps=6)
    clip.row.update(brace("time", clip.row["a0"], "7 minutes", last=clip.row["a6"]))
    clip.pause("7 minutes, with 5 litres in each", 1900, ["time_"])
    clip.row.update(write("n1", "7 × 5 = 35", 218), **write("answer", "35 litres", 262, RUST, 32))
    clip.finish("Find 1 first, then as many as you need", "3 × 5 = 15", ["answer"], y=308)
    return clip


def scale_recipe(hand):
    clip = begin(hand)
    x, unit, rows = 172, 96, (138, 196, 254)
    names = ("Flour", "Eggs", "Milk")
    full, half, total = ("300 g", "2", "360 ml"), ("150 g", "1", "180 ml"), ("450 g", "3",
                                                                             "540 ml")

    def people(column):
        return {"h%d%d" % (column, k): Dot(x+unit*(column+.5)+(k-1)*22, 98, GREEN if column < 2
                                           else RUST, 15, 15) for k in range(3)}
    clip.row = {**people(0), **people(1), **write("who", "6 people", 98, FOREST, 21, 96)}
    for r, y in enumerate(rows):
        clip.row.update(bar("abc"[r], [2], y, "g", x, unit, 42))
        clip.row.update(inside(clip.row, "abc"[r], [full[r]], size=23))
        clip.row["name%d" % r] = Piece(names[r], 96, y, 23)
    clip.pause("This feeds 6 people", 2100)
    clip.pause("How do we get from 6 to 9?", 2300)
    clip.row["join"] = Stroke(x+unit, 84, x+unit, 280, RUST, 3, 0)
    go(clip, "Cut the batch in half. 3 people each", {"join": clip.row["join"]._replace(done=1)},
       ["a_0", "b_0", "c_0"], wait=500, steps=8)
    clip.row = without(clip.row, "join")
    for r, y in enumerate(rows):
        clip.row.update(bar("abc"[r], 2, y, "gg", x, unit, 42))
        clip.row.update(inside(clip.row, "abc"[r], [half[r]]*2))
    clip.pause("Halve everything", 2300, ["a_1", "b_1", "c_1"])
    new, start = people(2), {}
    for k in range(3):
        start["h2%d" % k] = clip.row["h1%d" % k]
    for r, y in enumerate(rows):
        n = "abc"[r]
        new[n+"2"] = Box(x+unit*2.5, y, unit, 42, PEACH)
        new[n+"_2"] = Piece(half[r], x+unit*2.5, y, 21, RUST)
        start[n+"2"], start[n+"_2"] = clip.row[n+"1"], clip.row[n+"_1"]
    clip.row["who"] = clip.row["who"]._replace(text="9 people")
    go(clip, "Then add that half again", new, start=start, wait=2100, steps=12)
    for r, y in enumerate(rows):
        clip.row["t%d" % r] = Piece(total[r], 522, y, 27, RUST)
        clip.pause(("300 + 150 = 450", "2 + 1 = 3", "360 + 180 = 540")[r], 1500, ["t%d" % r])
    clip.finish("One batch, and half a batch more", "9 ÷ 6 = 3 ÷ 2", ["t0", "t1", "t2"], y=310)
    return clip


def runs_out(hand):
    clip = begin(hand)
    x, unit, rows = 134, 158, (122, 182, 242)
    have = (("a", "Flour", 2, "600 g"), ("b", "Eggs", 2.5, "5"), ("c", "Milk", 2.5, "900 ml"))
    clip.row = {}
    for (n, name, size, text), y in zip(have, rows):
        clip.row.update(bar(n, [size], y, "g", x, unit, 42))
        clip.row.update(inside(clip.row, n, [text], size=23))
        clip.row["name"+n] = Piece(name, 72, y, 23)
    clip.pause("This is what we have", 2100)
    clip.pause("6 people need 300 g, 2 eggs and 360 ml", 2700)
    cut(clip, "a", 2, "Cut the flour into 300s", 400, ["a_0"])
    clip.row.update(inside(clip.row, "a", ["300 g"]*2))
    clip.pause("600 ÷ 300 = 2", 1500)
    cut(clip, "b", [(2, 2, 1)], "Cut the eggs into 2s", 400, ["b_0"])
    clip.row.update(inside(clip.row, "b", ["2", "2", "1"]))
    clip.pause("2 + 2 + 1 = 5", 1500)
    cut(clip, "c", [(360, 360, 180)], "Cut the milk into 360s", 400, ["c_0"])
    clip.row.update(inside(clip.row, "c", ["360 ml", "360 ml", "180 ml"], size=20))
    clip.pause("360 + 360 + 180 = 900", 1500)
    clip.row.update(brace("first", clip.row["a0"], "6 people"))
    clip.pause("One column of all three feeds 6", 2100, ["first_"])
    clip.row.update(brace("second", clip.row["a1"], "6 more"))
    clip.pause("So does the next one", 1700, ["second_"])
    gap = Box(x+unit*2.25, rows[0], unit*.5, 42)
    clip.row["gap"] = Path(tuple((gap.x+u*(unit*.25-3), gap.y+v*18) for u, v in
                                 ((-1, -1), (1, -1), (1, 1), (-1, 1))), RUST, 2, "", True, 1, 6)
    clip.row["gap_"] = Piece("none", gap.x, gap.y, 20, RUST)
    for n in "bc":
        clip.row[n+"2"] = clip.row[n+"2"]._replace(colour=PEACH)
    clip.pause("The flour has run out", 2300, ["gap_"])
    clip.row.update(write("answer", "12 people", 291, RUST, 31))
    clip.finish("The first thing to run out decides", "2 × 6 = 12", ["answer"], y=328)
    return clip


def same_multiplier(hand):
    clip = begin(hand)
    x, unit, top, low = 118, 140, 124, 200
    clip.row = {**bar("a", [1], top, "g", x, unit), **bar("b", [1], low, "o", x, unit),
                "na": Piece("Pounds", 62, top, 22, GREEN), "nb": Piece("Euros", 62, low, 22, RUST)}
    clip.row.update(inside(clip.row, "a", ["15"], size=26),
                    **inside(clip.row, "b", ["18"], size=26))
    clip.pause("£15 is worth 18 euros", 2300)
    long = joined({"z0": clip.row["a0"], "z1": clip.row["a0"]._replace(x=x+unit*2.5)}, "z", 0, 1)
    clip.row.update(brace("want", long, "£45"))
    clip.pause("How many euros for £45?", 2300, ["want_"])
    clip.pause("How many 15s make 45?", 2100)
    for i in (1, 2):
        at = x+unit*(i+.5)
        go(clip, "15 more pounds, 18 more euros", {
            "a%d" % i: Box(at, top, unit, 46, MINT), "a_%d" % i: Piece("15", at, top, 26),
            "b%d" % i: Box(at, low, unit, 46, PEACH), "b_%d" % i: Piece("18", at, low, 26)},
           start={n: clip.row[n[:-1]+str(i-1)] for n in
                  ("a%d" % i, "a_%d" % i, "b%d" % i, "b_%d" % i)}, wait=900, steps=9)
    clip.pause("45 ÷ 15 = 3", 2100, ["a_0", "a_1", "a_2"])
    clip.row.update(brace("get", clip.row["b0"], "3 × 18 = 54", False, RUST, clip.row["b2"]))
    clip.pause("3 lots of 18 as well", 2100, ["get_"])
    clip.row.update(write("answer", "54 euros", 291, RUST, 31))
    clip.finish("Multiply both by the same number", "54 ÷ 45 = 18 ÷ 15", ["answer"], y=328)
    return clip


def same_amount(hand):
    clip = begin(hand)
    x, unit, top, low = 96, 78, 112, 190
    clip.row = {**bar("a", [3], top, "g", x, unit), **bar("b", [5], low, "o", x, unit),
                "na": Piece("A", 62, top, 27, GREEN), "nb": Piece("B", 62, low, 27, RUST),
                "pa": Piece("£1.35", 540, top, 26, GREEN), "pb": Piece("£2.05", 540, low, 26,
                                                                       RUST)}
    clip.row.update(inside(clip.row, "a", ["300 g"], size=24),
                    **inside(clip.row, "b", ["500 g"], size=24))
    clip.pause("Which is better value?", 2300)
    clip.pause("The amounts are different, so make them match", 2500)
    cut(clip, "a", 3, "Cut both into 100 g", 300, ["a_0"])
    cut(clip, "b", 5, "Cut both into 100 g", 700, ["b_0"])
    clip.row.update(inside(clip.row, "a", ["100 g"]*3, size=19),
                    **inside(clip.row, "b", ["100 g"]*5, size=19))
    clip.pause("Now every block is the same size", 1900)
    clip.row.update(inside(clip.row, "a", ["45p"]*3, size=23, colour=GREEN))
    clip.pause("135 ÷ 3 = 45", 2100, ["a_0"])
    clip.row.update(inside(clip.row, "b", ["41p"]*5, size=23, colour=RUST))
    clip.pause("205 ÷ 5 = 41", 2100, ["b_0"])
    pair = {"p0": Box(200, 258, unit, 46, MINT), "p_0": Piece("45p", 200, 258, 23, GREEN),
            "q0": Box(400, 258, unit, 46, PEACH), "q_0": Piece("41p", 400, 258, 23, RUST)}
    go(clip, "Compare one block of each", pair, start={
        "p0": clip.row["a0"], "p_0": clip.row["a_0"], "q0": clip.row["b0"], "q_0": clip.row["b_0"]},
       wait=2100)
    clip.row.update(write("answer", "B costs 4p less per 100 g", 302, RUST, 25))
    clip.finish("Compare the same amount of each", "45 − 41 = 4", ["answer"], y=332)
    return clip


def complete_group(hand):
    clip = begin(hand)
    x, unit, top, low = 90, 70, 121, 226
    clip.row = {**bar("a", 6, top, "gggggg", x, unit), "na": Piece("A", 56, top, 27, GREEN)}
    clip.row.update(inside(clip.row, "a", ["£2"]*6, size=23))
    clip.pause("Shop A. 4 for the price of 3", 2300)
    a = boxes(clip.row, "a")
    clip.row.update(brace("four", a[0], "a group of 4", last=a[3]))
    clip.pause("How many groups of 4 are there?", 2300, ["four_"])
    clip.row["a3"], clip.row["a_3"] = (a[3]._replace(colour=PEACH),
                                       clip.row["a_3"]._replace(text="free", colour=RUST))
    clip.pause("One of these is free", 1700, ["a_3"])
    clip.row.update(brace("last", a[4], "full price", colour=RUST, last=a[5]))
    clip.pause("The last 2 aren't a group, so no offer", 2300, ["last_"])
    clip.row["ta"] = Piece("£10", 552, top, 28, GREEN)
    clip.pause("3 × 2 + 2 × 2 = 10", 2100, ["ta"])
    clip.row.update(bar("b", 6, low, "gggggg", x, unit), nb=Piece("B", 56, low, 27, RUST))
    clip.row.update(inside(clip.row, "b", ["£2"]*6, size=23))
    clip.pause("Shop B. 20% off everything", 2100)
    clip.row = {"b0": joined(clip.row, "b", 0, 5), **without(clip.row, "b*"),
                "b_0": Piece("£12", x+unit*3, low, 25)}
    clip.pause("6 × 2 = 12", 1500, ["b_0"])
    cut(clip, "b", 5, "20% is one fifth", 500, ["b_0"])
    clip.row.update(inside(clip.row, "b", ["£2.40"]*5))
    clip.pause("12 ÷ 5 = 2.4", 1700, ["b_4"])
    clip.row["b4"] = clip.row["b4"]._replace(colour=PEACH)
    go(clip, "Take that fifth off", {n: clip.row[n]._replace(y=low+50) for n in ("b4", "b_4")},
       wait=700)
    clip.row["tb"] = Piece("£9.60", 552, low, 28, RUST)
    clip.pause("12 − 2.4 = 9.6", 1900, ["tb"])
    clip.row.update(write("answer", "B saves 40p", 288, RUST, 29, 260))
    clip.finish("The offer only works on a full group", "10 − 9.6 = 0.4", ["answer"], y=324, x=260)
    return clip


# ---- Maps --------------------------------------------------------------
def map_row(count, y, tiny, x=300):
    left = x - count*tiny/2
    return {"m%d" % i: Box(left+tiny*(i+.5), y, tiny, 26, PEACH) for i in range(count)}


def map_to_ground(hand):
    clip = begin(hand)
    y, wide, tiny = 186, 96, 34
    clip.row = {**map_row(5, 98, tiny), "nm": Piece("5 cm on the map", 480, 98, 20, RUST)}
    clip.row["nm"] = clip.row["nm"]._replace(x=492)
    clip.pause("The path is 5 cm on the map", 2100)
    clip.pause("1 cm on the map is 40 000 cm on the ground", 2700)
    for i in range(5):
        at = LEFT+wide*(i+.5)
        go(clip, "Swap each cm for 40 000", {
            "a%d" % i: Box(at, y, wide, 46, MINT), "a_%d" % i: Piece("40 000", at, y, 20, GREEN)},
           start={"a%d" % i: clip.row["m%d" % i], "a_%d" % i: clip.row["m%d" % i]},
           wait=300 if i else 1300, steps=7)
    a = boxes(clip.row, "a")
    clip.row.update(brace("all", a[0], "200 000 cm on the ground", last=a[4]))
    clip.pause("5 × 40 000 = 200 000", 2300, ["all_"])
    clip.pause("How many km is that?", 2100)
    clip.row = {"a0": joined(clip.row, "a", 0, 4), **without(clip.row, "a*")}
    clip.pause("1 km is 100 000 cm", 2100)
    cut(clip, "a", 2, "Cut it into 100 000s", 500)
    clip.row.update(inside(clip.row, "a", ["100 000 cm"]*2))
    clip.pause("200 000 ÷ 100 000 = 2", 1900, ["a_0", "a_1"])
    clip.row.update(inside(clip.row, "a", ["1 km"]*2, size=25))
    clip.pause("Each one is a kilometre", 1700, ["a_0", "a_1"])
    clip.row.update(write("answer", "2 km", 260, RUST, 34))
    clip.finish("Map to ground, then cm to km", "5 × 40 000 = 2 × 100 000", ["answer"], y=308)
    return clip


def ground_to_map(hand):
    clip = begin(hand)
    y, tiny = 128, 34
    clip.row = bar("a", [1], y, "g")
    clip.row.update(inside(clip.row, "a", ["2.4 km"], size=26))
    clip.pause("The real path is 2.4 km", 2100)
    clip.pause("The scale is in cm, so change it first", 2300)
    clip.row.update(inside(clip.row, "a", ["240 000 cm"], size=26))
    clip.pause("2.4 × 100 000 = 240 000", 2500, ["a_0"])
    clip.pause("40 000 cm on the ground is 1 cm on the map", 2700)
    clip.pause("How many 40 000s are there?", 2100)
    cut(clip, "a", 6, "Cut it into 40 000s", 500, ["a_0"])
    clip.row.update(inside(clip.row, "a", ["40 000"]*6, size=19))
    clip.pause("240 000 ÷ 40 000 = 6", 2100, ["a_0"])
    row = map_row(6, 202, tiny)
    for i in range(6):
        go(clip, "Each one is 1 cm on the map", {"m%d" % i: row["m%d" % i]},
           start={"m%d" % i: clip.row["a%d" % i]}, wait=250, steps=6)
    clip.row.update(brace("map", clip.row["m0"], "6 cm", False, RUST, clip.row["m5"], 25))
    clip.pause("6 of them, so 6 cm", 1900, ["map_"])
    clip.row.update(write("answer", "6 cm on the map", 292, RUST, 29))
    clip.finish("Change to cm, then share by the scale", "6 × 40 000 = 240 000", ["answer"], y=328)
    return clip


# ---- For each one ------------------------------------------------------
def per_hour(hand):
    clip = begin(hand)
    y, unit = 156, WIDE/3
    clip.row = {**bar("a", [1], y, "g"), "bike": Dot(LEFT, y-40, RUST, 18, 18)}
    clip.row.update(inside(clip.row, "a", ["84 km"], size=26))
    clip.pause("84 km in 3 hours", 2100)
    for i in range(3):
        clip.drive(lambda t: {"bike": Dot(LEFT+unit*(i+t), y-40, RUST, 18, 18)},
                   "Ride for %d hour%s" % (i+1, "s" if i else ""), 9)
        clip.row["f%d" % i] = Stroke(LEFT+unit*(i+1), y-52, LEFT+unit*(i+1), y-28, FOREST, 2)
        clip.row["h%d" % i] = Piece("hour %d" % (i+1), LEFT+unit*(i+.5), y-66, 20)
        clip.pause("Ride for %d hour%s" % (i+1, "s" if i else ""), 350)
    clip.pause("At a steady speed, how far each hour?", 2300)
    cut(clip, "a", 3, "Share the distance between the hours", 700, ["a_0"])
    clip.row.update(inside(clip.row, "a", ["28 km"]*3, size=25))
    clip.pause("84 ÷ 3 = 28", 2300, ["a_0", "a_1", "a_2"])
    clip.row.update(write("n1", "speed = distance ÷ time", 222, FOREST, 25))
    clip.pause("That is the average speed", 2100, ["n1"])
    clip.row.update(write("answer", "28 km/h", 266, RUST, 34))
    clip.finish("Speed is how far in one hour", "3 × 28 = 84", ["answer"], y=312)
    return clip


def cube(name, x, y, size=46):
    """One cube from the front, a little above. x and y are its near corner."""
    u, v = size*.36, size*.28
    a, b, c, d = (x, y), (x+size, y), (x+size, y-size), (x, y-size)
    e, f, g = (x+u, y-size-v), (x+size+u, y-size-v), (x+size+u, y-v)
    return {name+"f": Path((a, b, c, d), FOREST, 2.5, MINT),
            name+"t": Path((d, c, f, e), FOREST, 2.5, MINT),
            name+"s": Path((b, g, f, c), FOREST, 2.5, MINT)}


def one_cube(hand):
    clip = begin(hand)
    size = 50
    clip.row = {}
    for i in range(6):          # The lower three first, so the upper ones cover them
        clip.row.update(cube("c%d" % i, 216+size*(i % 3), 206-size*(i//3), size))
    clip.row["mass"] = Piece("42 g", 466, 156, 30, RUST)
    clip.pause("This metal block is 42 g", 2100, ["mass"])
    clip.pause("It is 6 cm³, so 6 cubes of 1 cm³", 2500)
    apart = {}
    for i in range(6):
        apart.update(cube("c%d" % i, 48+88*i, 176, size))
    go(clip, "Pull the cubes apart", {**apart, "mass": Piece("42 g", 300, 226, 30, RUST)},
       wait=1500, steps=13)
    clip.pause("How much of the 42 g is in each?", 2300, ["mass"])
    each = {"w%d" % i: Piece("7 g", 48+88*i+size/2, 151, 22, RUST) for i in range(6)}
    go(clip, "Share the mass between them", each, ["mass"], dict.fromkeys(each, clip.row["mass"]),
       wait=1100)
    clip.row.update(write("n1", "42 ÷ 6 = 7", 226, FOREST, 27))
    clip.pause("7 g in every cube", 2100, list(each))
    clip.row.update(write("answer", "7 g/cm³", 274, RUST, 34))
    clip.finish("Density is the mass of one cube", "6 × 7 = 42", ["answer"], y=318)
    return clip


def half_area(hand):
    clip = begin(hand)
    x, size, low = 70, 62, 246

    def square(i, row, tint=MINT):
        return Box(x+size*(i+.5), low-size*row, size, size, tint)

    def force(top):
        return {k: v for i in range(3) for k, v in
                arrow("f%d" % i, x+size*(i+.5), top, top+34).items()}
    face = {"s%d%d" % (r, i): square(i, r) for r in range(2) for i in range(3)}
    clip.row = {**face, **force(110), "force": Piece("96 N", x+size*1.5, 88, 25, RUST)}
    clip.pause("96 N pushes down on 6 cm²", 2300, ["force"])
    clip.pause("How much on each square?", 2300)
    push = {"p%d%d" % (r, i): Piece("16", *square(i, r)[:2], 25, RUST)
            for r in range(2) for i in range(3)}
    go(clip, "Share 96 between 6 squares", push, start=dict.fromkeys(push, clip.row["force"]),
       wait=1100)
    clip.row.update(write("n1", "96 ÷ 6 = 16", 130, FOREST, 27, 440),
                    **write("a1", "16 N/cm²", 169, GREEN, 28, 440))
    clip.pause("That is the pressure", 2100, ["a1"])
    clip.pause("Now stand it on a face half the size", 2500)
    # The far squares go, and what they carried lands on the ones that stay.
    keep = without(clip.row, "s10", "s11", "s12")
    drop = {"p1%d" % i: Piece("16", x+size*(i+.5)+13, low, 21, RUST) for i in range(3)}
    drop.update({"p0%d" % i: Piece("16", x+size*(i+.5)-15, low, 21, RUST) for i in range(3)})
    clip.glide({**keep, **force(110+size), **drop,
                "force": Piece("96 N", x+size*1.5, 88+size, 25, RUST)},
               "The same 96 N, on only 3 squares", steps=13)
    clip.pause("The same 96 N, on only 3 squares", 2100)
    after = {k: v for k, v in clip.row.items() if k not in drop}
    after.update({"q%d" % i: Piece("32", *square(i, 0)[:2], 27, RUST) for i in range(3)})
    clip.pinch({"q%d" % i: ["p0%d" % i, "p1%d" % i] for i in range(3)}, after, "16 + 16 = 32")
    clip.row.update(write("n2", "96 ÷ 3 = 32", 222, FOREST, 27, 440),
                    **write("a2", "32 N/cm²", 263, RUST, 30, 440))
    clip.pause("16 + 16 = 32", 1700, ["a2"])
    clip.finish("Half the area, twice the pressure", "3 × 32 = 96  and  6 × 16 = 96", ["a2"],
                [["a1"]],
                y=316)
    return clip


def double_flow(hand):
    clip = begin(hand)
    x, unit, low = 90, 70, 206
    clip.row = {"a%d" % i: Box(x+unit*(i+.5), low, unit, 46, MINT) for i in range(6)}
    clip.row.update(inside(clip.row, "a", ["10"]*6, size=25))
    clip.row.update(write("top", "60 litres, at 10 litres a minute", 84, FOREST, 24))
    clip.pause("Each tile is 10 litres", 1900)
    clip.pause("One goes in every minute", 1900)
    a = boxes(clip.row, "a")
    clip.row.update(brace("time", a[0], "6 minutes", False, last=a[5], size=25))
    clip.pause("60 ÷ 10 = 6", 2100, ["time_"])
    clip.pause("Now double the flow. What happens?", 2500)
    clip.row = without(clip.row, "time*")
    clip.row["top"] = clip.row["top"]._replace(text="60 litres, at 20 litres a minute")
    for k, i in enumerate((1, 3, 5)):
        # Each pair of minutes becomes one, with two tiles in it.
        row = {}
        at = x+unit*(k+.5)
        for n, up in ((i-1, 0), (i, 46)):
            row["a%d" % n] = clip.row["a%d" % n]._replace(x=at, y=low-up,
                                                         colour=PEACH if up else MINT)
            row["a_%d" % n] = clip.row["a_%d" % n]._replace(x=at, y=low-up)
        go(clip, "Now two tiles go in every minute", row, wait=700, steps=9)
    clip.row.update(brace("time", clip.row["a0"], "3 minutes", False, RUST, clip.row["a4"], 25))
    clip.pause("60 ÷ 20 = 3", 2100, ["time_"])
    clip.row.update(write("n1", "It is still 60 litres", 182, FOREST, 24, 440))
    clip.pause("The same 6 tiles", 1900, ["n1"])
    clip.finish("Twice the flow, half the time", "6 × 10 = 60  and  3 × 20 = 60", ["time_"], y=314)
    return clip


def two_taps(hand):
    clip = begin(hand)
    y, unit = 216, WIDE/18
    clip.row = {**bar("t", 18, y), **write("na", "A takes 18 hours", 84, GREEN, 23, 170),
                **write("nb", "B takes 9 hours", 84, RUST, 23, 440)}
    clip.pause("Tap A and tap B fill the same tank", 2300)
    clip.pause("Is it 18 + 9 hours? It should be quicker", 2700)
    clip.pause("Cut the tank into 18 equal parts", 2100)
    one = {"p0": Box(170, 130, unit, 46, MINT)}
    clip.row.update(one, **write("pa", "1 part an hour", 172, GREEN, 21, 170))
    clip.pause("18 ÷ 18 = 1", 2100, ["pa"])
    clip.row.update({"q%d" % i: Box(440+unit*(i-.5), 130, unit, 46, PEACH) for i in range(2)})
    clip.row.update(write("pb", "2 parts an hour", 172, RUST, 21, 440))
    clip.pause("18 ÷ 9 = 2", 2100, ["pb"])
    clip.pause("What goes in with both on?", 2100)
    for hour in range(6):
        new, start = {}, {}
        for k in range(3):
            n = "f%d" % (hour*3+k)
            new[n] = Box(LEFT+unit*(hour*3+k+.5), y, unit, 46, PEACH if k else MINT)
            start[n] = clip.row["q%d" % (k-1)] if k else clip.row["p0"]
        clip.glide({**clip.row, **new}, "Hour %d. 3 more parts" % (hour+1), start=start,
                   steps=9 if hour == 0 else 6)
        clip.row["h%d" % hour] = Piece(str(hour+1), LEFT+unit*(hour*3+1.5), y+40, 22)
        clip.pause("Hour %d. 3 more parts" % (hour+1), 1500 if hour == 0 else 350)
    clip.row.update(write("answer", "18 ÷ 3 = 6 hours", 292, RUST, 29))
    clip.finish("Add what goes in, not the times", "1/18 + 1/9 = 3/18 = 1/6", ["answer"], y=328)
    return clip


def whole_hour(hand):
    clip = begin(hand)
    a, b, rows = 160, 440, (92, 182, 272)

    def line(name, y, time, far):
        return {name+"0": Box(a, y, 190, 44, MINT), name+"1": Box(b, y, 190, 44, PEACH),
                name+"_0": Piece(time, a, y, 25, GREEN), name+"_1": Piece(far, b, y, 25, RUST)}

    def step(name, k, times, said, row, wait=2100, both=None):
        top = rows[k]+27
        go(clip, said, {**arrow(name+"p", a, top, rows[k+1]-27, FOREST),
                        **arrow(name+"q", b, top, rows[k+1]-27, FOREST),
                        name+"t": Piece(times, a+52, top+18, 23),
                        name+"u": Piece(both or times, b+52, top+18, 23)}, wait=wait)
        go(clip, said, row, wait=600)
    clip.row = line("x", rows[0], "1 second", "9 m")
    clip.pause("9 metres every second", 2100)
    clip.pause("How far in a whole hour?", 2300)
    clip.pause("60 × 60 = 3600", 2100)
    step("s", 0, "× 3600", "There are 3600 seconds in an hour",
         line("y", rows[1], "3600 seconds", "32 400 m"))
    clip.pause("9 × 3600 = 32 400", 2100, ["y_1"])
    clip.pause("It is the same speed, in larger units", 1900)
    step("k", 1, "÷ 3600", "3600 seconds is 1 hour, and 1000 m is 1 km",
         line("z", rows[2], "1 hour", "32.4 km"), both="÷ 1000", wait=2500)
    clip.pause("32 400 ÷ 1000 = 32.4", 2100, ["z_1"])
    clip.finish("9 m/s is 32.4 km/h", "32.4 × 1000 = 32 400  and  32 400 ÷ 3600 = 9", ["z_1"],
                y=322)
    return clip


# ---- Graphs and squares ------------------------------------------------
def starts_at_zero(hand):
    clip = begin(hand)
    g = Grid(58, 66, 50, 0, 6, 0, 8, 29, 1, 100)      # One square up is 5 litres
    g.lay(clip)
    marks = {"n%d" % v: Piece(str(v), 38, g.at(0, v/5)[1], 17) for v in (10, 20, 30, 40)}
    marks.update(up=Piece("litres", 92, 52, 17), along=Piece("minutes", 208, 333, 17))
    clip.row = {**marks, **g.line("a", 1, 0, GREEN),
                "na": Piece("A", 372, g.at(6, 6)[1], 24, GREEN)}
    clip.pause("Tank A starts empty", 1900)
    clip.glide({**clip.row, **g.line("b", 1, 2, RUST),
                "nb": Piece("B", 372, g.at(6, 8)[1], 24, RUST)}, "Tank B starts with 10 litres")
    clip.pause("Tank B starts with 10 litres", 1900)
    clip.pause("Both gain 5 litres every minute", 2100)
    clip.pause("If the time doubles, does the water?", 2500)

    def test(name, c, colour, y, first, second, said):
        clip.row.update(g.point(name+"p", (2, 2+c), colour))
        clip.row.update(g.join(name+"u", (2, 0), (2, 2+c), colour, 2, 5),
                        **write(name+"1", "2 min: " + first, y, colour, 21, 492))
        clip.pause("Look at 2 minutes", 1500, [name+"1"])
        clip.drive(lambda t: {**g.point(name+"q", (2+2*t, 2+c+2*t), colour),
                              **g.join(name+"v", (2+2*t, 0), (2+2*t, 2+c+2*t), colour, 2, 5)},
                   "Then double the time", 9)
        clip.row.update(write(name+"2", "4 min: " + second, y+30, colour, 21, 492))
        clip.pause(said, 2100, [name+"2"])
    test("s", 0, GREEN, 96, "10 litres", "20 litres", "A doubled. 2 × 10 = 20")
    test("r", 2, RUST, 176, "20 litres", "30 litres", "B didn't. 2 × 20 = 40")
    clip.row.update(g.point("zero", (0, 0), GREEN), **g.point("ten", (0, 2), RUST))
    clip.row.update(write("answer", "Only tank A", 246, RUST, 28, 492))
    clip.finish("Proportional lines start at (0, 0)", "B began with 10", ["answer"],
                y=288, x=492)
    return clip


def quarter_more(hand):
    clip = begin(hand)
    x, size, low = 52, 42, 268

    def tile(i, j, tint):
        return Box(x+size*(i+.5), low-size*(j+.5), size, size, tint)
    clip.row = {"s%d%d" % (i, j): tile(i, j, MINT) for i in range(4) for j in range(4)}
    clip.row.update(write("side", "x = 4", low+18, GREEN, 23, x+size*2))
    clip.pause("Try x = 4. Then x² is 16 squares", 2500, ["side"])
    clip.pause("What is 25% more than 4?", 2300)
    clip.row["side"] = clip.row["side"]._replace(text="x = 5", x=x+size*2.5)
    clip.pause("25% of 4 is 1, so x = 5", 1900, ["side"])
    right = {"r%d" % j: tile(4, j, PEACH) for j in range(4)}
    go(clip, "Add a quarter to the width", right,
       start={"r%d" % j: tile(3, j, PEACH) for j in range(4)}, wait=1300, steps=8)
    top = {"t%d" % i: tile(i, 4, PEACH) for i in range(5)}
    go(clip, "and a quarter to the height", top,
       start={"t%d" % i: tile(i, 3, PEACH) for i in range(5)}, wait=1300, steps=8)
    clip.pause("How many are new?", 1700)
    count = 0
    for n in ["r%d" % j for j in range(4)] + ["t%d" % i for i in range(4, -1, -1)]:
        count += 1
        clip.row["c"+n] = Piece(str(count), *clip.row[n][:2], 21, RUST)
        clip.pause("Count the new squares", 200)
    clip.row.update(write("n1", "25 − 16 = 9", 100, FOREST, 27, 440))
    clip.pause("9 more squares than before", 1900, ["n1"])
    clip.row.update(write("n2", "9 ÷ 16 = 0.5625", 146, FOREST, 27, 440))
    clip.pause("9 new ones, compared with 16", 2100, ["n2"])
    clip.row.update(write("answer", "56.25% more", 200, RUST, 31, 440))
    clip.pause("It isn't 25%, and it isn't 50%", 2300, ["answer"])
    clip.finish("Both sides grow, so x² grows by more", "1.25² = 1.5625", ["answer"], y=250, x=440)
    return clip


def whole_square(hand):
    clip = begin(hand, 320)
    top, y = 98, 196

    def over(name, up, down, x, at, half=34):
        return {name+"t": Piece(up, x, at-27), name+"l": Bar(x, at, half),
                name+"b": Piece(down, x, at+28)}
    clip.row = {"y": Piece("y", 118, top), "q": Piece("=", 154, top),
                **over("f", "k", "x²", 206, top),
                **write("given", "x = 3,  y = 25", top, FOREST, 27, 430)}
    clip.pause("y is inversely proportional to x²", 2300)
    clip.row.update(write("k", "k = 25 × 3² = 225", y, RUST, 29))
    clip.pause("First find k, the same way as before", 2500, ["k"])
    keep = without(clip.row, "k")
    keep["ft"] = Piece("225", 206, top-27)
    clip.glide(keep, "Put 225 where k was", start=None, steps=8, hot=["ft"])
    clip.pause("Put 225 where k was", 1500, ["ft"])
    clip.row["given"] = clip.row["given"]._replace(text="Now y = 9")
    clip.pause("This time we know y, not x", 2300, ["given"])
    rule = dict(clip.row)
    work = {"nine": Piece("9", 246, y), "eq": Piece("=", 300, y), **over("g", "225", "x²", 356, y)}
    go(clip, "Put in y = 9", work, start={"nine": clip.row["given"]}, wait=1700, hot=["nine"])
    clip.pause("Where does x² go?", 2300, ["gb"])
    up = {**rule, **clip.equation({"gb": "x²", "times": "×", "nine": "9"}, {"gt": "225"}, 300, y)}
    clip.step("x² moves up. It multiplies", up, {"gb": -46}, ["gb"], before=900, wait=1500,
              steps=12)
    right = {**rule, **clip.equation({"gb": "x²"}, {}, 300, y)}
    right.update(gt=Piece("225", 366, y-27), gl=Bar(366, y, 34), nine=Piece("9", 366, y+28))
    clip.step("Move 9 over as a division", right, {"nine": -50}, ["nine"], before=1100, wait=1500,
              steps=12)
    row = {**rule, **clip.equation({"gb": "x²"}, {"n": "25"}, 300, y)}
    clip.close(["gt", "gl", "nine"], "n", row, "225 ÷ 9 = 25", 1700)
    clip.pause("x² is 25. What is x?", 2300, ["gb"])
    row = {**rule, **clip.equation({"x": "x"}, {"five": "5"}, 300, y)}
    clip.pinch({"x": ["gb"], "five": ["n"]}, row, "√25 = 5")
    clip.finish("Get x² on its own, then take the root", "225 ÷ 5² = 9", ["five"], [["x"]], y=276)
    return clip


def rates(example, make, title="Watch both amounts", height=345):
    return drawing(example, make, "RATES", title, BLUE, height)


STORIES = {
    "one_minute": rates(("15 litres in 3 minutes",), one_minute),
    "scale_recipe": rates(("300 g flour, 2 eggs and 360 ml milk. How much",), scale_recipe),
    "runs_out": rates(("600 g flour, 5 eggs and 900 ml milk",), runs_out, "Watch the columns"),
    "same_multiplier": rates(("£15 is worth €18",), same_multiplier),
    "same_amount": rates(("300 g for £1.35 … 500 g for £2.05",), same_amount),
    "complete_group": rates(("4 for the price of 3 … 20% off",), complete_group,
                            "Watch the last two"),
    "map_to_ground": rates(("scale of 1 : 40 000 … 5 cm",), map_to_ground),
    "ground_to_map": rates(("scale of 1 : 40 000 … 2.4 km",), ground_to_map),
    "per_hour": rates(("84 km in 3 hours.",), per_hour, "Watch each hour"),
    "one_cube": rates(("mass of 42 g and a volume of 6 cm³",), one_cube, "Watch the cubes"),
    "half_area": rates(("weighs 96 N … 6 cm²",), half_area, "Watch the squares"),
    "double_flow": rates(("60 litre tank at 10 litres per minute", "60 litre tank at 20 litres"),
                         double_flow, "Watch the tiles"),
    "two_taps": rates(("in 18 hours … in 9 hours", "in 9 hours … in 18 hours"), two_taps,
                      "Watch one hour"),
    "whole_hour": rates(("Convert 9 m/s", "Convert 32.4 km/h"), whole_hour),
    "starts_at_zero": rates(("(0, 10) and (6, 40)",), starts_at_zero, "Watch the time double"),
    "quarter_more": drawing(("proportional to x². x is increased by 25%",), quarter_more,
                            "PROPORTION", "Watch the square grow", BLUE),
    "whole_square": drawing(("When x = 3, y = 25. Find x when y = 9",), whole_square,
                            "PROPORTION", "Watch the moves", BLUE, 320),
}
