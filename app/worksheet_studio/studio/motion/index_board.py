"""Indices, shown as copies being multiplied, divided or flipped.

Role: clean · Part of: worksheet_studio/motion · Pure

An index counts copies, so the copies come out and are counted. The three
parts of − 3/2 each do one job, one at a time.
"""
from studio.card_ink import BLUE
from studio.card_kit import MINT, PEACH
from .board import CLEAR, Bar, Board, Box, Drawing, Piece, Stroke

# ---- Settings (editable) ---------------------------------------------
TILE, STEP = 38, 46         # One copy, and the distance to the next.
HIGH, LOW = 100, 226        # The two examples in groups and cover.
RULES = 5, 78, 52           # Lines in down, height of the first, and between them.


def copies(name, letter, count, centre, y, colour, step=STEP):
    """A row of tiles, all multiplied together."""
    row = {}
    for i in range(count):
        x = centre + (i - (count-1)/2)*step
        row["%sbox%d" % (name, i)] = Box(x, y, TILE, TILE, colour)
        row["%sp%d" % (name, i)] = Piece(letter, x, y, 28)
    return row


def groups(hand):
    """Count the copies of p. Add for ×, multiply for a power of a power."""
    clip = Board(hand, 330)
    top = clip.line({"a": "p³", "by": "×", "b": "p²"}, 150, HIGH)
    clip.row = dict(top)
    clip.pause("How many copies of p?", 2700, ["a"], [["b"]])
    three = copies("a", "p", 3, 334, HIGH, PEACH)
    two = copies("b", "p", 2, 484, HIGH, MINT)
    clip.glide({**clip.row, **three}, "p³ is 3 copies", start=dict.fromkeys(three, top["a"]),
               hot=["a"])
    clip.pause("p³ is 3 copies", 1300, ["a"])
    clip.glide({**clip.row, **two}, "p² is 2 more", start=dict.fromkeys(two, top["b"]),
               cover=[["b"]])
    clip.pause("p² is 2 more", 1500, cover=[["b"]])
    both = {**{k: v._replace(x=v.x+18) for k, v in three.items()},
            **{k: v._replace(x=v.x-8) for k, v in two.items()}}
    clip.glide({**top, **both}, "3 + 2 = 5", steps=8)
    clip.pause("3 + 2 = 5", 1700)
    clip.close(list(both), "five", {**top, "five": Piece("= p⁵", 410, HIGH)}, "So it is p⁵", 1900)
    kept = dict(clip.row)

    cube = clip.line({"open": "(", "p": "p³", "shut": ")²"}, 150, LOW)
    clip.row = {**kept, **cube}
    clip.pause("What does the 2 cover now?", 2500, cover=[["open", "p", "shut"]])
    clip.pause("All of p³. So there are 2 groups of 3", 2100, ["p"])
    first = copies("c", "p", 3, 334, LOW, PEACH)
    second = copies("d", "p", 3, 494, LOW, MINT)
    clip.glide({**clip.row, **first, **second}, "2 groups of 3",
               start=dict.fromkeys([*first, *second], cube["p"]), steps=12, hot=["p"])
    clip.pause("2 groups of 3", 1700)
    clip.pause("2 × 3 = 6", 1500)
    clip.close([*first, *second], "six", {**kept, **cube, "six": Piece("= p⁶", 410, LOW)},
               "So it is p⁶", 1500)
    clip.finish("3 and 2 more is 5.  2 lots of 3 is 6.", "p⁵ × p = p⁶",
                ["five", "six"])
    return clip


