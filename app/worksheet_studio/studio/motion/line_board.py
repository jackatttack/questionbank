"""Lines and curves on axes, with the algebra beside them.

Role: clean · Part of: worksheet_studio/motion · Pure

Numbers leave the graph and go into the equation, so a pupil can see where
each one came from. Order of moves: TEACHING_METHODS.txt.
"""
from studio.card_ink import BLUE, FOREST, GREEN
from studio.card_kit import RUST
from .board import CLEAR, Bar, Board, Drawing, Piece, between, track
from .grid import Grid, turned
from .moves import LINE

# ---- Settings (editable) ---------------------------------------------
TALL = 345
SIDE = 460              # Middle of the working beside the axes
FOOT = 306              # The check, under the working


def begin(hand, *grid, every=1, every_up=0, up=0):
    clip = Board(hand, TALL)
    axes = Grid(*grid, up, every, every_up)
    axes.lay(clip)
    return clip, axes


def fraction(name, top, bottom, x, y, size=30):
    half = 14 + 7*max(len(top), len(bottom))
    return {name+"t": Piece(top, x, y-24, size), name+"l": Bar(x, y, half),
            name+"b": Piece(bottom, x, y+26, size)}


def side(clip, texts, y, size=32, close=()):
    return clip.line(texts, SIDE, y, 11, close, size)


def steps(clip, g, a, b, across, up, at=(.5, 17)):
    """From the left point, count across and then count up.

    at says how far along its arrow the first label goes, and how far below.
    """
    corner = (b[0], a[1])
    clip.drive(lambda t: g.arrow("run", a, corner, t, GREEN), across, 11)
    x, y = g.at(between(a[0], b[0], at[0]), a[1])
    clip.row["run_"] = Piece(across, x, y+at[1], 20, GREEN)
    clip.pause(across, 1300)
    clip.drive(lambda t: g.arrow("rise", corner, b, t), up, 10)
    x, y = g.at(b[0], (a[1]+b[1])/2)
    clip.row["rise_"] = Piece(up, x+30, y, 20, RUST)
    clip.pause(up, 1300)


def gradient(hand):
    clip, g = begin(hand, 34, 58, 26, -5, 5, -1, 8, every=2, every_up=1)
    a, b = (-4, 1), (4, 7)
    clip.row = {**g.line("line", .75, 4), **g.point("a", a, RUST), **g.point("b", b, RUST)}
    clip.pause("How steep is this line?", 2300)
    clip.pause("Start at the left point", 1500)
    steps(clip, g, a, b, "8 across", "6 up", (.62, -14))
    y = 130
    line = {"m": Piece("gradient =", 414, y, 25), **fraction("f", "6", "8", 520, y)}
    clip.glide({**clip.row, **line}, "Up goes over across", start={
        "ft": clip.row["rise_"], "fb": clip.row["run_"]}, steps=12, hot=["ft"], cover=[["fb"]])
    clip.pause("Up goes over across", 2100, ["ft"], [["fb"]])
    keep = {k: v for k, v in clip.row.items() if k[0] != "f"}
    clip.row["old_t"], clip.row["old_b"] = clip.row.pop("ft"), clip.row.pop("fb")
    clip.pinch({"ft": ["old_t"], "fb": ["old_b"]}, {**keep, **fraction("f", "3", "4", 520, y)},
               "6 ÷ 2 = 3 and 8 ÷ 2 = 4", green=["fb"])
    clip.pause("6 ÷ 2 = 3 and 8 ÷ 2 = 4", 1700, ["ft"], [["fb"]])
    small = {k: v for k, v in clip.row.items() if k[:3] not in ("run", "ris")}
    clip.row = {**small, **g.point("mid", (0, 4), RUST)}
    steps(clip, g, a, (0, 4), "4 across", "3 up", (.68, 14))
    clip.finish("Any two points give the same gradient", "", ["ft"], [["fb"]])
    return clip


