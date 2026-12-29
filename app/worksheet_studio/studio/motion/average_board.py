"""Averages told with towers of books, and the tables they come from.

Role: clean · Part of: worksheet_studio/motion · Pure

One tile is one book. No book appears or goes missing while towers are being
levelled, so the total can be trusted at every step.
"""
from studio.card_ink import BLUE, FOREST, GREEN, PAPER
from studio.card_kit import MINT, PEACH, RUST, SKY
from .board import Box, Dot, Drawing, Piece, Slash, Stroke
from .chart import Towers, begin
from .figure import Over, note, working
from .number_line import NumberLine
from .strip import go, without, write

# ---- Settings (editable) ---------------------------------------------
BOOKS = 4, 2, 1, 7, 4, 0, 4, 2, 5, 1, 2, 4          # The 12 pupils, as they answered
TABLE = (0, 1), (1, 2), (2, 3), (4, 4), (5, 1), (7, 1)      # Books, pupils
TWELVE = [58 + 44*i for i in range(12)]             # Places for 12 pupils


def mark(name, towers, count, left, right, dash=0, colour=RUST):
    """A line across the towers at one height."""
    return {name: Stroke(left, towers.level(count), right, towers.level(count), colour, 3, 1,
                         dash)}


# ---- The mean -----------------------------------------------------------
def share_out(hand):
    """The tallest gives to the shortest until they are level. Nobody is told 3 first."""
    clip = begin(hand)
    towers = Towers(TWELVE, 281, 36, 25)
    for i, count in enumerate(BOOKS):
        towers.add(i, count, "b")
    clip.row = {**towers.row(), **towers.counts()}
    clip.pause("12 pupils, and the books they read", 2400)
    clip.pause("What if they shared them out equally?", 2300)
    said = "The tallest gives one to the shortest"
    towers.carry(clip, [(3, 5)], said, 11, 1100)
    towers.carry(clip, [(3, 5)], said, 8, 500)
    towers.carry(clip, [(3, 5)], said, 8, 800)
    said = "Keep going until they are level"
    towers.carry(clip, [(4, 2), (8, 9)], said, 10, 500)
    towers.carry(clip, [(0, 1), (6, 7)], said, 9, 400)
    towers.carry(clip, [(3, 2), (8, 9), (11, 10)], said, 10, 900)
    go(clip, "Now everyone has 3. That's the mean", mark("level", towers, 3, 30, 570),
       wait=2500, steps=7)
    clip.pause("Still 36 books. Still 12 pupils", 2300)
    go(clip, "So you can add them up and divide", write("sum", "36 ÷ 12 = 3", 140, RUST, 36),
       wait=2600, steps=6, hot=["sum"])
    clip.finish("The mean is everyone's equal share", "12 × 3 = 36", ["sum"], y=328)
    return clip


def rebuild_total(hand):
    """A mean doesn't say who read what, but it does give the total."""
    clip = begin(hand)
    towers = Towers([118 + 52*i for i in range(8)], 288, 42, 22)
    clip.row = {**towers.counts(["?"]*8), **mark("level", towers, 4, 84, 516, 9),
                "mean": Piece("mean 4", 556, towers.level(4), 18, RUST)}
    clip.pause("8 pupils, and their mean is 4", 2600)
    clip.pause("How many books is that altogether?", 2000)
    for i in range(8):
        towers.add(i, 4, "b")
    tiles = towers.row()
    said = "Pretend they all read 4"
    go(clip, said, {**tiles, **towers.counts()},
       start={k: v._replace(y=v.y-130) for k, v in tiles.items()}, wait=1800, steps=12)
    go(clip, "8 towers of 4 books", write("sum", "8 × 4 = 32 books", 92, RUST, 34), wait=2300,
       steps=6, hot=["sum"])
    said = "They might not really have all read 4"
    towers.carry(clip, [(1, 0), (3, 2), (7, 6)], said, 11, 500, lift=30)
    towers.carry(clip, [(1, 0), (7, 6)], said, 9, 300, lift=30)
    towers.carry(clip, [(7, 6)], said, 9, 1700, lift=30)
    clip.pause("But it's still the same 32 books", 2600, ["sum"])
    clip.finish("Number of pupils × mean = total", "32 ÷ 8 = 4", ["sum"], y=331)
    return clip


