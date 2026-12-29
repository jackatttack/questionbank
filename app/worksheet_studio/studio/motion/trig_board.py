"""Triangles whose sides and angles change, with the trigonometry beside them.

Role: present · Part of: worksheet_studio/motion · Pure

Every triangle is built from its real lengths and angles, so the numbers can
be read off the picture. Orange is what we want or what is moving, green is
what we know. Method: TEACHING_METHODS.txt.
"""
from math import acos, asin, atan, cos, degrees, radians, sin, tan

from studio.card_ink import BLUE, FOREST, GREEN
from studio.card_kit import MINT, PEACH, RUST
from .board import Drawing, Path, Piece, between
from .figure import (SIDE, Angle, Over, answer, arrow, begin, beside, laid, line, mix, on, rim,
                     show, square, wedge)

# ---- Settings (editable) ---------------------------------------------
TALL = 345
THICK = 5               # A side that has been picked out
COLUMN = SIDE-12        # Middle of the working


def drop(clip, *names):
    """Take pieces away. A star at the end means all that start so."""
    starts = tuple(n[:-1] for n in names if n.endswith("*"))
    clip.row = {k: v for k, v in clip.row.items()
                if k not in names and not (starts and k.startswith(starts))}


def grow(clip, name, a, b, said, colour=BLUE, wait=1500, steps=10, width=THICK):
    """Draw one line from a to b."""
    clip.drive(lambda t: line(name, a, mix(a, b, max(t, .02)), colour, width), said, steps)
    clip.pause(said, wait)


def middle(*points):
    return sum(p[0] for p in points)/len(points), sum(p[1] for p in points)/len(points)


def fill(name, points, tint=MINT, colour=FOREST, width=2.5):
    return {name: Path(tuple(points), colour, width, tint)}


class Right:
    """A right angled triangle. The angle we use is at the far end of the base."""

    def __init__(self, x, y, base, tall):
        self.v, self.e, self.t = (x, y), (x+base, y), (x, y-tall)
        self.centre = middle(self.v, self.e, self.t)

    def drawn(self, angle, reach=62):
        return {**line("base", self.v, self.e), **line("up", self.v, self.t),
                **line("long", self.t, self.e),
                **square("sq", self.v, self.e, self.t), **Angle(self.t, self.e,
                                                                self.v).draw("ang", angle, GREEN,
                                                                             40,
                                                                                         reach=reach)}

    def label(self, name, which, text, colour=FOREST, size=24):
        a, b = {"base": (self.v, self.e), "up": (self.v, self.t), "long": (self.t, self.e)}[which]
        return beside(name, a, b, text, self.centre, colour, size)


# ---- Right angled triangles -------------------------------------------
def inverse_tan(hand):
    """The opposite side grows until the fraction is right, and the angle comes with it."""
    clip = begin(hand)
    x, y, unit = 66, 280, 11

    def triangle(up):
        v, e, t = (x, y), (x+20*unit, y), (x, y-up*unit)
        row = {**line("base", v, e, GREEN, 4), **square("sq", v, e, (x, y-50)),
               **line("up", v, t, RUST, 4),
               **line("long", t, e), **Angle(t, e, v).draw("ang", "", BLUE, 58)}
        return row
    clip.row = {**triangle(13), "n20": Piece("20", x+10*unit, y+20, 25, GREEN),
                "n13": Piece("13", x-24, y-6.5*unit, 25, RUST),
                "th": Piece("θ", *on((x+20*unit, y), 163, 78), 24, BLUE)}
    clip.pause("We know O and A, so use TOA", 2300, ["n13"], [["n20"]])
    show(clip, "one", ["tan θ =", Over("13", "20"), "= 0.65"], 92,
         "tan is opposite over adjacent", {1: RUST}, 2500)
    clip.pause("Which angle has a tan of 0.65?", 2500, ["th"])
    drop(clip, "n13", "th")

    def turn(first, last, said, steps):
        def make(t):
            up = between(first, last, t)
            a = degrees(atan(up/20))
            return {**triangle(max(up, .3)), "deg": Piece("%.0f°" % a, COLUMN, 160, 30, BLUE),
                    "val": Piece("tan = %.2f" % (up/20), COLUMN, 200, 26, RUST)}
        clip.drive(make, said, steps)
    turn(0, 0, "Start with it flat", 1)
    clip.pause("Start with it flat. tan is 0", 1700)
    turn(0, 5, "Open the angle, and tan grows", 11)
    clip.pause("Not big enough yet", 1300)
    turn(5, 20, "Keep going", 16)
    clip.pause("At 45° both sides match, so tan is 1", 2300)
    turn(20, 13, "Too far. Come back to 0.65", 12)
    clip.row["deg"] = clip.row["deg"]._replace(text="33.0°")
    clip.row.update(n13=Piece("13", x-24, y-6.5*unit, 25, RUST))
    clip.pause("There it is", 1500, ["deg", "val"])
    drop(clip, "deg", "val")
    show(clip, "two", ["θ = tan⁻¹(0.65)"], 170, "Inverse tan finds it in one go", None, 2300)
    return answer(clip, ["θ = 33.0°"], 232, "Inverse tan goes back from the ratio to the angle",
                  "13 < 20, so θ < 45°")


def length_under(hand):
    clip = begin(hand)
    base = 262
    shape = Right(62, 282, base, base*tan(radians(37)))
    clip.row = {**shape.drawn("37°"), **shape.label("n19", "up", "19", RUST),
                **shape.label("nx", "long", "x", GREEN)}
    clip.row["n19"] = clip.row["n19"]._replace(x=36)
    clip.pause("19 is opposite, and x is the hypotenuse", 2500, ["n19"], [["nx"]])
    clip.pause("O and H, so use SOH", 1900)
    y, keep = 110, dict(clip.row)
    row = laid(clip, [("s", "sin 37°"), ("eq", "="), ("n", "19", "x", "x")], y)
    clip.glide({**keep, **row}, "sin is opposite over hypotenuse",
               start={"n": keep["n19"], "x": keep["nx"]}, steps=12, hot=["n"])
    clip.pause("sin is opposite over hypotenuse", 1900)
    clip.pause("x is underneath this time", 2100, ["x"])
    row = laid(clip, [("x", "x"), ("by", "×"), ("s", "sin 37°"), ("eq", "="), ("n", "19")], y)
    clip.step("Move x up. It multiplies", {**keep, **row}, {"x": -48}, ["x"], before=900,
              wait=1700, steps=13)
    row = laid(clip, [("x", "x"), ("eq", "="), ("n", "19", "s", "sin 37°")], y)
    clip.step("Move sin 37° over as a division", {**keep, **row}, {"s": -50}, ["s"], before=1300,
              wait=1700, steps=13)
    show(clip, "two", ["= 19 ÷ 0.602"], 186, "sin 37° is about 0.602", None, 1900)
    clip.row["nx"] = clip.row["nx"]._replace(text="31.6", x=clip.row["nx"].x+14,
                                             y=clip.row["nx"].y-7)
    return answer(clip, ["x = 31.6"], 240, "It is longer than 19, as the hypotenuse must be",
                  "to 1 d.p.")


