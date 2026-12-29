"""Quadratic graphs, where a point moves and the curve is what it leaves behind.

Role: present · Part of: worksheet_studio/motion · Pure

Every point is worked out from the rule, never placed by eye. The algebra
sits beside the axes and changes as the picture does.
"""
from math import cos, pi

from studio.card_ink import BLUE, FOREST, GREEN
from studio.card_kit import MINT, PEACH, RUST
from .board import CLEAR, Board, Box, Dot, Drawing, Piece, Stroke, between, track
from .figure import SIDE, note
from .grid import Grid
from .number_line import NumberLine

# ---- Settings (editable) ---------------------------------------------
TALL = 345
FOOT = 318              # The check, under the working


def begin(hand, *grid, up=0, every=1, every_up=2):
    clip = Board(hand, TALL)
    axes = Grid(*grid, up, every, every_up)
    axes.lay(clip)
    return clip, axes


def put(clip, name, text, y, caption, colour=FOREST, size=26, wait=1900, hot=True):
    """Write one line of working beside the graph and hold it."""
    clip.row.update(note(name, text, y, colour, size))
    clip.pause(caption, wait, [name] if hot else ())


def ends(clip, answer, y, caption, proof="", foot=FOOT, size=30):
    clip.row.update(note("answer", answer, y, RUST, size))
    clip.finish(caption, proof, ["answer"], y=foot, x=SIDE)
    return clip


# ---- Reading and drawing ----------------------------------------------
def smooth_plot(hand):
    clip = Board(hand, TALL)
    g = Grid(120, 116, 60, -3, 3, -10, 0, 18.4, 1, 2)
    g.lay(clip)

    def rule(x):
        return x*x - 10
    clip.row = {"x_": Piece("x", 70, 62, 22), "y_": Piece("y", 70, 92, 22)}
    for x in range(-3, 4):
        clip.row["x%d" % x] = Piece(str(x).replace("-", "− "), g.at(x, 0)[0], 62, 20)
    clip.pause("Square first, then take away 10", 2300)
    for x, said in ((-3, "9 − 10 = − 1"), (-2, "4 − 10 = − 6"), (-1, "1 − 10 = − 9"),
                    (0, "0 − 10 = − 10"), (1, "1 − 10 = − 9"), (2, "4 − 10 = − 6"),
                    (3, "9 − 10 = − 1")):
        at = g.at(x, rule(x))
        clip.row["y%d" % x] = Piece(("− %d" % -rule(x)), at[0], 92, 20, RUST)
        clip.pause(said, 1500 if x < -1 else 500, ["y%d" % x])
        clip.row["d%d" % x] = Dot(at[0], 104, RUST, 13, 13)
        clip.glide({**clip.row, "d%d" % x: Dot(*at, RUST, 13, 13)}, said, steps=6)
    clip.pause("− 2 and 2 give the same y", 2100, ["y-2", "y2"])
    straight = {"s%d" % x: g.join("s", (x, rule(x)), (x+1, rule(x+1)), BLUE, 2, 5)["s"]
                for x in range(-3, 3)}
    clip.glide({**clip.row, **straight}, "Join them with a ruler?", steps=6)
    clip.pause("Join them with a ruler?", 1900)
    keep = {k: v for k, v in clip.row.items() if k not in straight}
    clip.glide({**keep, **g.curve("u", rule, -3, 3)}, "No. One smooth curve", steps=16)
    clip.pause("No. One smooth curve", 1700)
    clip.finish("The lowest point is (0, − 10)", hot=["x0", "y0"])
    return clip