def read_line(hand):
    clip, g = begin(hand, 34, 58, 50, -2, 3, -5, 9, up=17.4, every_up=2)
    clip.row = dict(g.line("line", 5, -2))
    clip.pause("What are m and c?", 2300)
    c = (0, -2)
    clip.row.update(g.point("c", c, GREEN))
    clip.pause("Where does it cross the y-axis?", 2300)
    y = 246
    line = side(clip, {"y": "y", "eq": "=", "m": "5", "x": "x", "k": "− 2"}, y, 36, ("x",))
    first = {k: line[k] for k in ("y", "eq", "x", "k")}
    clip.row["cross"] = Piece("crosses at − 2", SIDE, 110, 25, GREEN)
    clip.pause("It crosses at − 2, so c = − 2", 1900, cover=[["cross"]])
    clip.glide({**clip.row, **first}, "c goes on the end", start={"k": Piece("", *g.at(*c))},
               steps=12, cover=[["k"]])
    clip.pause("c goes on the end", 1300, cover=[["k"]])
    clip.pause("From there, go 1 across. How far up?", 2300)
    steps(clip, g, c, (1, 3), "1 across", "5 up", (1.1, 17))
    clip.row["steep"] = Piece("5 up for 1 across", SIDE, 158, 25, RUST)
    clip.glide({**clip.row, "m": line["m"]}, "So m = 5", start={"m": clip.row["rise_"]}, steps=12,
               hot=["m"])
    clip.pause("So m = 5", 1900, ["m"], [["k"]])
    clip.finish("y = 5x − 2", "x = 2:  5 × 2 − 2 = 8", ["m"], [["k"]], FOOT, x=SIDE)
    return clip


def solve_c(clip, keep, left, product, moved, answer, y, said):
    """From 3 = 10 + c, move the number over and finish."""
    def line(a, b):
        return {**keep, **track("w", clip.equation(a, b, 440, y))}
    clip.glide(line({"a": left}, {"p": product, "c": "+ c"}), said, steps=6)
    clip.pause(said, 1900, ["w.p"])
    clip.step("Move %s over" % product, line({"a": left, "p": moved}, {"c": "c"}), {"w.p": CLEAR},
              ["w.p"], before=900, wait=900)
    clip.close(["w.a", "w.p"], "w.d", line({"d": answer}, {"c": "c"}),
               "%s %s = %s" % (left, moved, answer), 1300)


def two_points(hand):
    clip, g = begin(hand, 38, 56, 42, 0, 6, -8, 14, up=11.4, every_up=2)
    a, b = (2, 3), (4, 13)
    clip.row = {**g.point("a", a, RUST, "(2, 3)", (-1.7, 0), 18),
                **g.point("b", b, RUST, "(4, 13)", (-1.8, 0), 18)}
    clip.pause("One line goes through both", 2100)
    clip.glide({**clip.row, **g.join("line", a, b, BLUE, 3)}, "Find m first", steps=8)
    steps(clip, g, a, b, "2 across", "10 up")
    y = 96
    clip.row["m"] = Piece("m =", 410, y, 30)
    clip.glide({**clip.row, **fraction("f", "10", "2", 480, y)}, "Up over across", start={
        "ft": clip.row["rise_"], "fb": clip.row["run_"]}, steps=11, hot=["ft"], cover=[["fb"]])
    clip.pause("Up over across", 1500, ["ft"], [["fb"]])
    keep = {k: v for k, v in clip.row.items() if k[0] != "f"}
    clip.close(["ft", "fl", "fb"], "five", {**keep, "five": Piece("5", 462, y, 32)}, "10 ÷ 2 = 5",
               1300)
    clip.row["rule"] = Piece("y = 5x + c", SIDE, 156, 32)
    clip.pause("Now find c", 1900, ["rule"])
    clip.pause("Put in (2, 3). 5 × 2 = 10", 2300, ["a_"])
    solve_c(clip, dict(clip.row), "3", "10", "− 10", "− 7", 216, "3 = 5 × 2 + c")
    clip.row["rule"] = Piece("y = 5x − 7", SIDE, 156, 32)
    whole = g.line("line", 5, -7)["line"]
    clip.glide({**clip.row, "line": whole}, "It crosses at − 7", steps=10)
    clip.row.update(g.point("c0", (0, -7), GREEN))
    clip.finish("It crosses at − 7", "x = 4:  5 × 4 − 7 = 13", ["rule"], y=FOOT, x=SIDE)
    return clip


