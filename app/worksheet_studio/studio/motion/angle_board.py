"""Angles, polygons and bearings, where equal angles are carried and compared.

Role: clean · Part of: worksheet_studio/motion · Pure

An alternate angle makes half a turn on its way and a corresponding one only
slides, so the picture gives the reason. Methods: TEACHING_METHODS.txt.
"""
from math import radians, sin, tan

from studio.card_ink import BLUE, FOREST, GREEN
from studio.card_kit import MINT, PEACH, RUST
from .board import CLEAR, Dot, Drawing, Path, Piece, track
from .figure import (LETTER, SIDE, Angle, arrow, begin, carry, chevron, compact, line, mirrored,
                     mix,
                     note, on, opens, rim, settle, square, tag, tick, wedge)

# ---- Settings (editable) ---------------------------------------------
TALL = 345
LEFT, RIGHT = 24, 372           # Ends of a long line in the figure
TOP, LOW = 120, 236             # A pair of parallel lines
NORTH = 78                      # Length of a north line


def letter(name, p, way, size=LETTER):
    """A letter beside its point. Way is a direction in degrees."""
    x, y = on(p, way, 17)
    return {"at"+name: Piece(name, x, y, size)}


def parallels(top=TOP, low=LOW):
    row = {}
    for name, y in (("top", top), ("low", low)):
        a, b = (LEFT, y), (RIGHT, y)
        row.update(line(name, a, b), **chevron("c"+name, a, b, .1))
    return row


def crossing(angle, y, x, y0):
    """Where a line at this angle through (x, y0) meets the level y."""
    return x + (y0-y)/tan(radians(angle)), y


# ---- Lines and crossings ----------------------------------------------
def one_total(hand):
    clip = begin(hand)
    v, a, b = (190, 232), (LEFT, 232), (RIGHT-14, 232)
    p, q = on(v, 116, 150), on(v, 49, 150)
    clip.row = {**line("flat", a, b), **line("p", v, p), **line("q", v, q)}
    whole = Angle(b, v, a)
    opens(clip, whole, "whole", "", "A straight line is 180°", BLUE, 74, 1900, steps=12)
    clip.row.update(note("n1", "180°", 104, FOREST, 32))
    clip.pause("A straight line is 180°", 1300, ["n1"])
    del clip.row["whole"]
    opens(clip, Angle(p, v, a), "g1", "64°", "64° goes here", GREEN, 60, 1100, 84)
    opens(clip, Angle(b, v, q), "g2", "49°", "and 49° goes here", GREEN, 60, 1100, 84)
    opens(clip, Angle(q, v, p), "x", "x", "x fills the space that is left", RUST, 60, 2100, 82)
    clip.row.update(note("n2", "180° − 64° − 49°", 150, RUST, 25))
    clip.pause("x fills the space that is left", 1900, ["n2"])
    return settle(clip, "x = 67°", 204, "Angles on a straight line add up to 180°",
                  "64 + 67 + 49 = 180")


def across(hand):
    clip = begin(hand)
    v = (190, 186)
    a, b, c, d = (LEFT, 186), (RIGHT-14, 186), on(v, 33, 170), on(v, 213, 170)
    clip.row = {**line("one", a, b), **line("two", d, c)}
    given = Angle(b, v, c)
    clip.row.update(given.draw("given", "33°", GREEN, 60, reach=86))
    clip.pause("Two straight lines cross", 1900)
    big = Angle(c, v, a)
    opens(clip, big, "big", "147°", "33° and this one make a straight line", BLUE, 40, 2100, 66)
    clip.row.update(note("n1", "180° − 33° = 147°", 104, BLUE, 24))
    clip.pause("33° and this one make a straight line", 1500)
    opens(clip, Angle(a, v, d), "x", "x", "So do 147° and x", RUST, 60, 1900, 82)
    clip.row.update(note("n2", "180° − 147° = 33°", 144, RUST, 24))
    clip.pause("They share the same neighbour", 2300, ["n2"], [["big_"]])
    carry(clip, given, "copy", v, 180, "Half a turn puts 33° exactly on x", GREEN, 60, turn=180,
          steps=18)
    return settle(clip, "x = 33°", 200, "Vertically opposite angles are equal")