def read_across(hand):
    clip, g = begin(hand, 40, 54, 32, -1, 9, -6, 10, up=15.4)

    def rule(x):
        return x*x - 8*x + 10
    clip.row = g.curve("u", rule, 0, 8)
    clip.pause("This is y = x² − 8x + 10", 1900)
    put(clip, "q", "x² − 8x + 10 = 3", 84, "The left side is y. So where is y = 3?", size=27,
        wait=2700)
    clip.drive(lambda t: g.join("level", (-1, 3), (between(-1, 9, t), 3), RUST, 3),
               "Go across at y = 3", 16)
    clip.pause("Go across at y = 3", 1500)
    clip.row.update(g.point("p", (1, 3), RUST), **g.point("q_", (7, 3), RUST))
    clip.pause("It meets the curve twice", 2100)
    clip.drive(lambda t: {**g.join("d1", (1, 3), (1, 3-3*t), RUST, 2, 5),
                          **g.join("d2", (7, 3), (7, 3-3*t), RUST, 2, 5)},
               "Go down from each one to x", 9)
    clip.row.update(g.point("e1", (1, 0), GREEN), **g.point("e2", (7, 0), GREEN))
    clip.pause("Go down from each one to x", 1500)
    put(clip, "n1", "x = 1:  1 − 8 + 10 = 3", 146, "Check them both", GREEN, 22, 1900)
    put(clip, "n2", "x = 7:  49 − 56 + 10 = 3", 180, "Check them both", GREEN, 22, 1900)
    clip.pause("Where it crosses the x-axis is y = 0, not 3", 2300)
    return ends(clip, "x = 1 or 7", 240, "Across to the curve, then down to x")


def three_anchors(hand):
    clip, g = begin(hand, 44, 54, 27, -6, 5, -14, 14, up=9.4, every_up=7)

    def rule(x, a=1.):
        return a*(x+4)*(x-3)
    clip.row = note("rule", "y = −(x + 4)(x − 3)", 78, FOREST, 26)
    clip.pause("What do we need for a sketch?", 2300)
    put(clip, "n1", "x + 4 = 0 or x − 3 = 0", 126, "First, where is y = 0?", GREEN, 23, 2100,
        False)
    clip.glide({**clip.row, **g.point("a", (-4, 0), GREEN, "− 4", (-.9, -.8), 19),
                **g.point("b", (3, 0), GREEN, "3", (.8, -.8), 19)}, "At − 4 and at 3",
               start={"a": clip.row["n1"], "b": clip.row["n1"]}, steps=10)
    clip.pause("At − 4 and at 3", 1700)
    clip.glide({**clip.row, **g.curve("u", lambda x: rule(x), -5, 4, BLUE, 2)},
               "Without the minus, it opens upwards", steps=11)
    clip.pause("Without the minus, it opens upwards", 1900)
    clip.pause("What does the minus do to it?", 2300, ["rule"])

    def turn(t):
        a = cos(pi*t)
        return g.curve("u", lambda x: rule(x, a), -5, 4, GREEN, 3)
    clip.drive(turn, "Every y changes sign, so it turns over", 16)
    clip.pause("Every y changes sign, so it turns over", 2100)
    put(clip, "n2", "− 4 × − 3 = 12", 178, "Now put in x = 0", RUST, 26, 2100)
    clip.glide({**clip.row, **g.point("c", (0, 12), RUST, "12", (1, -.5), 19)}, "It crosses at 12",
               start={"c": clip.row["n2"]}, steps=9)
    clip.pause("It crosses at 12", 1500)
    clip.row.update(note("n3", "(− 4, 0) and (3, 0)", 230, GREEN, 25),
                    **note("n4", "(0, 12)", 262, RUST, 25))
    clip.finish("Three points and a direction", "− 1 × 4 × ( − 3 ) = 12", ["n4"], y=FOOT, x=SIDE)
    return clip


