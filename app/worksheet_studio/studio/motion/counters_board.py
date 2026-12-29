"""Ratio stories told with counters and equal piles.

Role: clean · Part of: worksheet_studio/motion · Pure

Nothing appears from nowhere: counters go in, come out or change colour, and
the ones that stay put really do stay put. A pile marked k can hold anything,
but every k holds the same.
"""
from studio.card_ink import BLUE, FOREST, GREEN, PAPER
from studio.card_kit import MINT, PEACH, RUST
from .board import CLEAR, Bar, Board, Box, Dot, Drawing, Piece, Stroke

# ---- Settings (editable) ---------------------------------------------
COUNTER = 19                # Across one counter.
PILE = 42                   # Across one pile of k.


def piles(name, count, left, y, colour, text="k", size=PILE):
    """Equal piles from the left. Each is a box and its letter."""
    row = {}
    for i in range(count):
        x = left + (size+6)*i
        row["%sbox%d" % (name, i)] = Box(x, y, size, size, colour)
        row["%sk%d" % (name, i)] = Piece(text, x, y, 24)
    return row


def bracket(name, left, right, y, colour, way=1):
    """A line under some piles, or over them with way -1."""
    return {name+"m": Stroke(left, y, right, y, colour),
            name+"l": Stroke(left, y, left, y-7*way, colour),
            name+"r": Stroke(right, y, right, y-7*way, colour)}


def ratio(clip, texts, centre, y, size=32):
    """12 : 16, with green first and orange second."""
    names = ("g", "c", "o")
    row = clip.line(dict(zip(names, (texts[0], ":", texts[1]))), centre, y, size=size)
    row["g"] = row["g"]._replace(colour=GREEN)
    row["o"] = row["o"]._replace(colour=RUST)
    return row