def pass_height(hand):
    """The height belongs to both triangles, so it goes across from one to the other."""
    clip = begin(hand)
    unit, y, foot = 6.4, 280, 150
    top = (foot, y-30*unit)
    a, b = (foot-16*unit, y), (foot+30*tan(radians(32))*unit, y)
    f = (foot, y)

    def halves(gap):
        g, h = gap/2, gap
        l = [(p[0]-g*.3, p[1]) for p in (a, f, top)]
        r = [(p[0]+h, p[1]) for p in (f, b, top)]
        row = {**fill("lt", l, MINT), **fill("rt", r, PEACH), **line("hl", l[1], l[2], RUST, 4),
               **line("hr", r[0], r[2], RUST, 4),
               **square("sl", l[1], l[0], l[2]), **square("sr", r[0], r[1], r[2])}
        row.update(Angle(r[0], r[2], r[1]).draw("ang", "32°", GREEN, 52, reach=88))
        row.update(beside("n34", l[0], l[2], "34", l[1], FOREST, 23),
                   n16=Piece("16", (l[0][0]+l[1][0])/2, y+19, 23),
                   nx=Piece("x", (r[0][0]+r[1][0])/2, y+19, 24, RUST))
        return row
    clip.row = halves(0)
    clip.pause("We know nothing about the lengths on the right", 2500, ["nx"])
    clip.pause("What do both triangles share?", 2300)
    clip.drive(lambda t: halves(62*t), "They share this height", 12)
    clip.pause("They share this height", 1700)
    show(clip, "one", ["h² = 34² − 16²"], 84, "Find it on the left, with Pythagoras", None, 2100)
    show(clip, "two", ["h = √900 = 30"], 126, "1156 − 256 = 900", None, 2100)
    left = (foot-62*.15, y-15*unit)
    clip.row["h1"] = Piece("30", left[0]-20, left[1]+40, 24, RUST)
    clip.pause("Now the left one has a height", 1500, ["h1"])
    clip.glide({**clip.row, "h2": Piece("30", foot+62-20, left[1]+40, 24, RUST)},
               "Pass it across", start={"h2": clip.row["h1"]}, steps=11,
               hot=["h2"])
    clip.pause("Pass it across. It is the same length", 1900, ["h2"])
    show(clip, "three", ["tan 32° =", Over("x", "30")], 184,
         "x is opposite 32°, and 30 is adjacent", None, 2300)
    show(clip, "four", ["x = 30 × tan 32°"], 238, "Move 30 up. It multiplies", None, 1900, 26)
    return answer(clip, ["x = 18.7 cm"], 282, "The answer from one triangle starts the next",
                  "32° < 45°, so x < 30", 29, 324)


def halve_apex(hand):
    clip = begin(hand)
    unit, x, y = 13.2, 172, 292
    half, tall = 17*sin(radians(27))*unit, 17*cos(radians(27))*unit
    top, a, b, f = (x, y-tall), (x-half, y), (x+half, y), (x, y)
    clip.row = {**fill("t", (top, a, b)), **Angle(a, top, b).draw("ang", "54°", GREEN, 42,
                                                                  reach=62),
                **beside("l", a, top, "17", f), **beside("r", b, top, "17", f), "nx": Piece("x",
                                                                                            x, y+19, 25, RUST)}
    clip.pause("There is no right angle to use", 2300)
    clip.pause("Two sides match, so it is the same on both sides", 2500, ["l", "r"])

    def fold(t):
        k = cos(radians(180*t))
        return {**fill("rt", (top, (x+half*k, y), f), PEACH), **line("mid", top, f, RUST, 3, 6)}
    clip.row = {**{k: v for k, v in clip.row.items() if k not in ("t", "ang", "ang_", "r")},
                **fill("lt", (top, a, f)), **fold(0)}
    clip.drive(fold, "Fold it down the middle", 13)
    clip.pause("One half lands exactly on the other", 2100)
    drop(clip, "rt")
    clip.row.update(**line("mid", top, f, RUST, 4), **square("sq", f, a, top),
                    **Angle(a, top, f).draw("ang", "27°", GREEN, 70, reach=100))
    clip.row["nx"] = Piece("half of x", x-half/2, y+19, 22, RUST)
    clip.pause("54 ÷ 2 = 27", 2300, ["ang_"])
    show(clip, "one", ["sin 27° =", Over("half", "17")], 100, "Half the base is opposite 27°",
         None, 2300)
    show(clip, "two", ["half = 17 × sin 27°"], 156, "Move 17 up. It multiplies", None, 1900, 25)
    show(clip, "three", ["half = 7.718"], 196, "Don't round it yet", None, 1700, 25)
    clip.drive(lambda t: fold(1-t), "Open it out again", 12)
    clip.row["nx"] = Piece("x", x, y+19, 25, RUST)
    clip.pause("2 × 7.718 = 15.436", 1900)
    return answer(clip, ["x = 15.4 cm"], 250, "Half the angle gives half the base, so double it",
                  "to 1 d.p.")