def make_y(hand):
    """Get y on its own, then share the 2 between both terms."""
    clip = Board(hand, 300)
    clip.row = clip.equation({"five": "5x", "two": "+ 2y"}, {"n": "14"}, 330)
    clip.pause("We want y on its own", 2300)
    clip.step("Move 5x over", clip.equation({"two": "2y"}, {"n": "14", "five": "− 5x"}, 260),
              {"five": CLEAR}, ["five"])
    now = clip.row
    whole = now["two"]
    y = Piece("y", whole.x+clip.wide(whole)/2-clip.wide(Piece("y", 0))/2)
    two = Piece("2", whole.x-clip.wide(whole)/2+clip.wide(Piece("2", 0))/2)
    clip.row = {**{k: v for k, v in now.items() if k != "two"}, "y": y, "factor": two}
    x = 352
    after = {"eq": now["eq"], "y": clip.equation({"y": "y"}, {}, 260)["y"],
             "bar": Bar(x, LINE, 66),
             **clip.line({"n": "14", "five": "− 5x"}, x, LINE-27), "factor": Piece("2", x,
                                                                                   LINE+27)}
    clip.step("Move 2 over as a division", after, {"factor": -46}, ["factor"], steps=12, wait=1100)
    clip.pause("The 2 goes under both terms", 2300, ["factor"], [["n", "five"]])
    row = clip.equation({"y": "y"}, {"seven": "7", "minus": "−"}, 260)
    at = row["minus"].x + 34
    row.update(mt=Piece("5", at, LINE-24, 30), ml=Bar(at, LINE, 16),
               mb=Piece("2", at, LINE+25, 30),
               x=Piece("x", at+34))
    # 14 ÷ 2 closes up. 5x keeps its 2 underneath.
    clip.row["f2"] = clip.row["factor"]
    clip.pinch({"seven": ["n", "factor"]}, row, "14 ÷ 2 = 7")
    clip.pause("14 ÷ 2 = 7, and 5 stays over 2", 1900, ["seven"], [["mt"], ["mb"]])
    clip.pause("Which one is the gradient?", 2300)
    clip.row["said"] = Piece("m is − 5/2, and c is 7", 300, 230, 26, GREEN)
    clip.finish("The number with x is the gradient", "x = 2:  5 × 2 + 2 × 2 = 14", ["mt", "mb"],
                [["seven"]], 272)
    return clip


def parallel(hand):
    clip, g = begin(hand, 34, 56, 24, -5, 6, -8, 13, up=11.8, every=2, every_up=4)
    p = (4, 5)
    clip.row = {**g.line("line", 3, 7), **g.point("p", p, RUST, "(4, 5)", (1.6, .3), 18),
                "rule": Piece("y = 3x + 7", SIDE, 84, 30, BLUE)}
    clip.pause("We want a parallel line through (4, 5)", 2500, ["p_"])
    clip.pause("What stays the same?", 2300)
    clip.drive(lambda t: g.line("new", 3, between(7, -7, t), RUST),
               "Slide it. It is just as steep", 20)
    clip.pause("Slide it. It is just as steep", 1700)
    clip.row["rule2"] = Piece("y = 3x + c", SIDE, 132, 30, RUST)
    clip.pause("Same 3, but a new place to cross", 2300, ["rule2"])
    clip.pause("Put in (4, 5). 3 × 4 = 12", 2100, ["p_"])
    solve_c(clip, dict(clip.row), "5", "12", "− 12", "− 7", 200, "5 = 3 × 4 + c")
    clip.row["rule2"] = Piece("y = 3x − 7", SIDE, 132, 30, RUST)
    clip.row.update(g.point("c0", (0, -7), GREEN))
    clip.finish("y = 3x − 7", "x = 4:  3 × 4 − 7 = 5", ["rule2"], y=FOOT, x=SIDE)
    return clip


