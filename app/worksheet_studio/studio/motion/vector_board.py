"""Vectors as journeys, where a dot walks the route before it is written down.

Role: present · Part of: worksheet_studio/motion · Pure

Every point comes from 𝐚 and 𝐛, so a route that is drawn is a route that adds
up. 𝐚 is green and 𝐛 is orange all the way through. Blue is the answer.
"""
from studio.card_ink import BLUE, FOREST, GREEN
from studio.card_kit import RUST
from .board import Board, Dot, Drawing, Piece, between
from .figure import (SIDE, Over, answer, begin, column, heading, line, mix, on, show, vector,
                     working)
from .grid import Grid

# ---- Settings (editable) ---------------------------------------------
TALL = 345
LETTER = 23
WALK = 12               # Samples for one leg of a journey


class Plan:
    """O, 𝐚 and 𝐛 on the board. at(p, q) is where p𝐚 + q𝐛 ends."""

    def __init__(self, o, a, b):
        self.o, self.a, self.b = o, a, b

    def at(self, p, q):
        return tuple(self.o[i] + p*(self.a[i]-self.o[i]) + q*(self.b[i]-self.o[i]) for i in (0, 1))


def spot(name, letter, p, way=(0, -1), reach=19, colour=FOREST):
    """A point with its letter."""
    x, y = p
    return {name: Dot(x, y, colour, 10, 10),
            name+"_": Piece(letter, x+way[0]*reach, y+way[1]*reach, LETTER, colour)}


def walk(clip, route, said, colour=BLUE, wait=0, steps=WALK):
    """A dot goes from place to place and leaves its path behind it."""
    for leg, (a, b) in enumerate(zip(route, route[1:])):
        name = "path%d" % (len([k for k in clip.row if k[:4] == "path" and k[4:].isdigit()]))

        def make(t):
            x, y = mix(a, b, t)
            return {**line(name, a, (x, y), colour, 6), "walker": Dot(x, y, colour, 18, 18)}
        clip.drive(make, said if isinstance(said, str) else said[leg], steps)
        clip.pause(said if isinstance(said, str) else said[leg], wait or 900)


def clean(clip, *also):
    """Take the walker and its path off again."""
    clip.row = {k: v for k, v in clip.row.items()
                if k[:4] != "path" and k != "walker" and k not in also}


# ---- On a grid ---------------------------------------------------------
def squares(hand):
    clip = Board(hand, TALL)
    g = Grid(28, 64, 34, 1, 10, 1, 8, 0, 99, 99)
    g.lay(clip)
    return clip, g


def join(hand):
    clip, g = squares(hand)
    start, a, b = (1, 2), (5, 1), (2, 3)

    def arrow_from(name, p, v, colour):
        q = p[0]+v[0], p[1]+v[1]
        return vector(name, g.at(*p), g.at(*q), colour)
    end = start[0]+a[0], start[1]+a[1]
    clip.row = {**arrow_from("a", start, a, GREEN), **arrow_from("b", start, b, RUST),
                "a_": Piece("𝐚", g.at(4, 2)[0], g.at(4, 2)[1]+2, 25, GREEN),
                "b_": Piece("𝐛", g.at(1.4, 4)[0], g.at(1.4, 4)[1], 25, RUST),
                "ea": Piece("𝐚 =", 418, 96, 27, GREEN), **column("ca", "5", "1", 474, 96, GREEN),
                "eb": Piece("𝐛 =", 418, 168, 27, RUST), **column("cb", "2", "3", 474, 168, RUST)}
    clip.pause("𝐚 is 5 across and 1 up. 𝐛 is 2 across and 3 up", 2700)
    clip.pause("What is one after the other?", 2300)

    def slide(t):
        p = between(start[0], end[0], t), between(start[1], end[1], t)
        return {**arrow_from("b", p, b, RUST),
                "b_": Piece("𝐛", g.at(p[0]+1.4, 0)[0]+between(0, 34, t), g.at(0, p[1]+1.7)[1], 25,
                            RUST)}
    clip.drive(slide, "Slide 𝐛 along, so it starts where 𝐚 finishes", 16)
    clip.pause("It hasn't turned, so it is still 𝐛", 2100)
    walk(clip, [g.at(*start), g.at(*end), g.at(end[0]+2, end[1]+3)],
         ("Go along 𝐚", "then along 𝐛"))
    clean(clip)
    far = end[0]+b[0], end[1]+b[1]
    clip.drive(lambda t: vector("sum", g.at(*start), mix(g.at(*start), g.at(*far), max(t, .05)),
                                BLUE),
               "This goes straight there", 11)
    clip.pause("This goes straight there. It is 𝐚 + 𝐛", 1900)
    clip.pause("5 + 2 = 7", 1900, ["cax", "cbx"])
    clip.pause("1 + 3 = 4", 1900, ["cay", "cby"])
    clip.row.update(es=Piece("𝐚 + 𝐛 =", 424, 256, 27, BLUE),
                    **column("cs", "7", "4", 510, 256, BLUE))
    clip.finish("Add across, and add up", "7 across and 4 up", ["csx", "csy"], y=316, x=SIDE-14)
    return clip


