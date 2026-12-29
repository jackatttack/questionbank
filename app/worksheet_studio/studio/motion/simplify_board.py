"""Simplifying stories, where terms gather, cancel or make a shape.

Role: clean · Part of: worksheet_studio/motion · Pure

Green is for the first kind of term and orange for the second.
A tile is a real count: four strips are drawn for 4x and three squares for 3x².
"""
from studio.card_ink import GREEN
from studio.card_kit import MINT, PEACH, RUST
from .board import Bar, Board, Box, Drawing, Piece, Slash

# ---- Settings (editable) ---------------------------------------------
TALL = 360
QUESTION = 88          # Line for the question on every board here.
SQUARE, STRIP = 56, 18 # Width of an x² tile and of an x tile. Both are 56 high.
CELL = 44              # One m, the same along and down, so that m² is square.


def like_terms(hand):
    """Each term brings its own sign when it goes to sit with its match."""
    clip = Board(hand)
    question = clip.line({"x1": "9x", "y1": "+ 2y", "x2": "− 4x", "y2": "+ 6y"}, 300, QUESTION)
    clip.row = question
    clip.pause("Which terms are alike?", 2600)
    clip.pause("x goes with x, and y goes with y", 2100, ["y1", "y2"], [["x1"], ["x2"]])
    below = {**clip.line({"sx1": "9x", "sx2": "− 4x"}, 170, 188),
             **clip.line({"sy1": "+ 2y", "sy2": "+ 6y"}, 430, 188)}
    green, orange = [["sx1"], ["sx2"]], ["sy1", "sy2"]
    clip.glide({**question, **below}, "Each sign goes with the term after it",
               {"sx2": -34, "sy1": 18}, {k: question[k[1:]] for k in below}, 14, orange, green)
    clip.pause("Each sign goes with the term after it", 2500, orange, green)
    after = {k: v for k, v in clip.row.items() if k not in ("sx1", "sx2")}
    clip.pinch({"x": ["sx1", "sx2"]}, {**after, "x": Piece("5x", 170, 188)}, "9x − 4x = 5x",
               orange, green=["x"])
    clip.pause("9x − 4x = 5x", 1500, orange, [["x"]])
    after = {k: v for k, v in clip.row.items() if k not in ("sy1", "sy2")}
    clip.pinch({"y": ["sy1", "sy2"]}, {**after, "y": Piece("+ 8y", 430, 188)}, "2y + 6y = 8y")
    clip.pause("2y + 6y = 8y", 1500, ["y"], [["x"]])
    clip.glide({**question, **clip.line({"x": "5x", "y": "+ 8y"}, 300, 188)},
               "Different letters stay apart", steps=8, hot=["y"], cover=[["x"]])
    clip.row["proof"] = Piece("x = 1, y = 1:  9 + 2 − 4 + 6 = 13  and  5 + 8 = 13",
                              300, 262, 18, GREEN)
    clip.pause("Different letters stay apart", 4300, ["y"], [["x"]])
    return clip


def powers(hand):
    """x² is a square and x is a strip, so only matching shapes are counted."""
    clip = Board(hand, TALL)
    clip.row = {"t0": Piece("2x²", 152, QUESTION), "t1": Piece("+ 4x", 278, QUESTION),
                "t2": Piece("+ x²", 392, QUESTION), "t3": Piece("+ x", 478, QUESTION)}
    question = dict(clip.row)
    clip.pause("Which terms are alike?", 2600)

    def tiles(squares, strips, y):
        row = {}
        for i, x in enumerate(squares):
            row["s%d" % i] = Box(x, y, SQUARE, SQUARE, MINT)
            row["sl%d" % i] = Piece("x²", x, y, 20)
        for i, x in enumerate(strips):
            row["r%d" % i] = Box(x, y, STRIP, SQUARE, PEACH)
            row["rl%d" % i] = Piece("x", x, y, 15, RUST)
        return row

    first = tiles((122, 182), (245, 267, 289, 311), 158)
    last = tiles((0, 0, 398), (0, 0, 0, 0, 484), 158)
    first.update({k: v for k, v in last.items() if k not in first})
    owner = {"s0": "t0", "s1": "t0", "s2": "t2", "r4": "t3"}
    start = {k: question[owner.get(k.replace("l", ""), "t1")] for k in first}
    clip.glide({**question, **first}, "x² is a square. x is a strip.", start=start)
    clip.pause("x² is a square. x is a strip.", 2600)
    second = tiles((120, 180, 240), (376, 398, 420, 442, 464), 240)
    clip.glide({**question, **second}, "Put the same shapes together",
               {"s2": -46, "sl2": -46}, steps=14)
    clip.pause("Put the same shapes together", 2000)
    answers = {"squares": Piece("3x²", 180, 306), "strips": Piece("+ 5x", 420, 306)}
    clip.row["squares"] = answers["squares"]
    clip.pause("2x² + x² = 3x²", 2000, cover=[["squares"]])
    clip.row["strips"] = answers["strips"]
    clip.pause("4x + x = 5x", 2000, ["strips"], [["squares"]])
    clip.row["proof"] = Piece("x = 2:  8 + 8 + 4 + 2 = 22  and  12 + 10 = 22", 300, 344, 17, GREEN)
    clip.pause("Different shapes stay apart", 4300, ["strips"], [["squares"]])
    return clip