def cover(hand):
    """The index only belongs to what it touches."""
    clip = Board(hand, 330)
    plain = {"five": Piece("5", 96, HIGH), "x": Piece("x³", 124, HIGH)}
    clip.row = dict(plain)
    clip.pause("What is the 3 touching?", 2500, ["x"])

    def tiles(name, texts, y, colours, left=226, step=STEP, inner=36):
        row, x = {}, left
        for i, text in enumerate(texts):
            row["%sbox%d" % (name, i)] = Box(x, y, 34, TILE, colours[text])
            row["%sp%d" % (name, i)] = Piece(text, x, y, 28)
            x += inner if text == "5" and len(texts) > 4 else step
        return row
    colours = {"5": MINT, "x": PEACH}
    row = tiles("a", "5xxx", HIGH, colours)
    start = {k: plain["five" if k[-1] == "0" else "x"] for k in row}
    clip.glide({**plain, **row}, "Only the x", start=start, hot=["x"])
    clip.pause("One 5, and 3 copies of x", 2300)
    clip.row["same"] = Piece("= 5x³", 500, HIGH)
    clip.pause("It is still 5x³", 1300, ["same"])
    kept = dict(clip.row)
    wrap = clip.line({"open": "(", "five2": "5", "x2": "x", "shut": ")³"}, 104, LOW, 6)
    clip.row = {**kept, **wrap}
    clip.pause("What is the 3 touching now?", 2500, cover=[["open", "five2", "x2", "shut"]])
    row = tiles("b", "5x5x5x", LOW, colours, 200, 62)
    start = {k: wrap["five2" if int(k[-1]) % 2 == 0 else "x2"] for k in row}
    clip.glide({**kept, **wrap, **row}, "All of the bracket. 3 copies of 5x", start=start,
               steps=12, cover=[["open", "five2", "x2", "shut"]])
    clip.pause("All of the bracket. 3 copies of 5x", 2300)
    # The fives come together, and so do the x's.
    after = {**kept, **wrap}
    for i in range(3):
        for j, name in enumerate(("box", "p")):
            f, x = "b%s%d" % (name, 2*i), "b%s%d" % (name, 2*i+1)
            after[f] = row[f]._replace(x=212+38*i)
            after[x] = row[x]._replace(x=344+38*i)
    clip.glide(after, "Put the 5s together, and the x's", steps=12)
    clip.pause("Put the 5s together, and the x's", 1700)
    fives = ["b%s%d" % (n, i) for n in ("box", "p") for i in (0, 2, 4)]
    exes = ["b%s%d" % (n, i) for n in ("box", "p") for i in (1, 3, 5)]
    after = {**kept, **wrap, "n": Piece("125", 250, LOW), "e": Piece("x³", 300, LOW)}
    clip.pinch({"n": fives, "e": exes}, after, "5 × 5 × 5 = 125")
    clip.pause("5 × 5 × 5 = 125", 1900, ["n"])
    clip.finish("The 3 belongs to whatever it touches", "x = 1:  5x³ is 5, and (5x)³ is 125",
                ["x"], [["open", "five2", "x2", "shut"]])
    return clip


def down(hand):
    """Keep dividing by 7. The pattern doesn't stop at 1."""
    count, first, gap = RULES
    clip = Board(hand, 348)
    powers = ["7²", "7¹", "7⁰", "7⁻¹", "7⁻²"]
    values = [("49", ""), ("7", ""), ("1", ""), ("1", "7"), ("1", "49")]
    said = ["49 ÷ 7 = 7", "7 ÷ 7 = 1", "1 ÷ 7 is one seventh", "Divide by 7 once more"]

    def line(i):
        y = first + gap*i
        top, below = values[i]
        row = {"p%d" % i: Piece(powers[i], 180, y, 30), "e%d" % i: Piece("=", 246, y, 30)}
        if below:
            row["v%d" % i] = Piece(top, 312, y-14, 19)
            row["b%d" % i] = Bar(312, y, 17)
            row["w%d" % i] = Piece(below, 312, y+15, 19)
        else:
            row["v%d" % i] = Piece(top, 312, y, 30)
        return row
    clip.row = line(0)
    clip.pause("7² = 49", 2100, ["v0"], [["p0"]])
    clip.pause("What happens when the index goes down by 1?", 2700, cover=[["p0"]])
    for i in range(1, count):
        new, y = line(i), first + gap*(i-.5)
        arrow = {"go%d" % i: Stroke(376, y-17, 376, y+17, BLUE),
                 "tip%da" % i: Stroke(376, y+17, 369, y+9, BLUE),
                 "tip%db" % i: Stroke(376, y+17, 383, y+9, BLUE),
                 "by%d" % i: Piece("÷ 7", 424, y, 24)}
        start = {k: clip.row[k[0]+str(i-1)] for k in new if k[0]+str(i-1) in clip.row}
        clip.glide({**clip.row, **new, **arrow}, said[i-1], start=start, steps=9,
                   hot=["v%d" % i] if i < 3 else [])
        clip.pause(said[i-1], 2300 if i == 3 else 1700, ["v%d" % i] if i < 3 else [], [["p%d" % i]])
        if i == 2:
            clip.pause("So 7⁰ has to be 1. What is next?", 2700, ["v2"], [["p2"]])
    clip.finish("One less in the index, one more ÷ 7", cover=[["p4"]])
    return clip