def floor_angle(hand):
    """The triangle that matters is lifted out of the box and stood up straight."""
    clip = begin(hand)
    ox, oy, u = 52, 296, 8.6
    # Along the front, back into the page, and up.
    def at(p, q, r):
        return ox + p*u + q*u*.62, oy - q*u*.5 - r*u
    a, c, g, b = at(0, 0, 0), at(16, 12, 0), at(16, 12, 13), at(16, 0, 0)
    edges = [((0, 0, 0), (16, 0, 0)), ((16, 0, 0), (16, 12, 0)), ((16, 12, 0), (0, 12, 0)),
             ((0, 12, 0), (0, 0, 0))]
    row = {}
    for i, (p, q) in enumerate(edges):
        row.update(line("f%d" % i, at(*p), at(*q)))
        row.update(line("t%d" % i, at(p[0], p[1], 13), at(q[0], q[1], 13)))
        row.update(line("u%d" % i, at(*p), at(p[0], p[1], 13)))
    row.update(line("ag", a, g, RUST, 4), A=Piece("A", a[0]-16, a[1]+6, 23),
               G=Piece("G", g[0]+14, g[1]-10, 23),
               C=Piece("C", c[0]+16, c[1]+4, 23), n16=Piece("16", (a[0]+b[0])/2, a[1]+20,
                                                            22), n12=Piece("12", (b[0]+c[0])/2+17,
                                                                           (b[1]+c[1])/2+13, 22),
               n13=Piece("13", g[0]+20, (c[1]+g[1])/2, 22))
    clip.row = row
    clip.pause("Find the angle between AG and the floor", 2500)
    clip.pause("What is straight underneath AG?", 2300)
    floor = tuple(at(*p) for p in ((0, 0, 0), (16, 0, 0), (16, 12, 0), (0, 12, 0)))
    clip.row = {**fill("floor", floor, MINT), **clip.row}
    grow(clip, "ac", a, c, "Its shadow on the floor is AC", GREEN, 1700)
    show(clip, "one", ["AC² = 16² + 12²"], 88, "AC cuts across the floor", None, 2100)
    show(clip, "two", ["AC = √400 = 20"], 128, "256 + 144 = 400", None, 2100)
    # The same triangle, square on. Its corners travel there from the box.
    k = 8.6
    flat = (374, 296), (374+20*k, 296), (374+20*k, 296-13*k)

    def lift(t):
        p = [mix(q, w, t) for q, w in zip((a, c, g), flat)]
        return {**fill("tri", p, PEACH, RUST, 3)}
    clip.drive(lift, "Lift the triangle out, and look at it flat", 16)
    p, q, s = flat
    clip.row.update(**square("sq", q, p, s), **Angle(q, p, s).draw("ang", "", BLUE, 44),
                    th=Piece("θ", p[0]+62, p[1]-15, 23, BLUE),
                    m20=Piece("20", (p[0]+q[0])/2, p[1]+20, 23, GREEN), m13=Piece("13", q[0]+18,
                                                                                  (q[1]+s[1])/2, 23, RUST))
    clip.pause("13 up, and 20 along the floor", 2300, ["m13"], [["m20"]])
    drop(clip, "one*", "two*")
    show(clip, "three", ["tan θ =", Over("13", "20")], 86, "tan is opposite over adjacent", None,
         2100)
    return answer(clip,
                  ["θ = 33.0°"], 146, "The angle with the floor is the angle with its shadow", "", 29)


# ---- Exact values ------------------------------------------------------
def exact(hand):
    clip = begin(hand)
    s, x, y = 200, 160, 282
    top, a, b, f = (x, y-s*sin(radians(60))), (x-s/2, y), (x+s/2, y), (x, y)
    clip.row = {**fill("t", (top, a, b)), **beside("l", a, top, "2", f),
                **beside("r", b, top, "2", f), "n": Piece("2", x, y+20, 24),
                **Angle(b, a, top).draw("p", "60°", GREEN, 34), **Angle(top, b, a).draw("q",
                                                                                        "60°", GREEN, 34)}
    clip.pause("All of its sides are 2, so its angles are 60°", 2500)
    clip.pause("How can we make a right angle?", 2100)

    def halves(gap):
        lt, rt = [(p[0]-gap/2, p[1]) for p in (top, a, f)], [(p[0]+gap/2, p[1]) for p in (top, b,
                                                                                          f)]
        return {**fill("lt", lt), **fill("rt", rt, PEACH)}
    clip.row = halves(0)
    clip.drive(lambda t: halves(44*t), "Cut it in half", 10)
    clip.pause("Cut it in half", 900)
    clip.drive(lambda t: {k: None for k in ("lt",)}, "One half is all we need", 1)
    b2, f2, t2 = (b[0]+22, y), (f[0]+22, y), (top[0]+22, top[1])
    clip.row.update(**square("sq", f2, b2, t2), n1=Piece("1", (b2[0]+f2[0])/2, y+20, 24),
                    **beside("r", b2, t2, "2", f2),
                    **Angle(t2, b2, f2).draw("q", "60°", GREEN, 34), **Angle(f2, t2, b2).draw("w",
                                                                                              "30°", RUST, 46, reach=68))
    clip.pause("The base is halved, and so is the top angle", 2500, ["n1", "w_"])
    clip.row["h"] = Piece("√3", f2[0]-24, y-86, 24, BLUE)
    show(clip, "one", ["2² − 1² = 3"], 84, "Pythagoras. The height is √3", None, 2300)
    clip.pause("Look from 30°. Opposite is 1", 1900, ["w_", "n1"])
    show(clip, "two", ["sin 30° =", Over("1", "2")], 144, "Opposite over hypotenuse", {1: RUST},
         2300)
    clip.pause("Now look from 60°. Opposite is √3", 2100, ["h"], [["q_"]])
    show(clip, "three", ["sin 60° =", Over("√3", "2")], 218, "Opposite over hypotenuse",
         {1: GREEN}, 2300)
    clip.pause("The same triangle, from two corners", 1900)
    clip.finish("Draw this triangle whenever you forget", "√3/2 is about 0.866", y=296, x=COLUMN)
    return clip


