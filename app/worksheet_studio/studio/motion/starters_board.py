"""The first time a method is met, for the cards that fill a long gap.

Role: clean · Part of: worksheet_studio/motion · Pure

Each of these comes where a new idea starts. The picture gives the reason first,
and the rule is only written down once it can be seen. Orange is what moves or
is wanted, and green is what is known. Methods: TEACHING_METHODS.txt.
"""
from math import asin, cos, degrees, radians, sin, sqrt

from studio.card_ink import BLUE, FOREST, GREEN
from studio.card_kit import MINT, PEACH, RUST, SKY
from .angle_board import north, turn
from .average_board import card
from .board import CLEAR, Bar, Board, Box, Dot, Drawing, Piece, Stroke
from .chart import Towers
from .chart import begin as chart_begin
from .figure import Angle, begin, heading, line, note, on, rim, square
from .line_board import begin as grid_begin
from .line_board import steps
from .moves import LINE
from .prime_board import prime
from .strip import bar, cut, go, paint, stack, without, write

# ---- Settings (editable) ---------------------------------------------
SIDE = 480              # Middle of the working beside a picture


# ---- Algebra ------------------------------------------------------------------
def how_steep(hand):
    """Climb the line in one go, then in two. Each 1 across is worth the same."""
    clip, g = grid_begin(hand, 34, 56, 80, -1, 3, -4, 8, up=20.5, every_up=2)
    a, b = (0, -3), (2, 7)
    clip.row = {**g.line("line", 5, -3), **g.point("a", a, RUST), **g.point("b", b, RUST)}
    clip.pause("How steep is this line?", 2200)
    clip.pause("Gradient is how far up for each 1 across", 2500)
    steps(clip, g, a, b, "2 across", "10 up", (.5, 15))
    y = 104
    clip.glide({**clip.row, "m": Piece("gradient =", 424, y, 25), "ft": Piece("10", 528, y-19, 28),
                "fl": Bar(528, y, 22), "fb": Piece("2", 528, y+19, 28)}, "Up goes over across",
               start={"ft": clip.row["rise_"], "fb": clip.row["run_"]}, steps=12, hot=["ft"],
               cover=[["fb"]])
    clip.pause("Up goes over across", 2100, ["ft"], [["fb"]])
    clip.row["five"] = Piece("= 5", 478, 166, 36, RUST)
    clip.pause("10 ÷ 2 = 5", 1900, ["five"])
    clip.row = without(clip.row, "run*", "rise*")
    said = "Check it. 1 across, 5 up"
    for i, (x, low) in enumerate(((0, -3), (1, 2))):
        clip.drive(lambda t: g.arrow("p%d" % i, (x, low), (x+1, low), t, GREEN), said, 6)
        clip.drive(lambda t: g.arrow("q%d" % i, (x+1, low), (x+1, low+5), t), said, 8)
        px, py = g.at(x+1, low+2.5)
        clip.row["q%d_" % i] = Piece("5", px+15, py, 21, RUST)
        clip.pause(said, 900)
        said = "And again. 1 across, 5 up"
    clip.finish("It goes up 5 for every 1 across", "", ["five"])
    return clip


