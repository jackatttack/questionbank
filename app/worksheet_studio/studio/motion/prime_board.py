"""Numbers that split into primes, and primes that are shared.

Role: clean · Part of: worksheet_studio/motion · Pure

A factor tree only ever splits a number into two that multiply to make it. The
primes at its ends keep their names, so each one can be followed into the Venn.
"""
from math import cos, pi, sin

from studio.card_ink import BLUE, FOREST, GREEN, PAPER
from studio.card_kit import MINT, PEACH, RUST
from .board import Dot, Drawing, Path, Piece, Stroke
from .figure import begin, rim
from .strip import go, without, write

# ---- Settings (editable) ---------------------------------------------
BALL, SMALL = 52, 40    # Across one prime, on a tree and in the circles
TREES = {               # Each number, and the two that it splits into
    "l": (36, (150, 88)), "ll": (4, (77, 170)), "lr": (9, (223, 170)),
    "lll": (2, (42, 258)), "llr": (2, (112, 258)), "lrl": (3, (188, 258)), "lrr": (3, (258, 258)),
    "r": (90, (450, 88)), "rl": (6, (377, 170)), "rr": (15, (523, 170)),
    "rll": (2, (342, 258)), "rlr": (3, (412, 258)), "rrl": (3, (488, 258)), "rrr": (5, (558, 258))}
PAIRS = ("lll", "rll"), ("lrl", "rlr"), ("lrr", "rrl")


def prime(name, value, x, y, colour, size=BALL):
    """A prime is a full circle, because it can't be split again."""
    return {"c."+name: Dot(x, y, colour, size, size), "c."+name+"_": Piece(
        str(value), x, y, round(size*.62), PAPER)}


def split(clip, name, caption, wait=1300, steps=7):
    """The number opens into the two under it. They come out of their parent."""
    value, (x, y) = TREES[name]
    new, start = {}, {}
    for side in "lr":
        child = name+side
        number, (p, q) = TREES[child]
        last = child+"l" not in TREES
        new["b."+child] = Stroke(x+(p-x)*.25, y+(q-y)*.25+8, p-(p-x)*.12,
                                 q-(BALL/2+2 if last else 23),
                                 FOREST, 3)
        if last:
            ball = prime(child, number, p, q, GREEN if name[0] == "l" else RUST)
            new.update(ball)
            start.update({k: clip.row["n."+name] for k in ball})
        else:
            new["n."+child] = Piece(str(number), p, q, 40)
            start["n."+child] = clip.row["n."+name]
    go(clip, caption, new, start=start, wait=wait, steps=steps)


def around(centre, radius, first, last, count=20):
    return [(centre[0]+radius*cos(first+(last-first)*i/count), centre[1]-radius*sin(
        first+(last-first)*i/count)) for i in range(count+1)]


def hcf(hand):
    """Two trees grow. Their primes drop into a Venn, and shared ones go in once."""
    clip = begin(hand, 400)
    clip.row = {"n.l": Piece("36", 150, 88, 52, GREEN), "n.r": Piece("90", 450, 88, 52, RUST)}
    clip.pause("Find the HCF and LCM of 36 and 90", 2100)
    split(clip, "l", "36 is 4 × 9", 1000)
    split(clip, "ll", "Split 4 again. 2 is prime, so stop", 1300)
    split(clip, "lr", "9 is 3 × 3", 900, 6)
    split(clip, "r", "90 is 6 × 15", 900, 6)
    split(clip, "rl", "Keep going until they're all prime", 500, 6)
    split(clip, "rr", "Keep going until they're all prime", 1200, 6)
    go(clip, "Each number is its primes multiplied", {
        "pl": Piece("2 × 2 × 3 × 3 = 36", 150, 326, 27, GREEN),
        "pr": Piece("2 × 3 × 3 × 5 = 90", 450, 326, 27, RUST)}, wait=2100, steps=5)
    # The two circles overlap. A prime that both numbers have goes in the overlap.
    r, one, two = 122, (222, 232), (378, 232)
    rings = {"v1": rim("v", one, 90, 360, r, GREEN, 4)["v"],
             "v2": rim("v", two, 90, 360, r, RUST, 4)["v"]}
    spots = {"llr": (160, 232), "rrr": (440, 232)}
    middle = (300, 172), (300, 232), (300, 292)
    balls = {k: v for k, v in clip.row.items() if k.startswith("c.")}
    heads = {"n.l": Piece("36", 112, 124, 32, GREEN), "n.r": Piece("90", 488, 124, 32, RUST)}
    clip.row = without(clip.row, "b.*", "n.l?", "pl", "pr", "n.ll", "n.lr", "n.rl", "n.rr")
    lined = {}
    for k, (name,
            x) in enumerate((("lll", 40), ("llr", 86), ("lrl", 132), ("lrr", 178), ("rll", 422), (
            "rlr", 468), ("rrl", 514), ("rrr", 560))):
        lined.update(prime(name, TREES[name][0], x, 78, GREEN if name[0] == "l" else RUST, SMALL))
    go(clip, "Put the primes into two circles", {**rings, **heads, **lined}, wait=1300, steps=9)
    for (a, b), (x, y) in zip(PAIRS, middle):
        value = TREES[a][0]
        for n in (a, b):
            clip.row["c."+n] = clip.row["c."+n]._replace(colour=BLUE, wide=48, high=48)
        clip.pause("Both have a %d" % value, 800)
        go(clip, "So it goes in the middle, once", {
            **{"c."+n+e: clip.row["c."+n+e]._replace(x=x, y=y) for n in (a, b) for e in ("",
                                                                                         "_")}},
           wait=60, steps=7)
        clip.row = {**without(clip.row, "c."+a, "c."+a+"_", "c."+b, "c."+b+"_"),
                    **prime(a, value, x, y, BLUE, SMALL)}
        clip.pause("So it goes in the middle, once", 600)
    go(clip, "The other 2 is only in 36, and 5 only in 90", {
        "c."+n+e: clip.row["c."+n+e]._replace(x=x, y=y) for n, (x, y) in spots.items()
        for e in ("", "_")}, wait=1900, steps=8)
    # Where the circles cross: 78 along from each centre, out of a radius of 122.
    lean = 0.8774                              # The angle whose cos is 78/122
    lens = Path(tuple(around(two, r, pi-lean, pi+lean)+around(one, r, -lean, lean)), BLUE, 3,
                PEACH)
    clip.row = {"lens": lens, **clip.row}
    go(clip, "The HCF is what they share", write("h", "HCF = 2 × 3 × 3 = 18", 78, RUST, 30),
       wait=2300,
       steps=5, hot=["h"])
    clip.row = {"f1": Path(clip.row["v1"].points, GREEN, 3, MINT), "f2": Path(
        clip.row["v2"].points, RUST, 3, MINT), **without(clip.row, "lens")}
    clip.pause("The LCM has to have everything in both", 2100)
    go(clip, "Multiply everything, with the middle once", write(
        "m", "LCM = 2 × (2 × 3 × 3) × 5 = 180", 378, GREEN, 28), wait=2600, steps=5)
    clip.finish("HCF 18 and LCM 180", "", ["h"], [["m"]], ms=3600)
    return clip