def half_square(hand):
    clip = begin(hand)
    s, x, y = 190, 52, 278
    p = (x, y), (x+s, y), (x+s, y-s), (x, y-s)
    clip.row = {**fill("sq0", p), "n1": Piece("1", x+s/2, y+20, 24),
                "n2": Piece("1", x-18, y-s/2, 24)}
    clip.pause("Start with a square with sides of 1", 2100)
    clip.row = {"n1": clip.row["n1"], "n2": clip.row["n2"], **fill("lo", (p[0], p[1], p[3])),
                **fill("hi", (p[1], p[2], p[3]), PEACH)}
    clip.drive(lambda t: fill("hi", [(q[0]+34*t, q[1]-14*t) for q in (p[1], p[2], p[3])], PEACH),
               "Cut it from corner to corner", 10)
    clip.pause("Half of 90° is 45°", 1700)
    drop(clip, "hi")
    clip.row.update(**square("sq", p[0], p[1], p[3]),
                    **Angle(p[3], p[1], p[0]).draw("q", "45°", GREEN, 40, reach=62),
                    **Angle(p[0], p[3], p[1]).draw("w", "45°", GREEN, 40, reach=62))
    clip.pause("Half of 90° is 45°", 1500, cover=[["q_"], ["w_"]])
    clip.row.update(d=Piece("√2", x+s/2+22, y-s/2-18, 26, RUST))
    show(clip, "one", ["1² + 1² = 2"], 78, "Pythagoras. The long side is √2", None, 2300)
    show(clip, "two", ["sin 45° =", Over("1", "√2")], 134, "Opposite over hypotenuse", None, 2100)
    clip.pause("cos 45° is the same, because both sides are 1", 2500, ["n1", "n2"])
    show(clip, "three", [Over("1 × √2", "√2 × √2"), "=", Over("√2", "2")], 204,
         "Times the top and bottom by √2", None, 2700)
    show(clip, "four", ["tan 45° = 1 ÷ 1 = 1"], 262, "Opposite and adjacent match", None, 2100, 25)
    clip.finish("Half a square gives you 45°", "cos 45° is √2/2 as well", y=310, x=COLUMN)
    return clip


def exact_length(hand):
    clip = begin(hand)
    unit = 14.6
    small = (74, 288)

    def triangle(k):
        base, tall = k*unit, k*unit*3**.5
        v, e, t = small, (small[0]+base, small[1]), (small[0], small[1]-tall)
        return v, e, t, {**fill("t", (v, e, t), MINT), **square("sq", v, e, t, min(12, 5+k)),
                         **Angle(t, e, v).draw("ang", "", GREEN, 12+3*k)}
    v, e, t, row = triangle(7)
    clip.row = {**row, "a60": Piece("60°", e[0]+24, e[1]-12, 22, GREEN),
                **beside("n14", e, t, "14", v, RUST, 25), "nx": Piece("x", v[0]-20, 180, 26, RUST)}
    clip.pause("14 is the hypotenuse. x is opposite 60°", 2500, ["n14", "nx"])
    row = laid(clip, [("s", "sin 60°"), ("eq", "="), ("x", "x", "n", "14")], 92)
    keep = dict(clip.row)
    clip.glide({**keep, **row}, "sin is opposite over hypotenuse",
               start={"x": keep["nx"], "n": keep["n14"]}, steps=11, hot=["x", "n"])
    clip.pause("sin is opposite over hypotenuse", 1700)
    row = laid(clip, [("n", "14"), ("by", "×"), ("s", "sin 60°"), ("eq", "="), ("x", "x")], 92)
    clip.step("Move 14 up. It multiplies", {**keep, **row}, {"n": -46}, ["n"], before=900,
              wait=1500, steps=12)
    clip.pause("Now use the triangle we know", 1900, ["s"])
    clip.row.update(**line("k1", (330, 232), (330+34, 232)),
                    **line("k2", (330, 232), (330, 232-59)), **line("k3", (330, 173), (364, 232)),
                    l0=Piece("not to scale", 336, 268, 16), l1=Piece("1", 347, 248,
                                                                     18), l2=Piece("√3", 312, 202,
                                                                                   18), l3=Piece("2", 358,
                                                                                        194, 18))
    show(clip, "two", ["= 14 ×", Over("√3", "2")], 156, "sin 60° is √3 over 2", None, 2500)
    clip.pause("14 ÷ 2 = 7", 1900)
    base = {k: q for k, q in clip.row.items() if k not in ("a60", "n14", "nx")}
    clip.row = base
    clip.drive(lambda u: triangle(between(1, 7, u))[3], "It is that triangle, 7 times as big", 15)
    clip.row.update({"a60": keep["a60"], "n14": keep["n14"]._replace(text="14"),
                     "nx": Piece("7√3", v[0]-30, 180, 25, RUST),
                     "n7": Piece("7", (v[0]+e[0])/2, v[1]+20, 24)})
    clip.pause("1 becomes 7, 2 becomes 14, √3 becomes 7√3", 2700, ["nx"], [["n7"], ["n14"]])
    return answer(clip, ["x = 7√3"], 292, "Leave it as a surd, so it is exact", "", 30)


def turning_radius(hand):
    clip = begin(hand)
    o, r = (56, 284), 196
    arc = rim("arc", o, 0, 90, r)
    axes = {**line("ax", o, (o[0]+r, o[1])), **line("ay", o, (o[0], o[1]-r))}

    def scene(d):
        p = on(o, d, r)
        foot = (p[0], o[1])
        c, s = cos(radians(d)), sin(radians(d))
        ratio = "%.2f" % (s/c) if d < 80 else "%.1f" % (s/c) if d < 89.95 else ""
        row = {**line("rad", o, p, FOREST, 4), **line("cos", o, foot, GREEN, 6),
               **line("sin", foot, p, RUST, 6),
               "w1": Piece("%.0f°" % d, COLUMN, 80, 30), "w2": Piece("cos = %.2f" % c, COLUMN,
                                                                     126, 27, GREEN),
               "w3": Piece("sin = %.2f" % s, COLUMN, 164, 27, RUST), "w4": Piece("tan = "+ratio,
                                                                                 COLUMN, 218, 27, BLUE)}
        if 4 < d < 90:
            row.update(wedge("ang", o, 0, d, BLUE, 34))
        return row
    clip.row = {**arc, **axes, **scene(0)}
    clip.pause("This radius is 1 long", 1900)
    clip.pause("cos is how far across. sin is how far up", 2700, ["w3"], [["w2"]])

    def turn(a, b, said, steps):
        clip.drive(lambda t: scene(between(a, b, t)), said, steps)
    turn(0, 30, "Turn it, and watch both change", 8)
    clip.pause("At 30° sin is a half", 1900, ["w3"])
    turn(30, 60, "Keep going", 7)
    clip.pause("At 60° they have swapped over", 1900, ["w3"], [["w2"]])
    clip.pause("tan is sin ÷ cos", 1900, ["w4"])
    turn(60, 80, "Now watch tan", 7)
    clip.pause("cos is shrinking, so tan is growing", 2300, ["w4"])
    turn(80, 89, "Nearly there", 5)
    clip.pause("1 ÷ 0.02 is already more than 50", 2100, ["w4"])
    turn(89, 90, "All the way up", 2)
    drop(clip, "ang")
    clip.row["w4"] = Piece("tan = 1 ÷ 0", COLUMN, 218, 27, BLUE)
    clip.pause("At 90° cos is 0. Can we divide by 0?", 2500, ["w4"], [["w2"]])
    return answer(clip, ["tan 90° is undefined"], 266, "You can't divide by 0",
                  "tan 0° = 0 ÷ 1 = 0", 26)