def divide_terms(hand):
    """Every factor on the bottom looks for its match on the top."""
    clip = Board(hand)
    top, line, bottom = 160, 188, 216
    question = clip.line({"big": "44mn", "sign": "÷", "small": "11n"}, 300, 84)
    clip.row = question
    clip.pause("What will cancel?", 2600)
    whole = {"over": Piece("44mn", 300, top), "bar": Bar(300, line, 60),
             "under": Piece("11n", 300, bottom)}
    clip.glide({**question, **whole}, "Write it as a fraction",
               start={"over": question["big"], "under": question["small"]},
               hot=["over", "under"])
    clip.pause("Write it as a fraction", 1800)
    places = dict(zip(("4", "11", "m", "n"), (192, 264, 336, 408)))
    parts = {"bar": Bar(300, line, 142)}
    for text, x in places.items():
        parts["top"+text] = Piece(text, x, top)
    parts.update(bot11=Piece("11", places["11"], bottom), botn=Piece("n", places["n"], bottom))
    parts.update(by1=Piece("×", 228, top), by2=Piece("×", 300, top), by3=Piece("×", 372, top),
                 by4=Piece("×", 336, bottom))
    factors = [k for k in parts if k[:3] in ("top", "bot")]
    clip.glide({**question, **parts}, "Split into factors",
               start={k: whole["over" if k[0] == "t" else "under"] for k in factors}, hot=factors)
    clip.pause("Split into factors", 1900)
    clip.pause("What matches, top and bottom?", 2400)
    for text in ("11", "n"):
        pair = ["top"+text, "bot"+text]
        said = "%s ÷ %s = 1, so they cancel" % (text, text)
        if not text.isdigit():
            said = "%s ÷ %s = 1, as long as %s isn't 0" % (text, text, text)
        clip.pause(said, 900, pair)
        after = dict(clip.row)
        after.update({"cut"+k: Slash(clip.row[k].x, clip.row[k].y) for k in pair})
        clip.glide(after, said, steps=7, hot=pair)
        clip.pause(said, 1500, pair)
    left = {**question, "top4": parts["top4"], "topm": parts["topm"],
            "times": Piece("×", 264, top)}
    clip.glide(left, "This is what is left", steps=8)
    clip.pause("This is what is left", 2100, cover=[["top4"], ["topm"]])
    clip.pinch({"answer": ["top4", "times", "topm"]},
               {**question, "answer": Piece("4m", 300, line)}, "This is what is left")
    clip.row["proof"] = Piece("m = 2, n = 5:  440 ÷ 55 = 8  and  4 × 2 = 8", 300, 262, 18, GREEN)
    clip.pause("Cancel what matches. Keep the rest.", 4300, ["answer"])
    return clip


def power_covers(hand):
    """The ² only reaches what it touches."""
    clip = Board(hand, TALL)
    upper, lower = 130, 262
    clip.row = {"a": Piece("4", 96, upper), "am": Piece("m²", 0, upper),
                "ae": Piece("=", 190, upper), **clip.line(
                    {"bo": "(", "b": "4m", "bs": ")²"}, 104, lower, 9), "be": Piece("=", 190,
                                                                                    lower)}
    clip.row["am"] = clip.beside(clip.row["a"], "m²", 3)
    first, second = ["a", "am", "ae"], ["bo", "b", "bs", "be"]
    clip.pause("What does the ² touch?", 2600)
    clip.pause("Here it only touches m", 2000, cover=[["am"]], faint=second)
    clip.pause("Here it touches all of 4m", 2000, cover=[["bo", "b", "bs"]], faint=first)
    out = clip.line({"u4": "4", "uby": "×", "um": "m", "uby2": "×", "um2": "m"}, 328, upper)
    clip.glide({**clip.row, **out}, "Only m is multiplied by itself",
               start={"u4": clip.row["a"], "um": clip.row["am"], "um2": clip.row["am"]},
               hot=["u4", "um", "um2"], faint=second)
    clip.pause("Only m is multiplied by itself", 2200, ["um", "um2"], faint=second)
    first += list(out)
    twice = clip.line({"w1": "4m", "wby": "×", "w2": "4m"}, 328, lower)
    clip.glide({**clip.row, **twice}, "All of 4m is multiplied by itself",
               start={"w1": clip.row["b"], "w2": clip.row["b"]}, hot=["w1", "w2"], faint=first)
    clip.pause("All of 4m is multiplied by itself", 2200, ["w1", "w2"], faint=first)
    # Open each 4m where it stands, then bring the numbers together.
    kept = {k: v for k, v in clip.row.items() if k not in twice}
    clip.row = {**kept, **clip.line({"l4": "4", "lm": "m", "wby": "×", "l4b": "4", "lm2": "m"},
                                    328, lower, close=("lm", "lm2"))}
    after = {**kept, **clip.line({"l4": "4", "wby": "×", "l4b": "4", "lby": "×", "lm": "m",
                                  "lby2": "×", "lm2": "m"}, 328, lower, 9)}
    clip.glide(after, "Times the numbers, then the letters", {"lm": 34}, hot=["lm"], faint=first)
    clip.pause("There are two 4s this time", 2300, ["l4", "l4b"], faint=first)
    clip.pinch({"n": ["l4", "wby", "l4b"], "ll": ["lm", "lby2", "lm2"]},
               {**kept, **clip.line({"n": "16", "ll": "m²"}, 328, lower, close=("ll",))},
               "4 × 4 = 16 and m × m = m²", faint=first)
    clip.pause("4 × 4 = 16 and m × m = m²", 1900, cover=[["n", "ll"]], faint=first)
    clip.row["check1"] = Piece("m = 2:  4 × 4 = 16", 508, upper, 17, GREEN)
    clip.row["check2"] = Piece("m = 2:  8 × 8 = 64", 508, lower, 17, GREEN)
    clip.pause("A power belongs to what it touches", 4300,
               cover=[["am"], ["bo", "b", "bs"]])
    return clip