def families(hand):
    clip = begin(hand)
    p, q = (112, LOW), crossing(31, TOP, 112, LOW)
    ends = on(p, 211, 88), on(q, 31, 84)
    clip.row = {**parallels(), **line("cut", *ends)}
    clip.pause("One line crosses two parallel lines", 2100)
    small, big = Angle((RIGHT, LOW), p, q), Angle(q, p, (LEFT, LOW))
    opens(clip, small, "s1", "31°", "Start with one angle", GREEN, 30, 1300, 54)
    carry(clip, small, "s2", p, 180, "The opposite one is equal", GREEN, 30, "31°", 1300, 54,
          turn=180)
    clip.drive(lambda t: big.draw("b1", "149°", RUST, 24, t, 40), "180° − 31° = 149°", 9)
    carry(clip, big, "b2", p, 211, "180° − 31° = 149°", RUST, 24, "149°", 1700, 40, turn=180)
    clip.row.update(note("n1", "180° − 31°", 150, RUST, 24), **note("n2", "= 149°", 180, RUST, 28))
    clip.pause("Now this crossing is complete", 1700)
    clip.pause("What about the other crossing?", 2300)
    four = {"s1": (0, 31, GREEN, 30), "s2": (180, 31, GREEN, 30), "b1": (31, 149, RUST, 24),
            "b2": (211, 149, RUST, 24)}

    def make(t):
        row = {}
        for name, (first, size, colour, radius) in four.items():
            row.update(wedge("up"+name, mix(p, q, t), first, size, colour, radius))
        return row
    clip.drive(make, "Slide all four along the line", 18)
    for name, (first, size, colour, radius) in four.items():
        clip.row.update(tag("up"+name+"_", "%d°" % size, q, first+size/2,
                            54 if size == 31 else 40, colour))
    clip.pause("They fit, because the lines are parallel", 2500)
    return settle(clip, "x = 31°", 244, "Four of each, in the same places", "31 + 149 = 180")


def inside(hand):
    clip = begin(hand)
    p, q = (118, LOW), crossing(31, TOP, 118, LOW)
    clip.row = {**parallels(), **line("cut", on(p, 211, 88), on(q, 31, 84))}
    given = Angle((LEFT, TOP), q, p)
    clip.row.update(given.draw("given", "31°", GREEN, 40, reach=64))
    x = Angle(q, p, (LEFT, LOW))
    clip.row.update(x.draw("x", "x", RUST, 34, reach=50))
    clip.pause("Both are inside, on the same side", 2300)
    clip.pause("Are they equal?", 2100, ["x_"], [["given_"]])
    carry(clip, given, "copy", p, 0, "Turn 31° round and take it down", GREEN, 46, "31°", 1700,
          70, turn=180)
    clip.pause("Alternate angles are equal", 2100)
    clip.row["low"] = clip.row["low"]._replace(colour=BLUE, width=5)
    clip.pause("Now x and 31° make a straight line", 2500)
    clip.row.update(note("n1", "180° − 31°", 146, RUST, 26))
    clip.pause("So together they are 180°", 1700, ["n1"])
    return settle(clip, "x = 149°", 200, "Co-interior angles add up to 180°", "31 + 149 = 180")


def two_tracks(hand):
    clip = begin(hand)
    row, tracks = parallels(), {}
    for name, angle, x, colour in (("one", 53, 74, GREEN), ("two", 72, 262, RUST)):
        low = (x, LOW)
        high = crossing(angle, TOP, x, LOW)
        tracks[name] = angle, low, high, colour
        row.update(line(name, on(low, angle+180, 46), on(high, angle, 46), colour, 3))
        row.update(Angle((RIGHT+40, LOW), low, high).draw(name+"g", "%d°" % angle, colour, 32,
                                                          reach=54))
        row.update(tag(name+"q", {"one": "x", "two": "y"}[name], high, angle/2, 32, colour, 25))
    clip.row = row
    clip.pause("Two different lines cross the parallels", 2300)
    clip.pause("Are x and y equal?", 2300, ["twoq"], [["oneq"]])
    for name, said in (("one", "Follow the green line"), ("two", "Then follow the orange line")):
        angle, low, high, colour = tracks[name]
        clip.pause(said, 1100)
        del clip.row[name+"q"]
        carry(clip, Angle((RIGHT+40, LOW), low, high), name+"c", high, 0, said, colour, 32,
              "%d°" % angle, 1500, 54)
        clip.row.update(note(name+"n", {"one": "x = 53°", "two": "y = 72°"}[name],
                             {"one": 130, "two": 176}[name], colour, 30))
        clip.pause("Corresponding angles are equal", 1700)
    clip.finish("Match them one crossing line at a time", "", ["twon"], [["onen"]])
    return clip