# ---- Any triangle ------------------------------------------------------
class Any:
    """A triangle from its base and the two angles on it, or two sides and an angle."""

    def __init__(self, x, y, base, left, side):
        self.a, self.b = (x, y), (x+base, y)
        self.c = on(self.a, left, side)
        self.centre = middle(self.a, self.b, self.c)

    def edge(self, name, ends, colour=FOREST, width=3):
        p, q = (getattr(self, k) for k in ends)
        return line(name, p, q, colour, width)

    def name(self, name, ends, text, colour=FOREST, size=25):
        p, q = (getattr(self, k) for k in ends)
        return beside(name, p, q, text, self.centre, colour, size)


def sine_triangle(base=250, x=44, y=276):
    """42° on the left and 68° on the right, drawn exactly."""
    return Any(x, y, base, 42, base*sin(radians(68))/sin(radians(70)))


def pairs(clip, shape, first, second, waits=1300):
    """An arrow goes from each angle to the side it faces."""
    for name, corner, ends, colour, said in (("p", shape.a, (shape.b, shape.c), GREEN, first),
                                             ("q", shape.b, (shape.a, shape.c), RUST, second)):
        aim = middle(*ends)
        clip.drive(lambda t: arrow(name+"go", mix(corner, aim, .46), aim, max(t, .1), colour, 3),
                   said, 9)
        clip.row.update(line(name+"side", *ends, colour, THICK))
        clip.pause(said, waits)


def opposite_pairs(hand):
    clip = begin(hand)
    s = sine_triangle()
    clip.row = {**s.edge("ab", "ab"), **s.edge("bc", "bc"), **s.edge("ac", "ac"),
                **s.name("p", "bc", "p"), **s.name("q", "ac", "q"),
                **Angle(s.b, s.a, s.c).draw("x", "42°", GREEN, 42, reach=66), **Angle(s.c, s.b,
                                                                                      s.a).draw("y", "68°", RUST, 36, reach=58)}
    clip.pause("Which side goes with 42°?", 2500, cover=[["x_"]])
    pairs(clip, s, "Look straight across from 42°", "Look straight across from 68°", 1700)
    clip.row["p"], clip.row["q"] = clip.row["p"]._replace(colour=GREEN), clip.row["q"]._replace(colour=RUST)
    clip.pause("p goes with 42°, and q goes with 68°", 2300, ["q", "y_"], [["p"], ["x_"]])
    clip.pause("A side never touches its own angle", 2300)
    row = laid(clip, [("tp", "p", "bp", "sin 42°"), ("eq", "="), ("tq", "q", "bq", "sin 68°")],
               156, size=29)
    for n, colour in (("tp", GREEN), ("bp", GREEN), ("tq", RUST), ("bq", RUST)):
        row[n] = row[n]._replace(colour=colour)
    clip.glide({**clip.row, **row}, "Each pair makes one fraction",
               start={"tp": clip.row["p"], "bp": clip.row["x_"], "tq": clip.row["q"],
                                                                       "bq": clip.row["y_"]}, steps=14)
    clip.pause("Each pair makes one fraction", 2300)
    clip.finish("Look across the triangle for each pair", "This is the sine rule", y=232, x=COLUMN)
    return clip


def sine_side(hand):
    clip = begin(hand)
    s = sine_triangle()
    clip.row = {**s.edge("ab", "ab"), **s.edge("bc", "bc"), **s.edge("ac", "ac"),
                **s.name("p", "bc", "11", GREEN), **s.name("q", "ac", "x", RUST),
                **Angle(s.b, s.a, s.c).draw("x", "42°", GREEN, 42, reach=66), **Angle(s.c, s.b,
                                                                                      s.a).draw("y", "68°", RUST, 36, reach=58)}
    clip.pause("Find the opposite pairs first", 2100)
    pairs(clip, s, "11 faces 42°", "x faces 68°")
    clip.pause("We want a side, so put the sides on top", 2300, ["q"])
    y, keep = 104, dict(clip.row)
    row = laid(clip, [("tx", "x", "bx", "sin 68°"), ("eq", "="), ("tn", "11", "bn", "sin 42°")], y)
    clip.glide({**keep, **row}, "Each side goes over its own sine",
               start={"tx": keep["q"], "bx": keep["y_"], "tn": keep["p"], "bn": keep["x_"]},
               steps=13)
    clip.pause("Each side goes over its own sine", 2100)
    row = laid(clip,
               [("tx", "x"), ("eq", "="), ("bx", "sin 68°"), ("by", "×"),
                ("tn", "11", "bn", "sin 42°")], y, size=26, gap=7)
    clip.step("Move sin 68° up. It multiplies", {**keep, **row}, {"bx": -46}, ["bx"], before=1300,
              wait=1900, steps=13)
    show(clip, "two", ["11 × 0.927 ÷ 0.669"], 178, "Put it all in the calculator in one go", None,
         2300, 25)
    clip.row["q"] = clip.row["q"]._replace(text="15.2", x=clip.row["q"].x-14, y=clip.row["q"].y-6)
    return answer(clip, ["x = 15.2 cm"], 236, "The larger angle faces the longer side",
                  "68° > 42°  and  15.2 > 11")