def two_negatives(hand):
    """The answers go up by 2 each time, so past 0 they have to be positive."""
    clip = Board(hand, 345)
    top = clip.line({"two": "− 2", "x": "x"}, 190, 84, close=("x",), size=40)
    given = Piece("x = − 7", 430, 84, 32, GREEN)
    clip.row = {**top, "given": given}
    clip.pause("What is − 2x worth?", 2200)
    put = clip.line({"two": "− 2", "by": "×", "seven": "( − 7 )"}, 190, 84, size=36)
    clip.glide({"given": given, **put}, "Put − 7 in, with a bracket", start={"seven": given},
               steps=12, hot=["seven"])
    clip.pause("Put − 7 in, with a bracket", 1900, ["seven"])
    clip.pause("Is it 14 or − 14? Let's look for a pattern", 2400)
    rows, first = [], 142
    for i, n in enumerate((2, 1, 0, -1, -2)):
        y = first + 36*i
        name = "( − %d )" % -n if n < 0 else str(n)
        value = -2*n
        rows.append({"l%d" % i: Piece("− 2 × "+name, 196, y, 27),
                     "e%d" % i: Piece("=", 300, y, 27),
                     "r%d" % i: Piece(str(value).replace("-", "− "), 350, y, 29,
                                      RUST if value > 0 else FOREST)})
    for i, row in enumerate(rows[:3]):
        go(clip, "Multiply by one less each time", row, wait=800, steps=4)
        if i:
            y = first + 36*i - 18
            clip.row["h%d" % i] = Piece("+ 2", 420, y, 21, GREEN)
    clip.pause("The answers go up by 2", 2100, cover=[["h1"], ["h2"]])
    clip.pause("So what comes after 0?", 2300, ["r2"])
    for i in (3, 4):
        go(clip, "Keep going up by 2", {**rows[i], "h%d" % i: Piece(
            "+ 2", 420, first+36*i-18, 21, GREEN)}, wait=1200, steps=5, hot=["r%d" % i])
    clip.pause("Two negatives make a positive", 2400, ["r3", "r4"])
    clip.row = without(clip.row, "given")
    end = clip.line({"two": "− 2", "by": "×", "seven": "( − 7 )", "eq": "=", "ans": "14"}, 240, 84,
                    size=36)
    go(clip, "Keep going to − 7, and you get to 14",
       {**end, "ans": end["ans"]._replace(colour=RUST)}, wait=2000,
       steps=7, hot=["ans"])
    clip.finish("− 2x is worth 14", "2 × ( − 7 ) is − 14, because only one is negative", ["ans"],
                y=322)
    return clip


def lost_zero(hand):
    """Dividing by x loses an answer. Bringing 13x over keeps them both."""
    clip = Board(hand, 345)
    top = 92
    clip.row = clip.equation({"sq": "x²"}, {"n": "13", "x": "x"}, 280, top)
    clip.row["x"] = clip.row["x"]._replace(x=clip.row["n"].x+30)
    whole = dict(clip.row)
    clip.pause("What if we divide both by x?", 2300)
    one = clip.equation({"sq": "x"}, {"n": "13"}, 280, top)
    clip.glide(one, "x² ÷ x is x, and 13x ÷ x is 13", steps=9)
    clip.pause("x² ÷ x is x, and 13x ÷ x is 13", 2100)
    clip.pause("So x = 13. But is that all of them?", 2300, ["n"])
    go(clip, "Try x = 0 in x² = 13x", {"t1": Piece("0² = 13 × 0", 300, 168, 32)}, wait=2100,
       steps=6)
    go(clip, "0 = 0. It works, so we lost an answer", {"t2": Piece("0 = 0", 300, 216, 32, RUST)},
       wait=2700, steps=6, hot=["t2"])
    clip.row = whole
    clip.pause("Go back, and don't divide", 1900)
    moved = clip.equation({"sq": "x²", "n": "− 13x"}, {"zero": "0"}, 340, top)
    clip.row = {**without(whole, "x"), "n": Piece("13x", (whole["n"].x+whole["x"].x)/2, top)}
    clip.step("Move 13x over", moved, {"n": CLEAR}, ["n"], before=1100, wait=1500)
    both = clip.equation({"x1": "x", "o": "(", "x2": "x", "n": "− 13", "s": ")"}, {"zero": "0"},
                         340,
                         top)
    clip.glide(both, "x is in both terms, so take it out", start={"x1": moved["sq"],
               "x2": moved["sq"]}, steps=11, hot=["x1"])
    clip.pause("x is in both terms, so take it out", 1900, ["x1"])
    clip.pause("They multiply to make 0", 2100, cover=[["x1"], ["o", "x2", "n", "s"]])
    low = 188
    left = {"l."+k: p for k, p in clip.equation({"x": "x"}, {"z": "0"}, 160, low).items()}
    right = {"r."+k: p for k, p in clip.equation({"x": "x", "n": "− 13"}, {"z": "0"}, 440,
                                                low).items()}
    clip.glide({**both, **left, **right, "or": Piece("or", 282, low, 26)}, "So one of them is 0",
               start={"l.x": both["x1"], "l.z": both["zero"], "r.x": both["x2"], "r.n": both["n"],
                      "r.z": both["zero"]}, steps=13, cover=[["l.x"], ["r.x", "r.n"]])
    clip.pause("So one of them is 0", 2000, cover=[["l.x"], ["r.x", "r.n"]])
    final = {"r."+k: p for k, p in clip.equation({"x": "x"}, {"n": "13"}, 440, low).items()}
    clip.step("Move 13 over", {**both, **left, "or": clip.row["or"], **final}, {"r.n": 40},
              ["r.n"],
              before=700, wait=1100)
    clip.finish("Now we have both answers", "0² = 13 × 0   and   13² = 13 × 13", ["l.z", "r.n"],
                y=262)
    return clip