def sum_first(hand):
    clip = begin(hand)
    p, q = (150, LOW+20), crossing(66, TOP, 150, LOW+20)
    clip.row = {**parallels(TOP, LOW+20), **line("cut", on(p, 246, 40), on(q, 66, 40))}
    low, high = Angle(q, p, (LEFT, LOW+20)), Angle((LEFT, TOP), q, p)
    clip.row.update(low.draw("a", "", RUST, 30), **high.draw("b", "", GREEN, 30))
    clip.row.update(at=Piece("3x + 24", p[0]-66, p[1]-34, 21, RUST),
                    bt=Piece("2x + 6", q[0]-66, q[1]+20, 21, GREEN))
    clip.pause("Are these equal, or do they add to 180°?", 2700)
    clip.pause("Inside, on the same side. They add to 180°", 2500)
    keep, y = dict(clip.row), 92

    def small(left, right):
        return compact(clip.equation(left, right, 480, y+52))
    first = track("w", clip.line({"a": "2x + 6", "b": "+ 3x + 24", "eq": "=", "n": "180"},
                                 460, y, 5, size=19))
    clip.glide({**keep, **first}, "Add them, and make 180",
               start={"w.a": keep["bt"], "w.b": keep["at"]},
               steps=13, hot=["w.b"], cover=[["w.a"]])
    clip.pause("Add them, and make 180", 1700)
    keep2 = {**keep, **{"top"+k[2:]: v for k, v in first.items()}}
    line2 = track("w", small({"x": "5x", "n": "+ 30"}, {"t": "180"}))
    clip.row = keep2
    clip.glide({**keep2, **line2}, "2x + 3x = 5x and 6 + 24 = 30", steps=6)
    clip.pause("2x + 3x = 5x and 6 + 24 = 30", 1900, ["w.x", "w.n"])
    clip.step("Move 30 over",
              {**keep2,
               **track("w", small({"x": "5x"}, {"t": "180", "n": "− 30"}))},
              {"w.n": CLEAR}, ["w.n"], before=800, wait=900)
    clip.close(["w.t", "w.n"], "w.s", {**keep2,
                                       **track("w", small({"x": "5x"}, {"s": "150"}))},
               "180 − 30 = 150", 1100)
    clip.pinch({"w.y": ["w.x"], "w.r": ["w.s"]},
               {**keep2, **track("w", small({"y": "x"}, {"r": "30"}))},
               "150 ÷ 5 = 30")
    clip.pause("x is 30, but that isn't an angle yet", 2100, ["w.r"])
    clip.row.update(bt=Piece("66°", q[0]-56, q[1]+22, 22, GREEN),
                    at=Piece("114°", p[0]-46, p[1]-34, 22, RUST))
    clip.row.update(note("n1", "2 × 30 + 6 = 66", 210, GREEN, 23),
                    **note("n2", "3 × 30 + 24 = 114", 242, RUST, 23))
    clip.finish("Put 30 back in to get both angles", "66 + 114 = 180", ["at"], [["bt"]], 298,
                x=SIDE)
    return clip


# ---- Triangles ---------------------------------------------------------
def share_base(hand):
    clip = begin(hand)
    a, b = (40, 248), (356, 248)
    top = (198, 248 - 158*tan(radians(40)))
    clip.row = {**line("ab", a, b), **line("at", a, top), **line("bt", b, top),
                **tick("t1", a, top),
                **tick("t2", b, top), **Angle(a, top, b).draw("given", "100°", GREEN, 30,
                                                              reach=48)}
    clip.pause("Two sides are the same length", 2100)
    opens(clip, Angle(b, a, top), "x1", "x", "This is x", RUST, 46, 1300, 66)
    foot = (198, 248)
    clip.glide({**clip.row, **line("fold", top, foot, BLUE, 2.5, 7)},
               "Fold the triangle down the middle", steps=7)
    clip.drive(lambda t: {"x2": Path(tuple(mirrored(p, top, foot,
                                                    t) for p in clip.row["x1"].points), RUST, 2, PEACH)},
               "Fold the triangle down the middle", 18)
    clip.pause("The two bottom angles match", 2100)
    clip.row.update(note("n1", "180° − 100° = 80°", 100, FOREST, 24))
    clip.pause("80° is left for the two of them", 2100, ["n1"])
    clip.row.update(note("n2", "80° ÷ 2 = 40°", 140, RUST, 24))
    clip.pause("Share it equally", 1500, ["n2"])
    return settle(clip, "x = 40°", 196, "Equal sides, so equal angles at the bottom",
                  "40 + 40 + 100 = 180")


def outside(hand):
    clip = begin(hand)
    a, y = (30, 262), 262
    # Sides from the sine rule, so that the angles are exactly 43, 66 and 71.
    base = 230
    c = (a[0]+base, y)
    left = base*sin(radians(71))/sin(radians(66))
    top = on(a, 43, left)
    end = (RIGHT, y)
    clip.row = {**line("ac", a, end), **line("at", a, top), **line("ct", c, top)}
    one, two = Angle(c, a, top), Angle(a, top, c)
    clip.row.update(one.draw("g1", "43°", GREEN, 40, reach=64),
                    **two.draw("g2", "66°", GREEN, 32, reach=52))
    clip.pause("x is outside the triangle", 1700)
    x = Angle(end, c, top)
    opens(clip, x, "x", "x", "x is outside the triangle", RUST, 34, 1500)
    opens(clip, Angle(top, c, a), "in", "71°", "Find the one inside first", BLUE, 34, 1700, 52)
    clip.row.update(note("n1", "180° − 43° − 66°", 88, BLUE, 23),
                    **note("n2", "= 71°", 116, BLUE, 25))
    clip.pause("The triangle adds up to 180°", 2100)
    clip.row.update(note("n3", "180° − 71°", 160, RUST, 24))
    clip.pause("So does the straight line", 1900, ["n3"])
    clip.row.update(tag("x_", "109°", c, 40, 84, RUST))
    clip.row.update(note("n4", "x = 109°", 200, RUST, 32))
    clip.pause("x = 109°", 1700, ["n4"])
    clip.pause("Is there a quicker way?", 1900)
    carry(clip, two, "f2", c, 43, "Bring 66° here", GREEN, 60, wait=700)
    carry(clip, one, "f1", c, 0, "and 43° beside it", GREEN, 60, wait=700)
    clip.row.update(note("n5", "43° + 66° = 109°", 262, GREEN, 23))
    clip.finish("The two far angles make it too", "", ["n4"], [["n5"]])
    return clip


