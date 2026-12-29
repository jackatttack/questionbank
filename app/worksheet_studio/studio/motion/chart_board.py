"""Pictures of data that can be opened, rolled up, turned and tested.

Role: clean · Part of: worksheet_studio/motion · Pure

Displays, pie charts, samples and scatter graphs. A pupil is always one dot
or one slice, so a share can be counted as well as measured.
"""
from questionbank import statistics_stories as story
from studio.card_ink import BLUE, FOREST, GREEN
from studio.card_kit import MINT, PEACH, RUST
from .board import Box, Dot, Drawing, Path, Piece, Stroke, between
from .chart import Axes, around, begin, rolled, sector, spoke
from .figure import SIDE, line, note, rim
from .strip import go, without, write

# ---- Settings (editable) ---------------------------------------------
FAINT = "CFDDD3"        # Squares, and dots that nobody is asking about


# ---- Displays -------------------------------------------------------------
def cut_axis(hand):
    """Let the bottom of the chart back in, and the difference shrinks."""
    clip = begin(hand)
    low, top, xs = 284, 84, (150, 262)

    def chart(start):
        """The two bars when the axis starts at this number."""
        def y(v):
            return low - (low-top)*(v-start)/(60-start)
        row = {"foot": Stroke(84, low, 330, low), "side": Stroke(84, low, 84, top-8)}
        for name, x, count, colour, tint in (("f", xs[0], 56, GREEN, MINT),
                                             ("s", xs[1], 60, RUST, PEACH)):
            hidden = y(52)
            if low-hidden > 1:
                row[name+"low"] = Box(x, (low+hidden)/2, 70, low-hidden, tint)
            row[name+"up"] = Box(x, (hidden+y(count))/2, 70, hidden-y(count), colour)
            row[name+"n"] = Piece(str(count), x, y(count)-20, 24, colour)
        row["ns"] = Piece(str(round(start)), 62, low, 20, RUST)
        row["n60"] = Piece("60", 62, top, 18)
        if low-y(52) > 24:
            row["n52"] = Piece("52", 62, y(52), 18)
        return row
    clip.row = {**chart(52), "tf": Piece("Friday", xs[0], 304, 19), "ts": Piece("Saturday", xs[1],
                                                                             304, 19)}
    clip.pause("Did twice as many come on Saturday?", 2700)
    clip.pause("One bar is twice as high", 2000)
    clip.pause("But look where the axis starts", 2200, ["ns"])
    go(clip, "Every bar has 52 people hidden", note("a", "starts at 52", 110, RUST), wait=2100,
       steps=5)

    def back(first, last):
        return lambda t: {**{k: None for k in ("flow", "slow", "n52", "a")}, **chart(
            between(first, last, t))}
    clip.drive(back(52, 0), "Let them back in", 26)
    clip.pause("Now the axis starts at 0", 2300, ["ns"])
    go(clip, "Take away to compare them", note("b", "60 − 56 = 4", 130, RUST, 32), wait=2200,
       steps=5, hot=["b"])
    clip.finish("Only 4 more people came", "56 × 2 = 112, not 60", ["b"], y=180, x=SIDE)
    return clip