def primes(hand):
    """Try to make equal rows. If a prime number of rows fits, the number isn't prime."""
    clip = begin(hand)

    def rows(count, high, top=112):
        """The dots in this many rows. Any that are left over are orange."""
        across, over = divmod(count, high)
        step = min(20, 520/max(across, 1))
        size = min(13, step-2.5)
        left = 300-step*(across-1)/2
        row = {}
        for i in range(count):
            if i < across*high:
                row["d%d" % i] = Dot(left+step*(i // high), top+18*(i % high), GREEN, size, size)
            else:
                row["d%d" % i] = Dot(300+20*(i-across*high-(over-1)/2), top+18*high+16, RUST, 13,
                                     13)
        return row

    def heap(count):
        return {"d%d" % i: Dot(300+18*(i % 15-7), 112+18*(i//15), GREEN, 12,
                               12) for i in range(count)}
    clip.row = {**heap(87), "t": Piece("87", 300, 72, 32)}
    clip.pause("Is 87 prime? Is 89?", 2300)
    clip.pause("A prime only fits in 1 row, or rows of 1", 2300)
    go(clip, "Try 87 in 2 rows. There's 1 left over", rows(87, 2), wait=1500, steps=11)
    go(clip, "Try 3 rows. It fits!", rows(87, 3), wait=1900, steps=11)
    go(clip, "3 rows of 29, so 87 isn't prime",
       {"b1": Stroke(286, 208, 258, 236, FOREST, 3), "b2": Stroke(
        314, 208, 342, 236, FOREST, 3), "t2": Piece("87", 300, 192, 30), **prime("a", 3, 246, 258,
                                                                                 GREEN),
        **prime("b", 29, 354, 258, GREEN)}, wait=2400, steps=8)
    clip.row = {**heap(89), "t": Piece("89", 300, 72, 32)}
    clip.pause("Now try 89", 1300)
    tried = []
    for high, wait in ((2, 1300), (3, 1100), (5, 1100), (7, 1500)):
        over = 89 % high
        tried.append("%d: %d left over" % (high, over))
        go(clip, "%d rows. %d left over" % (high, over), rows(89, high), wait=wait, steps=8)
    clip.pause("Do we need to try 11?", 2000)
    clip.pause("No. 11 × 11 = 121, and that's past 89", 2700)
    clip.row.update(write("s", "89 is prime", 292, RUST, 32))
    clip.pause("A smaller number would have fitted already", 2600, ["s"])
    clip.finish("87 = 3 × 29. 89 is prime", "Only try 2, 3, 5 and 7", ["s"], y=328)
    return clip


def number(example, make, title, height=345):
    return Drawing(example, make, height, "", "FACTORS", title, BLUE)


STORIES = {
    "primes": number(("Is 87 prime", "87 is prime", "Is 89 prime"), primes, "Try equal rows"),
    "hcf": number(("36 and 90",), hcf, "Grow two trees", 400),
}