# ---- Polygons ----------------------------------------------------------
def hexagon(hand):
    clip = begin(hand)
    o, r, n = (186, 192), 124, 11
    corners = [on(o, 180 + 360*i/n, r) for i in range(n)]
    clip.row = {"poly": Path(tuple(corners), FOREST, 3)}
    clip.pause("11 sides. What do the angles add up to?", 2700)
    clip.row["dot"] = Dot(*corners[0], RUST, 12, 12)
    clip.pause("Start at one corner", 1500)
    count = {"count": Piece("0", SIDE, 120, 46, RUST), "word": Piece("triangles", SIDE, 158, 23)}
    clip.row.update(count)
    for i in range(1, n-1):
        tri = (corners[0], corners[i], corners[i+1])
        clip.row["tri%d" % i] = Path(tri, RUST, 2, MINT if i % 2 else PEACH)
        clip.row["count"] = clip.row["count"]._replace(text=str(i))
        clip.add(clip.show("Join it to every other corner", clip.row), 420)
    clip.pause("9 triangles, 2 fewer than the sides", 2500, ["count"])
    clip.pause("Each triangle adds up to 180°", 2100)
    clip.row.update(note("n1", "9 × 180°", 214, FOREST, 27))
    clip.pause("Each triangle adds up to 180°", 1300, ["n1"])
    return settle(clip, "1620°", 262, "Take 2 from the sides, then times 180°",
                  "( 11 − 2 ) × 180 = 1620")


def regular_turn(hand):
    clip = begin(hand)
    c, r = (180, 182), 118
    clip.row = {**rim("ring", c, 0, 360, r)}
    clip.row["n0"] = Piece("36 equal sides", SIDE, 84, 23)
    clip.pause("Walk round it and you turn 36 times", 2700)
    clip.drive(lambda t: wedge("turn", c, 90, -360*max(t, .01), GREEN, r),
               "Altogether that is one full turn", 20)
    clip.row.update(note("n1", "360°", 122, GREEN, 30))
    clip.pause("Altogether that is one full turn", 1500, cover=[["n1"]])
    cuts = {}
    for i in range(36):
        cuts.update(line("cut%d" % i, c, on(c, 10*i, r), FOREST, 1))
    clip.glide({**clip.row, **cuts}, "Share it between the 36 corners", steps=8)
    clip.row.update(wedge("one", c, 0, 10, RUST, r))
    clip.row["one"] = clip.row["one"]._replace(width=4)
    clip.row.update(note("n2", "360° ÷ 36 = 10°", 162, RUST, 24))
    clip.pause("Each turn is 10°. That is the exterior angle", 2500, ["n2"])
    keep = {k: v for k, v in clip.row.items() if k[0] == "n"}
    v, a, b = (190, 240), (LEFT, 240), (RIGHT, 240)
    up = on(v, 10, 176)
    clip.glide({**keep, **line("flat", a, b), **line("side", v, up, FOREST, 3)},
               "Now look at one corner", steps=6)
    opens(clip, Angle(b, v, up), "ext", "10°", "The exterior angle is the turn", RUST, 120, 1500,
          146)
    opens(clip, Angle(up, v, a), "int", "x", "The interior angle is the rest of the line", GREEN,
          54, 1900, 76)
    clip.row.update(note("n3", "180° − 10°", 208, GREEN, 24))
    clip.pause("The interior angle is the rest of the line", 1300, cover=[["n3"]])
    return settle(clip, "x = 170°", 254, "Exterior first, then interior", "170 + 10 = 180")


def sides_from_inside(hand):
    clip = begin(hand)
    v, a, b = (190, 236), (LEFT, 236), (RIGHT, 236)
    up = on(v, 8, 176)
    clip.row = {**line("flat", a, v), **line("side", v, up, FOREST, 3),
                **Angle(up, v, a).draw("int", "172°", GREEN, 60, reach=84)}
    clip.pause("We know the inside angle", 2100)
    clip.glide({**clip.row, **line("on", v, b, BLUE, 2.5, 7)}, "Carry the side straight on",
               steps=7)
    opens(clip, Angle(b, v, up), "ext", "8°", "How far do you turn here?", RUST, 126, 1900, 148)
    clip.row.update(note("n1", "180° − 172° = 8°", 92, RUST, 24))
    clip.pause("Every corner turns you 8°", 2100, ["n1"])
    c, r = (186, 188), 112
    clip.glide({**{"n1": clip.row["n1"]}, **rim("ring", c, 0, 360, r)},
               "How many turns make 360°?", steps=6)
    clip.pause("How many turns make 360°?", 1900)
    clip.row.update(count=Piece("0", c[0], c[1], 44, RUST))
    for i in range(5, 46, 5):
        clip.row.update(wedge("done", c, 90, -8*i, RUST, r))
        for j in range(i-5, i):
            clip.row.update(line("cut%d" % j, c, on(c, 90-8*j, r), RUST, 1))
        clip.row["count"] = clip.row["count"]._replace(text=str(i))
        clip.add(clip.show("Count them", clip.row, ["count"]), 330)
    clip.row.update(note("n2", "360° ÷ 8° = 45", 140, FOREST, 25))
    clip.pause("45 turns, so 45 corners", 2300, ["count"])
    return settle(clip, "45 sides", 194, "Find the turn first, then share 360°", "45 × 8 = 360",
                  ["count"])