def one_missing(hand):
    """The mean gives the total. What isn't there yet is the missing pupil's."""
    clip = begin(hand)
    towers = Towers([56 + 58*i for i in range(5)], 292, 48, 21)
    for i, count in enumerate((3, 5, 8, 4)):
        towers.add(i, count, "b")
    names = towers.counts(["3", "5", "8", "4", "?"], 22)
    names["n4"] = names["n4"]._replace(colour=RUST)
    clip.row = {**towers.row(), **names}
    clip.pause("The mean for all five is 6", 2500)
    clip.pause("How many did the last pupil read?", 2000)
    go(clip, "Level towers would all be 6 high", mark("level", towers, 6, 24, 316, 9), wait=2100,
       steps=7)
    go(clip, "So they need 30 books altogether", note("a", "5 × 6 = 30", 98, GREEN), wait=2100,
       steps=5)
    go(clip, "Here are the books we know about", note("b", "3 + 5 + 8 + 4 = 20", 144),
       wait=2200, steps=5)
    go(clip, "How many are left for the last pupil?", note("c", "30 − 20 = 10", 190, RUST, 30),
       wait=2200, steps=5, hot=["c"])
    new = towers.add(4, 10, "m", PEACH)
    row = towers.row()
    go(clip, "The last pupil read 10", {**row, "n4": Piece("10", 288, 308, 22, RUST)},
       start={n: row[n]._replace(y=row[n].y-230) for n in new}, wait=2000, steps=12)
    said = "Check it. Are they level at 6?"
    towers.carry(clip, [(4, 0), (2, 3)], said, 10, 300)
    towers.carry(clip, [(4, 0), (2, 1)], said, 9, 300)
    towers.carry(clip, [(4, 0), (4, 3)], said, 9, 1400)
    clip.finish("All level at 6, so it's 10 books", "(20 + 10) ÷ 5 = 6", ["c"], y=250, x=488)
    return clip


def two_groups(hand):
    """Halfway between two means is only right when the groups are the same size."""
    clip = begin(hand)
    xs = [50 + 42*i for i in range(4)] + [240 + 42*i for i in range(8)]
    towers = Towers(xs, 270, 34, 30)
    for i in range(12):
        towers.add(i, 1 if i < 4 else 4, "b", MINT if i < 4 else PEACH)
    clip.row = {**towers.row(), "a": Piece("A:  4 pupils, mean 1", 113, 292, 19, GREEN),
                "b": Piece("B:  8 pupils, mean 4", 387, 292, 19, RUST)}
    clip.pause("What is the mean for everyone together?", 2700)
    go(clip, "Is it halfway from 1 to 4?", {**mark("level", towers, 2.5, 24, 556, 9, BLUE),
       "half": Piece("2.5?", 574, towers.level(2.5), 18, BLUE)}, wait=2300, steps=7)
    go(clip, "Count the books in each group", {
        "ta": Piece("4 × 1 = 4", 113, 104, 25, GREEN),
        "tb": Piece("8 × 4 = 32", 387, 104, 25, RUST)}, wait=2400, steps=6)
    said = "Now share them between all 12"
    towers.carry(clip, [(4, 0), (5, 1), (6, 2), (7, 3)], said, 13, 500, None, False, 22)
    towers.carry(clip, [(8, 0), (9, 1), (10, 2), (11, 3)], said, 13, 1300, None, False, 22)
    go(clip, "They level at 3. That's above halfway", {**mark("level", towers, 3, 24, 556),
       "half": Piece("3", 578, towers.level(3), 22, RUST)}, wait=2400, steps=8)
    go(clip, "36 books and 12 pupils", write("sum", "(4 + 32) ÷ 12 = 3", 90, RUST, 34),
       ["ta", "tb"], wait=2400, steps=7, hot=["sum"])
    clip.finish("B has more pupils, so the mean is nearer 4", "4 + 32 = 36 and 4 + 8 = 12",
                ["sum"], y=325)
    return clip


# ---- The median ---------------------------------------------------------
def card(name, text, x, y, wide=60, high=50, colour=MINT, size=28):
    return {name: Box(x, y, wide, high, colour), name+"_": Piece(text, x, y, size)}