def halfway_roots(hand):
    clip, g = begin(hand, 44, 62, 34, -9, -1, -5, 6, up=22)

    def rule(x):
        return (x+7)*(x+3)
    clip.row = note("rule", "y = (x + 7)(x + 3)", 78, FOREST, 27)
    clip.pause("Where is y = 0?", 2300)
    clip.glide({**clip.row, **g.point("a", (-7, 0), GREEN, "− 7", (-1.2, .9), 19),
                **g.point("b", (-3, 0), GREEN, "− 3", (1.2, .9), 19)}, "When either bracket is 0",
               start={"a": clip.row["rule"], "b": clip.row["rule"]}, steps=10)
    clip.pause("At − 7 and at − 3", 1900)
    clip.pause("The curve is the same on both sides", 2100)
    clip.pause("So where is the turning point?", 2300)

    def meet(t):
        return {**g.arrow("l", (-7, .7), (-7+2*t, .7), 1),
                **g.arrow("r", (-3, .7), (-3-2*t, .7), 1)}
    clip.drive(meet, "Walk in from both roots", 14)
    x, y = g.at(-6, .7)
    clip.row.update(two=Piece("2", x, y-15, 21, RUST),
                    two2=Piece("2", g.at(-4, 0)[0], y-15, 21, RUST))
    clip.pause("They meet halfway, at − 5", 2100, ["two", "two2"])
    put(clip, "n1", "x = − 5", 126, "They meet halfway, at − 5", RUST, 28, 1100)
    put(clip, "n2", "(− 5 + 7) × (− 5 + 3)", 176, "Put x = − 5 into both brackets", FOREST, 24,
        2100, False)
    put(clip, "n3", "2 × − 2 = − 4", 212, "− 5 + 7 = 2 and − 5 + 3 = − 2", FOREST, 27, 2300)
    clip.drive(lambda t: {**g.join("down", (-5, .7), (-5, .7-4.7*t), RUST, 2, 5),
                          **g.point("v", (-5, .7-4.7*t), RUST)}, "Go down to − 4", 10)
    clip.glide({**clip.row, **g.curve("u", rule, -8.16, -1.84)},
               "Then the curve goes through all three",
               steps=14)
    clip.pause("Then the curve goes through all three", 1500)
    return ends(clip, "(− 5, − 4)", 262, "Halfway between the roots", "( − 7 − 3 ) ÷ 2 = − 5")


def lowest_value(hand):
    """The square beside the graph really is x + 5 on each side."""
    clip, g = begin(hand, 44, 54, 48, -8, -2, -5, 6, up=22.5, every_up=1)
    big, cx, cy = 30, 480, 172

    def rule(x):
        return (x+5)**2 - 4

    def scene(x, seen):
        side = abs(x+5)*big
        row = {**g.point("p", (x, rule(x)), RUST),
               "side": Box(cx, cy, side, side, PEACH) if side > 1 else None}
        first, last = seen
        if last-first > .05:
            row.update(g.curve("u", rule, first, last))
        return row
    clip.row = note("rule", "y = (x + 5)² − 4", 78, FOREST, 28)
    clip.pause("When is this as low as it can be?", 2500)
    clip.row.update({k: v for k, v in scene(-2, (-2, -2)).items() if v})
    clip.row["area"] = Piece("9", cx, cy, 28, RUST)
    clip.row.update(note("n1", "9 − 4 = 5", 250, FOREST, 27))
    clip.pause("At x = − 2 the square is 3 by 3", 2500, ["n1"])

    def walk(first, last, said, seen, steps):
        clip.row = {k: v for k, v in clip.row.items() if k not in ("area", "n1")}
        clip.drive(lambda t: scene(between(first, last, t), seen(between(first, last, t))), said,
                   steps)

    def stop(area, sum_, said, wait=1500):
        if area:
            clip.row["area"] = Piece(area, cx, cy, 28 if area != "1" else 21, RUST)
        clip.row.update(note("n1", sum_, 250, FOREST, 27))
        clip.pause(said, wait, ["n1"])
    walk(-2, -4, "Move x to the left. The square shrinks", lambda x: (x, -2), 14)
    stop("1", "1 − 4 = − 3", "At x = − 4 the square is only 1")
    walk(-4, -5, "Keep going", lambda x: (x, -2), 9)
    stop("", "0 − 4 = − 4", "At x = − 5 there is no square at all", 2500)
    walk(-5, -8, "Go past it, and the square grows again", lambda x: (x, -2), 18)
    stop("9", "9 − 4 = 5", "A square is never less than 0", 2100)
    clip.row = {k: v for k, v in clip.row.items() if k not in ("area", "side", "p")}
    clip.row.update(g.point("p", (-5, -4), RUST), **g.join("a1", (-5, 0), (-5, -4), RUST, 2, 5))
    clip.row.update(note("n1", "x + 5 = 0,  so x = − 5", 150, FOREST, 24),
                    **note("n2", "0 − 4 = − 4", 192, FOREST, 27))
    return ends(clip, "lowest y is − 4", 250, "Make the square 0", "− 5 + 5 = 0", size=27)