def top_and_bottom(hand):
    """Get x off the bottom, bring the x's together, then take x out."""
    clip = Board(hand, 300)
    y0, eq = 128, 300
    start = clip.equation({"y": "y"}, {}, 240, y0)
    middle = 350
    start.update(bar=Bar(middle, y0, 58), **clip.line({"xt": "x", "four": "+ 4"}, middle, y0-27),
                 **clip.line({"xb": "x", "six": "− 6"}, middle, y0+27))
    clip.row = start
    clip.pause("x is on the top and on the bottom", 2400, ["xt", "xb"])
    up = clip.equation({"y": "y", "o": "(", "xb": "x", "six": "− 6", "s": ")"}, {
        "xt": "x", "four": "+ 4"}, eq+20, y0)
    clip.step("Move all of x − 6 up. It multiplies", up, {"xb": -46, "six": -46}, ["xb", "six"],
              wait=1900, steps=13)
    clip.pause("Expand. y goes with each one", 1700, ["y"], [["xb"], ["six"]])
    out = clip.equation({"yx": "yx", "six": "− 6y"}, {"xt": "x", "four": "+ 4"}, eq, y0)
    clip.glide(out, "Expand. y goes with each one", start={"yx": up["y"]}, steps=10)
    clip.pause("Expand. y goes with each one", 1700)
    clip.pause("Get everything with an x on the left", 2100, ["yx", "xt"])
    a = clip.equation({"yx": "yx", "xt": "− x", "six": "− 6y"}, {"four": "4"}, eq+60, y0)
    clip.step("Move x over", a, {"xt": CLEAR}, ["xt"], before=900, wait=1100)
    b = clip.equation({"yx": "yx", "xt": "− x"}, {"four": "4", "six": "+ 6y"}, eq, y0)
    clip.step("Move 6y over", b, {"six": -46}, ["six"], before=900, wait=1500)
    clip.pause("x is in both terms, so take it out", 1900, cover=[["yx"], ["xt"]])
    c = clip.equation({"x": "x", "o": "(", "y": "y", "one": "− 1", "s": ")"}, {
        "four": "4", "six": "+ 6y"}, eq+10, y0)
    clip.glide(c, "x is in both terms, so take it out", start={"x": b["yx"], "y": b["yx"],
                                                             "one": b["xt"]}, steps=11, hot=["x"])
    clip.pause("Now x only appears once", 2100, ["x"])
    end = clip.equation({"x": "x"}, {}, 230, y0)
    end.update(bar=Bar(middle, y0, 66), **clip.line({"four": "4", "six": "+ 6y"}, middle, y0-27),
               **clip.line({"y": "y", "one": "− 1"}, middle, y0+27))
    clip.step("Move the whole bracket over as a division", end, {"y": -46, "one": -46},
              ["y", "one"], wait=1900, steps=13)
    clip.finish("x is the subject", "Try x = 8:  y = 12 ÷ 2 = 6,  and  40 ÷ 5 = 8", ["x"], y=248)
    return clip