def shared_side(hand):
    clip = begin(hand)
    s, m, low = 100, (156, 150), (156, 250)
    sq = [(m[0]-s, m[1]), m, low, (low[0]-s, low[1])]
    # The pentagon turns 72 degrees at each corner, starting up the shared side.
    pent, d = [low], 90
    for _ in range(4):
        pent.append(on(pent[-1], d, s))
        d -= 72
    top = pent[2]
    clip.row = {"sq": Path(tuple(sq), FOREST, 3), "pent": Path(tuple(pent), FOREST, 3),
                **line("join", sq[0], top, BLUE, 3)}
    clip.pause("Find x, inside the thin triangle", 2300)
    clip.row.update(tag("x_", "x", sq[0], 62, 44, RUST, 24),
                    **line("lead", on(sq[0], 58, 32), on(sq[0], 4.5, 40), RUST, 1.5))
    clip.pause("Look at the corner where they meet", 2100)
    clip.row.update(Angle(sq[0], m, low).draw("g1", "90°", GREEN, 26, reach=42))
    clip.pause("The square has 90°", 1500)
    clip.row.update(Angle(low, m, top).draw("g2", "108°", GREEN, 26, reach=46))
    clip.pause("The pentagon has 108°", 1900)
    clip.row.update(note("n1", "180° − 360° ÷ 5 = 108°", 88, GREEN, 20))
    clip.pause("360° ÷ 5 = 72°, so 180° − 72°", 1900)
    gap = Angle(top, m, sq[0])
    opens(clip, gap, "gap", "162°", "The gap finishes the full turn", RUST, 22, 1700, 52)
    clip.row.update(note("n2", "360° − 90° − 108° = 162°", 122, RUST, 20))
    clip.pause("Everything round a point makes 360°", 2100, ["n2"])
    clip.row.update(tick("t1", sq[0], m, RUST), **tick("t2", m, top, RUST))
    clip.pause("These sides are equal. Both match the shared one", 2700)
    clip.row.update(note("n3", "180° − 162° = 18°", 166, FOREST, 22),
                    **note("n4", "18° ÷ 2 = 9°", 196, RUST, 23))
    clip.pause("So 18° is shared by two equal angles", 2100, ["n4"])
    return settle(clip, "x = 9°", 246, "Find the gap first", "9 + 162 + 9 = 180")


# ---- Join two ideas ----------------------------------------------------
def top_line(hand):
    clip = begin(hand)
    h = 150
    a = (56, TOP+h-20)
    low = a[1]
    span = low-TOP
    top = (a[0]+span/tan(radians(51)), TOP)
    b = (top[0]+span/tan(radians(68)), low)
    clip.row = {**parallels(TOP, low), **line("at", a, top, GREEN, 3),
                **line("bt", b, top, RUST, 3)}
    one, two = Angle(b, a, top), Angle(top, b, a)
    clip.row.update(one.draw("g1", "51°", GREEN, 40, reach=62),
                    **two.draw("g2", "68°", RUST, 34, reach=54))
    clip.pause("We know both angles at the bottom", 2300)
    carry(clip, one, "c1", top, 180, "Alternate angles. 51° goes up to the left", GREEN, 40,
          "51°", 1700, 62, turn=180)
    carry(clip, two, "c2", top, 292, "68° goes up to the right", RUST, 40, "68°", 1700, 62,
          turn=180)
    clip.pause("What is left in the middle?", 2300)
    opens(clip, Angle(a, top, b), "x", "x", "These three make a straight line", FOREST, 40, 1900,
          58)
    clip.row.update(note("n1", "180° − 51° − 68°", 152, FOREST, 24))
    clip.pause("These three make a straight line", 1700, ["n1"])
    return settle(clip, "x = 61°", 206, "So every triangle adds up to 180°", "51 + 61 + 68 = 180")


def bend(hand):
    clip = begin(hand)
    v, top, low = (96, 184), 98, 276
    p = (v[0]+(v[1]-top)/tan(radians(34)), top)
    q = (v[0]+(low-v[1])/tan(radians(39)), low)
    clip.row = {**parallels(top, low), **line("vp", v, p, FOREST, 3),
                **line("vq", v, q, FOREST, 3)}
    one, two = Angle((LEFT, top), p, v), Angle(v, q, (LEFT, low))
    clip.row.update(one.draw("g1", "34°", GREEN, 40, reach=64),
                    **two.draw("g2", "39°", RUST, 40, reach=62))
    whole = Angle(q, v, p)
    clip.row.update(whole.draw("x", "x", BLUE, 30))
    clip.pause("How can we join these up?", 2300)
    clip.glide({**clip.row, **line("mid", (LEFT, v[1]), (RIGHT, v[1]), BLUE, 3, 8),
                **chevron("c3", (LEFT, v[1]), (RIGHT, v[1]), .1, BLUE)},
               "Draw a third parallel line through the bend", steps=10)
    clip.pause("Draw a third parallel line through the bend", 2100)
    del clip.row["x"], clip.row["x_"]
    carry(clip, one, "c1", v, 0, "Alternate angles. 34° comes down", GREEN, 46, "34°", 1700, 70,
          turn=180)
    carry(clip, two, "c2", v, 321, "39° comes up", RUST, 46, "39°", 1700, 70, turn=180)
    clip.row.update(note("n1", "34° + 39°", 152, FOREST, 27))
    clip.pause("Together they fill the bend", 2100, ["c2_"], [["c1_"]])
    return settle(clip, "x = 73°", 206, "Two pairs of alternate angles")