def stack(name, top, below, x, y, size=30):
    """A small fraction as three named pieces."""
    return {name+"t": Piece(top, x, y-23, size), name+"l": Bar(x, y, 20),
            name+"b": Piece(below, x, y+24, size)}


def fraction_turn(hand):
    """The minus turns the fraction over, and then its job is done."""
    clip = Board(hand)
    y = 156
    clip.row = {**stack("f", "5", "8", 180, y), "open": Piece("(", 144, y, 70),
                "shut": Piece(")", 216, y, 70), "minus": Piece("−", 240, y-38, 22),
                "two": Piece("2", 258, y-38, 22)}
    clip.pause("What does the minus do?", 2700, ["minus"])
    clip.pause("It flips the fraction", 1500, ["minus"])
    after = {**clip.row, "ft": Piece("5", 180, y+24, 30), "fb": Piece("8", 180, y-23, 30),
             "two": Piece("2", 242, y-38, 22)}
    del after["minus"]
    # Swing one round each side, so that both can be followed.
    way = {**clip.row, "ft": Piece("5", 158, y, 30), "fb": Piece("8", 202, y, 30)}
    del way["fl"], way["minus"]
    clip.glide(way, "It flips the fraction", steps=7, hot=["ft"], cover=[["fb"]])
    clip.glide(after, "It flips the fraction", steps=7, hot=["ft"], cover=[["fb"]])
    clip.pause("Now the index is just 2", 2100, ["two"])
    kept = dict(clip.row)
    a, b = stack("a", "8", "5", 342, y), stack("b", "8", "5", 432, y)
    clip.pause("Two copies, multiplied", 1100, ["two"])
    start = {}
    for name in "ab":
        start.update({name+"t": kept["fb"], name+"b": kept["ft"]})
    clip.glide({**kept, "eq": Piece("=", 292, y), **a, **b, "by": Piece("×", 387, y)},
               "Two copies, multiplied", start=start, steps=12)
    clip.pause("Two copies, multiplied", 1700)
    after = {**kept, "eq": Piece("=", 292, y), "tt": Piece("64", 356, y-24, 32),
             "bar": Bar(356, y, 28), "bb": Piece("25", 356, y+26, 32)}
    said = "8 × 8 = 64 and 5 × 5 = 25"
    clip.row["mt"], clip.row["mb"] = clip.row.pop("bt"), clip.row.pop("bb")
    clip.pinch({"tt": ["at", "mt"], "bb": ["ab", "mb"]}, after, said)
    clip.pause(said, 1900, ["tt"], [["bb"]])
    clip.finish("The minus flips it. The answer is positive", "", ["tt", "bb"])
    return clip


def read_flip(hand):
    """Each part of the index leaves when its job is done."""
    clip = Board(hand, 320)
    y = 120
    base = {"n": Piece("100", 262, y, 46)}
    minus, three = Piece("−", 316, y-34, 26), Piece("3", 344, y-54, 24)
    line, two = Bar(344, y-33, 13), Piece("2", 344, y-11, 24)
    clip.row = {**base, "minus": minus, "three": three, "line": line, "two": two}
    clip.pause("The index has three jobs to do", 2700, ["minus", "three", "two"])
    clip.pause("2 on the bottom is a square root", 2300, ["two"])
    low = 218
    clip.glide({**clip.row, "root": Piece("√100", 110, low)}, "2 on the bottom is a square root",
               start={"root": base["n"]}, hot=["two"])
    after = {k: v for k, v in clip.row.items() if k != "root"}
    after["ten"] = Piece("10", 110, low)
    clip.close(["root"], "ten", after, "√100 = 10", 1700)
    clip.pause("3 on the top means cube it", 2100, ["three"])
    after = {**clip.row, "go1": Piece("10³", 262, low)}
    clip.glide(after, "3 on the top means cube it", start={"go1": clip.row["ten"]},
               hot=["three", "go1"])
    after = {k: v for k, v in clip.row.items() if k != "go1"}
    after["big"] = Piece("1000", 262, low)
    clip.close(["go1"], "big", after, "10³ = 1000", 1700)
    clip.pause("The minus flips it", 2100, ["minus"])
    after = {**clip.row, "one": Piece("1", 440, low-26), "bar": Bar(440, low, 48),
             "flip": Piece("1000", 440, low+28)}
    clip.glide(after, "The minus flips it", {"flip": -10}, {"flip": clip.row["big"]}, 12,
               hot=["minus", "flip"])
    clip.pause("The minus flips it", 1900, ["minus", "flip"])
    clip.finish("Root, then cube, then flip", "The minus does not make the answer negative",
                ["one", "flip"])
    return clip


