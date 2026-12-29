"""Probability told with things to count: counters, spins, tosses and people.

Role: clean · Part of: worksheet_studio/motion · Pure

A chance is always shown as so many out of so many before it is multiplied or
added. The people on a tree are never made up or lost: 25 start and 25 finish.
"""
from studio.card_ink import BLUE, FOREST, GREEN, PAPER
from studio.card_kit import MINT, PEACH, RUST
from .board import Bar, Box, Dot, Drawing, Path, Piece, Stroke, between
from .chart import around, begin, sector
from .figure import SIDE, Over, arrow, note, rim, working
from .number_line import NumberLine
from .strip import go, without, write
from .tree import Tree, crowd

# ---- Settings (editable) ---------------------------------------------
INKS = {"B": BLUE, "R": RUST, "G": GREEN}
GAMES = {"W": "3/5", "L": "2/5", "WW": "1/5", "WL": "4/5", "LW": "1/5", "LL": "4/5"}
TALL = 410              # Room for a tree, with a chance beside every branch
SPLIT = {"W": 15, "L": 10, "WW": 3, "WL": 12, "LW": 2, "LL": 8}     # Out of 25 people


def counter(name, letter, x, y, size=44):
    """One counter with its letter, as the cards draw them."""
    return {name: Dot(x, y, INKS[letter], size, size),
            name+"_": Piece(letter, x, y, round(size*.5), PAPER)}


