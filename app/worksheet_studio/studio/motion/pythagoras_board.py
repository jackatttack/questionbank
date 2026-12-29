"""Pythagoras told with tiles that move from square to square.

Role: clean · Part of: worksheet_studio/motion · Pure

An area is always made of pieces that can be followed. Nothing is added to a
square or taken from it unless the pupil sees where it went.
"""
from math import cos, pi, sin

from studio.card_ink import BLUE, FOREST, GREEN
from studio.card_kit import MINT, PEACH, RUST
from .board import Dot, Drawing, Path, Piece, Stroke, between
from .figure import SIDE, begin, mirrored, mix, note, square, tick
from .strip import go, without

# ---- Settings (editable) ---------------------------------------------
UNIT = 33               # One tile, 10 cm by 10 cm, on the first story
LONG, SHORT = 61, 60    # The two sides that are known in missing_side


def triangle(name, points, colour=FOREST, tint=""):
    return {name: Path(tuple(points), colour, 3, tint)}


# ---- The rule -----------------------------------------------------------
def squares(hand):
    """9 tiles and 16 tiles make exactly 25, and 25 tiles make a square."""
    clip = begin(hand, 434)
    x0, y0 = 114, 290

    def at(x, y):
        """Tiles across and up from the right angle."""
        return x0 + UNIT*x, y0 - UNIT*y

    def tile(corner, turn):
        """One tile from its bottom left corner, turned about that corner."""
        x, y = corner
        c, s = cos(turn), sin(turn)
        return tuple(at(x+c*u-s*v, y+s*u+c*v) for u, v in ((0, 0), (1, 0), (1, 1), (0, 1)))
    homes = {**{"a%d" % i: ((-3+i % 3, i//3), 0) for i in range(9)},
             **{"b%d" % i: ((i % 4, -4+i//4), 0) for i in range(16)}}
    # The long side goes from (0, 3) to (4, 0), and its square is on the far side.
    lean = (.8, -.6), (.6, .8)
    seats = [(j*lean[0][0]+k*lean[1][0], 3+j*lean[0][1]+k*lean[1][1]) for k in range(5)
             for j in range(5)]
    angle = -.6435011087932844              # The slope of the long side
    names = {"n3": Piece("30", *at(.42, 1.6), 21, GREEN),
             "n4": Piece("40", *at(1.9, .36), 21, RUST),
             "n5": Piece("?", *at(1.55, 1.2), 25)}

    def opening(t):
        """The triangle fills the board first, then makes room for its squares."""
        unit = between(80, UNIT, t)
        left, foot = between(140, x0, t), between(350, y0, t)
        p, q, r = (left, foot), (left+4*unit, foot), (left, foot-3*unit)
        words = {} if 0 < t < 1 else names if t == 1 else {
            "n3": Piece("30", left-28, foot-120, 32, GREEN),
            "n4": Piece("40", left+160, foot+28, 32, RUST),
            "n5": Piece("?", left+185, foot-145, 38)}
        return {**triangle("t", (p, q, r)), **square("r", p, q, r, between(20, 12, t)),
                **{k: words.get(k) for k in names}}
    clip.row = opening(0)
    clip.pause("Two sides are 30 and 40. How long is the third?", 2900)
    clip.drive(opening, "Make some room for squares", 10, wait=900)

    def lay(keys, tint, ink):
        return {k: Path(tile(*homes[k]), ink, 2, tint) for k in keys}
    first, second = [k for k in homes if k[0] == "a"], [k for k in homes if k[0] == "b"]
    go(clip, "Put a square on the 30. Each tile is 10 by 10", {
        **lay(first, MINT, GREEN), **note("a", "30² = 900", 110, GREEN)}, wait=2300, steps=6)
    go(clip, "And a square on the 40", {**lay(second, PEACH, RUST), **note(
        "b", "40² = 1600", 156, RUST)}, wait=2100, steps=6)
    big = (at(0, 3), at(4, 0), at(7, 4), at(3, 7))
    go(clip, "Will they all fit on the long side?", {"big": Path(big, FOREST, 3, "", True, 1, 7)},
       wait=2500, steps=6)

    def fly(keys, seats_, ink, tint):
        def make(t):
            row = {}
            for key, seat in zip(keys, seats_):
                (x, y), _ = homes[key]
                row[key] = Path(tile((between(x, seat[0], t), between(y, seat[1], t)), angle*t),
                                ink, 2, tint)
            return row
        return make
    clip.row = {**without(clip.row, "a?"), **clip.row}
    clip.drive(fly(first, seats[:9], GREEN, MINT), "Move the 9 tiles", 15, wait=1100)
    clip.drive(fly(second, seats[9:], RUST, PEACH), "Move the 16 tiles", 15, wait=1700)
    clip.pause("They fit exactly. 25 tiles, 5 along each side", 2400)
    outside = {"n3": names["n3"]._replace(x=at(-.6, 0)[0], size=26), "n4": names["n4"]._replace(
        y=at(0, -.55)[1], size=26)}
    go(clip, "So the two areas add up to the big one", {**outside, **note(
        "c", "900 + 1600 = 2500", 214)}, wait=2400, steps=6)
    go(clip, "Which number squared is 2500?", {**note("d", "√2500 = 50", 268, RUST, 32),
       "n5": names["n5"]._replace(text="50", x=at(1.25, 0)[0], y=at(0, 1.1)[1], size=28,
                                                            colour=RUST)}, wait=2300, steps=6, hot=["d"])
    clip.finish("The long side is 50 cm", "30² + 40² = 50²", ["d"], y=322, x=SIDE)
    return clip


def missing_side(hand):
    """The big square less the other one leaves a thin strip. It holds 121."""
    clip = begin(hand)
    unit, left, top = 4, 34, 70
    foot = top + unit*LONG
    a, b, c = (590, 128), (590-240, 128), (590-240, 84)
    tri = {**triangle("t", (b, a, c)), **square("r", b, a, c, 9),
           "x": Piece("x", 336, 106, 23, RUST), "n61": Piece("61", 478, 91, 20, GREEN),
           "n60": Piece("60", 470, 147, 20, BLUE)}
    # It is drawn twice as large first, then goes to the corner.
    a2, b2, c2 = (548, 226), (68, 226), (68, 138)
    large = {**triangle("t", (b2, a2, c2)), **square("r", b2, a2, c2, 16),
             "x": Piece("x", 46, 182, 34, RUST), "n61": Piece("61", 320, 156, 32, GREEN),
             "n60": Piece("60", 308, 256, 32, BLUE)}
    clip.row = dict(large)
    clip.pause("Find x. Which side is the longest?", 2700)
    go(clip, "61 is across from the right angle", {"long": Stroke(*c2, *a2, GREEN, 6)}, wait=2100,
       steps=7)
    go(clip, "Make some room for its square", {**tri, "long": Stroke(*c, *a, GREEN, 5)}, wait=500,
       steps=10)
    whole = Path(((left, foot), (left+unit*61, foot), (left+unit*61, top), (left, top)), GREEN, 3,
                 MINT)
    go(clip,
       "So its square is the biggest", {"big": whole, "nb": Piece("61²", left+122, top+122, 34,
                                                                     GREEN)}, wait=2100, steps=6)
    cut = Path(((left, foot), (left+240, foot), (left+240, foot-240), (left, foot-240)), FOREST, 2,
               "")
    go(clip,
       "Take away the square on the 60", {"cut": cut, "nb": Piece("60²", left+120, foot-120, 34,
                                                                     BLUE)}, wait=1900, steps=6)
    # The strip along the top and down the right is one wide: 60, then 1, then 60.
    places = [(left+unit*(i+.5), top+2) for i in range(61)] + [
        (left+unit*60.5, top+unit*(j+.5)) for j in range(1, 61)]
    strip = {"s%d" % i: Dot(x, y, RUST, 4, 4) for i, (x, y) in enumerate(places)}
    clip.row = {**without(clip.row, "big", "cut", "nb"), **strip}
    clip.pause("Only this thin strip is left. It's 1 wide", 2300)
    go(clip, "How much is in it?", note("a", "61² − 60²", 186), wait=1500, steps=5)
    go(clip, "Take the two squares away", note("b", "3721 − 3600 = 121", 220), wait=2300, steps=5)
    size = 17
    block = {"s%d" % i: Dot(66+size*(i % 11), 106+size*(i//11), RUST, 13, 13) for i in range(121)}
    go(clip, "Fold the strip into a square", block, wait=1900, steps=16)
    edge = 66+size*10
    go(clip, "It's 11 by 11", {"k1": Piece("11", 66+size*5, 304, 24, RUST), "k2": Piece(
        "11", edge+28, 106+size*5, 24, RUST)}, wait=2100, steps=5)
    go(clip, "So x is the side of that square", {**note("d", "x = √121 = 11", 270, RUST, 30),
       "x": Piece("11", 332, 106, 22, RUST)}, wait=2200, steps=5, hot=["d"])
    clip.finish("x is 11 cm. It's shorter than 61", "11² + 60² = 61²", ["d"], y=314, x=SIDE)
    return clip


# ---- Find the right angle first --------------------------------------------
def half_isosceles(hand):
    """Fold it down the middle. The base is halved, but the sloping side isn't."""
    clip = begin(hand)
    scale = 3.95
    a, b, c = (150, 66), (150-25*scale, 66+60*scale), (150+25*scale, 66+60*scale)
    m = (150, b[1])
    clip.row = {**triangle("w", (a, b, c), FOREST, MINT), **tick("t1", a, b), **tick("t2", a, c),
                "n1": Piece("65", 76, 168, 27), "n2": Piece("65", 226, 168, 27),
                "n3": Piece("50", 150, m[1]+22, 27)}
    clip.pause("Find the height. Is there a right angle?", 2700)
    clip.row = {**triangle("w", (a, b, c), FOREST, MINT), **without(clip.row, "w")}
    go(clip, "Drop a line straight down from the top", {"h": Stroke(*a, *m, RUST, 4),
       **square("q", m, a, c)}, wait=1900, steps=8)
    clip.row = {**triangle("l", (a, b, m), FOREST, PEACH),
                **triangle("r", (a, m, c), FOREST, MINT),
                **without(clip.row, "w", "n1", "n3", "t1")}

    def fold(t):
        """The left half turns over the line and lands on the right half."""
        return {"l": Path((a, mirrored(b, a, m, t), m), FOREST, 3, PEACH)}
    clip.drive(fold, "Fold the left half over", 15, wait=1500)
    clip.pause("They match, so the base is cut in half", 2200)
    clip.row = without(clip.row, "l")
    half = {"n3": Piece("25", 199, m[1]+22, 27, RUST), "hn": Piece("h", 132, 190, 28, RUST)}
    go(clip, "Half of 50 is 25", half, wait=2200, steps=5, hot=["n3"])
    clip.pause("Is 65 cut in half too?", 2200, ["n2"])
    clip.pause("No. It's still the whole sloping side", 2300, (), [["n2"]])
    go(clip, "65 is the longest side, so subtract", note("a", "h² = 65² − 25²", 118), wait=2300,
       steps=5)
    go(clip, "Work out the squares", note("b", "4225 − 625 = 3600", 160), wait=2300, steps=5)
    go(clip, "Then take the square root", note("d", "h = 60", 214, RUST, 34), wait=1900, steps=5,
       hot=["d"])
    clip.finish("The height is 60 cm", "25² + 60² = 65²", ["d"], y=262, x=SIDE)
    return clip


def across_cuboid(hand):
    """Go along the floor first. That line is the bottom of a second triangle."""
    clip = begin(hand, 400)
    a, b = (50, 356), (178, 356)
    back = (72, -54)
    c, d = (b[0]+back[0], b[1]+back[1]), (a[0]+back[0], a[1]+back[1])

    def up(p):
        return p[0], p[1]-206
    edges = {}
    for i, (p, q) in enumerate(((a, up(a)), (b, up(b)), (d, up(d)), (up(a), up(b)), (up(b), up(c)),
                                (up(c), up(d)), (up(d), up(a)), (a, d), (d, c))):
        edges["e%d" % i] = Stroke(*p, *q, "879F99", 2)
    g = up(c)
    clip.row = {**edges, "ab": Stroke(*a, *b, FOREST, 3), "bc": Stroke(*b, *c, FOREST, 3),
                "cg": Stroke(*c, *g, FOREST, 3), "A": Piece("A", 32, 360, 25), "G": Piece(
                    "G", g[0]+17, g[1]-6, 25), "n20": Piece("20", 114, 377, 23),
                "n15": Piece("15", 230, 340, 23), "n60": Piece("60", 270, 200, 23),
                "ag": Stroke(*a, *g, RUST, 4)}
    clip.pause("How far is it from A straight to G?", 2700)
    clip.pause("It goes across, back and up, all at once", 2200)
    floor = {"f": Path((a, b, c), GREEN, 3, MINT)}
    go(clip, "Start with the floor", {**floor, "ac": Stroke(*a, *c, GREEN, 4)}, wait=2000, steps=7)
    # The floor triangle is lifted out and turned to face you, 20 by 15 to scale.
    flat = (362, 260), (362+20*8.6, 260), (362+20*8.6, 260-15*8.6)

    def lift(t):
        return {"f2": Path(tuple(mix(p, q, t) for p, q in zip((a, b, c), flat)), GREEN, 3, MINT)}
    clip.drive(lift, "Lift it out and look straight at it", 13)
    texts = {"m20": Piece("20", 448, 281, 25), "m15": Piece("15", 556, 196, 25),
             **square("q", flat[1], flat[0], flat[2], 10)}
    go(clip, "It has a right angle, so use Pythagoras", texts, wait=2000, steps=5)
    go(clip, "20² + 15² = 625", {"m25": Piece("25", 424, 180, 29, GREEN), "k25": Piece(
        "25", 178, 310, 23, GREEN)}, wait=2500, steps=6, hot=["m25"])
    wall = {"w": Path((a, c, g), RUST, 3, PEACH)}
    go(clip, "Now stand a triangle on that line", {**wall},
       ["f", "f2", "m20", "m15", "m25", "q1", "q2"],
       wait=2200, steps=8)
    tall = (420, 366), (420+25*2.9, 366), (420+25*2.9, 366-60*2.9)

    def stand(t):
        return {"w2": Path(tuple(mix(p, q, t) for p, q in zip((a, c, g), tall)), RUST, 3, PEACH)}
    clip.drive(stand, "Lift that one out too", 13)
    go(clip, "The floor line is its bottom side", {"o25": Piece("25", 456, 384, 22, GREEN), "o60":
       Piece("60", 514, 280, 24), **square("z", tall[1], tall[0], tall[2],
                                           10)}, wait=2200, steps=5)
    go(clip, "Use Pythagoras again", {"s1": Piece("25² + 60² = 4225", 452, 92, 25)}, wait=2300,
       steps=5)
    go(clip, "Then take the square root", {"s2": Piece("√4225 = 65", 452, 134, 31, RUST), "o65":
       Piece("65", 432, 268, 26, RUST)}, wait=2100, steps=5, hot=["s2"])
    clip.finish("A to G is 65 cm", "20² + 15² + 60² = 65²", ["s2"], y=170, x=452)
    return clip


def shape(example, make, title, heading="PYTHAGORAS", height=345):
    return Drawing(example, make, height, "", heading, title, BLUE)


STORIES = {
    "squares": shape(("30² + 40²", "sides 30, 40 and 50"), squares, "Move the tiles",
                     height=434),
    "missing_side": shape(("61² − 60²", "sides 11, 60 and 61"), missing_side, "Fold up the strip"),
    "half_isosceles": shape(("65² − 25²",), half_isosceles, "Fold it in half"),
    "across_cuboid": shape(("20² + 15² + 60²",), across_cuboid, "Lift out two triangles",
                           height=400),
}