def turn_b(hand):
    clip, g = squares(hand)
    start, a, b = (2, 5), (5, 1), (2, 3)
    end = start[0]+a[0], start[1]+a[1]

    def arrow_from(name, p, q, colour):
        return vector(name, g.at(*p), g.at(*q), colour)
    clip.row = {**arrow_from("a", start, end, GREEN),
                "a_": Piece("𝐚", g.at(4.4, 0)[0], g.at(0, 6.2)[1], 25, GREEN),
                **arrow_from("b", (2, 1), (4, 4), RUST),
                "b_": Piece("𝐛", g.at(2.3, 0)[0], g.at(0, 2.9)[1], 25, RUST),
                "ea": Piece("𝐚 =", 418, 96, 27, GREEN), **column("ca", "5", "1", 474, 96, GREEN),
                "eb": Piece("𝐛 =", 418, 168, 27, RUST), **column("cb", "2", "3", 474, 168, RUST)}
    clip.pause("We want 𝐚 − 𝐛", 1900)
    clip.pause("Taking 𝐛 away is the same as adding − 𝐛", 2500)
    clip.pause("What does − 𝐛 look like?", 2100, ["b_"])
    middle = g.at(3, 2.5)
    p, q = g.at(2, 1), g.at(4, 4)
    size, first = ((q[0]-p[0])**2+(q[1]-p[1])**2)**.5/2, heading(p, q)

    def turn(t):
        d = first + 180*t
        return {**vector("b", on(middle, d+180, size), on(middle, d, size), RUST), "b_": None}
    clip.drive(turn, "Turn it round, to point the other way", 16)
    clip.row.update(b_=Piece("− 𝐛", g.at(1.7, 0)[0], g.at(0, 2.9)[1], 25, RUST),
                    eb=Piece("− 𝐛 =", 408, 168, 27, RUST), **column("cb", "− 2", "− 3", 482, 168,
                                                                    RUST))
    clip.pause("Both of its signs change", 2300, ["cbx", "cby"])

    def slide(t):
        s = between(4, end[0], t), between(4, end[1], t)
        return {**arrow_from("b", s, (s[0]-2, s[1]-3), RUST),
                "b_": Piece("− 𝐛", g.at(s[0]-.1, 0)[0]+between(-60, 6, t), g.at(0, s[1]-1.9)[1],
                            25, RUST)}
    clip.drive(slide, "Start it where 𝐚 finishes", 14)
    clip.pause("Start it where 𝐚 finishes", 1300)
    last = end[0]-2, end[1]-3
    walk(clip, [g.at(*start), g.at(*end), g.at(*last)], ("Along 𝐚", "then along − 𝐛"), steps=10)
    clean(clip)
    clip.drive(lambda t: vector("sum", g.at(*start), mix(g.at(*start), g.at(*last), max(t, .05)),
                                BLUE),
               "Straight there is 𝐚 − 𝐛", 10)
    clip.pause("5 − 2 = 3 and 1 − 3 = − 2", 2500, ["cax", "cbx"], [["cay"], ["cby"]])
    clip.row.update(es=Piece("𝐚 − 𝐛 =", 420, 256, 27, BLUE),
                    **column("cs", "3", "− 2", 512, 256, BLUE))
    clip.finish("3 across and 2 down", "", ["csx", "csy"])
    return clip