def symbol_key(hand):
    """Open each symbol to see its runners. Half a symbol is half of them."""
    clip = begin(hand)
    xs, y, r = (100, 225, 350, 490), 130, 46

    def circle(name, x, colour=GREEN, dash=0, first=90, size=360):
        points = [around((x, y), -a, r) for a in range(first-90, first-90+size+1, 6)]
        return {name: Path(tuple(points), colour, 3, "", True, 1, dash)}

    def six(k, x):
        """Three runners in each half of the symbol."""
        return {"d%d.%d" % (k, i): Dot(x+(-15 if i < 3 else 15), y+22*(i % 3-1), GREEN, 14, 14)
                for i in range(6)}
    clip.row = {**{k: v for i in range(3) for k, v in circle("c%d" % i, xs[i]).items()},
                **circle("c3", xs[3], size=180),
                **write("key", "One full circle stands for 6 runners", 285, FOREST, 22)}
    clip.pause("How many runners is this?", 2700)
    for i in range(3):
        go(clip, "Each full circle is 6 runners", {**six(i, xs[i]), "n%d" % i: Piece(
            "6", xs[i], 208, 30, GREEN)}, wait=900, steps=6)
    clip.pause("What about the half?", 2100)
    whole = circle("ghost", xs[3], RUST, 7)
    other = {k: v._replace(colour=RUST) for k, v in six(3, xs[3]).items() if k[-1] > "2"}
    go(clip, "A full one would be 6", {**whole, **six(3, xs[3]), **other}, wait=2000, steps=7)
    clip.row["cut"] = Stroke(xs[3], y-62, xs[3], y+62, RUST, 3)
    clip.pause("Cut it in half", 1600)
    away = {k: v._replace(x=v.x+42) for k, v in other.items()}
    go(clip, "3 on each side", away, wait=900, steps=8)
    go(clip, "So half a circle is 3 runners", {"n3": Piece("3", xs[3]-21, 208, 30, RUST)},
       ["ghost", "cut", *other], wait=2100, steps=7, hot=["n3"])
    go(clip, "Add them up", write("sum", "6 + 6 + 6 + 3 = 21", 258, RUST, 34), ["key"], wait=2100,
       steps=6, hot=["sum"])
    clip.finish("21 runners entered", "It isn't 4 symbols, and it isn't 3 and a half runners",
                ["sum"], y=305)
    return clip


# ---- Pie charts -------------------------------------------------------------
def share_turn(hand):
    """A row of 18 pupils is rolled up into a pie, so each has the same slice."""
    clip = begin(hand)
    radius, foot = 104, 296

    def pie(t):
        return rolled("p", 18, 7, (between(300, 178, t), foot), radius, 500, 62, t)
    clip.row = pie(0)
    clip.pause("18 pupils in a row. 7 chose the relay", 2700)
    clip.pause("What angle will the 7 get?", 2000)
    clip.drive(pie, "Roll them up into a pie chart", 26)
    clip.pause("Everyone gets the same slice", 2000)
    go(clip, "A full turn is 360°", note("a", "360° ÷ 18 = 20°", 110, GREEN), wait=2400, steps=5)
    centre = 178, foot-radius
    one = sector("one", centre, 0, 20, radius+13)
    go(clip, "Each pupil is 20°", {**one, "one_": Piece("20°", *around(centre, 12, radius+30), 20,
                                                        RUST)}, wait=1900, steps=5)
    clip.row = without(clip.row, "one", "one_")

    def turn(t):
        angle = 140*t
        edge = rim("arc", centre, 90, -max(angle, 1), radius+12, RUST, 5)
        return {**edge,
                "deg": Piece("%d°" % (20*int(angle/20+1e-6)), *around(centre, 62, radius+42),
                                     24, RUST)}
    clip.drive(turn, "Count round 7 slices", 15, wait=1500)
    go(clip, "7 slices of 20°", note("b", "7 × 20° = 140°", 170, RUST), wait=2200, steps=5,
       hot=["b"])
    clip.finish("The relay gets 140°", "18 × 20° = 360°", ["b"], y=218, x=SIDE)
    return clip


def reverse_sector(hand):
    """Turn a copy of the slice to see how many of them fill the pie."""
    clip = begin(hand)
    at, radius = (176, 188), 118
    clip.row = {**rim("rim", at, 90, 360, radius), **sector("s0", at, 0, 120, radius),
                "t0": Piece("120°", *around(at, 60, 66), 26, RUST),
                **note("a", "42 pupils altogether", 84)}
    clip.pause("How many pupils are in the orange part?", 2900)
    for k in (1, 2):
        clip.drive(lambda t: sector("s%d" % k, at, 120*(k-1+t), 120, radius, GREEN),
                   "How many times does it fit?", 13)
        clip.pause("How many times does it fit?", 700)
    clip.pause("3 of them fill the pie", 2000)
    go(clip, "So the orange part is one third", note("b", "360 ÷ 120 = 3", 134, GREEN), wait=2200,
       steps=5)
    names = {"t%d" % k: Piece("14", *around(at, 60+120*k, 66), 34, GREEN if k else RUST)
             for k in range(3)}
    go(clip, "Share the 42 pupils between the 3 parts", {**note("c", "42 ÷ 3 = 14", 184, RUST, 32),
       **names}, wait=2500, steps=7,
       hot=["c"])
    clip.finish("14 pupils chose it", "14 + 14 + 14 = 42", ["c"], y=236, x=SIDE)
    return clip