def pin_the_curve(hand):
    clip, g = begin(hand, 48, 62, 26, -4, 7, -8, 3, up=22, every_up=50)
    clip.row = {"y%d" % v: Piece(str(v).replace("-", "−"), 28, g.at(0, v/5)[1], 16) for v in (-10,
                                                                                              -20, -30)}

    def curve(a):
        def rule(x):
            return a*(x+2)*(x-5)/5
        # Where it leaves the top of the axes, so every one fills the board.
        far = ((49/4) + 14/a)**.5
        return g.curve("u", rule, max(-4, 1.5-far), min(7, 1.5+far))
    clip.row.update(g.point("r", (-2, 0), GREEN, "− 2", (-1.1, .9), 19),
                    **g.point("s", (5, 0), GREEN, "5", (1.1, .9), 19))
    clip.pause("These are the roots", 1700)
    put(clip, "rule", "y = a(x + 2)(x − 5)", 78, "The roots give both brackets", FOREST, 26, 2100)
    clip.glide({**clip.row, **curve(1)}, "But a could be 1", steps=11)
    clip.pause("But a could be 1", 1300)
    clip.drive(lambda t: curve(1+t), "or 2", 9)
    clip.pause("or 2. They all have the same roots", 2300)
    clip.row.update(g.point("dot", (0, -6), RUST, "(0, − 30)", (-2.2, 1), 19))
    clip.pause("Which one goes through (0, − 30)?", 2500, ["dot_"])
    clip.drive(lambda t: curve(2+t), "Stretch it until it hits the dot", 14)
    clip.pause("Stretch it until it hits the dot", 1900)
    put(clip, "n1", "− 30 = a × 2 × − 5", 134, "The dot is on the curve, so put it in", FOREST, 26,
        2500)
    put(clip, "n2", "− 30 = − 10a", 174, "2 × − 5 = − 10", FOREST, 27, 2100)
    put(clip, "n3", "− 30 ÷ − 10 = 3", 214, "Move − 10 over as a division", FOREST, 26, 2100)
    clip.row["rule"] = clip.row["rule"]._replace(text="y = 3(x + 2)(x − 5)")
    return ends(clip, "a = 3", 262, "Roots give the brackets. One more point gives a",
                "3 × 2 × ( − 5 ) = − 30")


