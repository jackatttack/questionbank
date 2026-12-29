"""Surds as real lengths and areas, so √13 is something to count or multiply.

Role: clean · Part of: worksheet_studio/motion · Pure

√13 is the side of a square whose area is 13. Every story rests on that.
"""
from studio.card_ink import BLUE, GREEN
from studio.card_kit import MINT, PEACH
from .board import Bar, Board, Box, Drawing, Piece, Slash, Stroke
from .expanding_board import fill

# ---- Settings (editable) ---------------------------------------------
LENGTH, THICK = 74, 42      # One strip of length √13.
ROOT = "√13"


def strips(name, count, left, y, colour):
    """Lengths of √13, end to end from the left."""
    row = {}
    for i in range(count):
        x = left + LENGTH*(i+.5)
        row["%sbox%d" % (name, i)] = Box(x, y, LENGTH, THICK, colour)
        row["%sr%d" % (name, i)] = Piece(ROOT, x, y, 24)
    return row


def root_groups(hand):
    """2 lengths and 3 more of the same length."""
    clip = Board(hand)
    top = clip.line({"a": "2√13", "plus": "+", "b": "3√13"}, 300, 88)
    clip.row = dict(top)
    clip.pause("How many lengths of √13?", 2700)
    y = 178
    two, three = strips("a", 2, 82, y, MINT), strips("b", 3, 296, y, PEACH)
    clip.glide({**top, **two}, "2√13 is 2 lengths", start=dict.fromkeys(two, top["a"]),
               cover=[["a"]])
    clip.pause("2√13 is 2 lengths", 1700, cover=[["a"]])
    clip.glide({**clip.row, **three}, "3√13 is 3 more", start=dict.fromkeys(three, top["b"]),
               hot=["b"])
    clip.pause("3√13 is 3 more", 1700, ["b"])
    clip.pause("Every piece is the same length", 2100)
    joined = {**strips("a", 2, 115, y, MINT), **strips("b", 3, 115+2*LENGTH, y, PEACH)}
    clip.glide({**top, **joined}, "Join them end to end", steps=12)
    clip.pause("How many altogether?", 2300)
    clip.row["count"] = Piece("2 + 3 = 5 lengths", 300, 226, 24, GREEN)
    clip.pause("How many altogether?", 1700)
    after = clip.line({"a": "2√13", "plus": "+", "b": "3√13", "eq": "=", "five": "5√13"}, 300, 88)
    clip.glide({**clip.row, **after}, "The length stays √13", steps=9)
    clip.finish("The length stays √13", "It is like 2x + 3x = 5x", ["five"])
    return clip


def hidden_root(hand):
    """√52 is really 2 lengths of √13."""
    clip = Board(hand, 330)
    top = clip.line({"a": "√52", "plus": "+", "b": ROOT}, 300, 88)
    clip.row = dict(top)
    clip.pause("Can we collect these?", 2500)
    clip.pause("Not yet. What square number is inside 52?", 2700, ["a"])
    y = 158
    line = clip.line({"whole": "√(4 × 13)"}, 300, y)
    clip.glide({**top, **line}, "52 = 4 × 13", start={"whole": top["a"]}, hot=["a", "whole"])
    clip.pause("52 = 4 × 13", 1900, ["whole"])
    split = clip.line({"four": "√4", "by": "×", "root": ROOT}, 300, y)
    clip.glide({**top, **split}, "4 has an exact root", steps=8)
    clip.pause("4 has an exact root", 1900, ["four"])
    after = clip.line({"two": "2", "root": ROOT}, 300, y, 3)
    clip.pinch({"two": ["four", "by"]}, {**top, **after}, "√4 = 2")
    clip.pause("So √52 is 2 lengths of √13", 2300, ["two", "root"])
    low = 232
    two, one = strips("a", 2, 150, low, MINT), strips("b", 1, 376, low, PEACH)
    start = {**dict.fromkeys(two, after["two"]), **dict.fromkeys(one, top["b"])}
    clip.glide({**clip.row, **two, **one}, "Now they are the same kind", start=start, steps=12)
    clip.pause("Now they are the same kind", 1900)
    joined = {**strips("a", 2, 189, low, MINT), **strips("b", 1, 189+2*LENGTH, low, PEACH)}
    clip.glide({**clip.row, **joined}, "2 lengths and 1 more", steps=9)
    clip.pause("2 lengths and 1 more", 1500)
    line = clip.line({"a": "√52", "plus": "+", "b": ROOT, "eq": "=", "three": "3√13"}, 300, 88)
    clip.glide({**clip.row, **line}, "3 lengths of √13", steps=8)
    clip.finish("3 lengths of √13", "2√13 + √13 = 3√13", ["three"])
    return clip