def half_diagonals(hand):
    clip = begin(hand)
    w = 290
    h = w*tan(radians(36))
    a, b, c, d = (44, 88), (44+w, 88), (44+w, 88+h), (44, 88+h)
    o = mix(a, c, .5)
    clip.row = {"rect": Path((a, b, c, d), FOREST, 3), **line("ac", a, c), **line("bd", b, d),
                **letter("A", a, 150), **letter("B", b, 30), **letter("C", c, 330), **letter("D",
                                                                                             d, 210),
                **letter("O", o, 270), **Angle(c, a, b).draw("g1", "36°", GREEN, 46, reach=70)}
    clip.pause("The diagonals meet at O", 2100)
    clip.row["tri"] = Path((a, b, o), GREEN, 3, MINT)
    clip.pause("Look at the top triangle", 1900)
    clip.drive(lambda t: line("oa", a, mix(a, o, max(t, .02)), RUST, 5),
               "OA is half of a diagonal", 8)
    clip.drive(lambda t: line("ob", b, mix(b, o, max(t, .02)), RUST, 5),
               "So is OB, and the diagonals are equal", 8)
    clip.row.update(tick("t1", a, o), **tick("t2", b, o))
    clip.pause("So OA and OB are the same length", 2500)
    clip.row.update(Angle(a, b, d).draw("g2", "36°", GREEN, 46, reach=70))
    clip.pause("Equal sides, so equal angles", 1900, cover=[["g1_"], ["g2_"]])
    opens(clip, Angle(b, o, a), "x", "x", "Now find the last one", RUST, 28, 1500)
    clip.row.update(note("n1", "180° − 36° − 36°", 140, RUST, 23))
    clip.pause("The triangle adds up to 180°", 1700, ["n1"])
    return settle(clip, "x = 108°", 192, "The diagonals cut each other in half",
                  "36 + 36 + 108 = 180")


def equate(hand):
    clip = begin(hand)
    v = (172, 196)
    a, b, c, d = (LEFT, 196), (322, 196), on(v, 69, 120), on(v, 249, 120)
    clip.row = {**line("one", a, b), **line("two", d, c)}
    high, low = Angle(b, v, c), Angle(a, v, d)
    clip.row.update(high.draw("h", "", GREEN, 46), **low.draw("l", "", RUST, 46))
    clip.row.update(ht=Piece("3x + 6", v[0]+88, v[1]-40, 22, GREEN),
                    lt=Piece("4x − 15", v[0]-92, v[1]+42, 22, RUST))
    clip.pause("Are these equal, or do they add to 180°?", 2700)
    carry(clip, high, "copy", v, 180, "Half a turn. They are opposite, so equal", GREEN, 46,
          turn=180, steps=18)
    del clip.row["copy"]
    keep = dict(clip.row)

    def row(left, right):
        return {**keep, **track("w", compact(clip.equation(left, right, 480, 104), .68))}
    first = row({"a": "3x", "b": "+ 6"}, {"c": "4x", "d": "− 15"})
    clip.glide(first,
               "So put = between them", start={"w.a": keep["ht"], "w.b": keep["ht"],
                                               "w.c": keep["lt"],
                                                     "w.d": keep["lt"]}, steps=12)
    clip.pause("So put = between them", 1700)
    clip.step("Two moves at once", row({"b": "6", "d": "+ 15"}, {"c": "4x", "a": "− 3x"}),
              {"w.a": 44, "w.d": -44}, ["w.a", "w.d"], before=1100, wait=1300, steps=12)
    said = "6 + 15 = 21 and 4x − 3x = x"
    clip.pinch({"w.n": ["w.b", "w.d"], "w.x": ["w.c", "w.a"]}, row({"n": "21"}, {"x": "x"}), said)
    clip.pause(said, 1700, ["w.n", "w.x"])
    clip.row.update(note("n1", "3 × 21 + 6 = 69", 170, GREEN, 23),
                    **note("n2", "4 × 21 − 15 = 69", 204, RUST, 23))
    clip.pause("Put 21 back in", 1900, cover=[["n1"]])
    clip.row.update(ht=Piece("69°", v[0]+76, v[1]-42, 23, GREEN),
                    lt=Piece("69°", v[0]-76, v[1]+44, 23, RUST))
    clip.finish("x = 21, and both angles are 69°", "", ["lt"], [["ht"]])
    return clip