# ---- One pick -----------------------------------------------------------
def one_counter(hand):
    """Three colours isn't three equal chances. Every counter gets its own turn."""
    clip = begin(hand)
    letters, y = "BRBBGBBBB", 118
    bag = {}
    for i, letter in enumerate(letters):
        bag.update(counter("c%d" % i, letter, 180+60*(i % 5), 105+62*(i//5)))
    clip.row = bag
    clip.pause("Pick one without looking. Will it be blue?", 2700)
    clip.pause("There are 3 colours, so is it 1 out of 3?", 2500)
    order = sorted(range(9), key=lambda i: "BRG".index(letters[i]))
    xs = [60+60*k for k in range(9)]
    lined = {}
    for k, i in enumerate(order):
        lined.update(counter("c%d" % i, letters[i], xs[k], y))
    go(clip, "Put the same colours together", lined, wait=1500, steps=13)

    def ring(k):
        return {"ring": Dot(xs[k], y, RUST, 58, 58, True)}
    clip.row = {**ring(0), **clip.row}
    for k in range(9):
        clip.row = {**clip.row, **ring(k)}
        clip.row["n%d" % k] = Piece(str(k+1), xs[k], 164, 20, BLUE if k < 7 else FOREST)
        clip.pause("You could pick any one of these 9", 420 if k else 900)
    clip.row = without(clip.row, "ring")
    clip.pause("Each one is just as likely", 2100)

    def brace(name, a, b, height, text, colour):
        return {name+"l": Stroke(xs[a]-24, height, xs[b]+24, height, colour, 3),
                name+"_": Piece(text, (xs[a]+xs[b])/2, height+18, 21, colour)}
    go(clip, "7 of the 9 are blue", brace("w", 0, 6, 184, "7 blue", BLUE), wait=2000, steps=6)
    go(clip, "Blue out of everything in the bag", working(clip, "a", [
        "P(blue) =", Over("7", "9")], 262, {1: RUST}, 32, 300, 400), wait=2400, steps=6)
    clip.finish("Count the counters, not the colours", "The other 2 out of 9 are red or green",
                y=322)
    return clip


# ---- What to expect ------------------------------------------------------
RUNS = "ARBCRACBRRACBARBCRCR", "RBCARCBABCRACBACRBCA", "RCRABACRRCABRCBACACB"


def fair_spinner(hand):
    """Expected is what a perfectly even share would give. Real spins wander round it."""
    clip = begin(hand)
    at, radius = (112, 158), 78
    faces = "RABC"
    dial = {**{"q%s" % f: sector("q", at, 90*k, 90, radius, RUST if f == "R" else FOREST)["q"]
               for k, f in enumerate(faces)}}
    dial = {k: v if k == "qR" else v._replace(fill="") for k, v in dial.items()}
    dial.update({"f%s" % f: Piece(f, *around(at, 45+90*k, 60), 24, RUST if f == "R" else FOREST)
                 for k, f in enumerate(faces)})

    def needle(turn):
        return arrow("pin", at, around(at, turn, 40), colour=GREEN, width=4)
    clip.row = {**dial, **needle(200)}
    clip.pause("The spinner is fair. We spin it 20 times", 2500)
    clip.pause("How many reds would you expect?", 2100)
    spins = {"s%d" % i: Box(236+17*i, 86, 14, 22, MINT) for i in range(20)}
    go(clip, "Here are the 20 spins", spins, wait=1400, steps=5)
    shared, names = {}, {}
    for k, f in enumerate(faces):
        height = 130+27*k
        names["l"+f] = Piece(f, 250, height, 21, RUST if f == "R" else FOREST)
        for i in range(5):
            shared["s%d" % (5*k+i)] = Box(280+19*i, height, 16, 20, PEACH if f == "R" else MINT)
    go(clip, "Share them equally between the 4 sections", {**shared, **names}, wait=2200, steps=13)
    go(clip, "5 each. So we expect 5 reds", {"sum": Piece("20 ÷ 4 = 5", 480, 157, 30, RUST)},
       wait=2400, steps=5, hot=["sum"])
    clip.pause("But will you get exactly 5?", 2100)
    clip.row = without(clip.row, "s*", "l*", "sum")
    clip.row["exp"] = Piece("Expected: 5 reds", 400, 80, 21, GREEN)
    turn = 200
    for run, results in enumerate(RUNS):
        height, stop = 128+44*run, 720+45+90*faces.index(results[-1])

        def spin(t, a=turn, b=stop):
            return needle(between(a, b, t))
        clip.drive(spin, "Try it for real" if not run else "Try it again", 8)
        turn = stop-720
        # The reds are put first, so that the runs can be compared.
        reds = results.count("R")
        clip.row.update({"x%d.%d" % (run, i): Box(236+14.5*i, height, 12, 24, PEACH if i < reds
                                                 else PAPER) for i in range(20)})
        clip.row["y%d" % run] = Piece("%d reds" % reds, 560, height, 20, RUST)
        clip.pause("%d reds this time" % reds, 1700, ["y%d" % run])
    clip.pause("Sometimes more than 5, sometimes fewer", 2300)
    line = {"mean": Stroke(236+14.5*5-7.3, 108, 236+14.5*5-7.3, 236, GREEN, 3, 1, 6)}
    go(clip, "But usually somewhere near 5", line, wait=2100, steps=6)
    clip.finish("5 is what we expect, not a promise", "1/4 × 20 = 5", y=290)
    return clip


def testing_coin(hand):
    """Change one toss in each test and see how far the result moves."""
    clip = begin(hand)
    few = [i not in (3, 6) for i in range(8)]
    tails = {2, 7, 11, 13, 19, 20, 26, 31, 34, 37, 45, 48, 51, 57, 62, 66, 68, 71, 74, 79}
    many = [i not in tails for i in range(80)]

    def tosses(flipped=()):
        """Eight on top, and eighty underneath. A filled dot is a head."""
        row = {}
        for i, head in enumerate(few):
            head = head and "a" not in flipped
            row["a%d" % i] = Dot(70+20*i, 82, RUST if i == 0 and flipped else GREEN, 15, 15,
                                 not (few[i] and not (i == 0 and "a" in flipped)))
        for i, head in enumerate(many):
            off = i == 0 and "b" in flipped
            row["b%d" % i] = Dot(56+13.6*(i % 20), 126+14*(i//20), RUST if off else GREEN, 11, 11,
                                 not head or off)
        return row
    line = NumberLine("n", 0, 1, 280)

    def pointer(name, value, words, up, colour):
        x = line.x(value)
        tip, tail = (272, 246) if up else (288, 314)
        return {name: Stroke(x, tail, x, tip, colour, 4), name+"1": Stroke(x, tip, x-6, tip+(
            -8 if up else 8), colour, 3), name+"2": Stroke(x, tip, x+6, tip+(-8 if up else 8),
                                                         colour, 3),
                name+"_": Piece(words, x-18-4.9*len(words), tail+(0 if up else 2), 19, colour)}
    scale = {k: v for k, v in line.pieces().items()}
    texts = {"wa": Piece("6 heads from 8", 440, 82, 23),
             "wb": Piece("60 heads from 80", 440, 147, 23)}
    clip.row = {**tosses(), **texts}
    clip.pause("Two tests of the same coin", 2400)
    clip.pause("Which one would you trust more?", 2200)
    ends = without(scale, "n*")
    ends = {**ends, **scale}
    go(clip, "Both are heads 3 times out of 4", {
        **ends, **pointer("pa", .75, "6 ÷ 8 = 0.75", True, RUST),
        **pointer("pb", .75, "60 ÷ 80 = 0.75", False, GREEN)}, wait=2800, steps=8)
    clip.pause("What if one head had been a tail?", 2300)
    clip.row.update(tosses("ab"))
    clip.row["wa"] = Piece("5 heads from 8", 440, 82, 23, RUST)
    clip.row["wb"] = Piece("59 heads from 80", 440, 147, 23, GREEN)
    clip.row = without(clip.row, "pa_", "pb_")
    clip.pause("Change one toss in each test", 2300)

    def slide(t):
        a, b = between(6/8, 5/8, t), between(60/80, 59/80, t)
        return {**pointer("pa", a, "5 ÷ 8 = 0.625" if t == 1 else "", True, RUST),
                **pointer("pb", b, "59 ÷ 80 = 0.7375" if t == 1 else "", False, GREEN)}
    clip.drive(slide, "How far does each result move?", 14, wait=2700)
    clip.pause("One toss moves the small test a long way", 2300, ["pa_"])
    clip.pause("It hardly moves the big one", 2200, (), [["pb_"]])
    clip.finish("Trust the 80 tosses more", "", (), [["wb"]])
    return clip


# ---- Two games --------------------------------------------------------------
PEOPLE = ["p%d" % i for i in range(25)]
ENDS = "WW", "WL", "LW", "LL"


def games():
    return Tree({"W": "Win", "L": "Lose"}, GAMES, (40, 190, 352), (98, 162, 272, 336), 32)


def group(route):
    """The people on one route. They keep the same names all the way along."""
    first = {"W": 0, "L": 15, "WW": 0, "WL": 3, "LW": 15, "LL": 17}[route]
    return PEOPLE[first:first+SPLIT[route]]


def standing(tree, routes, lit=()):
    """Everyone beside the result they have reached."""
    row = {}
    for route in routes:
        x, y = tree.place[route]
        last = len(route) == 2
        row.update(crowd(group(route), x+70 if last else x, y if last else y+34 if route == "L"
                         else y-34, 6 if last else 8, RUST if route in lit else GREEN))
    return row


TITLES = {"g1": Piece("Game 1", 190, 64, 19, GREEN), "g2": Piece("Game 2", 352, 64, 19, GREEN)}


def along(clip, tree, route, colour=RUST):
    """The multiplication for one route, beside the people who took it."""
    one, two = (tree.chances[r].split("/") for r in (route[0], route))
    total = str(int(one[0])*int(two[0])), str(int(one[1])*int(two[1]))
    row = working(clip, "m."+route, [Over(*one), "×", Over(*two), "=", Over(*total)],
                  tree.place[route][1], dict.fromkeys(range(5), colour), 20, 527, 132)
    return row


def exactly_one(hand):
    """25 people walk along the tree. Two of the groups win exactly one game."""
    clip = begin(hand, TALL)
    tree = games()
    clip.row = {**TITLES, **crowd(PEOPLE, 40, 215, 5)}
    clip.pause("Imagine 25 people. They each play 2 games", 2900)
    go(clip, "3 out of every 5 win the first game", tree.fork(""), wait=2000, steps=8)
    go(clip, "15 win it, and 10 lose it", standing(tree, "WL"), wait=1900, steps=13)
    go(clip, "Then 1 out of every 5 wins the second", tree.fork("W", "L"), wait=2300, steps=8)
    go(clip, "Everyone plays again", standing(tree, ENDS), wait=1900, steps=14)
    clip.pause("Who won exactly one game?", 2700)
    lit = "WL", "LW"
    clip.row = {**clip.row, **tree.whole(lit), **standing(tree, ENDS, lit)}
    clip.pause("Win then lose, or lose then win", 2500)
    go(clip, "Multiply along the first route", along(clip, tree, "WL"), wait=2500, steps=6)
    go(clip, "Multiply along the other one", along(clip, tree, "LW"), wait=2300, steps=6)
    go(clip, "12 people and 2 people. Add them", working(clip, "s", [
        Over("12", "25"), "+", Over("2", "25"), "=", Over("14", "25")], 379,
        dict.fromkeys(range(5), RUST), 22, 506, 180), wait=2500, steps=6)
    clip.finish("The chance of exactly one win is 14/25")
    return clip


def at_least_one(hand):
    """Everybody except the ones who lose twice. So only one route is needed."""
    clip = begin(hand, TALL)
    tree = games()
    clip.row = {**TITLES, **tree.whole(), **standing(tree, ENDS)}
    clip.pause("25 people have each played 2 games", 2400)
    clip.pause("Who won at least one game?", 2500)
    lit = "WW", "WL", "LW"
    clip.row = {**clip.row, **tree.whole(lit), **standing(tree, ENDS, lit)}
    clip.pause("Winning both counts as well", 2300)
    counts = {"k"+r: Piece(str(SPLIT[r]), 490, tree.place[r][1], 25, RUST) for r in lit}
    go(clip, "3 + 12 + 2 = 17", counts, wait=2300, steps=5)
    go(clip, "That's 3 routes. Is there a quicker way?", {}, ["k*"], wait=2100, steps=5)
    clip.row = {**clip.row, **tree.whole(("LL",)), **standing(tree, ENDS, ("LL",))}
    clip.pause("Only one route has no wins", 2300)
    go(clip, "Find that one instead", along(clip, tree, "LL"), wait=2500, steps=6)
    block = crowd(PEOPLE, 460, 130, 5)
    rest = group("LL")
    block = {n: d._replace(colour=RUST if n in rest else GREEN) for n, d in block.items()}
    go(clip, "Now start with all 25 people", block, wait=1500, steps=13)
    gone = {n: d._replace(y=d.y+74) for n, d in block.items() if n in rest}
    go(clip, "Take away the 8 who lost both", gone, wait=1500, steps=10)
    go(clip, "Everyone else won at least once", {"left": Piece("17 left", 540, 125, 24, GREEN)},
       wait=2000, steps=5)
    go(clip, "Take it away from 1", working(clip, "s", ["1 −", Over("8", "25"), "=", Over(
        "17", "25")], 268, {0: FOREST, 1: RUST, 3: RUST}, 25, 500, 180), wait=2500, steps=6)
    clip.finish("The chance of at least one win is 17/25")
    return clip


# ---- Two draws -----------------------------------------------------------------
def two_draws(hand):
    """The first counter stays out, so the bag has changed before the second draw."""
    clip = begin(hand)

    def bag(gone=0):
        row = {}
        for i in range(9):
            letter = "R" if i < 4 else "B"
            if i >= gone:
                row.update(counter("c%d" % i, letter, 66+50*(i % 5), 128+54*(i//5), 40))
        return row
    corners = (32, 94), (300, 94), (300, 216), (32, 216)
    clip.row = {"bag": Path(corners, FOREST, 3), **bag(),
                "inbag": Piece("9 in the bag", 166, 74, 20)}
    clip.pause("Take 2 counters, one after the other", 2500)
    clip.pause("What is the chance they're both red?", 2300)

    def tall(name, top, bottom, y, words):
        return {**working(clip, name, [Over(top, bottom)], y, {0: RUST}, 30, 540, 90),
                name+"w": Piece(words, 420, y, 20)}
    go(clip, "4 of the 9 are red", tall("a", "4", "9", 118, "First is red"), wait=2300, steps=6)
    clip.row = {**without(clip.row, "c0", "c0_"), "c0": clip.row["c0"], "c0_": clip.row["c0_"]}
    out = counter("c0", "R", 96, 266, 40)
    go(clip, "Say you take a red", {**out, "inbag": Piece("8 in the bag", 166, 74, 20, RUST)},
       wait=1900, steps=12)
    clip.pause("It doesn't go back in the bag", 2100)
    clip.pause("So how many reds are left? Out of how many?", 2600)
    go(clip, "Now it's 3 out of 8", tall("b", "3", "8", 196, "Second is red"), wait=2500, steps=6)
    clip.row = {**without(clip.row, "c1", "c1_"), "c1": clip.row["c1"], "c1_": clip.row["c1_"]}
    go(clip, "Take another red", {**counter("c1", "R", 146, 266, 40), "inbag": Piece(
        "7 in the bag", 166, 74, 20)}, wait=1700, steps=12)
    go(clip, "Both have to happen, so multiply", working(clip, "s", [
        Over("4", "9"), "×", Over("3", "8"), "=", Over("12", "72")], 284, {4: RUST}, 27, 420, 230),
       wait=2500, steps=6)
    after = {**without(clip.row, "s*"), **working(clip, "s", [
        Over("4", "9"), "×", Over("3", "8"), "=", Over("1", "6")], 284, {4: RUST}, 27, 420, 230)}
    clip.glide(after, "12 goes into both", steps=7)
    clip.pause("12 goes into both", 2100)
    clip.finish("The chance of two reds is 1/6")
    return clip


# ---- Three tosses ------------------------------------------------------------
def three_tosses(hand):
    """Every toss makes two routes from each one. Then the tail moves along."""
    clip = begin(hand, 350)
    ys = [72+35*i for i in range(8)]
    routes = ["".join(r) for r in ((a, b, c) for a in "HT" for b in "HT" for c in "HT")]
    xs = 34, 112, 206, 300

    def place(route):
        ends = [y for r, y in zip(routes, ys) if r.startswith(route)]
        return xs[len(route)], sum(ends)/len(ends)

    def coin(route, lit=False):
        x, y = place(route)
        colour = GREEN if route[-1] == "H" else RUST
        return {"o."+route: Dot(x, y, colour, 28, 28), "o."+route+"_": Piece(route[-1], x, y, 18,
                                                                          PAPER)}

    def grow(size):
        """The next toss. Each new coin comes from the one before it."""
        new, start, lines = {}, {}, {}
        for route in dict.fromkeys(r[:size] for r in routes):
            new.update(coin(route))
            (x, y), (p, q) = place(route[:-1]), place(route)
            start.update({"o."+route: Dot(x, y), "o."+route+"_": Piece("", x, y)})
            lines["b."+route] = Stroke(x+(14 if size > 1 else 0), y, p-14, q, FOREST, 3)
        return new, start, lines
    clip.row = {"dot": Dot(xs[0], sum(ys)/8, FOREST, 10, 10)}
    clip.pause("Toss a coin 3 times. How many ways can it go?", 2700)
    for size, said in ((1, "First toss: heads or tails"), (2, "Second toss: each way splits in 2"),
                       (3, "Third toss: they all split again")):
        new, start, lines = grow(size)
        go(clip, said, {**lines, **new}, start=start, wait=1700, steps=11)
    names = {"w."+r: Piece(r, 348, y, 22, FOREST) for r, y in zip(routes, ys)}
    go(clip, "Read each route from left to right", names, wait=2200, steps=5)
    clip.pause("8 routes, and they're all just as likely", 2300)
    clip.row["q"] = Piece("exactly 2 heads", 490, 76, 21, FOREST)
    clip.pause("Which routes have exactly 2 heads?", 2600)
    clip.pause("2 heads means there is just 1 tail", 2000)

    def big(route):
        """The three tosses, large, so the tail can be seen to move along."""
        row, heads = {}, 0
        for k, letter in enumerate(route):
            name = "big.t" if letter == "T" else "big.h%d" % heads
            heads += letter == "H"
            row[name] = Dot(426+56*k, 140, GREEN if letter == "H" else RUST, 46, 46)
            row[name+"_"] = Piece(letter, 426+56*k, 140, 27, PAPER)
        return row
    found = []
    for route, said in (("HHT", "The tail could be last"), ("HTH", "It could be in the middle"),
                        ("THH", "Or it could be first")):
        found.append("w."+route)
        thick = {"b."+route[:k]: clip.row["b."+route[:k]]._replace(width=7) for k in (1, 2, 3)}
        go(clip, said, {**big(route), **thick}, wait=1900, steps=10, hot=list(found))
    go(clip, "That's 3 of the 8 routes", working(clip, "s", [
        Over("3", "8")], 226, {0: RUST}, 38, 482, 120), wait=2500, steps=6, hot=found)
    clip.finish("The chance of exactly 2 heads is 3/8", "Each route is 1/8", found, y=290, x=482)
    return clip


def chance(example, make, title, height=345):
    return Drawing(example, make, height, "", "PROBABILITY", title, BLUE)


STORIES = {
    "one_counter": chance(("7 blue and",), one_counter, "Give every counter a turn"),
    "fair_spinner": chance(("probability 0.25 … 20 spins",), fair_spinner, "Share out the spins"),
    "testing_coin": chance(("6 heads from 8", "60 heads from 80"), testing_coin,
                           "Change one toss"),
    "exactly_one": chance(("6/10 then 2/10 … exactly one win", "2/10 then 6/10 … exactly one win"),
                          exactly_one, "Walk along the tree", TALL),
    "at_least_one": chance(("6/10 then 2/10 … at least one win",
                            "2/10 then 6/10 … at least one win"), at_least_one,
                           "Find who is left out", TALL),
    "two_draws": chance(("4 red and 5 blue counters",), two_draws, "Watch the bag change"),
    "three_tosses": chance(("coin three times", "three independent tosses"), three_tosses,
                           "Grow every route", 350),
}