def sine_angle(hand):
    clip = begin(hand)
    big = degrees(asin(9*sin(radians(68))/14))
    unit = 17.4
    base = 14*unit*sin(radians(112-big))/sin(radians(68))
    s = Any(46, 276, base, big, 14*unit)
    clip.row = {**s.edge("ab", "ab"), **s.edge("bc", "bc"), **s.edge("ac", "ac"),
                **s.name("p", "bc", "9", GREEN), **s.name("q", "ac", "14", RUST),
                **Angle(s.b, s.a, s.c).draw("x", "x", GREEN, 42, reach=62), **Angle(s.c, s.b,
                                                                                    s.a).draw("y",
                                                                                              "68°", RUST, 36, reach=58)}
    clip.pause("Find the opposite pairs first", 2100)
    pairs(clip, s, "x faces 9", "68° faces 14")
    clip.pause("We want an angle, so put the sines on top", 2300, cover=[["x_"]])
    y, keep = 104, dict(clip.row)
    row = laid(clip, [("tx", "sin x", "bx", "9"), ("eq", "="), ("tn", "sin 68°", "bn", "14")], y)
    clip.glide({**keep, **row}, "Each sine goes over its own side",
               start={"tx": keep["x_"], "bx": keep["p"], "tn": keep["y_"], "bn": keep["q"]},
               steps=13)
    clip.pause("Each sine goes over its own side", 2100)
    row = laid(clip,
               [("tx", "sin x"), ("eq", "="), ("bx", "9"), ("by", "×"),
                ("tn", "sin 68°", "bn", "14")], y, size=26, gap=7)
    clip.step("Move 9 up. It multiplies", {**keep, **row}, {"bx": -46}, ["bx"], before=1300,
              wait=1900, steps=13)
    show(clip, "two", ["sin x = 0.596"], 178, "9 × 0.927 ÷ 14 is about 0.596", None, 2100)
    clip.row["x_"] = clip.row["x_"]._replace(text="36.6°", size=20, x=clip.row["x_"].x+10)
    return answer(clip, ["x = 36.6°"], 236, "Use inverse sine to get back to the angle",
                  "9 < 14  and  36.6° < 68°")


def cosine_scene(angle, unit=13.6, x=0, y=276, arms=(17, 8)):
    """Two arms that meet at an angle, and the side across from it."""
    base, side = arms[0]*unit, arms[1]*unit
    a = x or 60, y
    b, c = (a[0]+base, y), on(a, angle, side)
    return a, b, c, {**line("b", a, b, GREEN, 4), **line("c", a, c, GREEN, 4),
                     **line("a", b, c, RUST, 4),
                     **wedge("ang", a, 0, angle, BLUE, 34)}


def two_arms(hand):
    """At 90° the rule is Pythagoras. Close the arms and the far side gets shorter."""
    clip = begin(hand)
    x, y, unit = 104, 276, 13

    def names(angle):
        a, b, c, row = cosine_scene(angle, unit, x, y)
        centre = middle(a, b, c)
        row.update(beside("lb", a, b, "b", centre, GREEN),
                   **beside("lc", a, c, "c", centre, GREEN), **beside("la", b, c, "a", centre,
                                                                      RUST))
        row["lA"] = Piece("A", *on(a, angle/2, 52), 23, BLUE)
        return row
    clip.row = names(60)
    clip.pause("A is between the two arms, b and c", 2300, cover=[["lb"], ["lc"]])
    clip.pause("a is across from A", 1900, ["la"])

    def swing(p, q, said, steps):
        clip.drive(lambda t: names(between(p, q, t)), said, steps)
    swing(60, 90, "Open the arms to 90°", 10)
    clip.row.update(square("sq", (x, y), (x+50, y), (x, y-50), 13))
    show(clip, "one", ["a² = b² + c²"], 92, "At 90° this is just Pythagoras", None, 2500)
    drop(clip, "sq*")
    swing(90, 60, "Close them, and a gets shorter", 11)
    clip.pause("So we have to take some away", 2100, ["la"])
    clip.row["swung"] = Piece("− 2bc cos A", COLUMN, 138, 28, RUST)
    clip.pause("This is how much", 2300, ["swung"])
    swing(60, 118, "Open them past 90°, and a gets longer", 14)
    clip.pause("Then cos A is negative, so it adds some on", 2700, ["swung"])
    swing(118, 60, "One rule for all of them", 12)
    drop(clip, "swung", "one*")
    clip.row["rule"] = Piece("a² = b² + c² − 2bc cos A", 300, 92, 32, RUST)
    clip.finish("Two arms, and the angle between them",
                "cos 90° is 0, so then it is just Pythagoras", ["rule"], y=330)
    return clip


def across_side(hand):
    clip = begin(hand)
    a, b, c, row = cosine_scene(60, 14.6, 52, 262)
    centre = middle(a, b, c)
    clip.row = {**row, **beside("n17", a, b, "17", centre, GREEN),
                **beside("n8", a, c, "8", centre, GREEN), **beside("nx", b, c, "x", centre, RUST),
                "n60": Piece("60°", *on(a, 26, 56), 22, BLUE)}
    clip.pause("x is across from 60°", 2300, ["nx"], [["n60"]])
    keep, y = dict(clip.row), 92
    row = laid(clip, [("sq", "x²"), ("eq", "="), ("p", "17²"), ("plus", "+"), ("q", "8²")], y)
    # The left side waits, because this is only half of the rule.
    first = {n: p for n, p in row.items() if n not in ("sq", "eq")}
    clip.glide({**keep, **first}, "Square both arms and add",
               start={"p": keep["n17"], "q": keep["n8"]}, steps=12, hot=["p", "q"])
    clip.pause("289 + 64 = 353", 2100, ["p", "q"])
    row2 = laid(clip,
                [("m", "− 2 ×"), ("p2", "17"), ("t1", "×"), ("q2", "8"), ("t2", "×"),
                 ("co", "cos 60°")], y+48, size=24, gap=6)
    clip.glide({**clip.row, **row2, "sq": row["sq"], "eq": row["eq"]},
               "Then take away 2 × both arms × cos 60°", start={
                   "p2": keep["n17"], "q2": keep["n8"], "co": keep["n60"], "sq": keep["nx"]},
               steps=12, hot=["p2", "q2", "co"])
    clip.pause("2 × 17 × 8 = 272 and 272 × 0.5 = 136", 2700, ["p2", "q2", "co"])
    show(clip, "three", ["x² = 353 − 136"], 186, "Work out both parts before you take away", None,
         2100)
    show(clip, "four", ["x² = 217"], 224, "353 − 136 = 217", None, 1900)
    clip.pause("217 is the square. Don't stop here", 2300, ["four0"])
    clip.row["nx"] = clip.row["nx"]._replace(text="14.7", x=clip.row["nx"].x+8)
    return answer(clip, ["x = √217 = 14.7"], 274, "Remember the square root", "9 < 14.7 < 25", 28)