# ---- Bearings ----------------------------------------------------------
def north(name, p, colour=FOREST, length=NORTH):
    end = (p[0], p[1]-length)
    return {**arrow("n"+name, p, end, 1, colour, 2.5),
            "N"+name: Piece("N", p[0], end[1]-14, 20, colour)}


def turn(name, p, bearing, radius, colour, t=1):
    """The clockwise turn from north, with an arrow on its end."""
    size = max(1, bearing*t)
    row = rim(name, p, 90, -size, radius, colour, 4)
    tip, way = on(p, 90-size, radius), -size
    for key, side in (("a", 145), ("b", 215)):
        row[name+key] = line("", tip, on(tip, way+side, 10), colour, 3)[""]
    return row


def long_turn(hand):
    clip = begin(hand)
    a = (196, 212)
    b = on(a, 151, 140)
    clip.row = {**north("a", a, length=116), **arrow("ab", a, b, 1, FOREST, 3),
                **letter("A", a, 290), **letter("B", b, 151),
                **Angle((a[0], 0), a, b).draw("given", "61°", GREEN, 50, reach=74)}
    clip.pause("B is 61° to the left of north", 2300)
    clip.pause("Is the bearing 61?", 2100, cover=[["given_"]])
    clip.pause("No. Bearings always turn clockwise", 2300)

    def make(t):
        return {**turn("sweep", a, 299, 84, RUST, t),
                "count": Piece("%03d°" % round(299*t), SIDE, 130, 40, RUST)}
    clip.drive(make, "Start at north and keep turning", 34)
    clip.pause("Stop when you face B", 2100, ["count"])
    clip.row.update(note("n1", "360° − 61° = 299°", 190, FOREST, 24))
    clip.pause("61° more would be a full turn", 2100, ["n1"])
    return settle(clip, "299°", 244, "The bearing of B from A is 299°", "299 + 61 = 360")


def return_trip(hand):
    clip = begin(hand)
    a = (92, 290)
    b = on(a, 31, 226)
    clip.row = {**north("a", a), **line("ab", a, b, FOREST, 3), **letter("A", a, 200),
                **letter("B", b, 160),
                **turn("given", a, 59, 48, GREEN), **tag("g_", "059°", a, 60, 76, GREEN)}
    clip.pause("From A, the bearing of B is 059°", 2300, cover=[["g_"]])
    clip.pause("Now go back. Stand at B", 2100, ["atB"])
    clip.glide({**clip.row, **north("b", b)}, "Draw north here", steps=8)
    clip.pause("Draw north here", 1300)

    def slide(t):
        p = mix(a, b, t)
        return {**arrow("copy", p, on(p, 31, 62), 1, GREEN, 3),
                **rim("copyr", p, 90, -59, 36, GREEN, 4)}
    clip.drive(slide, "Both norths are parallel, so 059° fits here", 16)
    clip.pause("But this way faces away from A", 2500)

    def spin(t):
        return {**arrow("copy", b, on(b, 31-180*t, 62), 1, RUST, 3),
                **turn("back", b, 59+180*t, 48, RUST),
                "count": Piece("%03d°" % round(59+180*t), SIDE, 130, 40, RUST)}
    clip.drive(spin, "Half a turn more, to face A", 24)
    clip.pause("Half a turn more, to face A", 1900, ["count"])
    clip.row.update(note("n1", "059° + 180° = 239°", 190, FOREST, 23))
    clip.pause("Going back adds half a turn", 1900, ["n1"])
    return settle(clip, "239°", 244, "The bearing of A from B is 239°", "59 + 180 = 239")


def journey_corner(hand):
    clip = begin(hand)
    a = (56, 300)
    b = on(a, 38, 168)
    c = on(b, -36, 170)
    clip.row = {**north("a", a, length=70), **line("ab", a, b, FOREST, 3),
                **line("bc", b, c, FOREST, 3), **letter("A", a, 200),
                **letter("B", b, 150), **letter("C", c, 330), **turn("ga", a, 52, 40, GREEN),
                **tag("ga_", "052°", a, 64, 68, GREEN)}
    clip.pause("A to B is 052°", 1900, cover=[["ga_"]])
    clip.row.update(**north("b", b), **turn("gb", b, 126, 42, GREEN),
                    **tag("gb_", "126°", b, 40, 66, GREEN))
    clip.pause("B to C is 126°", 1900, cover=[["gb_"]])
    corner = Angle(a, b, c)
    clip.row.update(corner.draw("x", "x", RUST, 26))
    clip.pause("We want the angle at B", 2100, ["x_"])
    clip.pause("From B, which way is A?", 2300)

    def make(t):
        return turn("back", b, 52+180*t, 86, RUST)
    clip.drive(make, "052° and then half a turn", 24)
    clip.row.update(note("n1", "052° + 180° = 232°", 104, RUST, 22))
    clip.pause("052° and then half a turn", 1900, ["n1"])
    clip.pause("Now both turns start from the same north", 2500)
    clip.row.update(note("n2", "232° − 126° = 106°", 144, FOREST, 22))
    clip.pause("The angle at B is the difference", 2300, ["n2"])
    clip.row.update(tag("x_", "106°", b, corner.first+corner.size/2, 46, RUST))
    return settle(clip, "106°", 196, "Look back from B first", "126 + 106 = 232")