# ---- Routes ------------------------------------------------------------
def via_o(hand):
    clip = begin(hand)
    p = Plan((62, 290), (102, 92), (306, 158))
    o, a, b = p.o, p.a, p.b
    clip.row = {**vector("oa", o, a, GREEN), **vector("ob", o, b, RUST),
                "oa_": Piece("3𝐚", 58, 186, 25, GREEN), "ob_": Piece("2𝐛", 200, 254, 25, RUST),
                **spot("O", "O", o, (-1, .3)), **spot("A", "A", a), **spot("B", "B", b, (1, 0))}
    clip.pause("How do we get from A to B?", 2300, cover=[["A_"], ["B_"]])
    clip.row.update(line("ab", a, b, FOREST, 2.5, 6))
    clip.pause("We don't know the way straight across", 2300)
    clip.pause("But we know two roads, and both meet at O", 2300)
    walk(clip, [a, o], "A to O goes against the arrow", wait=1500, steps=14)
    show(clip, "one", ["AO⃗", "= − 3𝐚"], 104, "So it is minus 3𝐚", {1: GREEN}, hot=(1,))
    walk(clip, [o, b], "O to B goes with the arrow", wait=1500, steps=14)
    show(clip, "two", ["OB⃗", "= 2𝐛"], 150, "So it is plus 2𝐛", {1: RUST}, hot=(1,))
    clean(clip, "ab")
    clip.drive(lambda t: vector("ab", a, mix(a, b, max(t, .05)), BLUE),
               "Both together get us there", 10)
    show(clip, "sum", ["AB⃗", "=", "AO⃗", "+", "OB⃗"], 206, "Both together get us there")
    return answer(clip, ["AB⃗", "= − 3𝐚 + 2𝐛"], 262, "Go back to O, then out to B",
                  "B to A is 3𝐚 − 2𝐛")


def ticks(a, b, count, name="tick", skip=()):
    """Marks that cut a line into equal parts."""
    d = heading(a, b) + 90
    row = {}
    for i in range(1, count):
        if i not in skip:
            at = mix(a, b, i/count)
            row.update(line("%s%d" % (name, i), on(at, d, 7), on(at, d+180, 7), FOREST, 2.5))
    return row


def base(p, extra=()):
    """O, A and B, with 𝐚 and 𝐛 drawn."""
    return {**vector("oa", p.o, p.a, GREEN), **vector("ob", p.o, p.b, RUST),
            "oa_": Piece("𝐚", (p.o[0]+p.a[0])/2-22, (p.o[1]+p.a[1])/2, 25, GREEN),
            "ob_": Piece("𝐛", (p.o[0]+p.b[0])/2+14, (p.o[1]+p.b[1])/2+24, 25, RUST),
            **spot("O", "O", p.o, (-1, .3)), **spot("A", "A", p.a), **dict(extra)}