# ---- Number and ratio ---------------------------------------------------------
def pick_powers(hand):
    """Write out the primes. What pairs up is shared, and the longer row is enough for both."""
    clip = begin(hand, 390)
    rows = {"A": 122, "B": 186}
    twos, fives = [128+50*i for i in range(4)], [416, 466]
    held = {"A": (4, 1), "B": (2, 2)}
    names = {"A": Piece("A", 44, rows["A"], 36, GREEN), "B": Piece("B", 44, rows["B"], 36, RUST)}
    clip.row = {**names, "pa": Piece("2⁴ × 5", 250, rows["A"], 36), "pb": Piece("2² × 5²", 250,
                                                                             rows["B"], 36)}
    clip.pause("Find the HCF and LCM", 2100)
    new, start = {}, {}
    for key, (two, five) in held.items():
        tint = GREEN if key == "A" else RUST
        for kind, many, places in ((2, two, twos), (5, five, fives)):
            for i in range(many):
                ball = prime("%s%d%d" % (key, kind, i), kind, places[i], rows[key], tint, 42)
                new.update(ball)
                start.update(dict.fromkeys(ball, clip.row["p"+key.lower()]))
    clip.glide({**names, **new}, "Write out all the primes", start=start, steps=11)
    clip.pause("Write out all the primes", 1900)
    full = dict(clip.row)

    def lit(*balls):
        """The same board, with some of the primes picked out."""
        row = dict(full)
        for ball in balls:
            row["c."+ball] = row["c."+ball]._replace(colour=BLUE, wide=48, high=48)
        return row
    shared = [("A2%d" % i, "B2%d" % i) for i in range(2)] + [("A50", "B50")]
    seen = []
    for pair in shared:
        seen += pair
        clip.row = lit(*seen)
        clip.pause("Pair up the ones they share", 850)
    low = 250
    go(clip, "They share two 2s and one 5", {"h": Piece("HCF = 2² × 5 = 20", 300, low, 33, RUST)},
       wait=2300, steps=6, hot=["h"])
    clip.pause("That's the smaller power of each prime", 2400, ["h"])
    done = clip.row["h"]
    clip.row = {**full, "h": done}
    clip.pause("The LCM needs enough for each number", 2300)
    clip.row = {**lit(*["A2%d" % i for i in range(4)]), "h": done}
    clip.pause("A needs four 2s. That's enough for B too", 2300)
    clip.row = {**lit(*["A2%d" % i for i in range(4)], "B50", "B51"), "h": done}
    clip.pause("B needs two 5s. That's enough for A too", 2300)
    go(clip, "That's the bigger power of each prime",
       {"m": Piece("LCM = 2⁴ × 5² = 400", 300, low+52,
                                                                33, GREEN)}, wait=2400, steps=6)
    clip.finish("Smaller powers, then bigger powers", "A = 80 and B = 100", ["h"], [["m"]], y=354)
    return clip


def no_bottoms(hand):
    """Cut both bars into the same small pieces. Then it's only a matter of counting."""
    clip = Board(hand, 345)
    top, low = 98, 186
    left = 92
    unit = 432
    ones = {"f": bar("f", 3, top, "gg.", left, unit/3),
            "s": bar("s", 5, low, "oooo.", left, unit/5)}
    clip.row = {**ones["f"], **ones["s"], **stack("a", "2", "3", 48, top, GREEN, 26),
                **stack("b", "4", "5", 48, low, RUST, 26)}
    clip.pause("Simplify 2/3 : 4/5", 2300)
    clip.pause("The pieces are different sizes", 2300)
    clip.pause("3 and 5 both go into 15", 2100)
    cut(clip, "f", 5, "Cut each third into 5", 1300)
    cut(clip, "s", 3, "Cut each fifth into 3", 1300)
    clip.row = without(clip.row, "cut*")
    clip.pause("Now all the pieces are the same size", 2300)
    go(clip, "Count them. 10 pieces and 12 pieces", {
        "n1": Piece("10", 560, top, 32, GREEN), "n2": Piece("12", 560, low, 32, RUST)}, wait=2300,
       steps=6)
    y = 262
    ten = clip.line({"n1": "10", "c": ":", "n2": "12"}, 190, y, size=38)
    ten = {**ten, "n1": ten["n1"]._replace(colour=GREEN), "n2": ten["n2"]._replace(colour=RUST)}
    go(clip, "So it's 10 to 12", ten, wait=1900, steps=11)
    end = clip.line({"d1": "5", "c2": ":", "d2": "6"}, 420, y, size=42)
    end = {**end, "d1": end["d1"]._replace(colour=GREEN), "d2": end["d2"]._replace(colour=RUST)}
    go(clip, "Divide both by 2", {**end, "to": Piece("=", 306, y, 34)}, start={
        "d1": ten["n1"], "d2": ten["n2"]}, wait=2000, steps=10, hot=["d2"])
    clip.finish("The ratio is 5 : 6", "15 × 2/3 = 10   and   15 × 4/5 = 12", ["d2"], [["d1"]],
                y=318)
    return clip