def quarter_turn(hand):
    clip, g = begin(hand, 34, 58, 20, -6, 8, -4, 8, every=2)
    o = (0, 0)
    tri = [(0, 0), (7, 0), (7, 4)]
    mark = g.at(3.5, 0), g.at(7, 2)
    clip.row = {**g.line("line", 4/7, 0), **g.shape("from", tri, GREEN),
                "l7": Piece("7", mark[0][0], mark[0][1]+16, 22, GREEN),
                "l4": Piece("4", mark[1][0]+13, mark[1][1], 22, GREEN)}
    y = 92
    clip.row.update(fraction("f", "4", "7", 400, y))
    clip.pause("4 up for 7 across", 2300, cover=[["ft"], ["fb"]])
    clip.pause("Turn the line 90°. What happens to 7 and 4?", 2700)

    def make(t):
        pts = turned(tri, o, -90, t)
        end = turned([(7, 4)], o, -90, t)[0]
        reach = 1 + .1*(1-t)
        return {**g.shape("to", pts, RUST), **g.join("line2", o, (end[0]*reach, end[1]*reach),
                                                     BLUE, 3)}
    clip.drive(make, "Turn the whole triangle", 22)
    clip.row.update(g.line("line2", -7/4, 0), **g.corner("sq", o, (7, 4), 11))
    a, b = g.at(0, 3.5), g.at(-2, 7)
    clip.row.update(n7=Piece("7", a[0]+13, a[1], 22, RUST), n4=Piece("4", b[0], b[1]-14, 22, RUST))
    clip.pause("7 across has become 7 up", 2300, ["n7"])
    clip.pause("4 up has become 4 left", 2300, ["n4"])
    after = {**clip.row, "minus": Piece("−", 482, y, 30), **fraction("h", "7", "4", 522, y)}
    clip.glide(after, "So they swap, and one sign changes", start={
        "ht": clip.row["n7"], "hb": clip.row["n4"]}, steps=13, hot=["ht", "hb"])
    clip.pause("So they swap, and one sign changes", 2500, ["minus", "ht", "hb"], [["ft"], ["fb"]])
    clip.row["check"] = Piece("4/7 × − 7/4 = − 1", SIDE, 178, 24)
    clip.finish("The new gradient is − 7/4", "", ["ht", "hb"])
    return clip


def bisector(hand):
    clip, g = begin(hand, 34, 56, 30, 0, 8, 0, 9, up=27)
    a, b, m = (1, 1), (7, 5), (4, 3)
    clip.row = {**g.join("ab", a, b, BLUE, 3), **g.point("a", a, BLUE, "A", (-.9, -.9)),
                **g.point("b", b, BLUE, "B", (.9, -.9))}
    clip.pause("Cut AB in half, at right angles", 2300)
    clip.glide({**clip.row, **g.point("m", m, RUST, "M", (.2, 1.1))}, "Halfway is (4, 3)",
               start={"m": clip.row["a"]}, steps=10)
    clip.pause("Halfway is (4, 3)", 1700, ["m_"])
    y = 92
    clip.row.update(fraction("f", "4", "6", 370, y))
    clip.pause("A to B is 4 up and 6 across", 2100, cover=[["ft"], ["fb"]])
    row = {**clip.row, "e": Piece("=", 410, y, 28), **fraction("h", "2", "3", 446, y)}
    clip.glide(row, "4 ÷ 2 = 2 and 6 ÷ 2 = 3", steps=5)
    clip.pause("4 ÷ 2 = 2 and 6 ÷ 2 = 3", 1500, cover=[["ht"], ["hb"]])

    def make(t):
        q = turned([(6.4, 4.6)], m, -90, t)[0]
        p = turned([(1.6, 1.4)], m, -90, t)[0]
        return g.join("new", p, q, RUST, 3)
    clip.drive(make, "Turn it 90° about M", 18)
    clip.row.update(g.line("new", -1.5, 9, RUST), **g.corner("sq", m, b, 11))
    clip.pause("Turn it 90° about M", 1300)
    after = {**clip.row, "n": Piece("−", 502, y, 28), **fraction("k", "3", "2", 540, y)}
    clip.glide(after, "Flip it, and change the sign", start={"kt": row["hb"], "kb": row["ht"]},
               steps=11, hot=["kt", "kb"])
    clip.pause("Flip it, and change the sign", 1900, ["n", "kt", "kb"])
    clip.row["rule"] = Piece("y = − 3/2 x + c", SIDE, 164, 28, RUST)
    clip.pause("Put in M. − 3/2 × 4 = − 6", 2300, ["m_"])
    solve_c(clip, dict(clip.row), "3", "− 6", "+ 6", "9", 218, "3 = − 3/2 × 4 + c")
    clip.row["rule"] = Piece("y = − 3/2 x + 9", SIDE, 164, 28, RUST)
    clip.row.update(g.point("c0", (0, 9), GREEN))
    clip.finish("It crosses at 9", "x = 4:  − 6 + 9 = 3", ["rule"], y=FOOT, x=SIDE)
    return clip