def part(hand):
    clip = begin(hand)
    p = Plan((56, 290), (62, 88), (322, 134))
    a, b, at = p.a, p.b, p.at(2/7, 5/7)
    clip.row = {**base(p), **line("ab", a, b), **spot("B", "B", b, (.6, -.8)),
                **spot("P", "P", at)}
    clip.pause("AP : PB = 5 : 2", 2100)
    clip.pause("How much of AB is AP?", 2300)
    clip.glide({**clip.row, **ticks(a, b, 7)}, "5 + 2 = 7 parts in AB", steps=7)
    clip.pause("5 + 2 = 7 parts in AB", 1700)
    walk(clip, [a, at], "P is 5 of them along", wait=1500, steps=12)
    clean(clip)
    show(clip, "one", ["AP⃗", "=", Over("5", "7"), "AB⃗"], 92, "So AP is 5 out of 7", wait=1900)
    show(clip, "two", ["AB⃗", "= − 𝐚 + 𝐛"], 146, "A to B goes back along 𝐚, then along 𝐛")
    clip.pause("Now start at O. Go to A first", 1900)
    walk(clip, [p.o, a, at], ("Up 𝐚", "then 5 sevenths of the way to B"), steps=11)
    clean(clip)
    clip.drive(lambda t: vector("op", p.o, mix(p.o, at, max(t, .05)), BLUE), "That is OP", 9)
    show(clip, "three", ["OP⃗", "= 𝐚 +", Over("5", "7"), "(𝐛 − 𝐚)"], 200, "That is OP", wait=2300)
    clip.pause("One 𝐚 take away 5 sevenths leaves 2 sevenths", 2500, ["three1"])
    return answer(clip, ["OP⃗", "=", Over("2", "7"), "𝐚 +", Over("5", "7"), "𝐛"], 262,
                  "Go to A first, then along to P",
                  "2/7 + 5/7 = 1", 28)


def past(hand):
    clip = begin(hand)
    p = Plan((56, 290), (62, 88), (246, 119))
    a, b, c = p.a, p.b, p.at(-.4, 1.4)
    clip.row = {**base(p), **line("ab", a, b), **spot("B", "B", b, (.1, -1))}
    clip.row["ob_"] = clip.row["ob_"]._replace(x=(p.o[0]+b[0])/2-14, y=(p.o[1]+b[1])/2-18)
    clip.pause("Go from A to B, and then keep going", 2300)
    clip.glide({**clip.row, **ticks(a, b, 5)}, "AB : BC = 5 : 2, so AB is 5 parts", steps=7)
    clip.pause("AB : BC = 5 : 2, so AB is 5 parts", 2100)
    walk(clip, [b, c], "C is 2 more parts, the same size", wait=1500, steps=12)
    clean(clip)
    clip.row.update(**line("bc", b, c), **spot("C", "C", c, (.7, -.8)), **ticks(b, c, 2, "more"))
    show(clip, "one", ["BC⃗", "=", Over("2", "5"), "AB⃗"], 92,
         "It is 2 fifths of AB, not 2 sevenths", wait=2500)
    show(clip, "two", ["AB⃗", "= 𝐛 − 𝐚"], 146, "AB is − 𝐚 + 𝐛", wait=1900)
    walk(clip, [p.o, b, c], ("From O, go to B first", "then 2 fifths of AB more"), steps=11)
    clean(clip)
    clip.drive(lambda t: vector("oc", p.o, mix(p.o, c, max(t, .05)), BLUE), "That is OC", 9)
    show(clip, "three", ["OC⃗", "= 𝐛 +", Over("2", "5"), "(𝐛 − 𝐚)"], 200, "That is OC", wait=2300)
    clip.pause("One 𝐛 and 2 fifths more makes 7 fifths", 2300, ["three1"])
    return answer(clip, ["OC⃗", "=", Over("7", "5"), "𝐛 −", Over("2", "5"), "𝐚"], 262,
                  "Go to B first, then keep going to C",
                  "7/5 − 2/5 = 1", 28)