def across_angle(hand):
    clip = begin(hand)
    big = degrees(acos((17**2+8**2-22**2)/(2*17*8)))
    a, b, c, row = cosine_scene(big, 13.4, 100, 262)
    centre = middle(a, b, c)
    clip.row = {**row, **beside("n17", a, b, "17", centre, GREEN),
                **beside("n8", a, c, "8", centre, GREEN), **beside("n22", b, c, "22", centre,
                                                                   RUST),
                "nx": Piece("x", *on(a, big/2, 52), 24, BLUE)}
    clip.pause("We know all three sides", 2100)
    clip.drive(lambda t: arrow("go", mix(a, middle(b, c), .3), middle(b, c), max(t, .1), RUST, 3),
               "22 is across from x", 9)
    clip.pause("22 is across from x", 1700, ["n22"])
    drop(clip, "go*")
    keep, y = dict(clip.row), 104
    row = laid(clip,
               [("co", "cos x"), ("eq", "="), ("top", "17² + 8² − 22²", "low",
                                               "2 × 17 × 8")], y, size=26)
    clip.glide({**keep, **row}, "Add the arms squared. Take away 22²",
               start={"co": keep["nx"], "top": keep["n22"], "low": keep["n17"]}, steps=12)
    clip.pause("Add the arms squared. Take away 22²", 2700, ["top"], [["low"]])
    clip.pause("289 + 64 − 484 = − 131", 2300, ["top"])
    clip.pause("2 × 17 × 8 = 272", 1900, ["low"])
    show(clip, "two", ["cos x =", Over("− 131", "272")], 176, "The top is negative", {1: RUST},
         2300)
    clip.row.update(line("ghost", a, on(a, 90, 8*13.4), BLUE, 2, 6))
    clip.pause("A negative cos means more than 90°", 2700)
    clip.row["nx"] = Piece("118.8°", clip.row["nx"].x+16, clip.row["nx"].y+4, 19, BLUE)
    drop(clip, "ghost")
    return answer(clip, ["x = 118.8°"], 244, "Take away the square of the side across",
                  "to 1 d.p.")


# ---- Area --------------------------------------------------------------
def vee_height(hand):
    clip = begin(hand)
    unit, x, y = 15.2, 46, 262
    base, side = 17*unit, 8*unit
    a, b, c = (x, y), (x+base, y), on((x, y), 60, side)
    f = c[0], y
    clip.row = {**fill("t", (a, b, c)), **beside("n8", a, c, "8", b),
                "n17": Piece("17", x+base/2+20, y+20, 25), **Angle(b, a, c).draw("ang", "60°",
                                                                                 GREEN, 20, reach=38)}
    clip.pause("8 leans over, so it isn't the height", 2500, ["n8"])
    clip.drive(lambda t: line("h", c, mix(c, f, max(t, .02)), RUST, 4),
               "Drop straight down from the top", 10)
    clip.row.update(**square("sq", f, b, c), nh=Piece("h", f[0]+15, y-42, 25, RUST))
    clip.pause("This is the height", 1700, ["nh"])
    clip.glide({**clip.row, **fill("small", (a, f, c), PEACH, RUST, 3)},
               "Use this small triangle to find it", steps=5)
    clip.row = {"t": clip.row["t"], "small": clip.row["small"],
                **{k: v for k, v in clip.row.items() if k not in ("t", "small")}}
    clip.pause("8 is its hypotenuse, and h is opposite 60°", 2500, ["n8", "nh"])
    show(clip, "one", ["h = 8 × sin 60°"], 88, "sin 60° is h over 8", {0: RUST}, 2300)
    drop(clip, "small")
    # The box round the triangle is exactly twice as big.
    d, e = (a[0], c[1]), (b[0], c[1])
    clip.glide({**clip.row,
                **{k: v for i, (p, q) in enumerate(((a, d), (d, e), (e, b))) for k,
                   v in line("box%d" % i, p, q, BLUE, 2, 6).items()}},
               "The box round it is 17 by h", steps=8)
    clip.pause("The triangle is half of that box", 2300)
    show(clip, "two", [Over("1", "2"), "× 17 × 8 × sin 60°"], 146, "Half of 17 × the height",
         None, 2700, 26)
    clip.pause("Two sides, and the angle between them", 2300, ["two1"])
    drop(clip, "box*")
    return answer(clip, ["58.9 cm²"], 214, "Half × side × side × sin of the angle between",
                  "less than half of 17 × 8")