def meet(hand):
    clip, g = begin(hand, 34, 56, 44, -2, 4, -4, 10, up=17.6, every_up=2)
    clip.row = {"r1": Piece("y = 5x − 3", SIDE, 78, 27, BLUE),
                "r2": Piece("y = x + 5", SIDE, 112, 27, GREEN)}
    clip.glide({**clip.row, **g.line("one", 5, -3)}, "Draw both lines", steps=8)
    clip.glide({**clip.row, **g.line("two", 1, 5, GREEN)}, "Draw both lines", steps=8)
    clip.pause("Draw both lines", 1100)
    clip.row.update(g.point("p", (2, 7), RUST))
    clip.pause("Here they have the same x and the same y", 2500)
    keep, y, eq = dict(clip.row), 170, SIDE
    row = clip.equation({"five": "5x", "three": "− 3"}, {"x": "x", "n": "+ 5"}, eq, y)
    clip.glide({**keep, **row}, "Both equal y, so they equal each other", start={
        "five": keep["r1"], "x": keep["r2"]}, steps=12)
    clip.pause("Both equal y, so they equal each other", 2300, ["three", "x"])
    row = clip.equation({"five": "5x", "x": "− x"}, {"n": "5", "three": "+ 3"}, eq, y)
    clip.step("Two moves at once", {**keep, **row}, {"three": 44, "x": -44}, ["three", "x"],
              wait=1300)
    row = clip.equation({"four": "4x"}, {"eight": "8"}, eq, y)
    said = "5x − x = 4x and 5 + 3 = 8"
    clip.pinch({"four": ["five", "x"], "eight": ["n", "three"]}, {**keep, **row}, said)
    clip.pause(said, 1500, ["four", "eight"])
    row = clip.equation({"ex": "x"}, {"ans": "2"}, eq, y)
    clip.pinch({"ex": ["four"], "ans": ["eight"]}, {**keep, **row}, "8 ÷ 4 = 2")
    clip.pause("x = 2", 1300, ["ans"])
    clip.drive(lambda t: g.join("down", (2, 0), (2, 7*t), RUST, 2, 6), "Go up to the line", 9)
    clip.drive(lambda t: g.join("left", (2, 7), (2-2*t, 7), RUST, 2, 6), "Go up to the line", 7)
    clip.row["why"] = Piece("y = 2 + 5 = 7", eq, 226, 30)
    clip.pause("y = 2 + 5 = 7", 1900, ["why"])
    clip.finish("They meet at (2, 7)", "5 × 2 − 3 = 2 + 5", ["ans", "why"], y=FOOT,
                x=SIDE)
    return clip