# ---- Shapes and bearings ------------------------------------------------------
def two_places(hand):
    """BC swings down from C, and it meets the line twice."""
    clip = begin(hand)
    a, unit, short, long = (40, 272), 21, 9, 12
    c = on(a, 40, long*unit)
    down = (a[1]-c[1])/unit
    reach = sqrt(short**2-down**2)*unit
    near, far = (c[0]-reach, a[1]), (c[0]+reach, a[1])
    ends = heading(c, near)-360, heading(c, far)-360
    first = degrees(asin(down/short))
    base = {**line("ray", a, (378, a[1]), FOREST, 2.5), **line("ac", a, c, FOREST, 3),
            "A": Piece("A", a[0]-8, a[1]+22, 23), "C": Piece("C", c[0], c[1]-20, 23),
            "twelve": Piece("12", (a[0]+c[0])/2-22, (a[1]+c[1])/2-12, 23),
            **Angle((378, a[1]), a, c).draw("t", "40°", GREEN, 40, reach=64)}
    clip.row = dict(base)
    clip.pause("BC is 9 cm. Where can B go on the line?", 2500)

    def swing(p, q):
        def make(t):
            tip = on(c, p+(q-p)*t, short*unit)
            return {**line("bc", c, tip, RUST, 4), **rim("trail", c, ends[0]-14, (
                p+(q-p)*t)-(ends[0]-14), short*unit, "9DB3AD", 2)}
        return make
    clip.drive(swing(ends[0]-14, ends[0]), "Let BC swing from C", 9)
    clip.row.update({"b1": Dot(*near, RUST, 13, 13),
                     "B1": Piece("B", near[0], near[1]+22, 23, RUST)})
    clip.pause("It meets the line here", 1900, ["B1"])
    left = {**line("k1", c, near, RUST, 4), "b1": clip.row["b1"], "B1": clip.row["B1"]}
    clip.row = {**clip.row, **left}
    clip.drive(swing(ends[0], ends[1]), "Keep swinging", 17)
    clip.row.update({"b2": Dot(*far, GREEN, 13, 13),
                     "B2": Piece("B", far[0], far[1]+22, 23, GREEN)})
    clip.pause("And it meets the line again here", 2100, cover=[["B2"]])
    clip.row = {**without(clip.row, "bc"), **line("k2", c, far, GREEN, 4)}
    clip.pause("So two different triangles fit", 2300)
    go(clip, "The sine rule gives one of the angles", {
        **note("s1", "sin B = 0.857", 92, FOREST, 25), **note("s2", "B = %.1f°" % first, 134,
                                                              GREEN,
                                                            28),
        **Angle(c, far, near).draw("w2", "", GREEN, 34)}, wait=2500, steps=7, hot=[])
    clip.pause("Both sides are 9, so this triangle is isosceles", 2600, cover=[["B2"], ["B1"]])
    go(clip, "So the angle here is %.1f° as well" % first, Angle(far, near, c).draw(
        "w1", "", GREEN, 34), wait=2300, steps=7)
    go(clip, "On a straight line, they make 180°", Angle(c, near, a).draw("w3", "", RUST, 26),
       wait=2300, steps=7)
    go(clip, "180 − %.1f = %.1f" % (first, 180-first),
       note("s3", "or B = %.1f°" % (180-first), 184,
                                                           RUST, 28), wait=2300, steps=6, hot=["s3"])
    clip.finish("Always check for the second angle", "40 + %.1f is less than 180" % (180-first),
                ["s3"], [["s2"]], y=326)
    return clip