def two_middle(hand):
    """In order first. Then one goes from each end until the middle is left."""
    clip = begin(hand)
    order, places, y = (8, 1, 3, 6, 2, 4), [130 + 68*i for i in range(6)], 145

    def lay(values, lit=()):
        row = {}
        for x, v in zip(places, values):
            row.update(card("c%d" % v, str(v), x, y, colour=PEACH if v in lit else MINT))
        return row
    clip.row = lay(order)
    clip.pause("The books that 6 pupils read", 2300)
    clip.row = lay(order, (3, 6))
    clip.pause("Are 3 and 6 in the middle?", 2200)
    clip.row = lay(order)
    clip.pause("Not until they're in order", 1500)
    after = lay(sorted(order))
    up = {n: 72 if v == 8 else -62 if v in (1, 2, 4) else 0
          for v in order for n in ("c%d" % v, "c%d_" % v)}
    clip.glide(after, "Put them in order", up, steps=16)
    clip.pause("Put them in order", 1700)
    for a, b in ((0, 5), (1, 4)):
        go(clip, "Cross off one from each end", {"s%d" % i: Slash(places[i], y, 24, 20)
           for i in (a, b)}, wait=1100, steps=6)
    clip.row = {**clip.row, **lay(sorted(order), (3, 4))}
    clip.pause("3 and 4 are left. The median is halfway", 2400)
    line = NumberLine("n", 3, 4, 235)
    row = {k: v for k, v in line.pieces().items()}
    half = line.x(3.5)
    row["half"] = Stroke(half, 229, half, 241)
    go(clip, "What is halfway from 3 to 4?", row, wait=1700, steps=8)
    dots = {"p": Dot(line.x(3), 235, RUST, 16, 16), "q": Dot(line.x(4), 235, RUST, 16, 16)}
    go(clip, "What is halfway from 3 to 4?", dots, wait=600, steps=5)
    go(clip, "Meet in the middle", {k: d._replace(x=half) for k, d in dots.items()},
       wait=700, steps=11)
    go(clip, "Add the two, then halve", write("sum", "(3 + 4) ÷ 2 = 3.5", 290, RUST, 32),
       wait=2000, steps=6, hot=["sum"])
    clip.finish("The median is 3.5 books", "3 pupils are below it and 3 are above", ["sum"],
                y=327)
    return clip


# ---- Tables ---------------------------------------------------------------
COLUMN = [178 + 72*i for i in range(6)]         # Middles of the six columns


def table(ys=(78, 112), high=32):
    """Books along the top, and how many pupils underneath."""
    row = {}
    for name, title, y, tint, line in (("v", "Books", ys[0], SKY, 0), ("f", "Pupils", ys[1],
                                                                         MINT, 1)):
        row.update(card(name+"t", title, 92, y, 92, high, tint, 19))
        for i, pair in enumerate(TABLE):
            row.update(card("%s%d" % (name, i), str(pair[line]), COLUMN[i], y, 70, high, tint, 21))
    return row


def pupils():
    """Each pupil in the table, as (column, books), from the fewest books."""
    return [(i, books) for i, (books, many) in enumerate(TABLE) for _ in range(many)]


def middle_places(hand):
    """The table is a list that has been folded up. Open it, then find the middle."""
    clip = begin(hand)
    everyone, y = pupils(), 215
    clip.row = table()
    clip.pause("Is the median 2 or 4, or in between?", 2700)
    start = {}
    for column in range(6):
        said = ("1 pupil read %d" if TABLE[column][1] == 1 else str(TABLE[column][1])
                + " pupils read %d") % TABLE[column][0]
        new = {}
        for n, (i, books) in enumerate(everyone):
            if i == column:
                new.update(card("p%d" % n, str(books), TWELVE[n], y, 40, 40, MINT, 23))
        source = clip.row["f%d" % column]
        start = dict.fromkeys(new, source)
        go(clip, said, new, start=start, wait=650, steps=7, hot=["v%d_" % column,
                                                                  "f%d_" % column])
    go(clip, "Give each pupil a place in the line", {
        "k%d" % n: Piece(str(n+1), x, y-36, 16) for n, x in enumerate(TWELVE)}, wait=1800,
       steps=5)
    for first in range(5):
        go(clip, "Cross off one from each end", {"s%d" % n: Slash(TWELVE[n], y, 16, 15)
           for n in (first, 11-first)}, wait=350, steps=4)
    clip.row.update({"p%d" % n: clip.row["p%d" % n]._replace(colour=PEACH) for n in (5, 6)})
    clip.pause("The 6th and 7th are left", 2300, ["k5", "k6"])
    go(clip, "Go halfway from 2 to 4", write("sum", "(2 + 4) ÷ 2 = 3", 280, RUST, 34),
       wait=2300, steps=6, hot=["sum"])
    clip.finish("The median is 3 books", "Nobody read 3, and that's fine", ["sum"], y=322)
    return clip