def axes(hand):
    clip, g = begin(hand, 34, 66, 24, -1, 11, -1, 7, up=27, every=2, every_up=1)
    clip.row = {"rule": Piece("3x + 5y = 30", 468, 78, 28, BLUE)}
    clip.pause("Where does it cross each axis?", 2300)
    a, b = (10, 0), (0, 6)
    clip.pause("On the x-axis, y is 0", 2300)
    clip.row["w1"] = Piece("3x + 0 = 30", 468, 126, 26, RUST)
    clip.pause("So 5y is nothing", 1700, ["w1"])
    clip.row["w1"] = Piece("x = 10", 468, 126, 28, RUST)
    clip.glide({**clip.row, **g.point("a", a, RUST)}, "30 ÷ 3 = 10", start={"a": clip.row["w1"]},
               steps=10)
    clip.pause("30 ÷ 3 = 10", 1500, ["w1"])
    clip.pause("On the y-axis, x is 0", 2300)
    clip.row["w2"] = Piece("0 + 5y = 30", 468, 172, 26, GREEN)
    clip.pause("So 3x is nothing", 1700, cover=[["w2"]])
    clip.row["w2"] = Piece("y = 6", 468, 172, 28, GREEN)
    clip.glide({**clip.row, **g.point("b", b, GREEN)}, "30 ÷ 5 = 6", start={"b": clip.row["w2"]},
               steps=10)
    clip.pause("30 ÷ 5 = 6", 1500, cover=[["w2"]])
    clip.glide({**clip.row, **g.line("line", -3/5, 6)}, "Two points make the line", steps=10)
    clip.pause("Two points make the line", 1500)
    clip.glide({**g.shape("area", [(0, 0), a, b], GREEN), **clip.row},
               "What area does it cut off?", steps=6)
    clip.pause("What area does it cut off?", 2300)
    clip.row["w3"] = Piece("10 × 6 ÷ 2 = 30", 468, 226, 27)
    clip.finish("Half of 10 by 6", "3 × 10 = 5 × 6 = 30", ["w3"], y=FOOT, x=SIDE)
    return clip


def shared_point(hand):
    """Walk along one line until the other equation is true as well."""
    clip, g = begin(hand, 34, 56, 28, 0, 9, 0, 12, up=20)
    clip.row = {"r1": Piece("y = x + 3", SIDE, 78, 27, GREEN),
                "r2": Piece("y = 11 − x", SIDE, 112, 27, RUST),
                **g.line("one", 1, 3, GREEN)}
    clip.pause("Every point on this line fits y = x + 3", 2500, cover=[["r1"]])
    clip.glide({**clip.row, **g.line("two", -1, 11, RUST)},
               "And every point on this one fits y = 11 − x", steps=9)
    clip.pause("And every point on this one fits y = 11 − x", 2300, ["r2"])
    clip.pause("Which point fits both?", 2300)
    for x, last in ((1, None), (4, 1)):
        y1, y2 = x+3, 11-x
        if last is None:
            clip.row.update(g.point("p", (x, y1), FOREST))
        else:
            clip.row = {k: v for k, v in clip.row.items() if k not in ("w1", "w2")}
            clip.drive(lambda t: g.point("p", (between(last, x, t), between(last, x, t)+3),
                                         FOREST),
                       "Move along the line", 16)
        clip.row["w1"] = Piece("%d = %d + 3" % (y1, x), SIDE, 164, 26, GREEN)
        clip.pause("(%d, %d) fits the first one" % (x, y1), 1700, cover=[["w1"]])
        same = y1 == y2
        clip.row["w2"] = Piece("%d %s 11 − %d" % (y1, "=" if same else "is not", x), SIDE, 198,
                               26, RUST)
        clip.pause("It fits the other one too" if same else "But not the other one", 2100, ["w2"])
    clip.drive(lambda t: g.join("down", (4, 7), (4, 7-7*t), FOREST, 2, 6),
               "Read both coordinates", 8)
    clip.drive(lambda t: g.join("left", (4, 7), (4-4*t, 7), FOREST, 2, 6),
               "Read both coordinates", 8)
    clip.row["answer"] = Piece("x = 4   y = 7", SIDE, 252, 32)
    clip.finish("Where they cross, both are true", "4 + 3 = 11 − 4", ["answer"],
                y=FOOT, x=SIDE)
    return clip