def root_square(hand):
    """Adding makes a longer line. Multiplying makes a square."""
    clip = Board(hand, 360)
    line = {"p": Stroke(190, 118, 300, 118, GREEN, 5), "q": Stroke(300, 118, 410, 118, GREEN, 5),
            "tick0": Stroke(190, 108, 190, 128), "tick1": Stroke(300, 108, 300, 128),
            "tick2": Stroke(410, 108, 410, 128),
            "lp": Piece(ROOT, 245, 88, 26), "lq": Piece(ROOT, 355, 88, 26)}
    clip.row = {k: v for k, v in line.items() if k not in ("q", "lq", "tick2")}
    clip.pause("This line is √13 long", 1900)
    clip.glide(line, "Add another √13", steps=8)
    clip.pause("How long is it now?", 2300)
    clip.row["sum"] = Piece("√13 + √13 = 2√13", 300, 154, 26)
    clip.pause("2 lengths, so 2√13", 2300, ["sum"])
    # The same two lengths, one of them turned to go down the side.
    side, left, top = 110, 170, 226
    kept = dict(clip.row)
    across = {"mp": Stroke(left, top, left+side, top, GREEN, 5)}
    clip.glide({**kept, **across}, "Now multiply. One goes across", start={}, steps=8)
    down_ = {"mq": Stroke(left, top, left, top+side, GREEN, 5),
             "ma": Piece(ROOT, left+side/2, top-19, 20), "md": Piece(ROOT, left-30, top+side/2, 20)}
    clip.glide({**kept, **across, **down_}, "One goes down", steps=8)
    clip.pause("What shape will √13 × √13 make?", 2500)
    square = {"box": Box(left+side/2, top+side/2, side, side, MINT)}
    grown = dict(clip.row)
    clip.row["box"] = Box(left+side/2, top+1, side, 2, MINT)
    clip.glide({**grown, **square}, "A square", steps=10)
    clip.row["area"] = Piece("13", left+side/2, top+side/2, 34)
    clip.pause("Its area is 13. That is what √13 means", 2700, ["area"])
    clip.row["product"] = Piece("√13 × √13 = 13", 430, top+side/2, 26)
    clip.finish("Adding gives a length. Multiplying gives an area", "", ["sum", "product"])
    return clip


def root_pair(hand):
    """Two of the four boxes undo each other, and both roots go."""
    clip = Board(hand, 350)
    top = clip.line({"o1": "(", "a": "5", "b": "+ √13", "s1": ")", "o2": "(", "c": "5",
                     "d": "− √13", "s2": ")"}, 300, 74)
    clip.row = dict(top)
    clip.pause("How many boxes will this need?", 2500)
    across, down_ = (248, 398), (184, 254)
    edges = {"top0": Piece("5", across[0], 126, 26), "top1": Piece("− √13", across[1], 124, 26),
             "side0": Piece("5", 118, down_[0], 26), "side1": Piece("+ √13", 118, down_[1], 26)}
    boxes = {"box%d%d" % (i, j): Box(x, y, 150, 70, PEACH if i != j else MINT)
             for i, x in enumerate(across) for j, y in enumerate(down_)}
    start = {"top0": top["c"], "top1": top["d"], "side0": top["a"], "side1": top["b"]}
    clip.glide({**top, **boxes, **edges}, "One bracket along the top, one down the side",
               start=start, steps=12)
    clip.pause("One bracket along the top, one down the side", 1500)
    fill(clip, edges, across, down_, [(0, 0, "25")], "5 × 5 = 25", 7)
    fill(clip, edges, across, down_, [(1, 0, "− 5√13"), (0, 1, "+ 5√13")],
         "5 lots of − √13, and 5 lots of + √13", 8)
    fill(clip, edges, across, down_, [(1, 1, "− 13")], "√13 × − √13 = − 13", 7)
    clip.pause("What happens to these two?", 2500, ["cell10", "cell01"])
    cuts = {"cut1": Slash(across[1], down_[0], 44, 14), "cut2": Slash(across[0], down_[1], 44, 14)}
    said = "They add to 0, so the roots have gone"
    clip.glide({**clip.row, **cuts}, said, steps=6, hot=["cell10", "cell01"])
    clip.pause(said, 2300, ["cell10", "cell01"])
    y = 320
    line = clip.line({"p": "25", "q": "− 13", "eq": "=", "twelve": "12"}, 300, y)
    clip.glide({**clip.row, **line}, "25 and − 13 are left",
               start={"p": clip.row["cell00"], "q": clip.row["cell11"]}, steps=10,
               hot=["p", "q"])
    clip.finish("25 − 13 = 12", "", ["twelve"])
    return clip


