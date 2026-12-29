"""One race, told as a histogram, a running total and a box plot.

Role: clean · Part of: worksheet_studio/motion · Pure

Every square of a histogram here is one runner: one minute across, and one
runner a minute up. So a bar can be cut up, moved and counted.
"""
from questionbank import statistics_stories as story
from studio.card_ink import BLUE, FOREST, GREEN
from studio.card_kit import MINT, PEACH, RUST
from .board import Box, Dot, Drawing, Path, Piece, Stroke
from .chart import Axes, begin
from .figure import arrow, line, note
from .strip import brace, go, without, write

# ---- Settings (editable) ---------------------------------------------
RACE = (16, 20, 8), (20, 24, 24), (24, 30, 24), (30, 42, 24)    # From, to, runners
SO_FAR = (16, 0), (20, 8), (24, 32), (30, 56), (42, 80)
TIME, RATE = "Finish time (minutes)", "Runners per minute"


# ---- Histograms ---------------------------------------------------------
def equal_area(hand):
    """Cut the tall bar and stand its halves side by side. No tile is lost."""
    clip = begin(hand)
    size, base = 17, 288

    def block(name, left, wide, high, colour=MINT):
        """Tiles in rows from the foot, so tile 0 is at the bottom left."""
        return {"%s%d" % (name, i): Box(left+size*(i % wide+.5), base-size*(i//wide+.5), size,
                                        size, colour) for i in range(wide*high)}

    def under(name, text, middle, colour=FOREST):
        return {name: Piece(text, middle, 308, 22, colour)}
    clip.row = {**block("a", 40, 2, 12), **block("b", 250, 4, 6),
                **block("c", 400, 8, 3), **under("ta", "A", 57), **under("tb", "B", 284),
                **under("tc", "C", 468)}
    clip.pause("Each tile is one runner", 2200)
    clip.pause("Which group has the most runners?", 2500)

    def halve(caption, wide, high):
        """The top half of the bar goes down beside the bottom half."""
        left = 40
        old = [clip.row["a%d" % i] for i in range(24)]
        for i in range(24):
            clip.row["a%d" % i] = old[i]._replace(colour=PEACH if i >= 12 else MINT)
        cut = base - size*high/2
        clip.row["cut"] = Stroke(left-12, cut, left+size*wide+12, cut, RUST, 3)
        clip.pause(caption, 1500)
        after = without(clip.row, "cut")
        for i in range(12, 24):
            box = after["a%d" % i]
            after["a%d" % i] = box._replace(x=box.x+size*wide, y=box.y+size*high/2)
        up = {n: v for n, v in after.items() if n not in ["a%d" % i for i in range(12, 24)]}
        after = {**up, **{"a%d" % i: after["a%d" % i] for i in range(12, 24)},
                 "ta": clip.row["ta"]._replace(x=left+size*wide)}
        clip.glide(after, "Stand the halves side by side", {
            "a%d" % i: 14 for i in range(12, 24)}, steps=13)
        # Number the tiles by rows again, now that the bar is wider.
        tiles = sorted((after.pop("a%d" % i) for i in range(24)), key=lambda b: (-b.y, b.x))
        clip.row = {**after, **{"a%d" % i: b for i, b in enumerate(tiles)}}
    halve("Cut A in half", 2, 12)
    clip.pause("Now it's the same shape as B", 2100)
    halve("Cut it in half again", 4, 6)
    clip.pause("And now it's the same shape as C", 2100)
    clip.row = {**clip.row, **{"a%d" % i: clip.row["a%d" % i]._replace(colour=MINT)
                               for i in range(24)}}
    go(clip, "They all have 24 runners", {
        "sa": Piece("8 × 3 = 24", 108, 212, 24, GREEN), "sb": Piece("4 × 6 = 24", 284, 164, 24),
        "sc": Piece("8 × 3 = 24", 468, 212, 24)}, wait=2500, steps=6)
    clip.finish("The area counts the runners, not the height", "2 × 12 = 24 as well", y=332)
    return clip


def draw_bar(hand):
    """48 runners are dealt out to 6 minutes, a row at a time."""
    clip = begin(hand)
    axes = Axes(66, 78, 330, 278, 24, 30, 0, 8)
    axes.lay(clip, range(24, 31), range(1, 9), titles=(TIME, RATE))
    heap = {"r%d" % i: Box(425+18*(i % 8), 128+18*(i//8), 18, 18, PEACH) for i in range(48)}
    clip.row = {**heap, "many": Piece("48 runners", 488, 96, 24, RUST)}
    clip.pause("48 runners took from 24 to 30 minutes", 2700)
    clip.pause("How high should the bar be?", 2000)
    minutes = {k: v for i in range(6) for k, v in
               brace("m%d" % i, axes.box("x", 24+i, 25+i, 0, .01)["x"],
                     "").items() if k[-1] != "_"}
    go(clip, "That's 6 minutes to share them over", {**minutes, **note(
        "wide", "30 − 24 = 6", 262, GREEN)}, wait=2100, steps=8)
    clip.row = without(clip.row, *minutes)
    dealt = axes.tiles("r", 24, 30, 8, PEACH)
    # The heap goes from its last row, so nothing is pulled out from underneath.
    for name, new in (("One for each minute", range(6)), ("And another for each", range(6, 12)),
                      ("Keep going until they've all gone", range(12, 48))):
        jobs = {}
        for i in new:
            tile = "r%d" % (47-i)
            jobs[tile] = dealt["r%d" % i]
        clip.row = {**without(clip.row, *jobs), **{n: clip.row[n] for n in jobs}}
        go(clip, name, jobs, wait=900 if len(jobs) == 6 else 1500,
           steps=10 if len(jobs) == 6 else 15)
    go(clip, "Each minute has 8 runners", note("a", "48 ÷ 6 = 8", 150, RUST, 32), ["many"],
       wait=2400, steps=6, hot=["a"])
    go(clip, "So the bar is 8 high", {**axes.join("top", (24, 8), (30, 8), RUST, 4),
       **note("b", "8 per minute", 200)}, wait=2100, steps=6)
    clip.finish("Frequency density = frequency ÷ width", "Check: 6 × 8 = 48", ["a"], y=310, x=488)
    return clip


def whole_race(clip, up, base=286, titles=True):
    """The histogram of the race, in squares. Returns its axes and its tiles."""
    axes = Axes(62, 100, 504, base, 16, 42, 0, 6)
    axes.lay(clip, [row[0] for row in RACE]+[42], up, titles=(TIME if titles else "", RATE))
    row = {}
    for k, (start, end, many) in enumerate(RACE):
        row.update(axes.tiles("b%d." % k, start, end, many//(end-start), MINT))
    return axes, row


def missing_scale(hand):
    """The bar that you know is a ruler for the bar that you don't."""
    clip = begin(hand)
    axes, row = whole_race(clip, ())
    first = {"b0.%d" % i: row["b0.%d" % i]._replace(colour=PEACH) for i in range(8)}
    clip.row = {**row, **first, "one": Piece("8", 96, 208, 24, RUST)}
    clip.pause("The first bar holds 8 runners", 2500)
    clip.pause("How many runners are in the last bar?", 2300)
    end = axes.at(42, 0)[0]
    step = axes.at(20, 0)[0]-axes.at(16, 0)[0]
    for k in range(3):
        moved = {"c%d.%d" % (k, i): box._replace(x=box.x+step*(3.5+k)) for i, box in
                 enumerate(first.values())}
        go(clip, "How many times does it fit?", moved, start={
            "c%d.%d" % (k, i): box for i, box in enumerate(first.values())}, wait=500, steps=11)
        middle = sum(box.x for box in moved.values())/8
        clip.row["e%d" % k] = Piece("8", middle, 208, 24, RUST)
        clip.pause("How many times does it fit?", 700)
    places = {"x": (axes.at(30, 0)[0]+end)/2}
    go(clip, "The same height, and 3 times as wide", write("a", "3 × 8 = 24", 158, RUST, 32,
       places["x"]), wait=2500, steps=6, hot=["a"])
    go(clip, "Now you can find the scale as well", {**write("w", "8 ÷ 4 = 2", 110, GREEN, 25,
       places["x"])}, wait=1900, steps=5)
    numbers = {"y%d" % v: Piece(str(v), 47, axes.at(16, v)[1], 16, RUST if v == 2 else FOREST)
               for v in range(1, 7)}
    go(clip, "The first bar is 2 runners a minute", numbers, wait=2300, steps=7, hot=["y2"])
    clip.finish("The last bar holds 24 runners", "12 × 2 = 24 too", ["a"], y=76, x=places["x"])
    return clip


def part_bar(hand):
    """Cut the bar at 27 minutes and count what is on the left."""
    clip = begin(hand)
    axes, row = whole_race(clip, range(1, 7))
    clip.row = dict(row)
    clip.pause("How many took from 24 to 27 minutes?", 2900)
    bar = {"b2.%d" % i: row["b2.%d" % i]._replace(colour=PEACH) for i in range(24)}
    clip.row.update(bar)
    clip.pause("They're all in this bar", 1700)
    x, foot = axes.at(27, 0)
    go(clip, "Cut it at 27", {"cut": Stroke(x, axes.at(27, 4.6)[1], x, foot+7, RUST, 4),
       "at": Piece("27", x, foot+13, 16, RUST)}, wait=1700, steps=8)
    keep = [i for i in range(24) if i % 6 < 3]
    after = {k: v._replace(colour=MINT) if k in bar and int(k[3:]) not in keep else v
             for k, v in clip.row.items()}
    clip.row = after
    clip.pause("We only want the part before 27", 1700)
    lift = {"b2.%d" % i: Box(347+34*(i % 6), 172-26*(i//6), 34, 26, PEACH) for i in keep}
    clip.row = {**without(clip.row, *lift), **{n: clip.row[n] for n in lift}}
    go(clip, "Lift it out and count it", lift, wait=1400, steps=13)
    go(clip, "3 minutes across, and 4 runners a minute", {
        "across": Piece("3", 381, 199, 22, GREEN), "up": Piece("4", 315, 133, 22, GREEN)},
       wait=2100, steps=5)
    go(clip, "Count the squares", {"a": Piece("3 × 4 = 12", 520, 133, 27, RUST)}, wait=2100,
       steps=5, hot=["a"])
    clip.finish("About 12 runners", "if spread evenly", ["a"], y=172, x=520)
    return clip


# ---- Cumulative frequency -------------------------------------------------
def keep_earlier(hand):
    """Each group is lifted onto everyone who finished before it."""
    clip = begin(hand)
    xs, base, each = (105, 235, 365, 495), 284, 2.5
    many = [row[2] for row in RACE]

    def piece(name, group, column, below):
        high = many[group]*each
        y = base - below*each - high/2
        tint = PEACH if group % 2 else MINT
        return {name: Box(xs[column], y, 84, high, tint), name+"_": Piece(str(many[group]),
                                                                       xs[column], y, 21 if group else 17)}
    row = {}
    for k, (start, end, _) in enumerate(RACE):
        row.update(piece("g%d.%d" % (k, k), k, k, 0))
        row["t%d" % k] = Piece("%d to %d" % (start, end), xs[k], 302, 19)
    clip.row = row
    clip.pause("How many finished in each group", 2300)
    clip.pause("How many took under 30 minutes?", 2300)
    clip.row["t0"] = Piece("under 20", xs[0], 302, 19, RUST)
    clip.row["s0"] = Piece("8", xs[0], base-8*each-18, 25, RUST)
    clip.pause("Under 20 minutes, there are only 8", 1900)
    total = many[0]
    for k in (1, 2, 3):
        new, start, below = {}, {}, 0
        for g in range(k):
            name = "g%d.%d" % (g, k)
            new.update(piece(name, g, k, below))
            for end in ("", "_"):
                start[name+end] = clip.row["g%d.%d" % (g, k-1) + end]
            below += many[g]
        said = "Under %d includes everyone under %d" % (RACE[k][1], RACE[k][0])
        go(clip, said, {**new, **piece("g%d.%d" % (k, k), k, k, below),
           "t%d" % k: Piece("under %d" % RACE[k][1], xs[k], 302, 19, RUST)}, start=start,
           wait=800, steps=13)
        clip.row["s%d" % k] = Piece(str(total+many[k]), xs[k], base-(total+many[k])*each-16, 25,
                                    RUST)
        clip.pause("%d + %d = %d" % (total, many[k], total+many[k]), 1900, ["s%d" % k])
        total += many[k]
    clip.pause("So 56 took under 30 minutes", 2400, ["s2"])
    clip.finish("The last total is everybody", "8 + 24 + 24 + 24 = 80", ["s3"], y=331)
    return clip


def running_total(clip, right=368, left=66, base=274, numbers=(16, 20, 24, 30, 42)):
    axes = Axes(left, 74, right, base, 16, 42, 0, 80)
    axes.lay(clip, numbers, (20, 40, 60, 80), (range(16, 43, 2), range(0, 81, 10)),
             (TIME, "Runners under this time"))
    return axes


def upper_end(hand):
    """The group is only complete when its last minute is over."""
    clip = begin(hand)
    axes = running_total(clip)
    group = [t for t in story.RACE_A if 20 <= t < 24]
    foot = axes.base

    def runners(now):
        """One dot for each runner, along the foot. A dot fills in at the finish."""
        return {"r%d" % i: Dot(axes.at(t, 0)[0], foot-9-9*(i % 4), GREEN, 8, 8, t > now)
                for i, t in enumerate(group)}
    clip.row = {**axes.point("p0", 16, 0), **axes.point("p1", 20, 8),
                **note("a", "20 to 24 minutes", 90, GREEN), **note("b", "24 runners", 124, GREEN)}
    clip.pause("8 runners took under 20 minutes", 2300)
    clip.pause("Where does the next point go?", 2200)
    go(clip, "Here are the 24 in the next group", runners(20), wait=1700, steps=5)
    top = axes.at(20, 80)[1]

    def sweep(first, last):
        def make(t):
            now = first + (last-first)*t
            x = axes.at(now, 0)[0]
            return {**runners(now if t < 1 else last), "now": Stroke(x, foot, x, top, RUST, 3)}
        return make
    clip.drive(sweep(20, 22), "Watch the clock", 9)
    clip.pause("Halfway, and some are still running", 2200)
    clip.drive(sweep(22, 24), "Watch the clock", 9)
    clip.pause("They've all finished by 24, not before", 2300)
    go(clip, "Count everyone so far", note("c", "8 + 24 = 32", 176, RUST, 30), wait=1900, steps=5,
       hot=["c"])
    point = axes.point("p2", 24, 32, RUST, 13)
    go(clip, "So plot it at the end of the group", {**point, **note(
        "d", "(24, 32)", 222, RUST, 30)}, ["r*", "now"], wait=2100, steps=6, hot=["d"])
    go(clip,
       "Do the same for the others", {**axes.point("p3", 30, 56), **axes.point("p4", 42, 80)},
       wait=1500, steps=5)
    go(clip, "Join them up", {"l%d" % i: axes.join("l", a, b, GREEN)["l"] for i, (a, b) in
                              enumerate(zip(SO_FAR, SO_FAR[1:]))}, wait=1700, steps=9)
    clip.finish("Always plot at the upper end", "Start at (16, 0)", ["d"], y=264, x=488)
    return clip


def drawn(axes):
    return {**{"l%d" % i: axes.join("l", a, b, GREEN)["l"] for i, (a, b) in
               enumerate(zip(SO_FAR, SO_FAR[1:]))},
            **{k: v for i, p in enumerate(SO_FAR) for k, v in axes.point("p%d" % i, *p).items()}}


def read_off(clip, axes, name, a, corner, b, colour, caption, steps=8):
    """Go from one axis to the curve, then turn and go to the other one."""
    clip.drive(lambda t: arrow(name+"1", axes.at(*a), axes.at(*corner), t, colour), caption, steps)
    clip.row = without(clip.row, name+"1a", name+"1b")
    clip.drive(lambda t: arrow(name+"2", axes.at(*corner), axes.at(*b), t, colour), caption, steps)


def both_ways(hand):
    clip = begin(hand)
    axes = running_total(clip, numbers=(16, 20, 24, 42))
    clip.row = {**drawn(axes), **note("a", "under 28 minutes", 88, RUST),
                "x": Piece("28", *axes.at(28, 0), 17, RUST)}
    clip.row["x"] = clip.row["x"]._replace(y=axes.base+13)
    clip.pause("How many took under 28 minutes?", 2700)
    clip.pause("You know the time, so start at the bottom", 1900, ["x"])
    read_off(clip, axes, "u", (28, 0), (28, 48), (16, 48), RUST, "Up to the line, then across")
    go(clip, "Read it off the side", {"y": Piece("48", 49, axes.at(16, 48)[1], 17, RUST),
       **note("b", "48 runners", 126, RUST, 30)}, wait=2300, steps=5, hot=["b"])
    go(clip, "When had 70 runners finished?", {**note("c", "70 runners", 194, GREEN),
       "y2": Piece("70", 49, axes.at(16, 70)[1], 17, GREEN)}, wait=2300, steps=5)
    clip.pause("You know the runners, so start at the side", 1900, (), [["y2"]])
    read_off(clip, axes, "v", (16, 70), (37, 70), (37, 0), GREEN, "Across to the line, then down")
    go(clip,
       "Read it off the bottom", {"x2": Piece("37", axes.at(37, 0)[0], axes.base+13, 17, GREEN),
       **note("d", "37 minutes", 232, GREEN, 30)}, wait=2200, steps=5)
    clip.finish("Start with what you know", "Both are estimates", ["b"], cover=[["d"]], y=274,
                x=488)
    return clip


def quarters(hand):
    """Cut the runners into four, not the time."""
    clip = begin(hand)
    axes = running_total(clip, 380, 118, numbers=(16, 42))
    y80, foot = axes.at(16, 80)[1], axes.base
    whole = {"w": Box(62, (y80+foot)/2, 38, foot-y80, MINT),
             "w_": Piece("80", 62, (y80+foot)/2, 21)}
    clip.row = drawn(axes)
    clip.pause("Where are the quartiles and the median?", 2600)
    go(clip, "Here are all 80 runners", whole, wait=1700, steps=6)
    quarter = {}
    for k in range(4):
        y = foot - (k+.5)*(foot-y80)/4
        quarter.update({"q%d" % k: Box(62, y, 38, (foot-y80)/4, PEACH if k in (1, 2) else MINT),
                        "q%d_" % k: Piece("20", 62, y, 20)})
    clip.row = {**without(clip.row, "w", "w_"), **quarter}
    clip.pause("Cut them into quarters", 2200)
    rows = (20, 22, GREEN, "Lower quartile 22"), (40, 26, RUST, "Median 26"), (
        60, 32, BLUE, "Upper quartile 32")
    for k, (count, time, colour, said) in enumerate(rows):
        read_off(clip, axes, "a%d" % k, (16, count), (time, count), (time, 0), colour,
                 "Go across from %d, then down" % count, 6)
        words = note("n%d" % k, said, 92+36*k, colour, 19)
        words["n%d" % k] = words["n%d" % k]._replace(x=494)
        clip.row.update({**words, "t%d" % k: Piece(str(time), axes.at(time, 0)[0], foot+13, 16,
                                                  colour)})
        clip.pause("Go across from %d, then down" % count, 1700)
    x1, x3 = axes.at(22, 0)[0], axes.at(32, 0)[0]
    span = {"iqr": Path(((x1, foot), (x3, foot), (x3, y80), (x1, y80)), RUST, 1, PEACH)}
    clip.row = {**span, **clip.row}
    clip.pause("The middle half took 22 to 32 minutes", 2400)
    go(clip, "Take them away for the spread", {"sum": Piece("32 − 22 = 10", 502, 218, 27, RUST)},
       wait=2100, steps=5, hot=["sum"])
    clip.finish("The interquartile range is 10 minutes", "It's an estimate", ["sum"], y=256, x=502)
    return clip


# ---- Box plots -------------------------------------------------------------
FIVE = (17, 22.5, 25.5, 31.5, 41)
OTHER = (18, 23, 27, 29, 38)
SCALE = Axes(60, 60, 540, 0, 16, 42, 0, 1)      # Only its scale along is used


def minutes_line(clip, base):
    """A scale in minutes along the foot of the board."""
    SCALE._replace(base=base, top=base-10).lay(clip, range(16, 43, 2), titles=(TIME, ""),
                                               side=False)


def five_values(hand):
    """Each number goes to its place, and the box is drawn round the middle three."""
    clip = begin(hand)
    minutes_line(clip, 280)
    names = "Fastest", "Lower quartile", "Median", "Upper quartile", "Slowest"
    y, rows = 228, [68 + 26*i for i in range(5)]
    clip.row = {}
    for i, (name, v) in enumerate(zip(names, FIVE)):
        clip.row["w%d" % i] = Piece(name, 230, rows[i], 18)
        clip.row["v%d" % i] = Piece("%g" % v, 370, rows[i], 19, RUST)
    clip.pause("These five numbers make a box plot", 2500)
    xs = [SCALE.at(v, 0)[0] for v in FIVE]
    for i, x in enumerate(xs):
        half = 11 if i in (0, 4) else 22
        go(clip, "%s: %g" % (names[i], FIVE[i]), {
            "k%d" % i: Stroke(x, y-half, x, y+half, GREEN, 3),
            "u%d" % i: Piece("%g" % FIVE[i], x, y+36, 17, RUST)}, start={
                "u%d" % i: clip.row["v%d" % i]}, wait=650, steps=9, hot=["v%d" % i, "u%d" % i])
    plot = SCALE.box_plot("b", FIVE, y)
    marks = ["k%d" % i for i in range(5)]
    go(clip, "Draw the box round the middle half", {
        "blo": plot["blo"], "bhi": plot["bhi"]}, wait=1900, steps=7)
    go(clip, "Lines go out to the fastest and slowest", {k: plot[k] for k in ("bwl", "bwr", "bel",
       "ber")}, marks, wait=2000, steps=9)

    def span(name, a, b, high, text):
        box = Box((xs[a]+xs[b])/2, high, xs[b]-xs[a], 0)
        return brace(name, box, text, colour=RUST if name == "i" else FOREST, size=23)
    go(clip, "How wide is the box?", span("i", 1, 3, 205, "IQR = 31.5 − 22.5 = 9"),
       ["w*", "v*"], wait=2500, steps=8)
    go(clip, "How wide is the whole plot?", span("r", 0, 4, 143, "Range = 41 − 17 = 24"),
       wait=2300, steps=8)
    clip.finish("The box is the middle half", "The IQR ignores the fastest and slowest", y=80)
    return clip


def four_sections(hand):
    """A long section isn't more runners. It is the same runners, further apart."""
    clip = begin(hand)
    minutes_line(clip, 284)
    times = sorted(story.RACE_A)
    ink = GREEN, RUST, GREEN, RUST
    plot = SCALE.box_plot("b", FIVE, 92, 40)
    clip.row = {**plot}
    clip.pause("Which section has the most runners?", 2700)
    clip.pause("There are 80. Let's see where they are", 1900)
    spread = {"d%d" % i: Dot(SCALE.at(t, 0)[0], 268-13*(i % 5), ink[i//20], 9, 9)
              for i, t in enumerate(times)}
    edges = {"e%d" % i: line("e", (x, 116), (x, 280), FOREST, 1.5, 6)["e"] for i, x in enumerate(
        SCALE.at(v, 0)[0] for v in FIVE[1:4])}
    go(clip, "One dot for each runner", {**edges, **spread}, start={
        k: v._replace(y=60) for k, v in spread.items()}, wait=2300, steps=11)
    clip.pause("The last section looks the biggest", 1900)
    middles = [90, 230, 370, 510]
    counted = {"d%d" % i: Dot(middles[i//20]+15*(i % 20//5-1.5), 186-14*(i % 5), ink[i//20], 10,
                              10)
               for i in range(80)}
    go(clip, "Gather up each section", counted, ["e*"], wait=900, steps=14)
    go(clip, "Gather up each section", {"c%d" % k: Piece("20", x, 218, 28, ink[k])
       for k, x in enumerate(middles)}, wait=2300, steps=5)
    clip.pause("They're all the same", 1700)
    go(clip, "Now put them back", {**edges, **spread}, ["c*"], wait=1500, steps=14)
    clip.pause("A longer section is more spread out", 2300)
    clip.finish("Every section has a quarter of them", "80 ÷ 4 = 20", y=148, x=462)
    return clip


def two_races(hand):
    """Compare the middles, then line the boxes up to compare their widths."""
    clip = begin(hand)
    minutes_line(clip, 284)
    a, b = SCALE.box_plot("a", FIVE, 92, 40), SCALE.box_plot("b", OTHER, 168, 40, RUST)
    names = {"na": Piece("A", 28, 92, 26, GREEN), "nb": Piece("B", 28, 168, 26, RUST)}
    clip.row = {**a, **b, **names}
    clip.pause("Which race was quicker?", 2200)
    clip.pause("Which one was more consistent?", 2000)
    (xa, _), (xb, _) = SCALE.at(FIVE[2], 0), SCALE.at(OTHER[2], 0)
    go(clip, "Look at the medians for speed", {
        "ma": line("m", (xa, 92), (xa, 280), GREEN, 3, 7)["m"],
        "mb": line("m", (xb, 168), (xb, 280), RUST, 3, 7)["m"],
        "ta": Piece("25.5", xa-26, 262, 21, GREEN), "tb": Piece("27", xb+20, 262, 21, RUST)},
       wait=2300, steps=8)
    clip.pause("A is quicker. Its median is 1.5 less", 2500, (), [["ta"]])
    go(clip, "Look at the boxes for spread", {}, ["ma", "mb", "ta", "tb"], wait=1400, steps=5)
    # Copies of the boxes come down and start level with one another.
    left, unit = 190, SCALE.at(17, 0)[0]-SCALE.at(16, 0)[0]
    copies, start = {}, {}
    for name, five, y, colour in (("a", FIVE, 224, GREEN), ("b", OTHER, 258, RUST)):
        wide = (five[3]-five[1])*unit
        copies["w"+name] = Box(left+wide/2, y, wide, 26, MINT if name == "a" else PEACH)
        start["w"+name] = Box((SCALE.at(five[1], 0)[0]+SCALE.at(five[3], 0)[0])/2,
                              92 if name == "a" else 168, wide, 40)
    go(clip, "Line them up from the same place", copies, start=start, wait=1700, steps=13)
    go(clip, "Measure each box", {
        "ia": Piece("31.5 − 22.5 = 9", left+9*unit+104, 224, 22, GREEN),
        "ib": Piece("29 − 23 = 6", left+9*unit+104, 258, 22, RUST)}, wait=2500, steps=5)
    clip.pause("B has less spread, so it's more consistent", 2500, ["ib"])
    clip.finish("A was quicker. B was more consistent", "", ["ib"])
    return clip


def race(example, make, heading, title):
    return Drawing(example, make, 345, "", heading, title, BLUE)


STORIES = {
    "equal_area": race(("rectangle shows 24 runners",), equal_area, "HISTOGRAMS",
                       "Cut the tall bar"),
    "draw_bar": race(("24 ≤ t < 30 … 48 runners",), draw_bar, "HISTOGRAMS", "Deal them out"),
    "missing_scale": race(("first bar holds 8 runners",), missing_scale, "HISTOGRAMS",
                          "Measure with a bar"),
    "part_bar": race(("from 24 minutes up to 27 minutes",), part_bar, "HISTOGRAMS", "Cut the bar"),
    "keep_earlier": race(("finished in under 30 minutes",), keep_earlier, "CUMULATIVE FREQUENCY",
                         "Keep everyone so far"),
    "upper_end": race(("cumulative frequency of 56",), upper_end, "CUMULATIVE FREQUENCY",
                      "Wait for the last one"),
    "both_ways": race(("under 28 minutes",), both_ways, "CUMULATIVE FREQUENCY",
                      "Start with what you know"),
    "quarters": race(("There are 80 people. Which three totals",), quarters,
                     "CUMULATIVE FREQUENCY", "Cut the runners into four"),
    "five_values": race(("22.5 … 25.5 … 31.5",), five_values, "BOX PLOTS", "Build a box plot"),
    "four_sections": race(("80 different finish times",), four_sections, "BOX PLOTS",
                          "Count each section"),
    "two_races": race(("Race A … Race B … 25.5",), two_races, "BOX PLOTS", "Line up the boxes"),
}