def below_zero(hand):
    """Factorise for the roots, sketch the U, and look for the part under the axis."""
    clip, g = begin(hand, 34, 58, 24, -7, 5, -17, 8, up=9.7, every=2, every_up=5)

    def rule(x):
        return x*x + 2*x - 15
    top = {"q": Piece("x² + 2x − 15 < 0", SIDE+4, 84, 25)}
    clip.row = dict(top)
    clip.pause("When is this less than 0?", 2500, ["q"])
    clip.row["f"] = Piece("(x + 5)(x − 3) < 0", SIDE+4, 128, 25)
    clip.pause("5 × − 3 = − 15 and 5 − 3 = 2", 2500, ["f"])
    clip.glide({**clip.row, **g.point("a", (-5, 0), BLUE, "− 5", (-1, -.8), 19),
                **g.point("b", (3, 0), BLUE, "3", (.9, -.8), 19)},
               "It is 0 at − 5 and at 3", start={"a": clip.row["f"], "b": clip.row["f"]}, steps=11)
    clip.pause("It is 0 at − 5 and at 3", 2100)
    clip.glide({**clip.row, **g.curve("u", rule, -5.75, 3.75, GREEN)},
               "The number in front of x² is 1", steps=16)
    clip.pause("1 is positive, so the curve opens upwards", 2300)
    clip.pause("Which part is below 0?", 2300)
    clip.drive(lambda t: g.curve("low", rule, -5, between(-4.9, 3, t), RUST, 6),
               "Follow the curve", 18)
    clip.pause("This part is under the axis", 1900)
    clip.drive(lambda t: g.join("span", (-5, 0), (between(-5, 3, t), 0), RUST, 6),
               "Read the x values there", 14)
    clip.pause("Read the x values there", 1700)
    clip.row["answer"] = Piece("− 5 < x < 3", SIDE+4, 200, 34)
    clip.finish("Between the two roots", "x = 0:  − 15 < 0 is true.", ["answer"], y=FOOT, x=SIDE)
    return clip


def drawing(example, make, title, height=TALL, heading="STRAIGHT LINES"):
    example = example if isinstance(example, tuple) else (example,)
    return Drawing(example, make, height, "", heading, title)


STORIES = {
    "gradient": drawing("(-4, 1) … (4, 7)", gradient, "Count across, then up"),
    "read_line": drawing("y = 5x - 2", read_line, "Read it off the graph"),
    "two_points": drawing("(2, 3) … (4, 13)", two_points, "Find m, then c"),
    "make_y": drawing("5x + 2y = 14", make_y, "Watch the moves", 300),
    "parallel": drawing(("parallel to y = 3x + 7", "parallel to y = 3x - 7"), parallel,
                        "Slide the line"),
    "quarter_turn": drawing(("gradient 4/7", "gradient -4/7", "gradient 7/4", "gradient -7/4"),
                            quarter_turn, "Turn the triangle"),
    "bisector": drawing(("(1, 1) … (7, 5)", "(7, 5) … (1, 1)"), bisector, "Middle, turn, then c"),
    "meet": drawing(("y = 5x - 3 … y = x + 5", "y = x + 5 … y = 5x - 3"), meet,
                    "Where do they meet?"),
    "axes": drawing("3x + 5y = 30", axes, "Put 0 in"),
    "shared_point": drawing(("y = x + 3 … y = 11 - x", "y = 11 - x … y = x + 3"), shared_point,
                            "Walk along the line", TALL, "SIMULTANEOUS EQUATIONS"),
    "below_zero": drawing("x² + 2x - 15 < 0", below_zero, "Look under the axis", TALL,
                          "INEQUALITIES"),
}