def count_crossings(hand):
    clip, g = begin(hand, 44, 54, 34, -8, 0, -4, 8, up=21)

    def curve(c):
        far = (8-(c-16))**.5
        return {**g.curve("u", lambda x: (x+4)**2 + c-16, max(-8, -4-far), min(0, -4+far)),
                **g.point("low", (-4, c-16), BLUE)}
    clip.row = {**note("rule", "x² + 8x + 13 = 0", 76, FOREST, 27), **curve(13)}
    clip.pause("The answers are where y = 0", 2300)
    root = 3**.5
    clip.row.update(g.point("p", (-4-root, 0), RUST), **g.point("q", (-4+root, 0), RUST))
    clip.pause("It crosses twice, so two answers", 2100)
    clip.row.update(note("n1", "64 − 4 × 13 = 12", 124, RUST, 24))
    clip.pause("b² − 4ac is more than 0", 2300, ["n1"])

    def rise(a, b):
        def make(t):
            c = between(a, b, t)
            gap = max(0, 16-c)**.5
            row = curve(c)
            if c <= 16.001:
                row.update(g.point("p", (-4-gap, 0), RUST), **g.point("q", (-4+gap, 0), RUST))
            else:
                row.update(p=None, q=None)
            return row
        return make
    clip.row["rule"] = clip.row["rule"]._replace(text="x² + 8x + 16 = 0")
    clip.pause("Add 3 more. The whole curve goes up 3", 2100, ["rule"])
    clip.drive(rise(13, 16), "The two answers slide together", 14)
    clip.pause("Now it only touches, so one answer", 1900)
    clip.row.update(note("n2", "64 − 4 × 16 = 0", 164, RUST, 24))
    clip.pause("b² − 4ac is exactly 0", 2300, ["n2"])
    clip.row["rule"] = clip.row["rule"]._replace(text="x² + 8x + 19 = 0")
    clip.pause("And 3 more again", 1500, ["rule"])
    clip.drive(rise(16, 19), "It lifts off the axis", 12)
    clip.pause("It never gets to 0, so no answers", 1900)
    clip.row.update(note("n3", "64 − 4 × 19 = − 12", 204, RUST, 24))
    clip.pause("b² − 4ac is less than 0", 2300, ["n3"])
    return ends(clip, "two, one, none", 262, "b² − 4ac counts the answers", "16 − 32 + 19 = 3",
                size=27)


# ---- Graphs with a problem --------------------------------------------
def both_coordinates(hand):
    clip, g = begin(hand, 40, 54, 36, -2, 6, -2, 16, up=14.2, every_up=2)

    def rule(x):
        return x*x - 2*x
    clip.row = {**note("r1", "y = x² − 2x", 72, GREEN, 24),
                **note("r2", "y = 2x + 5", 106, BLUE, 24)}
    clip.glide({**clip.row, **g.curve("u", rule, -2, 5.12), **g.line("line", 2, 5)},
               "A curve and a line",
               steps=13)
    clip.pause("Where they meet, both have the same y", 2500)
    y, size = 150, 20

    def side(texts):
        return track("w", clip.line(texts, SIDE-2, y, 4, (), size))
    keep = dict(clip.row)
    first = side({"sq": "x²", "a": "− 2x", "eq": "=", "b": "2x", "c": "+ 5"})
    clip.glide({**keep, **first}, "So put them equal", start={
        "w.sq": keep["r1"], "w.a": keep["r1"], "w.b": keep["r2"], "w.c": keep["r2"]}, steps=11)
    clip.pause("So put them equal", 1900, ["w.b", "w.c"])
    row = side({"sq": "x²", "a": "− 2x", "b": "− 2x", "c": "− 5", "eq": "=", "z": "0"})
    clip.step("Move both over", {**keep, **row}, {"w.b": CLEAR, "w.c": 34}, ["w.b", "w.c"],
              before=700, wait=1300)
    clip.close(["w.a", "w.b"], "w.ab", {**keep,
                                        **side({"sq": "x²", "ab": "− 4x", "c": "− 5", "eq": "=",
                                                     "z": "0"})}, "− 2x − 2x = − 4x", 1100)
    clip.row.update(note("n1", "(x − 5)(x + 1) = 0", 190, FOREST, 24))
    clip.pause("− 5 × 1 = − 5 and − 5 + 1 = − 4", 2300, ["n1"])
    clip.row.update(note("n2", "x = 5 or x = − 1", 226, RUST, 25))
    clip.pause("That is only half of the answer", 2100, ["n2"])
    clip.drive(lambda t: {**g.join("v1", (5, 0), (5, 15*t), RUST, 2, 5),
                          **g.join("v2", (-1, 0), (-1, 3*t), RUST, 2,
                                   5)}, "Go up to the line to find y", 12)
    clip.row.update(g.point("p", (5, 15), RUST), **g.point("q", (-1, 3), RUST))
    clip.row.update(note("n3", "2 × 5 + 5 = 15", 262, FOREST, 23))
    clip.pause("Put each x into the line", 2100, ["n3"])
    clip.row.update(note("n4", "2 × − 1 + 5 = 3", 290, FOREST, 23))
    clip.pause("Put each x into the line", 1900, ["n4"])
    clip.row = {k: v for k, v in clip.row.items() if k not in ("n3", "n4")}
    return ends(clip, "(5, 15), (− 1, 3)", 272, "Two places, with an x and a y each",
                "25 − 10 = 15", size=25)