def pupils_or_books(hand):
    """The bottom row counts pupils. Books only appear when each pupil gets a tower."""
    clip = begin(hand)
    everyone = pupils()
    towers = Towers(TWELVE, 272, 34, 15)
    clip.row = table((70, 102), 30)
    clip.pause("How many pupils? How many books?", 2700)
    dots = {"d%d" % n: Dot(x, 286, GREEN, 17, 17) for n, x in enumerate(TWELVE)}
    go(clip, "One dot for each pupil", dots, start={
        "d%d" % n: clip.row["f%d" % i] for n, (i, _) in enumerate(everyone)}, wait=1700, steps=13)
    clip.pause("1 + 2 + 3 + 4 + 1 + 1 = 12 pupils", 2200)
    begun = 0
    for column, (books, many) in enumerate(TABLE):
        names = []
        for n in range(begun, begun+many):
            names += towers.add(n, books, "b", PEACH)
        middle = (TWELVE[begun]+TWELVE[begun+many-1])/2
        begun += many
        said = ("%d pupil read %d" if many == 1 else "%d pupils read %d each") % (many, books)
        go(clip, said, {**towers.row(), "t%d" % column: Piece(str(books*many), middle, 313, 22,
                                                             RUST)},
           start=dict.fromkeys(names,
                               clip.row["v%d" % column]), wait=1500, steps=8 if books else 4,
           hot=["v%d_" % column, "f%d_" % column, "t%d" % column])
    go(clip, "Add up the towers", write("sum", "0 + 2 + 6 + 16 + 5 + 7 = 36", 166, RUST, 21, 176),
       wait=2500, steps=6, hot=["sum"])
    clip.finish("12 pupils read 36 books", "Reading 0 still counts", ["sum"], y=200, x=130)
    return clip


GROUPS = (0, 3), (2, 3), (4, 5), (6, 1)         # Where each class starts, and its pupils
MAYBE = ((.2, .9, 1.5), (2.3, 2.9, 3.7), (4.1, 4.5, 4.9, 5.3, 5.8), (6.4,))
OR_ELSE = ((.8, 1.4, 1.8), (2.1, 2.6, 3.2), (4.4, 4.8, 5.2, 5.5, 5.9), (7.6,))


def use_middles(hand):
    """The answers have been lost, so everyone in a group is treated as its middle."""
    clip = begin(hand)
    line = NumberLine("n", 0, 8, 180)

    def crowd(places):
        """Pupils somewhere in their groups, on three heights so that none is hidden."""
        return {"d%d.%d" % (g, i): Dot(line.x(v), 160-20*(i % 3), GREEN, 15, 15)
                for g, group in enumerate(places) for i, v in enumerate(group)}
    rooms = {"g%d" % g: Box(line.x(first+1), 122, 118, 114, PAPER if g % 2 else MINT)
             for g, (first, _) in enumerate(GROUPS)}
    clip.row = {**rooms, **line.pieces(), **crowd(MAYBE)}
    clip.pause("We only know which group they're in", 2600)
    go(clip, "They could be anywhere in it", crowd(OR_ELSE), wait=900, steps=9)
    go(clip, "They could be anywhere in it", crowd(MAYBE), wait=900, steps=9)
    middles = {"m%d" % g: Piece(str(first+1), line.x(first+1), 205, 24, RUST)
               for g, (first, _) in enumerate(GROUPS)}
    clip.row = {**without(clip.row, *("nn%d" % (first+1) for first, _ in GROUPS)), **middles}
    clip.pause("So use the middle of each group", 2000, list(middles))
    stacks = {"d%d.%d" % (g, i): Dot(line.x(first+1), 168-19*i, RUST, 15, 15)
              for g, (first, many) in enumerate(GROUPS) for i in range(many)}
    go(clip, "So use the middle of each group", stacks, wait=1800, steps=12)
    for g, (first, many) in enumerate(GROUPS):
        x, middle = line.x(first+1), first+1
        go(clip, "%d pupil at %d" % (many, middle) if many == 1 else "%d pupils at %d" % (
            many, middle), {"t%d" % g: Piece("%d × %d = %d" % (many, middle, many*middle), x, 242,
                                            18)}, wait=1150, steps=5, hot=["m%d" % g, "t%d" % g])
    go(clip, "Add them for the total. It's an estimate", write("sum", "3 + 9 + 25 + 7 = 44", 280,
       FOREST, 27), wait=2500, steps=5, hot=["sum"])
    clip.pinch({"mean": ["sum"]}, {**without(clip.row, "sum"), **write(
        "mean", "44 ÷ 12 = 3.67", 280, RUST, 31)}, "Divide by all 12 pupils")
    clip.pause("Divide by all 12 pupils", 2300, ["mean"])
    clip.finish("The mean is about 3.67 books", "3.67 is rounded to 2 decimal places", ["mean"],
                y=322)
    return clip