# ---- Proof -------------------------------------------------------------
def multiple(hand):
    clip = begin(hand)
    p = Plan((60, 296), (104, 88), (310, 140))
    o, a, b, k = p.o, p.a, p.b, 5/8
    m, n = p.at(k, 0), p.at(0, k)
    clip.row = {**base(p), **spot("B", "B", b, (1, 0)), **spot("M", "M", m, (-1, -.2)),
                **spot("N", "N", n, (.5, .9)),
                **vector("ab", a, b, FOREST), **vector("mn", m, n, BLUE)}
    clip.row["oa_"] = clip.row["oa_"]._replace(x=54, y=232)
    clip.pause("Is MN parallel to AB?", 2300)
    show(clip, "one", ["AB⃗", "= 𝐛 − 𝐚"], 84, "Back along 𝐚, then along 𝐛", wait=2100)
    clip.pause("5 : 3 makes 8 parts, so OM is 5 eighths of 𝐚", 2500, ["M_"])
    clip.pause("and ON is 5 eighths of 𝐛", 1900, ["N_"])
    walk(clip, [m, o, n], ("Back along 5 eighths of 𝐚", "then along 5 eighths of 𝐛"), steps=11)
    clean(clip)
    show(clip, "two", ["MN⃗", "= −", Over("5", "8"), "𝐚 +", Over("5", "8"), "𝐛"], 132,
         "So this is MN", wait=2300)
    show(clip, "three", ["MN⃗", "=", Over("5", "8"), "(𝐛 − 𝐚)"], 197,
         "Take 5 eighths out of both", wait=2300, hot=(3,))
    clip.pause("There is AB again", 1900, ["three3"], [["one1"]])

    def grow(t):
        s = between(k, 1, t)
        return vector("copy", p.at(s, 0), p.at(0, s), BLUE, 5)
    clip.drive(grow, "Stretch it from O. It lands on AB", 15)
    clip.pause("It never turned, so they are parallel", 2100)
    clip.row = {k_: v for k_, v in clip.row.items() if k_[:4] != "copy"}
    return answer(clip, ["MN⃗", "=", Over("5", "8"), "AB⃗"], 268,
                  "A number times AB is parallel to AB", "MN is 5/8 as long as AB")


def shared(hand):
    clip = begin(hand)
    p = Plan((58, 292), (96, 92), (308, 152))
    o, a, b, at = p.o, p.a, p.b, p.at(4/7, 3/7)
    clip.row = {**base(p), **spot("B", "B", b, (1, 0)), **spot("P", "P", at, (.2, -1)),
                **vector("op", o, at, FOREST, 2.5),
                **working(clip, "zero", ["OP⃗", "=", Over("4", "7"), "𝐚 +", Over("3", "7"), "𝐛"],
                          86)}
    clip.pause("Are A, P and B on one straight line?", 2500)
    clip.pause("Start at A, and find both arrows", 2100, ["A_"])
    walk(clip, [a, o, at], ("A to P. Back along 𝐚", "then along OP"), steps=11)
    clean(clip)
    clip.drive(lambda t: vector("ap", a, mix(a, at, max(t, .05)), BLUE), "This is AP", 9)
    show(clip, "one", ["= − 𝐚 +", Over("4", "7"), "𝐚 +", Over("3", "7"), "𝐛"], 138,
         "AP is − 𝐚 and then OP", wait=2500)
    clip.pause("− 1 and 4 sevenths makes − 3 sevenths", 2300, ["one0", "one2"])
    show(clip, "two", ["AP⃗", "=", Over("3", "7"), "(𝐛 − 𝐚)"], 197, "Take 3 sevenths out of both",
         wait=2100, hot=(3,))
    clip.pause("𝐛 − 𝐚 is AB", 1900, ["two3"])

    def lift(t):
        dx, dy = 34*t, 62*t
        return vector("copy", (a[0]+dx, a[1]+dy), (at[0]+dx, at[1]+dy), RUST, 4)
    clip.drive(lift, "This one is parallel to AB as well", 11)
    clip.pause("But it isn't on the same line", 2100)
    clip.drive(lambda t: lift(1-t), "AP starts at A, and so does AB", 9)
    clip.row = {k: v for k, v in clip.row.items() if k[:4] != "copy"}
    clip.drive(lambda t: vector("ab", a, mix(a, b, between(3/7, 1, t)), BLUE, 3.5),
               "Same start and same direction", 11)
    clip.pause("Same start and same direction", 1700, ["A_"])
    return answer(clip, ["AP⃗", "=", Over("3", "7"), "AB⃗"], 268,
                  "Parallel, and they share A. One straight line",
                  "4/7 + 3/7 = 1")