def sketch_distance(hand):
    """No grid. Count past 0 to go across, then up, then use Pythagoras."""
    clip = begin(hand)
    unit = 14
    a, corner = (124, 292), (124+12*unit, 292)
    b = (corner[0], 292-16*unit)
    clip.row = {"a": Dot(*a, BLUE, 14, 14), "b": Dot(*b, BLUE, 14, 14),
                "a_": Piece("( − 5, 2 )", a[0]-64, a[1]-2, 22), "b_": Piece("( 7, 18 )", b[0]+60,
                                                                             b[1]+4, 22)}
    clip.pause("How far apart are these points?", 2300)
    go(clip, "Join them, and make a right angle", {
        **line("long", a, b, BLUE, 4), **line("h", a, corner, GREEN, 4), **line("v", corner, b,
                                                                                RUST, 4),
        **square("q", corner, a, b)}, wait=1900, steps=11)
    zero = a[0]+5*unit
    clip.pause("How far is it across, from − 5 to 7?", 2100, ["a_", "b_"])
    go(clip, "5 to get to 0, then 7 more", {"z": Stroke(zero, 284, zero, 300, FOREST, 3),
       "z0": Piece("0", zero, 314, 19), "z5": Piece("5", (a[0]+zero)/2, 314, 22, GREEN),
       "z7": Piece("7", (zero+corner[0])/2, 314, 22, GREEN)}, wait=2400, steps=6)
    clip.row = without(clip.row, "z", "z0")
    clip.pinch({"w": ["z5", "z7"]}, {**without(clip.row, "z5", "z7"), "w": Piece(
        "12", (a[0]+corner[0])/2, 314, 25, GREEN)}, "It's 12 across")
    clip.pause("It's 12 across", 1300)
    go(clip, "2 up to 18 is 16", {"u": Piece("16", corner[0]+24, (b[1]+292)/2, 25, RUST)},
       wait=1700,
       steps=5, hot=["u"])
    row = clip.row
    go(clip, "Now it's Pythagoras", note("p1", "12² + 16²", 148, FOREST, 30), start={}, wait=1800,
       steps=8)
    go(clip, "144 + 256 = 400", note("p2", "= 400", 188, FOREST, 30), wait=1800, steps=5)
    go(clip, "20 × 20 = 400", note("p3", "20² = 400", 228, RUST, 30), wait=2000, steps=5,
       hot=["p3"])
    middle = (a[0]+b[0])/2-32, (a[1]+b[1])/2-14
    go(clip, "So they are 20 apart", {"d": Piece("20", *middle, 30, BLUE)}, wait=1500, steps=8,
       start={"d": row["u"]._replace(x=SIDE, y=228)})
    clip.finish("A quick sketch is all you need", "", ["d"])
    return clip


def stand_here(hand):
    """Stand at the place after from. North goes there, and then you turn."""
    clip = begin(hand)
    light, boat = (92, 272), (350, 192)
    places = {**line("way", light, boat, FOREST, 2.5), "l": Dot(*light, FOREST, 13, 13),
              "b": Dot(*boat, FOREST, 13, 13), "L": Piece("Lighthouse", light[0]-2, light[1]+26,
                                                          21),
              "B": Piece("Boat", boat[0]+4, boat[1]-24, 21)}
    said = clip.line({"s1": "the boat", "s2": "from", "s3": "the lighthouse"}, 300, 80, size=26)
    clip.row = {**places, **said}
    clip.pause("What is the bearing of", 2300)
    clip.pause("Where do you draw north?", 2300)
    clip.pause("Look at the word after from", 2300, ["s2"], [["s3"]])
    here = {"me": Dot(*light, GREEN, 24, 24)}
    go(clip, "So stand at the lighthouse", here, wait=1700, steps=8)
    go(clip, "Draw north there", north("a", light, GREEN, 104), wait=1300, steps=7)
    out = 90-heading(light, boat)
    clip.drive(lambda t: turn("s", light, out, 50, GREEN, t),
               "Turn clockwise until you face the boat", 12)
    clip.pause("Turn clockwise until you face the boat", 2300)
    swapped = clip.line({"s3": "the lighthouse", "s2": "from", "s1": "the boat"}, 300, 80, size=26)
    clip.glide({**places, **swapped}, "What if we swap them?", {"s1": 24, "s3": -24}, steps=12)
    clip.pause("What if we swap them?", 2100, ["s2"], [["s1"]])
    places["B"] = places["B"]._replace(x=boat[0]+70, y=boat[1]+4)
    go(clip, "Now stand at the boat", {"me": Dot(*boat, RUST, 24, 24), "B": places["B"]},
       wait=1500,
       steps=8)
    go(clip, "Draw north there", north("b", boat, RUST, 62), wait=1100, steps=7)
    back = (out+180) % 360
    clip.drive(lambda t: turn("t", boat, back, 34, RUST, t),
               "Turn clockwise until you face the lighthouse", 24)
    clip.pause("Turn clockwise until you face the lighthouse", 2300)
    clip.finish("From tells you where to stand", "", ["s2"], [["s1"]])
    return clip


# ---- Statistics ---------------------------------------------------------------
HOLIDAY = (0, 2), (1, 5), (2, 6), (3, 7)        # Books, and how many pupils read that many