WHOLE = (("Year", "Fiction", "Other", "Total"), ("Year 7", "7", "5", "12"),
         ("Year 8", "9", "3", "12"), ("Total", "16", "8", "24"))


def which_whole(hand):
    """Of Year 8 means that Year 8 is the whole. Nobody else is in the fraction."""
    clip = begin(hand)
    row = {}
    for j, words in enumerate(WHOLE):
        for i, text in enumerate(words):
            row.update(card("r%d.%d" % (j, i), text, 136+110*i, 82+42*j, 106, 38,
                            SKY if not j else MINT, 21))
    clip.row = row
    clip.pause("What fraction of Year 8 chose fiction?", 2800)
    year = {k: v._replace(colour=PEACH) if isinstance(v, Box) else v
            for k, v in row.items() if k.startswith("r2.")}
    clip.row = {**row, **year}
    clip.pause("Of Year 8. So only look at Year 8", 2300)
    heads = {k: v for k, v in row.items() if k.startswith("r0.")}
    up = {k: v._replace(y=124) for k, v in year.items()}
    go(clip, "Nobody in Year 7 is part of this", {**heads, **up}, ["r1.*", "r3.*"], wait=2000,
       steps=11)
    xs = [82 + 36*i + 16*(i//3) for i in range(12)]
    dots = {"d%d" % i: Dot(x, 190, RUST, 25, 25, i > 8) for i, x in enumerate(xs)}
    go(clip, "9 of these 12 chose fiction", dots, start={
        k: up["r2.1" if i < 9 else "r2.2"] for i, k in enumerate(dots)}, wait=2100, steps=12)
    size = dict(size=34, x=300)
    one = working(clip, "a", [Over("9", "12")], 268, {0: RUST}, **size)
    go(clip, "9 out of 12", one, wait=1900, steps=5)
    boxes = {"g%d" % i: Box(xs[3*i+1], 190, 114, 42, PEACH if i < 3 else MINT)
             for i in range(4)}
    go(clip, "Put them in threes", boxes, wait=1900, steps=6)
    both = working(clip, "a", [Over("9", "12"), "=", Over("3", "4")], 268, {0: RUST, 2: RUST},
                   **size)
    go(clip, "3 of the 4 groups chose fiction", both, wait=2100, steps=8)
    clip.finish("3/4 of Year 8 chose fiction", "Dividing by 24 would count Year 7 as well",
                y=325)
    return clip


def average(example, make, title, heading="AVERAGES", height=345):
    return Drawing(example, make, height, "", heading, title, BLUE)


LIST = ("0, 1, 1, 2, 2, 2, 4, 4, 4, 4, 5, 7",)
STORIES = {
    "share_out": average(("total of 36 … 12 pupils",), share_out, "Level the towers"),
    "rebuild_total": average(("Eight … mean of 4 books",), rebuild_total, "Build the towers"),
    "one_missing": average(("3, 5, 8, 4",), one_missing, "Fill the last tower"),
    "two_groups": average(("4 pupils … mean of 1 … 8 pupils … mean of 4",), two_groups,
                          "Share them all"),
    "two_middle": average(("8, 1, 3, 6, 2, 4",), two_middle, "Meet in the middle"),
    "middle_places": average(LIST, middle_places, "Open up the table", "TABLES"),
    "pupils_or_books": average(LIST, pupils_or_books, "Give each pupil a tower", "TABLES"),
    "use_middles": average(("0 ≤ b < 2",), use_middles, "Move to the middle", "TABLES"),
    "which_whole": average(("Year 8 chose fiction",), which_whole, "Find the whole", "TABLES"),
}