def components(hand):
    clip = begin(hand)
    a, k = (52, 268), 17.5
    b = on(a, 30, 16*k)
    east = (b[0], a[1])
    clip.row = {**north("a", a, length=130), **turn("given", a, 60, 50, GREEN),
                **tag("g_", "060°", a, 62, 76, GREEN)}
    clip.drive(lambda t: arrow("sail", a, b, t, FOREST, 3), "Sail 16 km on 060°", 16)
    clip.row["l16"] = Piece("16 km", mix(a, b, .56)[0]-26, mix(a, b, .56)[1]-22, 22)
    clip.pause("Sail 16 km on 060°", 1700)
    clip.pause("How far east, and how far north?", 2100)
    clip.drive(lambda t: arrow("right", a, east, t, RUST, 4), "All of the east first", 12)
    clip.drive(lambda t: arrow("up", east, b, t, GREEN, 4), "Then all of the north", 9)
    clip.row.update(square("sq", east, a, b), le=Piece("east", mix(a, east, .5)[0], a[1]+20, 22,
                                                       RUST),
                    ln=Piece("north", b[0]+42, mix(east, b, .5)[1], 22, GREEN))
    clip.pause("It is a right-angled triangle", 2100)

    def alternate(t):
        return wedge("top", mix(a, b, t), 30 + 180*t, 60, GREEN, 40)
    clip.drive(alternate, "60° is at the top as well", 16)
    clip.pause("60° is at the top as well", 1900)
    clip.row.update(tag("top_", "60°", b, 240, 58, GREEN, 20))
    clip.row.update(e1=Piece("east = 16 × sin 60°", SIDE, 88, 20, RUST),
                    e2=Piece("= 13.9 km", SIDE, 124, 25, RUST))
    clip.pause("East is opposite 60°, so sin", 2500, ["e2"])
    clip.row.update(o1=Piece("north = 16 × cos 60°", SIDE-2, 270, 20, GREEN),
                    o2=Piece("= 8 km", SIDE, 306, 25, GREEN))
    clip.pause("North is next to 60°, so cos", 2500, cover=[["o2"]])
    clip.finish("13.9 km east and 8.0 km north", "", ["e2"], [["o2"]])
    return clip


def drawing(example, make, title, name="ANGLES"):
    example = example if isinstance(example, tuple) else (example,)
    return Drawing(example, make, TALL, "", name, title, BLUE)


STORIES = {
    "one_total": drawing("49° and 64° … straight line", one_total, "Fill the straight line"),
    "across": drawing("crossing is 33°. Find the opposite", across, "Turn it half way round"),
    "families": drawing("transversal … U1 = 31°", families, "Two families of angles"),
    "inside": drawing("Co-interior angles are x and 31°", inside, "Inside, on the same side"),
    "two_tracks": drawing("base angles 53° and 72°", two_tracks, "One crossing line at a time"),
    "sum_first": drawing(("2x + 6 and 3x + 24", "3x + 24 and 2x + 6"), sum_first,
                         "Which rule comes first?"),
    "share_base": drawing(("apex angle 100°", "apex angle A = 100°"), share_base,
                          "Share what is left"),
    "outside": drawing("remote … 43° and 66°", outside, "Triangle first, then the line"),
    "hexagon": drawing(("sum of the interior angles of a 11-sided polygon", "sum to 1620°"),
                       hexagon,
                       "Count the triangles", "POLYGONS"),
    "regular_turn": drawing(("exterior angle of 10°", "interior angle of 170°"), regular_turn,
                            "Share one full turn", "POLYGONS"),
    "sides_from_inside": drawing(("interior angle of 172°", "exterior angle of 8°"),
                                 sides_from_inside,
                                 "Find the turn first", "POLYGONS"),
    "shared_side": drawing(("square and a regular pentagon", "regular pentagon and a square"),
                           shared_side,
                           "Find the gap first", "POLYGONS"),
    "top_line": drawing("base angles 51° and 68°", top_line, "Bring both angles up"),
    "bend": drawing("bend … 34° and 39°", bend, "Draw a line through the bend"),
    "half_diagonals": drawing("rectangle … angle BAC = 36°", half_diagonals,
                              "Half of each diagonal"),
    "equate": drawing(("3x + 6 and 4x - 15", "4x - 15 and 3x + 6"), equate,
                      "Opposite angles match"),
    "long_turn": drawing("61° west of north", long_turn, "Keep turning clockwise", "BEARINGS"),
    "return_trip": drawing(("bearing of 059° from A", "bearing of B from A is 059°"), return_trip,
                           "Start again at B", "BEARINGS"),
    "journey_corner": drawing("bearing of 052° … bearing of 126°", journey_corner,
                              "Look back from B first",
                              "BEARINGS"),
    "components": drawing("16 km on a bearing of 060°", components, "Split the journey",
                          "BEARINGS"),
}