def crossing(hand):
    clip = begin(hand)
    p = Plan((40, 268), (96, 88), (320, 268))
    o, a, b = p.o, p.a, p.b
    m, n, x = p.at(.5, .5), p.at(0, .6), p.at(3/8, 3/8)
    clip.row = {**line("ab", a, b), **line("om", o, m), **line("an", a, n), **base(p),
                **spot("B", "B", b, (0, 1)),
                **spot("M", "M", m, (.6, -.8)), **spot("N", "N", n, (0, 1)), **spot("X", "X", x,
                                                                                    (1.1, .35))}
    clip.row["O_"] = clip.row["O_"]._replace(x=o[0], y=o[1]+20)
    clip.row["ob_"] = clip.row["ob_"]._replace(x=o[0]+90, y=o[1]+22)
    clip.pause("How far along OM is X?", 2300, ["X_"])
    clip.pause("There are two ways to get there", 1900)
    walk(clip, [o, x], "Some of the way along OM. Call it t", wait=1300, steps=13)
    show(clip, "one", ["OX⃗", "=", Over("t", "2"), "𝐚 +", Over("t", "2"), "𝐛"], 86,
         "OM is half of 𝐚 and half of 𝐛", {3: GREEN, 5: RUST}, 2700)
    clean(clip)
    walk(clip, [o, a, x], ("Or go up 𝐚 first", "then some of the way along AN. Call it s"), RUST,
         1100, 12)
    show(clip, "two", ["OX⃗", "= 𝐚 + s (", Over("3", "5"), "𝐛 − 𝐚 )"], 138,
         "A to N is − 𝐚, then 3 fifths of 𝐛", None, 2900)
    clean(clip)
    clip.pause("Both end at X, so they must match", 2300, ["X_"])
    show(clip, "three", [Over("t", "2"), "= 1 − s"], 208, "Match the numbers of 𝐚",
         {0: GREEN, 1: GREEN}, 2500)
    show(clip, "four", [Over("t", "2"), "=", Over("3s", "5")], 266, "Match the numbers of 𝐛",
         {0: RUST, 1: RUST, 2: RUST}, 2500)
    clip.row = {k: v for k, v in clip.row.items() if k[:3] not in ("one", "two")}
    show(clip, "five", ["1 − s =", Over("3s", "5")], 88, "Both are t over 2, so put them equal",
         None, 2500)
    show(clip, "six", ["s =", Over("5", "8"), ",  t =", Over("3", "4")], 144,
         "1 is 8 fifths of s, so s is 5 eighths", None, 2700)
    d = heading(o, m) + 90
    marks = {}
    for i in (1, 2, 3):
        q = mix(o, m, i/4)
        marks.update(line("q%d" % i, on(q, d, 8), on(q, d+180, 8), BLUE, 3))
    clip.glide({**clip.row, **marks}, "X is 3 quarters of the way along OM", steps=7)
    clip.pause("X is 3 quarters of the way along OM", 1700)
    clip.row = {k: v for k, v in clip.row.items() if k[:4] not in ("thre", "four")}
    return answer(clip, ["OX : XM = 3 : 1"], 224, "Two routes to one point have to match",
                  "1 − 5/8 = 3/4 ÷ 2", 27)


def vectors(example, make, title="Walk the route"):
    return Drawing(example, make, TALL, "", "VECTORS", title, BLUE)


STORIES = {
    "join": vectors(("[5, 1] … [2, 3] … 𝐚 + 𝐛",), join, "One after the other"),
    "turn_b": vectors(("[5, 1] … [2, 3] … 𝐚 - 𝐛",), turn_b, "Turn it round"),
    "via_o": vectors(("OA⃗ = 3𝐚 and OB⃗ = 2𝐛",), via_o),
    "part": vectors(("AP : PB = 5 : 2 … OP⃗",), part),
    "past": vectors(("AB : BC = 5 : 2 … OC⃗",), past),
    "multiple": vectors(("OM : MA = 5 : 3 … parallel",), multiple, "Stretch it from O"),
    "shared": vectors(("OP⃗ = 4/7𝐚 + 3/7𝐛",), shared, "Start both at A"),
    "crossing": vectors(("midpoint of AB … ON : NB = 3 : 2",), crossing, "Two ways to X"),
}