def table_mean(hand):
    """Every pupil gets a tower, so nobody can be missed out of the total."""
    clip = chart_begin(hand, 375)
    step, gap, x, columns = 21, 20, 106, []
    for books, many in HOLIDAY:
        columns.append([x+step*i for i in range(many)])
        x += step*many+gap
    centres = [(places[0]+places[-1])/2 for places in columns]
    row = {}
    for name, title, y, tint, k in (("v", "Books", 74, SKY, 0), ("f", "Pupils", 110, MINT, 1)):
        row.update(card(name+"t", title, 46, y, 80, 32, tint, 18))
        for i, pair in enumerate(HOLIDAY):
            row.update(card("%s%d" % (name, i), str(pair[k]), centres[i], y, 52, 32, tint, 22))
    clip.row = row
    clip.pause("What is the mean number of books?", 2300)
    clip.pause("How many books are there altogether?", 2300)
    foot = 262
    dots, start, n = {}, {}, 0
    for i, places in enumerate(columns):
        for place in places:
            dots["d%d" % n], start["d%d" % n] = Dot(place, foot+16, GREEN, 15, 15), row["f%d" % i]
            n += 1
    go(clip, "One dot for each pupil. That's 20", dots, start=start, wait=2100, steps=12)
    towers = Towers([place for places in columns for place in places], foot, 18, 24)
    begun = 0
    for i, (books, many) in enumerate(HOLIDAY):
        names = []
        for n in range(begun, begun+many):
            names += towers.add(n, books, "b", PEACH)
        begun += many
        said = "%d pupils read %d %s" % (many, books, "book each" if books == 1 else
                                         "books" if not books else "books each")
        go(clip, said, {**towers.row(), "t%d" % i: Piece("%d × %d = %d" % (books, many, books*many)
           if i else "0", centres[i], foot+42, 19, RUST)}, start=dict.fromkeys(names,
                                                                               row["v%d" % i]),
           wait=1700, steps=8 if books else 4, hot=["v%d_" % i, "f%d_" % i])
    clip.pause("That's 7 threes, not just one", 2300, ["t3"])
    total = write("sum", "0 + 5 + 12 + 21 = 38 books", 340, RUST, 25)
    go(clip, "Add up all the books", total, wait=2100, steps=8, hot=["sum"])
    clip.row = {**without(clip.row, "sum"), **write("mean", "38 ÷ 20 = 1.9", 340, RUST, 32)}
    clip.pause("Share 38 books between 20 pupils", 2500, ["mean"])
    level = foot-1.9*24
    go(clip, "If they all read the same, it would be 1.9", {"level": Stroke(
        94, level, 588, level, BLUE, 3, 1, 7)}, wait=2500, steps=8)
    clip.finish("The mean is 1.9 books", "", ["mean"])
    return clip


def starter(example, make, heading_, title, height=345, ink=FOREST):
    return Drawing(example, make, height, "", heading_, title, ink)


STORIES = {
    "how_steep": starter(("y = 5x - 3",), how_steep, "STRAIGHT LINES", "Climb the line"),
    "two_negatives": starter(("x = -7 … -2x",), two_negatives, "SUBSTITUTION",
                             "Look for a pattern"),
    "lost_zero": starter(("x² = 13x",), lost_zero, "QUADRATIC EQUATIONS",
                         "Look for a lost answer"),
    "top_and_bottom": starter(("y = (x + 4)/(x - 6)",), top_and_bottom, "FORMULAE",
                              "Bring the x's together", 300),
    "pick_powers": starter(("2⁴ × 5 … 2² × 5²", "80 and 100"), pick_powers, "FACTORS",
                           "Write out the primes", 390, BLUE),
    "no_bottoms": starter(("2/3 : 4/5", "4/5 : 2/3"), no_bottoms, "RATIO",
                          "Cut the pieces to match",
                          ink=BLUE),
    "two_places": starter(("angle A = 40°, AC = 12 cm and BC = 9 cm",), two_places, "TRIGONOMETRY",
                          "Let BC swing", ink=BLUE),
    "sketch_distance": starter(("(−5, 2) and (7, 18)", "(-5, 2) and (7, 18)"), sketch_distance,
                               "PYTHAGORAS", "Sketch a triangle", ink=BLUE),
    "stand_here": starter(("bearing of the boat from the lighthouse",), stand_here, "BEARINGS",
                          "Stand in the right place", ink=BLUE),
    "table_mean": starter(("3 books … 7 pupils",), table_mean, "AVERAGES",
                          "Build a tower for each pupil",
                          375, BLUE),
}