def add_or_times(hand):
    """The same two strips make a length one way and an area the other."""
    clip = Board(hand, TALL)
    adding, along = 92, 172
    question = {"plus": Piece("4m + 3m", 92, adding, 28), "times": Piece("4m × 3m", 92, 252, 28)}
    clip.row = question
    clip.pause("What is different?", 2400)

    def strip(name, places, wide, high, colour):
        row = {}
        for i, (x, y) in enumerate(places):
            row["%s%d" % (name, i)] = Box(x, y, wide, high, colour)
            row["%sm%d" % (name, i)] = Piece("m", x, y, 17)
        return row

    left = [(200+CELL*i) for i in range(4)]
    apart, joined = 420, left[-1]+CELL
    upper = strip("p", [(x, adding) for x in left], CELL, 28, MINT)
    lower = strip("t", [(x+22, along) for x in left], CELL, 28, MINT)
    ends = {"p": strip("q", [(apart+CELL*i, adding) for i in range(3)], CELL, 28, PEACH),
            "t": strip("d", [(apart+22+CELL*i, along) for i in range(3)], CELL, 28, PEACH)}
    after = {**question, **upper, **lower, **ends["p"], **ends["t"]}
    clip.glide(after, "Four lots of m, and three lots of m",
               start={k: question["plus" if k[0] in "pq" else "times"]
                      for k in after if k not in question})
    clip.pause("Four lots of m, and three lots of m", 2200)
    after = {**clip.row,
             **strip("q", [(joined+CELL*i, adding) for i in range(3)], CELL, 28, PEACH)}
    clip.glide(after, "Adding: put them end to end")
    clip.pause("Adding: put them end to end", 1700)
    clip.row["length"] = Piece("7m", 548, adding)
    clip.pause("7 lots of m", 1800, cover=[["length"]])
    rows = [along+14+CELL*(j+.5) for j in range(3)]
    after = {**clip.row, **strip("d", [(left[0]-14, y) for y in rows], 28, CELL, PEACH)}
    clip.glide(after, "Multiplying: turn one to go down the side", steps=14)
    clip.pause("Multiplying: turn one to go down the side", 2100)
    after, start = dict(clip.row), {}
    for j, y in enumerate(rows):
        for i, x in enumerate(left):
            name = "%d%d" % (i, j)
            after["g"+name] = Box(x+22, y, CELL, CELL, PEACH)
            after["gm"+name] = Piece("m²", x+22, y, 17)
            start["g"+name] = start["gm"+name] = clip.row["t%d" % i]
    clip.glide(after, "Now they make squares", start=start)
    clip.pause("m along and m down makes m²", 2300)
    clip.row["area"] = Piece("12m²", 482, rows[1])
    clip.pause("4 × 3 = 12 squares", 2000, cover=[["area"]])
    clip.pause("Adding: a length. Multiplying: an area.", 4300,
               cover=[["length"], ["area"]])
    return clip


def drawing(example, make, height=300, title="Watch the terms"):
    return Drawing(example, make, height, "", "SIMPLIFYING", title)


STORIES = {
    "like_terms": drawing(("9x + 2y - 4x + 6y",), like_terms),
    "powers": drawing(("2x² + 4x + x² + x",), powers, TALL, "Watch the shapes"),
    "divide_terms": drawing(("44mn ÷ 11n",), divide_terms, 300, "Watch what cancels"),
    "power_covers": drawing(("(4m)²", "4 × m²"), power_covers, TALL, "Watch the power"),
    "add_or_times": drawing(("4m + 3m", "3m + 4m", "4m × 3m", "3m × 4m"), add_or_times, TALL,
                            "Watch the strips"),
}