def rationalise(hand):
    """√13 on the bottom needs another √13, and the top must match it."""
    clip = Board(hand, 320)
    y = 150
    clip.row = {"n": Piece("26", 250, y-28), "bar": Bar(250, y, 40),
                "d": Piece(ROOT, 250, y+32)}
    clip.pause("We don't want a root on the bottom", 2700, ["d"])
    clip.pause("What times √13 makes a whole number?", 2700, ["d"])
    after = {"n": Piece("26", 190, y-28), "bar": Bar(190, y, 40), "d": Piece(ROOT, 190, y+32),
             "by": Piece("×", 260, y), "n2": Piece(ROOT, 334, y-24), "bar2": Bar(334, y, 42),
             "d2": Piece(ROOT, 334, y+32)}
    clip.glide(after, "Another √13", start={"d2": clip.row["d"], "n2": clip.row["d"]}, steps=12,
               hot=["d2", "n2"])
    clip.pause("Another √13, on the top as well", 2300, ["d2", "n2"])
    clip.pause("√13 over √13 is 1, so nothing has changed", 2500, ["d2", "n2"])
    after = {"n": Piece("26", 268, y-28), "n2": Piece(ROOT, 322, y-28),
             "bar": Bar(300, y, 78), "d": Piece(ROOT, 244, y+32), "by": Piece("×", 300, y+30),
             "d2": Piece(ROOT, 354, y+32)}
    clip.glide(after, "Multiply across", steps=10)
    clip.pause("Multiply across", 1300)
    after = {"n": after["n"], "n2": after["n2"], "bar": Bar(300, y, 62), "d13": Piece("13", 300, y+28)}
    clip.close(["d", "by", "d2"], "d13", after, "√13 × √13 = 13", 2100)
    clip.pause("26 ÷ 13 = 2", 2100, ["n", "d13"])
    after = clip.line({"two": "2", "n2": ROOT}, 300, y, 3)
    clip.pinch({"two": ["n", "bar", "d13"]}, after, "26 ÷ 13 = 2")
    clip.finish("No root on the bottom", "2√13 × √13 = 26", ["two", "n2"])
    return clip


def surds(hand):
    """A square of area 117 cuts into nine squares that we know the side of."""
    clip = Board(hand, 370)
    left, top, small = 220, 92, 72
    whole = 3*small
    middle = left + whole/2, top + whole/2
    outline = {"square": Box(*middle, whole, whole, MINT)}
    clip.row = {**outline, "area": Piece("117", *middle, 40)}
    clip.pause("This square has an area of 117", 2300)
    clip.pause("How long is its side?", 2300)
    clip.pause("What square number goes into 117?", 2700, ["area"])
    cuts = {}
    for i in (1, 2):
        cuts["v%d" % i] = Stroke(left+i*small, top, left+i*small, top+whole)
        cuts["h%d" % i] = Stroke(left, top+i*small, left+whole, top+i*small)
    parts = {"n%d%d" % (i, j): Piece("13", left+(i+.5)*small, top+(j+.5)*small, 26)
             for i in range(3) for j in range(3)}
    clip.glide({**outline, **cuts}, "117 = 9 × 13", steps=9)
    clip.glide({**outline, **cuts, **parts}, "9 squares of area 13", steps=5)
    clip.pause("9 squares of area 13", 2300)
    clip.pause("What is the side of one of these?", 2300, ["n00"])
    rest = [k for k in parts if k != "n00"]
    first = {"r0": Piece(ROOT, left+.5*small, top-18, 24)}
    clip.glide({**clip.row, **first}, "Area 13, so the side is √13", steps=7, hot=["r0"],
               faint=rest)
    clip.pause("Area 13, so the side is √13", 2300, ["r0", "n00"], faint=rest)
    more = {"r%d" % i: first["r0"]._replace(x=left+(i+.5)*small) for i in (1, 2)}
    clip.glide({**clip.row, **more}, "3 of them along the top", start=dict.fromkeys(
        more, first["r0"]), steps=9, hot=["r0", *more], faint=rest)
    clip.pause("3 of them along the top", 1900, ["r0", *more], faint=rest)
    line = {"root": Piece("√117", 508, 176), "is": Piece("=", 508, 216),
            "answer": Piece("3√13", 508, 256)}
    clip.glide({**clip.row, **line}, "So √117 is 3√13", steps=6)
    clip.finish("So √117 is 3√13", "√117 = √(9 × 13) = 3√13", ["r0", "r1", "r2", "answer"],
                y=342)
    return clip


def drawing(example, make, height=300, title="Think of a length"):
    return Drawing(example, make, height, "", "SURDS", title, BLUE)


STORIES = {
    "surds": drawing(("√117",), surds, 370, "Cut up the square"),
    "root_groups": drawing(("2√13 + 3√13",), root_groups),
    "hidden_root": drawing(("√52 + √13",), hidden_root, 330),
    "root_square": drawing(("√13 + √13", "√13 × √13"), root_square, 360, "Add, then multiply"),
    "root_pair": drawing(("(5 + √13)(5 - √13)",), root_pair, 350, "Fill the boxes"),
    "rationalise": drawing(("26/(√13)",), rationalise, 320, "Move the root off the bottom"),
}