def same_base(hand):
    """Write 256 with the same base, and the indices have to match."""
    clip = Board(hand, 320)
    y = 92
    left = {"four": Piece("4", 196, y, 36), "x": Piece("x", 220, y-14, 19),
            "one": Piece("+ 1", 246, y-14, 19)}
    clip.row = {**left, "eq": Piece("=", 300, y), "n": Piece("256", 366, y)}
    clip.pause("One side is a power of 4", 2300, ["four"])
    clip.pause("Can we write 256 as a power of 4?", 2500, ["n"])
    kept = {**left, "eq": clip.row["eq"]}
    fours = clip.line({"a": "4", "p": "×", "b": "4", "q": "×", "c": "4", "r": "×", "d": "4"},
                      430, y, 8)
    clip.glide({**kept, **fours}, "4 × 4 × 4 × 4 = 256", steps=8)
    clip.pause("4 × 4 × 4 × 4 = 256", 1900, ["a", "b", "c", "d"])
    clip.pinch({"base": list(fours)}, {**kept, "base": Piece("4", 356, y, 36),
                                       "index": Piece("4", 380, y-14, 19)},
               "4 copies, so 4⁴")
    clip.pause("4 copies, so 4⁴", 1900, ["index"])
    clip.pause("The bases match, so the indices match", 2700, ["x", "one", "index"],
               [["four"], ["base"]])
    low = 200
    row = clip.equation({"lx": "x", "lone": "+ 1"}, {"lfour": "4"}, 300, low)
    row = {"low.eq": row["eq"], **{"low."+k[1:]: v for k, v in row.items() if k != "eq"}}
    top = dict(clip.row)
    start = {"low.x": top["x"], "low.one": top["one"], "low.four": top["index"],
             "low.eq": top["eq"]}
    clip.glide({**top, **row}, "The bases match, so the indices match", start=start, steps=12,
               hot=["low.x", "low.one", "low.four"])
    clip.pause("Now it is one move", 1500)
    row = clip.equation({"x": "x"}, {"four": "4", "one": "− 1"}, 300, low)
    clip.step("Move 1 over", {**top, **{"low."+k: v for k, v in row.items()}},
              {"low.one": CLEAR}, ["low.one"], before=900, wait=1100)
    row = clip.equation({"x": "x"}, {"three": "3"}, 300, low)
    clip.close(["low.four", "low.one"], "low.three",
               {**top, **{"low."+k: v for k, v in row.items()}}, "4 − 1 = 3")
    clip.finish("x = 3", "3 + 1 = 4  and  4⁴ = 256", ["low.three"])
    return clip


def drawing(example, make, height, title="Count the copies"):
    return Drawing(example, make, height, "", "INDICES", title, BLUE)


STORIES = {
    "groups": drawing(("p³ × p²", "p² × p³", "(p³)²"), groups, 330),
    "cover": drawing(("(5x)³",), cover, 330, "What does it touch?"),
    "down": drawing(("7⁻²", "power of 7. … 1/49"), down, 348, "Follow the pattern"),
    "fraction_turn": drawing(("(5/8)⁻²", "(8/5)²"), fraction_turn, 300, "Watch the minus"),
    "read_flip": drawing(("100^(-3/2)",), read_flip, 320, "Three jobs"),
    "same_base": drawing(("4^(x + 1) = 256",), same_base, 320, "Make the bases match"),
}