# ---- Counters that change ----------------------------------------------
def groups_of(letter, count, each, left, y, colour):
    """Counters in blocks, so that they can be counted without pointing."""
    wide = 2 if each == 4 else 3
    row = {}
    for i in range(count):
        block, k = divmod(i, each)
        row["%s%d" % (letter, i)] = Dot(left + block*(wide*21+14) + (k % wide)*21,
                                        y + (k//wide)*21 - (10 if each == 4 else 0),
                                        colour, COUNTER, COUNTER)
    return row


def change(hand, before, each, move, count, said, steady, simple, by):
    """Counters go in, come out or change colour. Then read what is there.

    move is "in", "out" or "flip". Before holds the green and the orange.
    """
    green, orange = before
    clip = Board(hand, 350)
    rows, left, names = (128, 208), 150, {}
    start_g = groups_of("g", green, each, left, rows[0], GREEN)
    start_o = groups_of("o", orange, each, left, rows[1], RUST)

    def tally(g, o):
        return {"ng": Piece(str(g), 90, rows[0], 32, GREEN),
                "no": Piece(str(o), 90, rows[1], 32, RUST)}
    clip.row = {**start_g, **start_o, **tally(green, orange)}
    clip.pause("%d green and %d orange" % before, 2500)
    clip.pause("Which colour is going to change?", 2300)
    new_g, new_o = green, orange
    after = dict(clip.row)
    if move == "in":
        new_g += count
        grown = groups_of("g", new_g, each, left, rows[0], GREEN)
        fresh = {k: v for k, v in grown.items() if k not in start_g}
        clip.glide({**after, **fresh}, said, start={
            k: v._replace(x=v.x+40, y=60) for k, v in fresh.items()}, steps=12)
    elif move == "out":
        new_o -= count
        for i in range(new_o, orange):
            after["o%d" % i] = start_o["o%d" % i]._replace(y=start_o["o%d" % i].y+86)
        clip.glide(after, said, steps=11)
        clip.pause(said, 900)
        clip.glide({k: v for k, v in after.items() if not (
            k[0] == "o" and k[1:].isdigit() and int(k[1:]) >= new_o)}, said, steps=6)
    else:
        new_g, new_o = green+count, orange-count
        grown = groups_of("g", new_g, each, left, rows[0], GREEN)
        # Change colour first, where they stand. Then go over to the others.
        for j, i in enumerate(range(new_o, orange)):
            del after["o%d" % i]
            clip.row["g%d" % (green+j)] = clip.row.pop("o%d" % i)._replace(colour=GREEN)
            after["g%d" % (green+j)] = grown["g%d" % (green+j)]
        clip.pause(said, 1900)
        clip.glide(after, said, steps=12)
    clip.pause(said, 1100)
    clip.row.update(tally(new_g, new_o))
    clip.pause("How many of each now?", 1900, ["no"], [["ng"]])
    clip.pause(steady, 2300, ["no"] if move == "in" else [], [["ng"]] if move == "out" else [])
    y = 296
    line = ratio(clip, (str(new_g), str(new_o)), 300, y)
    clip.glide({**clip.row, **line}, "Write the new ratio", start={
        "g": clip.row["ng"], "o": clip.row["no"]}, hot=["o"], cover=[["g"]])
    clip.pause("%d goes into both" % by, 2100, ["o"], [["g"]])
    after = ratio(clip, simple, 300, y)
    if (int(simple[0])*by, int(simple[1])*by) != (new_g, new_o):
        raise ValueError("Check the simplest form")
    said = "%d ÷ %d = %s and %d ÷ %d = %s" % (new_g, by, simple[0], new_o, by, simple[1])
    clip.row["was_g"], clip.row["was_o"] = clip.row.pop("g"), clip.row.pop("o")
    clip.pinch({"g": ["was_g"], "o": ["was_o"]}, {**{k: v for k, v in clip.row.items()
                                                    if k[:4] != "was_"}, **after}, said,
               green=["g"])
    clip.finish(said, "", ["o"], [["g"]])
    return clip


def green_in(hand):
    return change(hand, (8, 16), 4, "in", 4, "4 green go in", "All 16 orange stay put",
                  ("3", "4"), 4)


def orange_out(hand):
    return change(hand, (8, 16), 4, "out", 4, "4 orange come out", "All 8 green stay put",
                  ("2", "3"), 4)


def orange_flip(hand):
    return change(hand, (8, 16), 4, "flip", 4, "4 orange turn green",
                  "Both colours changed. There are still 24", ("1", "1"), 12)


def add_green(hand):
    return change(hand, (12, 21), 3, "in", 6, "6 more green go in", "All 21 orange stay put",
                  ("6", "7"), 3)


def counters_whole(hand):
    """A ratio compares two colours. A fraction compares with all of them."""
    clip = Board(hand, 340)
    y, gap = 104, 38
    xs = [300 + gap*(i-6) for i in range(13)]
    row = {"d%d" % i: Dot(x, y, GREEN if i < 4 else RUST, 26, 26) for i, x in enumerate(xs)}
    clip.row = dict(row)
    clip.pause("What fraction of these are green?", 2700)
    clip.glide({**row, **bracket("a", xs[0]-15, xs[3]+15, 130, GREEN)}, "4 are green", steps=6)
    clip.row["four"] = Piece("4", (xs[0]+xs[3])/2, 154, 30, GREEN)
    clip.pause("4 are green", 1500)
    clip.glide({**clip.row, **bracket("b", xs[4]-15, xs[12]+15, 130, RUST)}, "9 are orange",
               steps=6)
    clip.row["nine"] = Piece("9", (xs[4]+xs[12])/2, 154, 30, RUST)
    clip.pause("9 are orange. Is it 4 out of 9?", 2700, ["nine"], [["four"]])
    clip.pause("No. Green counters are counters too", 2300, cover=[["four"]])
    kept = {k: v for k, v in clip.row.items() if k in row or k in ("four", "nine")}
    clip.glide({**kept, **bracket("w", xs[0]-15, xs[12]+15, 180, BLUE)},
               "The whole bag is all of them",
               steps=9)
    clip.pause("The whole bag is all of them", 1900)
    after = {k: v for k, v in clip.row.items() if k not in ("four", "nine")}
    after["all"] = Piece("13", 300, 208, 30)
    clip.close(["four", "nine"], "all", after, "4 + 9 = 13", 1900)
    x, mid = 300, 278
    line = {"top": Piece("4", x, mid-25, 30, GREEN), "bar": Bar(x, mid, 26),
            "bottom": Piece("13", x, mid+27, 30)}
    clip.glide({**clip.row, **line}, "4 out of 13 are green", start={
        "top": Piece("", (xs[0]+xs[3])/2, y), "bottom": clip.row["all"]}, steps=11)
    clip.finish("4 out of 13 are green", "", ["bottom"], [["top"]])
    return clip


# ---- Piles marked k ----------------------------------------------------
def solve_pile(clip, count, worth, one, y, keep):
    """count piles hold worth, so one pile holds one."""
    if count*one != worth:
        raise ValueError("Check one pile")
    row, after = clip.under(str(count), str(worth), y)
    row, after = ({k: v._replace(text="k") if k == "x" else v for k, v in r.items()}
                  for r in (row, after))
    clip.glide({**keep, **row}, "%d piles hold %d" % (count, worth), steps=6)
    clip.pause("%d piles hold %d" % (count, worth), 1700)
    clip.step("Move %d over as a division" % count, {**keep, **after}, {"factor": -44},
              ["factor"], before=700, wait=700)
    said = "%d ÷ %d = %d" % (worth, count, one)
    line = clip.equation({"x": "k"}, {"one": str(one)}, 300, y)
    clip.close(["total", "bar", "factor"], "one", {**keep, **line}, said, 1300)


def fill_piles(clip, one, said):
    """Every k is the same, so every pile fills at once."""
    after = {k: v._replace(text=str(one), size=20) if isinstance(v, Piece) and v.text == "k"
             and v.size == 24 else v for k, v in clip.row.items()}
    changed = [k for k in after if after[k] != clip.row[k]]
    clip.glide(after, said, steps=6, hot=changed)
    clip.pause(said, 1900, changed)


def pile_k(hand):
    """Match the piles. The extra ones are worth the difference."""
    clip = Board(hand, 350)
    ys, left = (92, 146), 130
    x_piles, y_piles = piles("x", 4, left, ys[0], MINT), piles("y", 7, left, ys[1], PEACH)
    names = {"nx": Piece("x", 80, ys[0], 30, GREEN), "ny": Piece("y", 80, ys[1], 30, RUST)}
    clip.row = {**names, **x_piles, **y_piles}
    clip.pause("4 piles for x, and 7 for y", 2500)
    clip.pause("y is 57 more. Which piles is that?", 2700)
    pairs = [k for k in clip.row if k[0] == "x" or k[0] == "y" and int(k[-1]) < 4]
    clip.pause("Match them up. Ignore the 4 that match", 2300, faint=pairs)
    ends = left+4*48-21, left+6*48+21
    extra = {**bracket("e", *ends, 178, RUST), "e57": Piece("57", sum(ends)/2, 200, 28, RUST)}
    clip.glide({**clip.row, **extra}, "The 3 extra piles are the 57", steps=6, faint=pairs)
    clip.pause("The 3 extra piles are the 57", 2100, faint=pairs)
    keep = dict(clip.row)
    solve_pile(clip, 3, 57, 19, 266, keep)
    fill_piles(clip, 19, "Every pile holds 19")
    clip.row.update(tx=Piece("76", 520, ys[0], 30, GREEN), ty=Piece("133", 520, ys[1], 30, RUST))
    clip.pause("4 × 19 = 76 and 7 × 19 = 133", 2500, ["ty"], [["tx"]])
    clip.finish("x = 76 and y = 133", "133 − 76 = 57", ["ty"], [["tx"]])
    return clip


def level_jars(hand):
    """The 9 beads fill the gap, so the gap is 3 piles."""
    clip = Board(hand, 350)
    ys, left = (92, 146), 150
    a, b = piles("x", 2, left, ys[0], MINT), piles("y", 5, left, ys[1], PEACH)
    names = {"nx": Piece("A", 90, ys[0], 30, GREEN), "ny": Piece("B", 90, ys[1], 30, RUST)}
    clip.row = {**names, **a, **b}
    clip.pause("2 piles in A, and 5 in B", 2300)
    clip.pause("9 beads make A the same as B", 2500)
    beads = {"bead%d" % i: Dot(left+48*2-12+12*(i % 3)+48*(i//3), ys[0], GREEN, 10, 10)
             for i in range(9)}
    clip.glide({**clip.row, **beads}, "9 beads make A the same as B", start={
        k: v._replace(y=54, x=v.x+60) for k, v in beads.items()}, steps=12)
    clip.pause("What is the size of the gap?", 2300)
    pairs = [k for k in (*a, *b) if int(k[-1]) < 2]
    clip.pause("The gap is 3 piles", 2100, faint=pairs)
    keep = dict(clip.row)
    solve_pile(clip, 3, 9, 3, 232, keep)
    fill_piles(clip, 3, "Every pile holds 3")
    for name in beads:
        del clip.row[name]
    clip.row.update(tx=Piece("6", 460, ys[0], 30, GREEN), ty=Piece("15", 460, ys[1], 30, RUST))
    clip.pause("A had 2 × 3, and B has 5 × 3", 2300, ["ty"], [["tx"]])
    clip.finish("A had 6 and B had 15", "6 + 9 = 15", ["ty"], [["tx"]])
    return clip


def move_beads(hand):
    """Two whole piles move across, and there are still 8 piles."""
    clip = Board(hand, 350)
    ys, left = (92, 146), 150
    a, b = piles("x", 5, left, ys[0], MINT), piles("y", 3, left, ys[1], PEACH)
    names = {"nx": Piece("A", 90, ys[0], 30, GREEN), "ny": Piece("B", 90, ys[1], 30, RUST)}
    clip.row = {**names, **a, **b, "was": Piece("5 : 3", 530, 92, 28)}
    clip.pause("5 piles in A, and 3 in B", 2300)
    clip.pause("8 beads move, and it becomes 3 : 5", 2700)
    after = {**clip.row, "now": Piece("3 : 5", 530, 146, 28)}
    going = [k for k in a if int(k[-1]) >= 3]
    for k in going:
        after[k] = a[k]._replace(x=a[k].x, y=ys[1])
    clip.glide(after, "2 piles move from A to B", steps=13)
    clip.pause("2 piles move from A to B", 1900, cover=[["now"]])
    rest = [k for k in (*a, *b) if k not in going]
    clip.pause("So those 2 piles are the 8 beads", 2300, faint=rest)
    solve_pile(clip, 2, 8, 4, 232, dict(clip.row))
    back = {**clip.row, **{k: a[k] for k in going}}
    del back["now"]
    clip.glide(back, "Put them back to see the start", steps=12)
    clip.pause("Put them back to see the start", 1500)
    fill_piles(clip, 4, "Every pile holds 4")
    clip.row.update(tx=Piece("20", 420, ys[0], 30, GREEN), ty=Piece("12", 420, ys[1], 30, RUST))
    clip.finish("A had 20 and B had 12", "20 − 8 = 12  and  12 + 8 = 20", ["ty"], [["tx"]])
    return clip


def expand_and_solve(clip, y, products, left, right, moved, close, spare):
    """From 3(2k + 8) = 2 × 5k: multiply out, collect the letters, finish."""
    clip.expand([("m", {"p": "e1", "q": "e2"})], {**spare, **clip.equation(
        {"e1": left[0], "e2": left[1]}, {"r": right}, 300, y)}, "Expand", products)
    clip.pause(products, 1300)
    clip.step("Move %s over" % left[0], {**spare, **clip.equation(
        {"e2": left[1].strip("+ ")}, {"r": right, "e1": "− "+left[0]}, 300, y)},
        {"e1": 46}, ["e1"], before=900, wait=900)
    clip.close(["r", "e1"], "d", {**spare, **clip.equation(
        {"e2": left[1].strip("+ ")}, {"d": moved}, 300, y)}, close, 1300)


def two_fractions(clip, y, a, b, spare, c=("2", "3")):
    """(2k + 8)/5k = 2/3, and both bottoms cross over the equals sign."""
    def left(x):
        top = clip.line({"p": a[0], "q": a[1]}, x, y-26)
        return {**top, "lbar": Bar(x, y, 56), "u": Piece(b, x, y+28)}
    clip.row = {**spare, **left(200), "eq": Piece("=", 300, y), "r": Piece(c[0], 372, y-27),
                "rbar": Bar(372, y, 24), "m": Piece(c[1], 372, y+28)}
    clip.pause("Two equal fractions", 1700)
    said = "%s moves up and multiplies all of it" % c[1]
    after = {k: v for k, v in left(230).items() if k not in ("p", "q")}
    top = clip.line({"m": c[1], "open": "(", "p": a[0], "q": a[1], "shut": ")"}, 206, y-26)
    half = max(abs(p.x-206) + clip.wide(p)/2 for p in top.values()) + 4
    after.update(top, lbar=Bar(206, y, half), u=Piece(b, 206, y+28), eq=Piece("=", 338, y),
                 r=Piece(c[0], 390, y))
    clip.step(said, {**spare, **after}, {"m": -40}, ["m"], cover=[["p", "q"]], steps=13,
              wait=1500)
    after = clip.equation({"m": c[1], "open": "(", "p": a[0], "q": a[1], "shut": ")"},
                          {"r": c[0], "by": "×", "u": b}, 320, y)
    clip.step("%s moves up as well" % b, {**spare, **after}, {"u": -36}, ["u"], before=900,
              wait=1300, steps=13)
    doubled = "%s × %s = %s" % (c[0], b, "%d%s" % (int(c[0])*int(b[:-1]), b[-1]))
    clip.pinch({"r2": ["r", "by", "u"]}, {**spare, **clip.equation(
        {"m": c[1], "open": "(", "p": a[0], "q": a[1], "shut": ")"},
        {"r2": doubled.split(" = ")[1]}, 320, y)}, doubled)
    clip.pause(doubled, 1100, ["r2"])
    clip.row["r"] = clip.row.pop("r2")
    return doubled.split(" = ")[1]


def one_jar(hand):
    """B never changes, so it stays 5k."""
    clip = Board(hand, 340)
    ys, left = (84, 132), 140
    a = piles("x", 2, left, ys[0], MINT, size=36)
    b = piles("y", 5, left, ys[1], PEACH, size=36)
    spare = {"nx": Piece("A", 90, ys[0], 28, GREEN), "ny": Piece("B", 90, ys[1], 28, RUST),
             **a, **b}
    clip.row = dict(spare)
    clip.pause("2 piles in A, and 5 in B", 2100)
    spare["more"] = Piece("+ 8", left+2*42+16, ys[0], 26, GREEN)
    clip.row = dict(spare)
    clip.pause("8 beads go into A. Now it's 2 : 3", 2500, cover=[["more"]])
    y = 226
    right = two_fractions(clip, y, ("2k", "+ 8"), "5k", spare)
    expand_and_solve(clip, y, "3 × 2k = 6k and 3 × 8 = 24", ("6k", "+ 24"), right, "4k",
                     "10k − 6k = 4k", spare)
    clip.pinch({"d2": ["d"], "e3": ["e2"]}, {**spare, **clip.equation(
        {"e3": "6"}, {"d2": "k"}, 300, y)}, "24 ÷ 4 = 6")
    clip.pause("One pile holds 6", 1300, ["e3"])
    del clip.row["more"]
    fill_piles(clip, 6, "Go back to the start. Every pile holds 6")
    clip.row.update(tx=Piece("12", 420, ys[0], 30, GREEN), ty=Piece("30", 420, ys[1], 30, RUST))
    clip.finish("A had 12 and B had 30", "( 12 + 8 ) ÷ 30 = 2 ÷ 3", ["ty"], [["tx"]])
    return clip


def keep_bracket(hand):
    """The 5 multiplies all of x + 7."""
    clip = Board(hand, 300)
    y = 156
    clip.row = clip.line({"a": "x + 7", "c1": ":", "b": "3x", "eq": "=", "c": "2", "c2": ":",
                          "d": "5"}, 300, y)
    clip.pause("Write each ratio as a fraction", 2500, ["a", "b"], [["c", "c2", "d"]])
    right = two_fractions(clip, y, ("x", "+ 7"), "3x", {}, ("2", "5"))
    expand_and_solve(clip, y, "5 × x = 5x and 5 × 7 = 35", ("5x", "+ 35"), right, "x",
                     "6x − 5x = x", {})
    after = clip.equation({"d": "x"}, {"e2": "35"}, 300, y)
    clip.glide(after, "x = 35", {"d": 40, "e2": -40}, steps=11)
    clip.finish("x = 35", "( 35 + 7 ) ÷ ( 3 × 35 ) = 42 ÷ 105  and  42 ÷ 105 = 2 ÷ 5", ["e2"])
    return clip


def build_fraction(hand):
    """x is 2 piles and y is 5, so count piles."""
    clip = Board(hand, 350)
    y = 84
    known = {"nx": Piece("x", 92, y, 30, GREEN), "ny": Piece("y", 312, y, 30, RUST),
             **piles("x", 2, 134, y, MINT, size=34), **piles("y", 5, 354, y, PEACH, size=34)}
    clip.row = dict(known)
    clip.pause("x is 2 piles, and y is 5", 2500)
    rows = 164, 236
    for key, label, parts, height, said, total in (
            ("t", "2x + y", "xxy", rows[0], "2 + 2 + 5 = 9", "9k"),
            ("b", "x + 2y", "xyy", rows[1], "2 + 5 + 5 = 12", "12k")):
        clip.row[key+"name"] = Piece(label, 72, height, 28)
        clip.pause("Build %s" % label, 1700, [key+"name"])
        new, start, left = {}, {}, 152
        for j, letter in enumerate(parts):
            count = {"x": 2, "y": 5}[letter]
            part = piles("%s%d" % (key, j), count, left, height,
                         {"x": MINT, "y": PEACH}[letter], size=26)
            part = {k: v._replace(size=18) if isinstance(v, Piece) else v
                    for k, v in part.items()}
            for k in part:
                start[k] = known[letter+k[2:]]
            new.update(part)
            left += 32*count + 6
        clip.glide({**clip.row, **new}, "Build %s" % label, start=start, steps=12)
        clip.row[key+"sum"] = Piece(total, 568, height, 28)
        clip.pause(said, 1900, [key+"sum"])
    clip.pause("Every pile is the same size", 1900, ["tsum", "bsum"])
    mid = 302
    kept = {k: v for k, v in clip.row.items()}
    line = {"n1": Piece("9k", 200, mid-22, 28), "l1": Bar(200, mid, 26),
            "d1": Piece("12k", 200, mid+24, 28)}
    clip.glide({**kept, **line}, "So the size doesn't matter", start={
        "n1": kept["tsum"], "d1": kept["bsum"]}, steps=11)
    clip.pause("So the size doesn't matter", 1700, ["n1", "d1"])
    after = {**kept, **line, "e1": Piece("=", 258, mid), "n2": Piece("9", 306, mid-22, 28),
             "l2": Bar(306, mid, 20), "d2": Piece("12", 306, mid+24, 28)}
    clip.glide(after, "k cancels", steps=6)
    clip.pause("k cancels", 1500, ["n2", "d2"])
    after.update(e2=Piece("=", 356, mid), n3=Piece("3", 400, mid-22, 28), l3=Bar(400, mid, 18),
                 d3=Piece("4", 400, mid+24, 28))
    clip.glide(after, "9 ÷ 3 = 3 and 12 ÷ 3 = 4", steps=6)
    clip.finish("9 ÷ 3 = 3 and 12 ÷ 3 = 4", "", ["n3", "d3"])
    return clip


def letters_apart(hand):
    """Get x over y on its own, and read the ratio."""
    clip = Board(hand, 320)
    y = 150
    clip.row = clip.equation({"x": "4x", "three": "− 3y"}, {"y": "4y"}, 320, y)
    clip.pause("We want x : y", 2300, cover=[["x"], ["y"]])
    clip.step("Move − 3y over", clip.equation({"x": "4x"}, {"y": "4y", "three": "+ 3y"}, 290, y),
              {"three": CLEAR}, ["three"], wait=1100)
    clip.close(["y", "three"], "seven", clip.equation({"x": "4x"}, {"seven": "7y"}, 290, y),
               "4y + 3y = 7y", 1700)
    row = clip.row
    seven, x4 = row["seven"], row["x"]
    # Open 4x and 7y where they stand, so that y and 4 can leave.
    def open_(piece, first, last):
        a, b = Piece(first, 0, y), Piece(last, 0, y)
        half = clip.wide(piece)/2
        return (a._replace(x=piece.x-half+clip.wide(a)/2),
                b._replace(x=piece.x+half-clip.wide(b)/2))
    four, x = open_(x4, "4", "x")
    n7, ylet = open_(seven, "7", "y")
    clip.row = {"eq": row["eq"], "four": four, "x": x, "n": n7, "y": ylet}
    at = 216
    after = {"eq": Piece("=", 290, y), "four": Piece("4", at-13, y-26),
             "x": Piece("x", at+11, y-26),
             "lbar": Bar(at, y, 34), "y": Piece("y", at, y+27), "n": Piece("7", 344, y)}
    clip.step("Move y over as a division", after, {"y": -46}, ["y"], wait=1500, steps=12)
    after = {"eq": Piece("=", 290, y), "x": Piece("x", at+6, y-26), "lbar": Bar(at+6, y, 28),
             "y": Piece("y", at+6, y+27), "n": Piece("7", 352, y-26), "rbar": Bar(352, y, 28),
             "four": Piece("4", 352, y+27)}
    clip.step("Move 4 over as a division", after, {"four": 66}, ["four"], wait=1500, steps=12)
    clip.pause("x over y is 7 over 4", 1900, ["y", "four"], [["x"], ["n"]])
    line = clip.line({"rx": "x", "c1": ":", "ry": "y", "e": "=", "r7": "7", "c2": ":",
                      "r4": "4"}, 300, 240)
    start = {"rx": after["x"], "ry": after["y"], "r7": after["n"], "r4": after["four"]}
    clip.glide({**after, **line}, "x over y is 7 over 4", start=start, steps=11)
    clip.finish("x : y = 7 : 4", "4 × 7 − 3 × 4 = 16  and  4 × 4 = 16", ["ry", "r4"],
                [["rx"], ["r7"]])
    return clip


# ---- Groups that have to match -----------------------------------------
def match_blues(hand):
    """Copy each ratio until both show the same blues. Then count them once."""
    clip = Board(hand, 350, sky=True)
    size, lines = 24, 27
    top, low = 96, 226

    def lot(name, colours, k, y):
        """One lot of a ratio, as a line of counters."""
        row, x = {}, 150 if name == "a" else 270
        for j, (colour, count) in enumerate(colours):
            start = {GREEN: 150, BLUE: 300, RUST: 440}[colour]
            for i in range(count):
                row["%s%d_%d%d" % (name, k, j, i)] = Dot(start+lines*i, y+lines*k, colour,
                                                         size, size)
        return row
    first, second = ((GREEN, 3), (BLUE, 2)), ((BLUE, 3), (RUST, 5))
    names = {"la": Piece("3 : 2", 74, top, 28), "lb": Piece("3 : 5", 74, low, 28)}
    clip.row = {**names, **lot("a", first, 0, top), **lot("b", second, 0, low)}
    clip.pause("Blue is in both ratios", 2500)
    clip.pause("2 blues here, but 3 there. Do they match?", 2900, ["la", "lb"])
    for k, said in ((1, "2 lots gives 4 blues"), (2, "3 lots gives 6 blues")):
        new = lot("a", first, k, top)
        clip.glide({**clip.row, **new}, said, start={
            key: clip.row[key.replace("a%d" % k, "a%d" % (k-1))] for key in new}, steps=7)
        clip.pause(said, 1500)
    clip.pause("Can the other one make 6 blues?", 2500, ["lb"])
    new = lot("b", second, 1, low)
    clip.glide({**clip.row, **new}, "2 lots gives 6 blues", start={
        key: clip.row[key.replace("b1", "b0")] for key in new}, steps=7)
    clip.pause("2 lots gives 6 blues", 1700)
    others = [k for k, v in clip.row.items() if isinstance(v, Dot) and v.colour != BLUE]
    clip.pause("These are the same 6 blues", 2500, faint=[*others, "la", "lb"])
    clip.pause("So count them once", 1500, faint=[k for k in clip.row if k[:2] == "b0"
                                                  and k[3] == "0" or k[:2] == "b1" and k[3] == "0"])
    y = 316
    line = clip.line({"g": "9", "c1": ":", "b": "6", "c2": ":", "o": "10"}, 300, y)
    line["g"] = line["g"]._replace(colour=GREEN)
    line["o"] = line["o"]._replace(colour=RUST)
    line["b"] = line["b"]._replace(colour=BLUE)
    clip.glide({**clip.row, **line}, "Green, blue, orange", steps=7)
    clip.finish("9 : 6 = 3 : 2 and 6 : 10 = 3 : 5", "")
    return clip


def mix_paint(hand):
    """Count the litres of each colour before mixing."""
    clip = Board(hand, 350, sky=True)
    size = 28

    def tin(name, blue, white, y):
        row = {}
        for i in range(blue+white):
            x = 170 + 36*i
            row["%s%d" % (name, i)] = Dot(x, y, BLUE, size, size)
            if i >= blue:
                row["%s%dh" % (name, i)] = Dot(x, y, PAPER, size-6, size-6)
        return row
    names = {"na": Piece("A", 100, 90, 30), "nb": Piece("B", 100, 144, 30)}
    a, b = tin("a", 2, 4, 90), tin("b", 6, 2, 144)
    clip.row = dict(names)
    clip.pause("6 litres of A and 8 litres of B", 2500)
    clip.glide({**names, **a}, "A is 1 : 2, so 2 blue and 4 white", steps=5)
    clip.pause("A is 1 : 2, so 2 blue and 4 white", 2300, ["na"])
    clip.glide({**clip.row, **b}, "B is 3 : 1, so 6 blue and 2 white", steps=5)
    clip.pause("B is 3 : 1, so 6 blue and 2 white", 2300, ["nb"])
    clip.pause("Now mix them. How much is blue?", 2300)
    after = {"tb": Piece("blue", 90, 216, 26, BLUE), "tw": Piece("white", 90, 268, 26)}
    blues = ["a0", "a1", *["b%d" % i for i in range(6)]]
    whites = [n for n in (*a, *b) if n not in blues and n[-1] != "h"]
    for y, group in ((216, blues), (268, whites)):
        for i, n in enumerate(group):
            for k in (n, n+"h"):
                if k in clip.row:
                    after[k] = clip.row[k]._replace(x=170+36*i, y=y)
    clip.glide(after, "Put the colours together", steps=14)
    clip.pause("Put the colours together", 1700)
    clip.row.update(cb=Piece("8", 500, 216, 32, BLUE), cw=Piece("6", 500, 268, 32))
    clip.pause("2 + 6 = 8 and 4 + 2 = 6", 2300, ["cb", "cw"])
    line = clip.line({"p": "8", "c1": ":", "q": "6", "e": "=", "r": "4", "c2": ":", "s": "3"},
                     300, 112)
    clip.glide({**clip.row, **line}, "Divide both by 2", start={"p": clip.row["cb"],
                                                              "q": clip.row["cw"]}, steps=10)
    clip.finish("Blue to white is 4 : 3", "8 + 6 = 14 litres", ["r", "s"])
    return clip


def area_to_length(hand):
    """An area of 25 is 5 along the side. The ratio of sides is not 25 : 49."""
    clip = Board(hand, 350)
    cell, base = 22, 246
    row, sides = {}, {}
    for name, n, left, colour in (("a", 5, 110, MINT), ("b", 7, 330, PEACH)):
        side = n*cell
        row[name+"box"] = Box(left+side/2, base-side/2, side, side, colour)
        for i in range(1, n):
            sides[name+"v%d" % i] = Stroke(left+i*cell, base-side, left+i*cell, base, width=1)
            sides[name+"h%d" % i] = Stroke(left, base-i*cell, left+side, base-i*cell, width=1)
        row[name+"area"] = Piece({"a": "x² is 25", "b": "y² is 49"}[name], left+side/2,
                                 base-side-20, 24)
    clip.row = {k: v for k, v in row.items() if "box" in k}
    clip.row.update({k: v for k, v in row.items() if "area" in k})
    clip.pause("These areas are 25 : 49", 2300)
    clip.pause("What are the lengths?", 2500)
    clip.glide({**clip.row, **sides}, "Draw every square", steps=9)
    clip.pause("25 squares, and 49 squares", 1900)
    for name, n, left, said in (("a", 5, 110, "5 rows of 5 make 25"),
                                ("b", 7, 330, "7 rows of 7 make 49")):
        edge = {name+"edge": Stroke(left, base, left+n*cell, base, RUST, 6),
                name+"n": Piece(str(n), left+n*cell/2, base+24, 30)}
        clip.glide({**clip.row, **edge}, said, steps=8, hot=[name+"n"])
        clip.pause(said, 1900, [name+"n"])
    line = clip.line({"x": "x", "c1": ":", "y": "y", "e": "=", "p": "5", "c2": ":", "q": "7"},
                     300, 322)
    clip.glide({**clip.row, **line}, "Lengths, not areas", start={
        "p": clip.row["an"], "q": clip.row["bn"]}, steps=10)
    clip.finish("√25 = 5 and √49 = 7", "", ["p", "q"])
    return clip


def all_pairs(hand):
    """Add 4 and 9 each time. The first pair to reach 36 is the end."""
    clip = Board(hand, 345)
    left, unit, ys = 96, 12, (120, 196)
    wall = left+36*unit

    def bars(k):
        row = {}
        for name, y, size, tint in (("x", ys[0], 4, MINT), ("y", ys[1], 9, PEACH)):
            for i in range(k):
                row["%s%d" % (name, i)] = Box(left+unit*size*(i+.5), y, unit*size, 44, tint)
                row["%s%d_" % (name, i)] = Piece(str(size), left+unit*size*(i+.5), y, 22)
        return row
    names = {"nx": Piece("x", 66, ys[0], 30, GREEN), "ny": Piece("y", 66, ys[1], 30, RUST)}
    clip.row = {**names, "wall": Stroke(wall, 84, wall, 236, FOREST, 4),
                "w": Piece("36", wall, 68, 22)}
    clip.pause("x : y = 4 : 9, and both are less than 36", 2700)
    go_ = {**clip.row, **bars(1), "p1": Piece("(4, 9)", 150, 282, 28, RUST)}
    clip.glide(go_, "The smallest pair is 4 and 9", steps=6)
    clip.pause("The smallest pair is 4 and 9", 1900, ["p1"])
    clip.pause("Now add 4 to x, and 9 to y", 2100)
    for k, (x, y) in enumerate(((8, 18), (12, 27)), 2):
        after = {**clip.row,
                 **bars(k), "p%d" % k: Piece("(%d, %d)" % (x, y), 40+130*k-20, 282, 28, RUST)}
        fresh = {n: v for n, v in after.items() if n not in clip.row}
        said = "%d and %d. Both are still less than 36" % (x, y)
        clip.glide(after,
                   said, start={n: v._replace(x=v.x+60) for n, v in fresh.items() if n[0] in "xy"},
                   steps=9)
        clip.pause(said, 1900, ["p%d" % k])
    after = {**clip.row, **bars(4)}
    clip.glide(after, "What about the next one?", start={
        n: v._replace(x=v.x+40) for n, v in after.items() if n not in clip.row}, steps=9)
    clip.pause("What about the next one?", 1700)
    clip.pause("y is 36. That isn't less than 36", 2500, ["w"])
    last = {n: v for n, v in clip.row.items() if n not in ("x3", "x3_", "y3", "y3_")}
    clip.glide(last, "So we have to stop at 3 pairs", steps=6)
    clip.pause("So we have to stop at 3 pairs", 2100, ["p1", "p2", "p3"])
    clip.finish("(4, 9), (8, 18) and (12, 27)",
                "4 and 9 only share the factor 1, so there are no others",
                ["p1", "p2", "p3"], y=324)
    return clip


def drawing(example, make, height, title="Watch the counters"):
    return Drawing(example, make, height, "", "RATIO", title, BLUE)


TWO = ("8 green and 16 orange",)
STORIES = {
    "all_pairs": drawing(("4 : 9 … less than 36",), all_pairs, 345, "Add until you have to stop"),
    "counters_whole": drawing(("4 green and 9 orange",), counters_whole, 340, "Find the whole"),
    "add_green": drawing(("12 green and 21 orange",), add_green, 350),
    "green_in": drawing(TWO, green_in, 350),
    "orange_out": drawing(TWO, orange_out, 350),
    "orange_flip": drawing(TWO, orange_flip, 350),
    "pile_k": drawing(("x : y = 4 : 7 … y − x = 57",), pile_k, 350, "Watch the piles"),
    "match_blues": drawing(("green : blue = 3 : 2 … blue : orange = 3 : 5",), match_blues, 350,
                           "Make the blues match"),
    "level_jars": drawing(("2 : 5. Add 9 beads",), level_jars, 350, "Fill the gap"),
    "one_jar": drawing(("2 : 5. Add 8 beads",), one_jar, 340, "Only A changes"),
    "move_beads": drawing(("5 : 3. Move 8 beads",), move_beads, 350, "Watch two piles move"),
    "mix_paint": drawing(("1 : 2 … 3 : 1 … 6 litres of A are mixed with 8 litres of B",),
                         mix_paint, 350, "Count each colour"),
    "keep_bracket": drawing(("(x + 7) : 3x = 2 : 5",), keep_bracket, 300, "Watch the bracket"),
    "build_fraction": drawing(("x : y = 2 : 5. Find the value of (2x + y)/(x + 2y)",),
                              build_fraction, 350, "Build it from piles"),
    "letters_apart": drawing(("4x − 3y = 4y",), letters_apart, 320, "Watch the moves"),
    "area_to_length": drawing(("x² : y² = 25 : 49",), area_to_length, 350, "Areas and lengths"),
}