def share_or_count(hand):
    """Give every pupil the same space, and the bigger house has the bigger pie."""
    clip = begin(hand)
    places = (150, 160), (430, 160)

    def pies(small, large, spokes=True):
        row = {}
        for name, at, radius, angle, cuts in (("o", places[0], small, 135, 8),
                                              ("a", places[1], large, 90, 4)):
            row.update({**rim(name+"rim", at, 90, 360, radius), **sector(name+"s", at, 0, angle,
                                                                         radius)})
            if spokes:
                for k in range(cuts):
                    row.update(spoke("%sk%d" % (name, k), at, 360*k/cuts, radius))
        return row
    names = {"to": Piece("Oak: 16 pupils", 150, 284, 21),
             "ta": Piece("Ash: 52 pupils", 430, 284, 21)}
    clip.row = {**pies(82, 82, False), **names}
    clip.pause("The orange parts are sprinters", 2300)
    clip.pause("Which house has more sprinters?", 2400)
    go(clip, "Cut each pie to match its slice", pies(82, 82), wait=1900, steps=7)

    def written(name, at, count, each, reach, size=22):
        return {"%sn%d" % (name, k): Piece(str(each), *around(at, 360*(k+.5)/count, reach), size,
                                           RUST if k < (3 if name == "o" else 1) else FOREST)
                for k in range(count)}
    go(clip, "16 ÷ 8 = 2 pupils in each piece", written("o", places[0], 8, 2, 58), wait=2200,
       steps=5)
    go(clip, "52 ÷ 4 = 13 pupils in each piece", written("a", places[1], 4, 13, 48), wait=2200,
       steps=5)
    go(clip, "Count the sprinters", {
        "so": Piece("3 × 2 = 6", 150, 317, 23, RUST), "sa": Piece("1 × 13 = 13", 430, 317, 23,
                                                                  RUST)},
       wait=2400, steps=5, hot=["so", "sa"])
    # A pupil has the same area in both when the areas are in the ratio 16 : 52.
    large = 104
    small = large*(16/52)**.5

    def resize(t):
        a, b = between(82, small, t), between(82, large, t)
        return {**pies(a, b), **written("o", places[0], 8, 2, 58*a/82, round(22*a/82)), **written(
            "a", places[1], 4, 13, 48*b/82)}
    clip.drive(resize, "Now give every pupil the same space", 14, wait=2400)
    clip.pause("Oak has the bigger share of its pupils", 2200, ["so"])
    clip.finish("Ash has more sprinters. 13 is more than 6", "", ["sa"])
    return clip


# ---- Samples ----------------------------------------------------------------
CLUB, SCHOOL = (12, 4), (12, 20)         # Rows and columns of dots


def never_asked(hand):
    """At the club, only club members can be picked. Across the school, anyone can."""
    clip = begin(hand)

    def place(row, column):
        return 86+22.5*column, 66+15*row

    def ink(column):
        return GREEN if column < 4 else RUST
    school = {"p%d.%d" % (r, c): Dot(*place(r, c), ink(c), 11, 11) for r in range(12)
              for c in range(20)}
    names = {"club": Piece("48 in the book club", 122, 252, 18, GREEN),
             "rest": Piece("192 who aren't", 390, 252, 18, RUST)}
    clip.row = {**school, **names}
    clip.pause("240 pupils. Do they read for fun?", 2500)
    clip.pause("What if we only ask at the book club?", 2300)

    def sample(picks):
        return {"s%d" % i: Dot(135+30*i, 288, ink(c), 20, 20) for i, (r, c) in enumerate(picks)}

    def start(picks):
        return {"s%d" % i: school["p%d.%d" % p] for i, p in enumerate(picks)}
    inside = [(0, 2), (1, 0), (2, 3), (3, 1), (4, 2), (5, 0), (6, 3), (7, 1), (8, 2), (9, 0),
              (10, 3), (11, 1)]
    go(clip, "Pick 12 pupils from the club", sample(inside), start=start(inside), wait=1900,
       steps=13)
    clip.pause("Everyone we ask is in the club", 2200)
    faded = {k: v._replace(colour=FAINT) for k, v in school.items() if int(k.split(".")[1]) > 3}
    clip.row.update(faded)
    clip.pause("These 192 could never be asked", 2700, ["rest"])
    clip.row = {**school, **names}
    clip.pause("So put everybody's name in", 1900)
    across = [(7, 13), (2, 8), (10, 1), (5, 17), (0, 11), (9, 6), (3, 15), (11, 10), (6, 4),
              (1, 19), (8, 2), (4, 9)]
    go(clip, "Now pick 12 at random", sample(across), start=start(across), wait=2200, steps=13)
    clip.pause("Now anybody could be asked", 2100)
    clip.finish("Ask across the whole school", "Club members may read more than most", y=322)
    return clip