def largest_area(hand):
    clip = Board(hand, TALL)
    # Across, one square is 5 cm. Up, one square is 50 cm².
    g = Grid(332, 70, 29, 0, 8, 0, 9, 24, 50, 50)
    g.lay(clip)
    size, x0, foot = 6.2, 40, 286
    marks = {"x%d" % v: Piece(str(v), g.at(v/5, 0)[0], 302, 16) for v in (0, 10, 20, 30, 40)}
    marks.update({"y%d" % v: Piece(str(v), 312, g.at(0, v/50)[1], 16) for v in (100, 200, 300,
                                                                                400)})
    marks.update(across=Piece("x", 588, 288, 19), up=Piece("area", 332, 54, 17))

    def area(x):
        return x*(40-x)

    def scene(x, seen):
        wide, high = x*size, (40-x)*size
        tint = PEACH if abs(x-20) < .01 else MINT
        row = {"rect": Box(x0+wide/2, foot-high/2, wide, high, tint),
               **g.point("p", (x/5, area(x)/50), RUST)}
        if seen[1]-seen[0] > .2:
            row.update(g.curve("u", lambda v: area(5*v)/50, seen[0]/5, seen[1]/5))
        return row

    def label(x):
        wide, high = x*size, (40-x)*size
        return {"side": Piece("%d" % x, x0+wide/2, foot+16, 21, GREEN),
                "tall": Piece("%d" % (40-x), x0+wide+20, foot-high/2, 21, GREEN)}

    def stop(x, said, wait=1700):
        clip.row.update(label(x))
        clip.row["sum"] = Piece("%d × %d = %d" % (x, 40-x, area(x)), 180, 76, 24, RUST)
        clip.pause(said, wait, ["sum"])

    def walk(a, b, said, first, steps):
        clip.row = {k: v for k, v in clip.row.items() if k not in ("side", "tall", "sum")}
        clip.drive(lambda t: scene(between(a, b, t), (first, max(first, between(a, b, t)))), said,
                   steps)
    clip.row = {**marks, **scene(4, (4, 4))}
    clip.row.update(label(4))
    clip.pause("The perimeter is 80, so 4 + 36 = 40", 2500, ["side", "tall"])
    stop(4, "A thin one has a small area", 2100)
    walk(4, 10, "Make it wider. The other side gets shorter", 4, 9)
    stop(10, "The area has gone up")
    walk(10, 20, "Keep going", 4, 12)
    stop(20, "20 by 20 is a square", 2300)
    clip.pause("Can we get any more?", 1900)
    walk(20, 30, "Keep going", 4, 10)
    stop(30, "No. It is coming down again", 1900)
    walk(30, 36, "The same areas, in reverse", 4, 8)
    stop(36, "The same areas, in reverse", 1300)
    clip.row = {k: v for k, v in clip.row.items() if k not in ("side", "tall", "sum")}
    clip.row.update(scene(20, (4, 36)))
    clip.row.update(label(20))
    clip.row.update(g.join("top", (4, 0), (4, 8), RUST, 2, 5),
                    answer=Piece("400 cm²", 180, 76, 30, RUST))
    clip.finish("The square has the most area", "A = 400 − (x − 20)²,  so take nothing away",
                ["answer"], y=327)
    return clip