def twin_heights(hand):
    clip = begin(hand, 345)
    unit, x, y = 11.4, 140, 262
    base, side = 17*unit, 8*unit

    def scene(d):
        a, b, c = (x, y), (x+base, y), on((x, y), d, side)
        s = sin(radians(d))
        row = {**fill("t", (a, b, c)), **line("arm", a, c, GREEN, 5),
               **line("h", c, (c[0], y), RUST, 4), **wedge("ang", a, 0, d, BLUE, 28),
               "deg": Piece("%.0f°" % d, COLUMN, 88, 30,
                            BLUE), "hh": Piece("height = %.1f" % (8*s), COLUMN, 130, 26, RUST)}
        if d > 90:
            row.update(line("out", (c[0], y), a, FOREST, 2, 6))
        else:
            row["out"] = None
        return row
    clip.row = {k: v for k, v in scene(30).items() if v}
    clip.row.update(n17=Piece("17", x+base/2+10, y+20, 24),
                    track=rim("track", (x, y), 0, 180, side, FOREST,
                              1.5)["track"]._replace(dash=4))
    clip.pause("17 and 8, with 30° between them", 2300, ["deg"])
    clip.pause("How high is the top? 8 × 0.5 = 4", 2300, ["hh"])

    def swing(p, q, said, steps):
        clip.drive(lambda t: scene(between(p, q, t)), said, steps)
    swing(30, 90, "Open the angle, and it gets taller", 13)
    clip.pause("It is tallest at 90°", 1900, ["hh"])
    swing(90, 150, "Keep going, and it comes down again", 13)
    clip.pause("At 150° the height is 4 again", 2300, ["hh"])
    level = 4*unit
    clip.row.update(line("level", (x-side-14, y-level), (x+side+14, y-level), RUST, 2, 6))
    top = on((x, y), 30, side)
    clip.row.update(line("twin", (x, y), top, GREEN, 3, 6),
                    **line("twinh", top, (top[0], y), RUST, 3, 6))
    clip.pause("The two tops are level", 2300)
    clip.pause("The base is still 17, so the area is the same", 2500, ["n17"])
    show(clip, "one", ["sin 30° = sin 150°"], 186, "That is why their sines match", None, 2300, 26)
    return answer(clip, ["34 cm² each"], 244, "Same base and same height, so the same area",
                  "17 × 4 ÷ 2 = 34")


def keep_half(hand):
    clip = begin(hand)
    unit, x, y = 13.6, 44, 236
    base = 17*unit

    def scene(side):
        a, b, c = (x, y), (x+base, y), on((x, y), 30, side*unit)
        return {**fill("t", (a, b, c)), **line("arm", a, c, RUST, 5),
                **Angle(b, a, c).draw("ang", "30°", GREEN, 44, reach=68),
                "area": Piece("area = %.1f" % (4.25*side), COLUMN, 88, 28,
                              GREEN), "nx": Piece("x", *on((x, y), 30+18, side*unit/2+8), 25,
                                                  RUST)}
    clip.row = {**scene(3), "n17": Piece("17", x+base/2, y+20, 25)}
    clip.pause("The area has to be 34. How long is x?", 2500, ["nx"])
    clip.drive(lambda t: scene(between(3, 8, t)), "Make x longer until the area is 34", 15)
    clip.pause("There is a length that works", 1900, cover=[["area"]])
    show(clip, "one", [Over("1", "2"), "× 17 × x × sin 30°"], 142,
         "The area rule says this makes 34", None, 2500, 26)
    clip.pause("Put the numbers together. Keep the half", 2300, ["one0t", "one0b"])
    show(clip, "two", ["0.5 × 17 × 0.5 = 4.25"], 196, "That is everything except x", None, 2300,
         25)
    keep = {k: v for k, v in clip.row.items() if k[:3] not in ("one", "two")}
    row = laid(clip, [("k", "4.25"), ("x", "x"), ("eq", "="), ("n", "34")], 166, gap=8)
    clip.glide({**keep, **row}, "So 4.25 lots of x make 34", steps=8)
    clip.pause("So 4.25 lots of x make 34", 1700, ["k"])
    row = laid(clip, [("x", "x"), ("eq", "="), ("n", "34", "k", "4.25")], 166)
    clip.step("Move 4.25 over as a division", {**keep, **row}, {"k": -50}, ["k"], before=900,
              wait=1700, steps=13)
    clip.row["nx"] = clip.row["nx"]._replace(text="8")
    return answer(clip, ["x = 8 cm"], 240, "Don't lose the half on the way",
                  "17 × 8 × 0.5 ÷ 2 = 34")


def trig(example, make, heading="TRIGONOMETRY", title="Watch the triangle"):
    return Drawing(example, make, TALL, "", heading, title, BLUE)


STORIES = {
    "inverse_tan": trig(("tan(θ) = 13/20", "tan(θ) = 0.65"), inverse_tan,
                        title="Watch the angle open"),
    "length_under": trig(("sin(37°) = 19/x",), length_under, title="Two moves"),
    "pass_height": trig(("h² = 34² − 16²",), pass_height, title="Pass it across"),
    "halve_apex": trig(("17 × sin(27°)",), halve_apex, title="Fold it in half"),
    "floor_angle": trig(("tan(CAG) = 13/20",), floor_angle, title="Lift out the triangle"),
    "exact": trig(("sin(30°)", "sin(60°)", "sin(θ) = 1/2", "sin(θ) = √3/2"), exact,
                  "EXACT VALUES", "Cut it in half"),
    "half_square": trig(("sin(45°)", "cos(45°)", "tan(45°)", "denominator of 1/√2"), half_square,
                        "EXACT VALUES", "Cut a square"),
    "exact_length": trig(("equilateral triangle has sides of 14 cm",), exact_length,
                         "EXACT VALUES", "Grow the triangle"),
    "turning_radius": trig(("tan(90°)",), turning_radius, "EXACT VALUES", "Turn the radius"),
    "opposite_pairs": trig(("p/sin(42°) = q/sin(68°)",), opposite_pairs, "THE SINE RULE",
                           "Look straight across"),
    "sine_side": trig(("x/sin(68°) = 11/sin(42°)",), sine_side, "THE SINE RULE", "Sides on top"),
    "sine_angle": trig(("sin(x)/9 = sin(68°)/14",), sine_angle, "THE SINE RULE", "Sines on top"),
    "two_arms": trig(("Write a formula for a²",), two_arms, "THE COSINE RULE",
                     "Open and close the arms"),
    "across_side": trig(("17² + 8² − 2 × 17 × 8 × cos(60°)",), across_side, "THE COSINE RULE",
                        "Watch the numbers"),
    "across_angle": trig(("(17² + 8² − 22²)/(2 × 17 × 8)",), across_angle, "THE COSINE RULE",
                         "Look across from x"),
    "vee_height": trig(("17 × 8 × sin(60°)",), vee_height, "AREA OF A TRIANGLE",
                       "Find the height"),
    "twin_heights": trig(("17 × 8 × sin(30°)",), twin_heights, "AREA OF A TRIANGLE",
                         "Swing the arm"),
    "keep_half": trig(("34 = ½ × 17 × x",), keep_half, "AREA OF A TRIANGLE", "Watch it grow"),
}