def same_fraction(hand):
    """One from every four, in each year, keeps the years in proportion."""
    clip = begin(hand)
    years, rows = (("Year 7", 24), ("Year 8", 16), ("Year 9", 8)), (82, 146, 210)
    picks = {0: (2, 0, 3, 1, 1, 2), 1: (1, 3, 0, 2), 2: (0, 3)}       # At random in each four
    dots, names = {}, {}
    for k, ((year, many), y) in enumerate(zip(years, rows)):
        names["y%d" % k] = Piece(year, 54, y, 21)
        for i in range(many):
            dots["d%d.%d" % (k, i)] = Dot(116+19*(i//2), y-10+20*(i % 2), GREEN, 15, 15)
    clip.row = {**dots, **names}
    clip.pause("48 members. We want a sample of 12", 2700)
    clip.pause("How many from each year?", 1900)
    go(clip, "12 out of 48 is 1 out of every 4", write("a", "48 ÷ 12 = 4", 284, FOREST, 27),
       wait=2300, steps=5)
    grouped = {}
    for k, y in enumerate(rows):
        for i in range(years[k][1]):
            grouped["d%d.%d" % (k, i)] = dots["d%d.%d" % (k, i)]._replace(
                x=118+60*(i//4)+20*(i % 4//2))
    boxes = {"b%d.%d" % (k, g): Box(128+60*g, y, 48, 48, MINT) for k, y in enumerate(rows)
             for g in range(years[k][1]//4)}
    go(clip, "Put each year into fours", {**boxes, **grouped}, wait=1800, steps=10)
    chosen = ["d%d.%d" % (k, 4*g+p) for k in picks for g, p in enumerate(picks[k])]
    clip.row.update({n: clip.row[n]._replace(colour=RUST) for n in chosen})
    clip.pause("Pick 1 at random from every 4", 2300)
    for k, (year, many) in enumerate(years):
        go(clip, "%d from %s" % (many//4, year), {"n%d" % k: Piece(
            "%d ÷ 4 = %d" % (many, many//4), 530, rows[k], 23, RUST)}, wait=1300, steps=5,
           hot=["n%d" % k])
    line_up = {n: clip.row[n]._replace(x=113+34*i, y=284, wide=22, high=22)
               for i, n in enumerate(chosen)}
    go(clip, "Here's the sample", line_up, ["a"], wait=1700, steps=12)
    clip.pause("6 + 4 + 2 = 12", 2100, ["n0", "n1", "n2"])
    clip.finish("Take the same fraction of each year",
                "Half of the club is in Year 7, and so is half of the sample",
                y=322)
    return clip


def same_gap(hand):
    """One place from each four in the list, always the same step apart."""
    clip = begin(hand)

    def at(n):
        """The list goes along in fours, with a space after each four."""
        n -= 1
        return 62+39*(n % 8)+18*(n % 8//4), 80+41*(n//8)
    names = {}
    for n in range(1, 49):
        x, y = at(n)
        names.update({"b%d" % n: Box(x, y, 34, 32, MINT), "n%d" % n: Piece(str(n), x, y, 19)})
    clip.row = names
    clip.pause("A list of 48 names. We want 12", 2500)
    go(clip, "That's 1 name in every 4", note("a", "48 ÷ 12 = 4", 100, GREEN), wait=2300, steps=5)

    def pick(*places):
        for n in places:
            clip.row["b%d" % n] = clip.row["b%d" % n]._replace(colour=PEACH)

    def ring(n, spread=22):
        x, y = at(n)
        return {"ring": Path(((x-spread, y-spread+1), (x+spread, y-spread+1),
                              (x+spread, y+spread-1),
                              (x-spread, y+spread-1)), RUST, 4)}
    go(clip, "Choose a start at random from 1 to 4", ring(3), wait=1100, steps=5)
    pick(3)
    clip.pause("Say it's 3", 1600)
    for count, n in enumerate((4, 5, 6, 7), 1):
        clip.row.update(ring(n))
        clip.pause("Count on 4 from there: %d" % count, 520)
    pick(7)
    clip.pause("So the next one is 7", 1700)
    for n in range(11, 48, 4):
        go(clip, "Keep adding 4", ring(n), wait=60, steps=3)
        pick(n)
        clip.pause("Keep adding 4", 330 if n > 15 else 700)
    clip.row = without(clip.row, "ring")
    clip.pause("One from every four, all the way down", 2300)
    go(clip, "That's 12 names", {**note("b", "3, 7, 11, 15", 160, RUST), **note(
        "c", "and on to 47", 194, RUST)}, wait=2000, steps=5)
    clip.finish("Take every fourth name", "The start is random", y=250, x=SIDE)
    return clip


# ---- Scatter graphs -----------------------------------------------------------
def how_close(hand):
    """Measure every cross from the line, then lay the gaps end to end."""
    clip = begin(hand)
    graphs = Axes(36, 66, 266, 232, 0, 11, 0, 12), Axes(330, 66, 560, 232, 0, 11, 0, 12)
    data = story.STRONG, story.WEAK
    clip.row = {}
    for axes, points, name, x in zip(graphs, data, "ab", (152, 446)):
        axes.lay(clip)
        clip.row.update({**axes.crosses(name, points), name+"t": Piece(name.upper(), x, 250, 26)})
    clip.pause("Which one has stronger correlation?", 2700)
    clip.pause("B is steeper, but is it stronger?", 2200)
    fits = [tuple(map(float, story.best_line(points))) for points in data]
    go(clip, "Draw a line of best fit on each", {
        name+"fit": axes.join("f", (.5, .5*m+c), (10.5, 10.5*m+c), GREEN)["f"]
        for axes, name, (m, c) in zip(graphs, "ab", fits)}, wait=1900, steps=10)
    gaps = {}
    for axes, points, name, (m, c) in zip(graphs, data, "ab", fits):
        for i, (x, y) in enumerate(points):
            gaps["%sg%d" % (name, i)] = axes.join("g", (x, m*x+c), (x, y), RUST, 4)["g"]
    go(clip, "How far is each cross from the line?", gaps, wait=2300, steps=8)
    laid = {}
    for name, y in (("a", 276), ("b", 298)):
        edge = 46
        for i in range(10):
            gap = gaps["%sg%d" % (name, i)]
            size = abs(gap.y2-gap.y1)
            laid["%sg%d" % (name, i)] = Stroke(edge, y, edge+size, y, RUST, 7)
            edge += size
    ends = {"ka": Piece("A", 24, 276, 20), "kb": Piece("B", 24, 298, 20)}
    go(clip, "Put all the gaps end to end", {**laid, **ends}, wait=2500, steps=15)
    clip.pause("The gaps in A are tiny", 2100, (), [["at"]])
    clip.finish("A is stronger. Its crosses stay near the line",
                "Steep only tells you about the slope",
                ["at"], y=325)
    return clip


def which_line(hand):
    """Slide the high line down and tilt the flat one until each fits."""
    clip = begin(hand)
    axes = Axes(44, 66, 330, 292, 0, 11, 0, 12)
    axes.lay(clip)
    points = story.MIDDLING
    m, c = map(float, story.best_line(points))

    def fit(slope, start, colour=RUST):
        return axes.join("fit", (.6, slope*.6+start), (10.4, slope*10.4+start), colour, 4)
    clip.row = {**axes.crosses("p", points), **fit(7/9, 29/9), **note("name", "Line A", 84, RUST)}
    clip.pause("Is this a good line of best fit?", 2600)
    go(clip, "Every cross is underneath it", {**note("up", "0 above", 128), **note(
        "down", "10 below", 162)}, wait=2200, steps=5)
    clip.row = without(clip.row, "up", "down")
    clip.drive(lambda t: fit(between(7/9, m, t), between(29/9, c, t), GREEN if t == 1 else RUST),
               "It's too high, so slide it down", 13)
    clip.pause("Now they're on both sides, all the way along", 2400)
    # Line C begins again from the start, so it isn't mistaken for the last one.
    middle = sum(x for x, _ in points)/10
    height = m*middle+c
    clip.row = {**axes.crosses("p", points), **fit(0, 5), **note("name", "Line C", 84, RUST)}
    clip.pause("What about this one?", 2300)
    go(clip, "Low crosses on the left, high on the right",
       {**note("l", "all below at first", 128), **note(
        "r", "all above at the end", 162)}, wait=2700, steps=5)
    clip.row = without(clip.row, "l", "r")

    def tilt(t):
        slope = m*t
        level = between(5, height, t)
        return fit(slope, level-slope*middle, GREEN if t == 1 else RUST)
    clip.drive(tilt, "It's too flat, so tilt it", 13)
    clip.row.update(note("name", "Line B", 84, GREEN))
    clip.pause("That's line B. It follows the trend", 2300, (), [["name"]])
    clip.finish("Look on both sides, all the way along", "It can miss (0, 0)", (),
                [["name"]], y=140, x=SIDE)
    return clip


def too_far(hand):
    """Follow the line past the data until it says something that can't happen."""
    clip = begin(hand)
    axes = Axes(60, 74, 372, 282, 0, 12, 0, 12)
    axes.lay(clip, range(0, 13, 2), range(2, 13, 2), (range(13), range(13)),
             ("Practice hours", "Hits out of 10"))
    crosses = axes.crosses("p", story.THROWS)
    fit = axes.join("fit", (2, 3), (8, 9), GREEN, 4)
    clip.row = {**crosses, **fit}
    clip.pause("Everyone had 10 throws", 2300)
    clip.pause("What would 10 hours of practice give?", 2500)
    corners = [axes.at(*p) for p in ((2, 0), (8, 0), (8, 12), (2, 12))]
    clip.row = {"seen": Path(tuple(corners), GREEN, 1, MINT), **clip.row}
    clip.pause("We only asked people with 2 to 8 hours", 2500)
    go(clip, "Carry the line on", axes.join("on", (8, 9), (11, 12), RUST, 3, 8), wait=1500,
       steps=9)
    go(clip, "Go up from 10 hours", axes.join("up", (10, 0), (10, 11), RUST, 3), wait=900, steps=8)
    go(clip, "It says 11 hits", {**axes.point("end", 10, 11, RUST, 13), **note(
        "a", "11 hits", 110, RUST, 32)}, wait=2100, steps=5, hot=["a"])
    go(clip, "But they only get 10 throws", {**axes.join("cap", (0, 10), (12, 10), FOREST, 4),
       **note("b", "10 throws", 158, FOREST, 30)}, wait=2500, steps=9)
    clip.pause("Nobody can hit 11 out of 10", 2200, ["a"])
    clip.finish("Don't trust it past the data", "Patterns can change", y=206, x=SIDE)
    return clip


def data(example, make, heading, title):
    return Drawing(example, make, 345, "", heading, title, BLUE)


STORIES = {
    "cut_axis": data(("56 to 60", "from 56 … to 60"), cut_axis, "MISLEADING CHARTS",
                     "Bring back the bottom"),
    "symbol_key": data(("symbol stands for 6 runners",), symbol_key, "PICTOGRAMS",
                       "Open the symbols"),
    "share_turn": data(("7 out of 18",), share_turn, "PIE CHARTS", "Roll up a row"),
    "reverse_sector": data(("120° … 42 people",), reverse_sector, "PIE CHARTS", "Turn the slice"),
    "share_or_count": data(("16 pupils … 52 pupils",), share_or_count, "PIE CHARTS",
                           "Count the people"),
    "never_asked": data(("pupils in the book club", "pupils at a book club"), never_asked,
                        "SAMPLING", "Who can be picked?"),
    "same_fraction": data(("48 members of a club",), same_fraction, "SAMPLING",
                          "One in every four"),
    "same_gap": data(("list has 48 pupils",), same_gap, "SAMPLING", "Count along the list"),
    "how_close": data(("Graph A is steeper than graph B",), how_close, "SCATTER GRAPHS",
                      "Measure the gaps"),
    "which_line": data(("Line B fits best",), which_line, "SCATTER GRAPHS", "Move the line"),
    "too_far": data(("hits out of 10",), too_far, "SCATTER GRAPHS", "Carry the line on"),
}