def two_steps(hand):
    clip = Board(hand, TALL)
    top, line = 82, NumberLine("n", -9, -1, 232)

    def write(texts, y=top):
        return clip.line(texts, 300, y)
    bracket = {"o": "(", "x": "x", "f": "+ 5", "s": ")²"}
    names = ["o", "x", "f", "s"]
    clip.row = write({**bracket, "four": "− 4", "eq": "=", "z": "0"})
    clip.pause("Get the bracket on its own first", 2300, cover=[names])
    clip.step("Move 4 over", write({**bracket, "eq": "=", "four": "4"}), {"four": -44}, ["four"],
              before=900, wait=1500)
    clip.pause("What squares to make 4?", 2300, ["four"], [names])
    keep = dict(clip.row)
    keep["say"] = Piece("x + 5 is 2, or it is − 2", 300, 134, 27, RUST)
    clip.row = keep
    clip.pause("2 × 2 = 4 and − 2 × − 2 = 4", 2500, ["say"])
    at = line.x(-5)
    clip.glide({**keep, **line.pieces(), "home": Dot(at, 232, GREEN, 17, 17)},
               "x + 5 is 0 when x is − 5", steps=9)
    clip.pause("x + 5 is 0 when x is − 5", 2100)
    clip.pause("So x is 2 steps away from − 5", 2300, ["say"])

    def steps(t):
        row = {}
        for name, way in (("r", 1), ("l", -1)):
            tip = line.x(-5+2*way*t)
            row[name] = Stroke(at, 206, tip, 206, RUST, 3)
            for key, side in (("a", 1), ("b", -1)):
                row[name+key] = Stroke(tip, 206, tip-way*9, 206+side*6, RUST, 3)
        return row
    clip.drive(steps, "2 steps each way", 13)
    clip.row.update(t1=Piece("2", line.x(-4), 188, 22, RUST),
                    t2=Piece("2", line.x(-6), 188, 22, RUST),
                    e1=Dot(line.x(-3), 232, RUST, 17, 17), e2=Dot(line.x(-7), 232, RUST, 17, 17))
    clip.pause("− 5 + 2 = − 3 and − 5 − 2 = − 7", 2500, ["t1", "t2"])
    clip.row["answer"] = Piece("x = − 3 or x = − 7", 300, 292, 30, RUST)
    clip.finish("Two ways to square to 4", "( − 3 + 5 )² = 4  and  ( − 7 + 5 )² = 4", ["answer"],
                y=329)
    return clip


def graphs(example, make, title="Watch the point"):
    return Drawing(example, make, TALL, "", "QUADRATIC GRAPHS", title)


STORIES = {
    "smooth_plot": graphs(("y = x² - 10",), smooth_plot, "Watch the points"),
    "read_across": graphs(("x² - 8x + 10 = 3",), read_across, "Across, then down"),
    "three_anchors": graphs(("y = -(x + 4)(x - 3)",), three_anchors, "Watch it turn over"),
    "halfway_roots": graphs(("y = (x + 7)(x + 3)",), halfway_roots, "Walk in from both sides"),
    "lowest_value": graphs(("y = (x + 5)² - 4",), lowest_value, "Watch the square"),
    "pin_the_curve": graphs(("roots -2 and 5 … (0, -30)",), pin_the_curve, "Watch it stretch"),
    "count_crossings": graphs(("x² + 8x + 13 = 0", "x² + 8x + 16 = 0", "x² + 8x + 19 = 0"),
                              count_crossings, "Watch it rise"),
    "both_coordinates": graphs(("y = x² - 2x … y = 2x + 5", "y = 2x + 5 … y = x² - 2x"),
                               both_coordinates, "Where they meet"),
    "largest_area": graphs(("perimeter of 80 cm",), largest_area, "Watch the rectangle"),
    "two_steps": graphs(("(x + 5)² - 4 = 0", "(x + 5)² = 4"), two_steps, "Two steps each way"),
}
