"""Substitution and Expanding stories, where the hidden multiplying is shown.

Role: clean · Part of: worksheet_studio/motion · Pure

Each story belongs to one card and refuses any other example. The question
stays on the board and copies of its terms are used, so nothing goes missing.
"""
from studio.card_ink import GREEN, PAPER
from studio.card_kit import MINT, PEACH, RUST
from .board import GLIDE, Board, Box, Drawing, Piece

# ---- Settings (editable) ---------------------------------------------
TALL = 360                 # Height of the board that holds the grid.
QUESTION, WORK = 95, 198   # Lines for the question and for its products.
ACROSS, DOWN = (262, 382), (190, 260)   # Middles of the grid's boxes.
WIDE, HIGH = 120, 70


def hidden_times(hand):
    """9n is nine lots of n, so 7 goes in with a times sign."""
    clip = Board(hand)
    clip.row = clip.line({"nine": "9", "n": "n"}, 230, QUESTION, close=("n",))
    clip.row["given"] = Piece("n = 7", 420, QUESTION, 28, GREEN)
    clip.pause("What is 9n worth?", 2600)
    lots = ["lot%d" % i for i in range(9)]
    after = dict(clip.row)
    for i, name in enumerate(lots):
        after[name] = Piece("n", 300+(i-4)*52, WORK, 28)
    clip.glide(after, "9n means 9 lots of n", start=dict.fromkeys(lots, clip.row["n"]),
               hot=lots)
    clip.pause("9n means 9 lots of n", 2000, lots)
    for i, name in enumerate(lots):
        clip.row[name] = clip.row[name]._replace(text="7")
        clip.pause("Each n is worth 7", 1700 if i == 8 else 150, lots[:i+1])
    apart = clip.line({"nine": "9", "times": "×", "n": "n"}, 230, QUESTION)
    clip.glide({**clip.row, **apart}, "There is a × hiding", steps=8)
    clip.pause("There is a × hiding", 2000, ["times"])
    after = {k: v for k, v in clip.row.items() if k != "n"}
    after["seven"] = apart["n"]._replace(text="7")
    given = clip.row["given"]
    clip.glide(after, "Put 7 in place of n", {"seven": 34},
               {"seven": given._replace(x=given.x+28)}, hot=["seven"])
    clip.pause("9 × 7, the same as 9 lots of 7", 2000, ["seven"]+lots)
    after = {k: v for k, v in clip.row.items() if k not in lots}
    after["total"] = Piece("63", 300, WORK)
    clip.pinch({"total": lots}, after, "9 lots of 7 make 63")
    clip.pause("9 lots of 7 make 63", 1300, ["total"])
    clip.glide(clip.line({"nine": "9", "times": "×", "seven": "7", "eq": "=", "total": "63"},
                         300, QUESTION), "9 × 7 = 63", hot=["total"], steps=8)
    clip.row["not"] = Piece("Not 97. The × was hidden.", 300, WORK, 24, RUST)
    clip.pause("A number next to a letter multiplies it", 4200, ["total"])
    return clip


def letter_outside(hand):
    """The x outside meets the x inside, and that makes x²."""
    clip = Board(hand)
    question = clip.line({"out": "4x", "open": "(", "two": "2x", "nine": "+ 9", "shut": ")"},
                         300, QUESTION)
    clip.row = question
    products = clip.line({"first": "8x²", "second": "+ 36x"}, 300, WORK)
    clip.pause("What does 4x multiply?", 2600)

    def multiply(term, texts, centre, caption, order, ways, made, spoken, wait):
        # Two copies come down whole, then each opens into its number and letter.
        copies = clip.line(texts, centre, WORK, close=("x", "xx"))
        groups = [[k for k in copies if k in pair] for pair in (("four", "x"), ("2", "xx", "9"))]
        whole = {}
        for name, group in zip(("left", "right"), groups):
            ends = copies[group[0]], copies[group[-1]]
            whole[name] = Piece("".join(texts[k] for k in group), (ends[0].x-clip.wide(ends[0])/2
                                + ends[1].x+clip.wide(ends[1])/2)/2, WORK)
        kept = dict(clip.row)
        clip.pause(caption, 1000, ["out", term])
        clip.glide({**kept, **whole, "by": copies["by"]}, caption,
                   start={"left": question["out"], "right": question[term]},
                   hot=["out", term, "left", "right"])
        clip.row = {**kept, **copies}
        clip.pause(caption, 1500, cover=groups)
        sorted_out = clip.line(order, centre, WORK, 9)
        clip.glide({**kept, **sorted_out}, "Times the numbers, then the letters",
                   {"x": 34}, hot=["x"])
        clip.pause("Times the numbers, then the letters", 1700, ways[0])
        answer = products[made]
        parts = clip.line(spoken[1], answer.x, WORK, close=("letter",))
        clip.pinch(dict(zip(("number", "letter"), ways)), {**kept, **parts}, spoken[0])
        clip.pause(spoken[0], wait, cover=[["number", "letter"]])
        clip.row = {**kept, made: answer}

    multiply("two", {"four": "4", "x": "x", "by": "×", "2": "2", "xx": "x"}, 300,
             "4x multiplies 2x", {"four": "4", "by": "×", "2": "2", "by2": "×", "x": "x",
             "by3": "×", "xx": "x"}, (["four", "by", "2"], ["x", "by3", "xx"]), "first",
             ("4 × 2 = 8 and x × x = x²", {"number": "8", "letter": "x²"}), 2300)
    multiply("nine", {"four": "4", "x": "x", "by": "×", "9": "9"}, 420,
             "4x multiplies 9 as well", {"four": "4", "by": "×", "9": "9", "by2": "×", "x": "x"},
             (["four", "by", "9"], ["x"]), "second",
             ("4 × 9 = 36. Keep the x.", {"number": "+ 36", "letter": "x"}), 1900)
    clip.row["proof"] = Piece("x = 1:  4 × 11 = 44  and  8 + 36 = 44", 300, 264, 19, GREEN)
    clip.pause("x² and x are different, so stop here", 4300, cover=[["first"], ["second"]])
    return clip


def fill(clip, edges, across, down, cells, caption, steps=GLIDE):
    """Each box takes a copy of its two edges and becomes their product."""
    after, start, pairs, made = dict(clip.row), {}, {}, dict(clip.row)
    for i, j, answer in cells:
        name = "%d%d" % (i, j)
        side, top = edges["side%d" % j], edges["top%d" % i]
        texts = {name+"s": side.text.replace("+ ", ""), name+"by": "×",
                 name+"t": top.text.replace("+ ", "")}
        after.update(clip.line(texts, across[i], down[j], 5, size=26))
        start[name+"s"], start[name+"t"] = side, top
        pairs["cell"+name] = list(texts)
        made["cell"+name] = Piece(answer, across[i], down[j], 30)
    clip.glide(after, caption, start=start, hot=list(start), steps=steps)
    clip.pause(caption, 1400, list(start))
    clip.pinch(pairs, made, caption)


def square_bracket(hand):
    """Two of the four boxes are not x² or 81."""
    clip = Board(hand, TALL)
    clip.row = clip.line({"o": "(", "x": "x", "n": "+ 9", "s": ")²"}, 300, 80)
    clip.pause("Is it x² + 81?", 2600)
    twice = clip.line({"o": "(", "x": "x", "n": "+ 9", "s": ")", "o2": "(", "x2": "x",
                       "n2": "+ 9", "s2": ")"}, 300, 80)
    second = ["o2", "x2", "n2", "s2"]
    clip.glide(twice, "Write it out twice", start={k: clip.row[k[0]] for k in second},
               hot=second)
    clip.pause("Write it out twice", 1800, second)
    grid = {"box%d%d" % (i, j): Box(x, y, WIDE, HIGH, MINT if i == j else PEACH)
            for j, y in enumerate(DOWN) for i, x in enumerate(ACROSS)}
    edges = {"top0": Piece("x", ACROSS[0], 134, 28), "top1": Piece("+ 9", ACROSS[1], 134, 28),
             "side0": Piece("x", 160, DOWN[0], 28), "side1": Piece("+ 9", 160, DOWN[1], 28)}
    clip.glide({**clip.row, **grid, **edges}, "One bracket along each edge",
               start={"side0": twice["x"], "side1": twice["n"], "top0": twice["x2"],
                      "top1": twice["n2"]}, hot=list(edges))
    clip.pause("One bracket along each edge", 1700, list(edges))

    fill(clip, edges, ACROSS, DOWN, ((0, 0, "x²"), (1, 1, "+ 81")), "x × x and 9 × 9")
    clip.pause("So is it x² + 81?", 2400)
    clip.pause("Two boxes are still empty", 2000)
    fill(clip, edges, ACROSS, DOWN, ((1, 0, "+ 9x"), (0, 1, "+ 9x")), "x × 9 and 9 × x")
    clip.pause("x² + 81 misses the two 9x boxes", 2300, ["cell10", "cell01"])
    line = clip.line({"a": "x²", "b": "+ 9x", "c": "+ 9x", "d": "+ 81"}, 300, 328)
    cells = {"a": "cell00", "b": "cell10", "c": "cell01", "d": "cell11"}
    clip.glide({**clip.row, **line}, "Add all four boxes",
               start={k: clip.row[v] for k, v in cells.items()}, hot=["b", "c"])
    clip.pause("Add all four boxes", 1700, ["b", "c"])
    kept = {k: v for k, v in clip.row.items() if k not in line}
    clip.pinch({"both": ["b", "c"]}, {**kept, **clip.line({"a": "x²", "both": "+ 18x",
               "d": "+ 81"}, 300, 328)}, "9x + 9x = 18x")
    for i, text in enumerate(("x = 1", "10² = 100", "1 + 18 + 81 = 100")):
        clip.row["proof%d" % i] = Piece(text, 522, 200+26*i, 16, GREEN)
    clip.pause("Write it out twice, then expand", 4300, ["both"])
    return clip


def minus_outside(hand):
    """The minus belongs to the 6, so both products use − 6."""
    clip = Board(hand)
    clip.row = clip.line({"out": "− 6", "open": "(", "x": "x", "seven": "− 7", "shut": ")"},
                         300, QUESTION)
    answer = clip.line({"first": "− 6x", "second": "+ 42"}, 300, WORK)
    clip.pause("What does − 6 multiply?", 2600)
    clip.product("out", "x", "first", answer["first"], 290, "− 6 multiplies x",
                 "− 6 × x = − 6x", 1100)
    clip.product("out", "seven", "second", answer["second"], 410, "− 6 multiplies − 7 as well",
                 "− 6 × − 7 = + 42", 1800)
    clip.pause("Negative × negative = positive", 2000, ["second"])
    clip.row["proof"] = Piece("x = 10:  − 6 × 3 = − 18  and  − 60 + 42 = − 18", 300, 262, 18,
                              GREEN)
    clip.pause("− 6 multiplies everything in the bracket", 4300, cover=[["first", "second"]])
    return clip


def take_bracket(hand):
    """A minus with no number is − 1, and it reaches both terms."""
    clip = Board(hand)
    texts = {"eight": "8x", "out": "−", "open": "(", "three": "3x", "eleven": "− 11", "shut": ")"}
    clip.row = clip.line(texts, 300, QUESTION)
    clip.pause("What is the bracket multiplied by?", 2700)
    clip.pause("There is only a minus", 1700, ["out"])
    said = "A minus outside means − 1 times the bracket"
    clip.glide(clip.line({**texts, "out": "− 1"}, 300, QUESTION), said, steps=8, hot=["out"])
    clip.pause(said, 2500, ["out"])
    answer = clip.line({"8": "8x", "first": "− 3x", "second": "+ 11"}, 290, WORK)
    clip.glide({**clip.row, "8": answer["8"]}, "8x stays as it is", start={"8": clip.row["eight"]},
               hot=["8"], steps=8)
    clip.pause("8x stays as it is", 1200, ["8"])
    clip.product("out", "three", "first", answer["first"], 355, "− 1 multiplies 3x",
                 "− 1 × 3x = − 3x", 1100)
    clip.product("out", "eleven", "second", answer["second"], 440, "− 1 multiplies − 11 as well",
                 "− 1 × − 11 = + 11", 1800)
    clip.pause("Both signs in the bracket have changed", 2300, ["first", "second"])
    kept = {k: v for k, v in clip.row.items() if k not in answer}
    clip.pinch({"left": ["8", "first"]}, {**kept, **clip.line({"left": "5x", "second": "+ 11"},
               300, WORK)}, "8x − 3x = 5x")
    clip.row["proof"] = Piece("x = 1:  8 − ( − 8 ) = 16  and  5 + 11 = 16", 300, 262, 18, GREEN)
    clip.pause("Take away all of the bracket", 4300, cover=[["left", "second"]])
    return clip


def two_brackets(hand):
    """x takes the whole second bracket, and so does + 2."""
    clip = Board(hand)
    question = clip.line({"o": "(", "x": "x", "two": "+ 2", "s": ")", "o2": "(", "x2": "x",
                          "n": "+ 12", "s2": ")"}, 300, 84)
    clip.row = question
    whole = ["o2", "x2", "n", "s2"]
    clip.pause("What does each term multiply?", 2600)
    clip.pause("Split the first bracket", 1900, ["two"], [["x"]])
    parts = clip.line({"a": "x", "ao": "(", "ax": "x", "an": "+ 12", "as": ")",
                       "b": "+ 2", "bo": "(", "bx": "x", "bn": "+ 12", "bs": ")"}, 300, 196, 15)
    first, second = [k for k in parts if k[0] == "a"], [k for k in parts if k[0] == "b"]
    kept = dict(clip.row)
    for names, term, caption in ((first, "x", "x takes the whole bracket"),
                                 (second, "two", "So does + 2")):
        start = dict(zip(names, [question[k] for k in [term]+whole]))
        orange = names if term == "two" else []
        clip.glide({**clip.row, **{k: parts[k] for k in names}}, caption, start=start, hot=orange,
                   cover=[] if orange else [names])
        clip.pause(caption, 2000, orange, [] if orange else [names])
    after = {**kept, **clip.line({"xx": "x²", "p": "+ 12x", "q": "+ 2x", "r": "+ 24"}, 300, 196)}
    clip.expand([("a", {"ax": "xx", "an": "p"}), ("b", {"bx": "q", "bn": "r"})], after,
                "Expand each one", "Every term is multiplied")
    clip.pause("Four products", 1900)
    clip.pinch({"both": ["p", "q"]}, {**kept, **clip.line({"xx": "x²", "both": "+ 14x",
               "r": "+ 24"}, 300, 196)}, "12x + 2x = 14x")
    clip.pause("12x + 2x = 14x", 1500, ["both"])
    clip.row["proof"] = Piece("x = 1:  3 × 13 = 39  and  1 + 14 + 24 = 39", 300, 262, 18, GREEN)
    clip.pause("x takes the whole bracket. So does 2.", 4300, cover=[["xx", "both", "r"]])
    return clip


def six_boxes(hand):
    """Three terms by two terms is six boxes, and the matches lie on diagonals."""
    clip = Board(hand, TALL)
    across, down, foot = (210, 330, 450), (173, 227), 303
    question = clip.line({"o": "(", "a": "x²", "b": "+ 2x", "c": "+ 5", "s": ")",
                          "o2": "(", "d": "x", "e": "+ 6", "s2": ")"}, 300, 76)
    clip.row = question
    clip.pause("How many boxes will the grid need?", 2700)
    grid = {"box%d%d" % (i, j): Box(x, y, 120, 54, PAPER)
            for j, y in enumerate(down) for i, x in enumerate(across)}
    edges = {"top%d" % i: Piece(question[k].text, across[i], 122, 28) for i, k in enumerate("abc")}
    edges.update({"side%d" % j: Piece(question[k].text, 112, down[j], 28)
                  for j, k in enumerate("de")})
    clip.glide({**question, **grid, **edges}, "3 terms by 2 terms is 6 boxes",
               start={name: question[k] for name, k in zip(edges, "abcde")}, hot=list(edges))
    clip.pause("3 terms by 2 terms is 6 boxes", 2100)
    fill(clip, edges, across, down, ((0, 0, "x³"), (1, 0, "+ 2x²"), (2, 0, "+ 5x")),
         "x multiplies all three", 8)
    clip.pause("x multiplies all three", 1500)
    fill(clip, edges, across, down, ((0, 1, "+ 6x²"), (1, 1, "+ 12x"), (2, 1, "+ 30")),
         "6 multiplies all three", 8)
    clip.pause("All 6 boxes are full", 1700)
    squares, singles = ["cell10", "cell01"], ["cell20", "cell11"]
    clip.pause("Which boxes match?", 2300)
    for (i, j), tint in (((1, 0), PEACH), ((0, 1), PEACH), ((2, 0), MINT), ((1, 1), MINT)):
        clip.row["box%d%d" % (i, j)] = grid["box%d%d" % (i, j)]._replace(colour=tint)
    clip.pause("Matching terms are on a diagonal", 2600, squares)
    line = clip.line({"p": "x³", "q": "+ 2x²", "r": "+ 6x²", "t": "+ 5x", "u": "+ 12x",
                      "v": "+ 30"}, 300, foot, 9, size=28)
    cells = dict(zip("pqrtuv", ("cell00", "cell10", "cell01", "cell20", "cell11", "cell21")))
    kept = dict(clip.row)
    clip.glide({**kept, **line}, "Put the matches side by side",
               start={k: clip.row[v] for k, v in cells.items()}, hot=["q", "r"],
               cover=[["t"], ["u"]])
    clip.pause("Put the matches side by side", 2000, ["q", "r"], [["t", "u"]])
    said = "2x² + 6x² = 8x² and 5x + 12x = 17x"
    clip.pinch({"w": ["q", "r"], "y": ["t", "u"]}, {**kept, **clip.line(
               {"p": "x³", "w": "+ 8x²", "y": "+ 17x",
                "v": "+ 30"}, 300, foot, 11, size=28)}, said, green=["y"])
    clip.pause(said, 2100, ["w"], [["y"]])
    clip.row["proof"] = Piece("x = 1:  8 × 7 = 56  and  1 + 8 + 17 + 30 = 56", 300, 343, 17, GREEN)
    clip.pause("Count the boxes, so that nothing is missed", 4300, ["w"], [["y"]])
    return clip


def negative_in(hand):
    """The number goes in with its brackets, so its minus is not lost."""
    clip = Board(hand)
    question = clip.line({"seven": "7", "three": "− 3", "x": "x"}, 225, QUESTION, close=("x",))
    given = Piece("x = − 4", 440, QUESTION, 28, GREEN)
    clip.row = {**question, "given": given}
    clip.pause("What is 7 − 3x worth?", 2600)
    work = clip.line({"w7": "7", "w3": "− 3", "by": "×", "wx": "x"}, 280, WORK)
    clip.glide({**clip.row, **work}, "There is a × between − 3 and x",
               start={"w7": question["seven"], "w3": question["three"], "wx": question["x"]},
               hot=["w3", "wx"])
    clip.pause("There is a × between − 3 and x", 2000, ["by"])
    put = clip.line({"w7": "7", "w3": "− 3", "by": "×", "wn": "( − 4 )"}, 300, WORK)
    clip.glide({**question, "given": given, **put}, "Put − 4 in, with its brackets",
               start={"wn": given._replace(x=given.x+24)}, hot=["wn"])
    clip.pause("Put − 4 in, with its brackets", 2400, ["wn"])
    clip.pause("Multiply first", 1500, ["w3", "by", "wn"])
    kept = {**question, "given": given}
    clip.pinch({"twelve": ["w3", "by", "wn"]}, {**kept, **clip.line({"w7": "7", "twelve": "+ 12"},
               300, WORK)}, "− 3 × ( − 4 ) = + 12")
    clip.pause("Negative × negative = positive", 2300, ["twelve"])
    clip.pinch({"answer": ["w7", "twelve"]}, {**kept, "answer": Piece("19", 300, WORK)},
               "7 + 12 = 19")
    clip.row["proof"] = Piece("Taking away three − 4s puts 12 on", 300, 262, 19, RUST)
    clip.pause("The brackets keep the minus safe", 4200, ["answer"])
    return clip


def square_first(hand):
    """The ² only touches n, so − 6 goes in twice and 3 once."""
    clip = Board(hand)
    question = clip.line({"three": "3", "n": "n²"}, 225, QUESTION, close=("n",))
    given = Piece("n = − 6", 440, QUESTION, 28, GREEN)
    kept = {**question, "given": given}
    clip.row = dict(kept)
    clip.pause("What does the ² touch?", 2600)
    clip.pause("Only n is squared", 1800, cover=[["n"]])
    work = clip.line({"w3": "3", "by": "×", "n1": "n", "by2": "×", "n2": "n"}, 300, WORK)
    clip.glide({**kept, **work}, "Two copies of n, and one 3",
               start={"w3": question["three"], "n1": question["n"], "n2": question["n"]},
               hot=["n1", "n2"])
    clip.pause("Two copies of n, and one 3", 2100, ["n1", "n2"])
    put = clip.line({"w3": "3", "by": "×", "m1": "( − 6 )", "by2": "×", "m2": "( − 6 )"}, 300,
                    WORK)
    source = given._replace(x=given.x+24)
    clip.glide({**kept, **put}, "− 6 goes in twice, with its brackets",
               start={"m1": source, "m2": source}, hot=["m1", "m2"])
    clip.pause("− 6 goes in twice, with its brackets", 2200, ["m1", "m2"])
    clip.pause("Square first", 1500, ["m1", "by2", "m2"])
    clip.pinch({"square": ["m1", "by2", "m2"]}, {**kept, **clip.line({"w3": "3", "by": "×",
               "square": "36"}, 300, WORK)}, "( − 6 ) × ( − 6 ) = 36")
    clip.pause("A minus times a minus is a plus", 2300, ["square"])
    clip.pinch({"answer": ["w3", "by", "square"]}, {**kept, "answer": Piece("108", 300, WORK)},
               "3 × 36 = 108")
    clip.pause("Square first, then multiply by 3", 4200, ["answer"])
    return clip


STORIES = {
    "hidden_times": Drawing(("n = 7 … 9n",), hidden_times, 300, "",
                            "SUBSTITUTION", "Watch the n"),
    "letter_outside": Drawing(("4x(2x + 9)",), letter_outside, 300, "4x(2x + 9)",
                              "EXPANDING", "Watch the letters"),
    "square_bracket": Drawing(("(x + 9)²", "(x + 9)(x + 9)"), square_bracket, TALL, "",
                              "EXPANDING", "Watch the boxes"),
    "minus_outside": Drawing(("-6(x - 7)",), minus_outside, 300, "− 6(x − 7)",
                             "EXPANDING", "Watch the minus"),
    "take_bracket": Drawing(("8x - (3x - 11)",), take_bracket, 300, "8x − (3x − 11)",
                            "EXPANDING", "Watch the signs"),
    "two_brackets": Drawing(("(x + 2)(x + 12)",), two_brackets, 300, "(x + 2)(x + 12)",
                            "EXPANDING", "Watch the brackets"),
    "six_boxes": Drawing(("(x² + 2x + 5)(x + 6)", "(x + 6)(x² + 2x + 5)"), six_boxes, TALL, "",
                         "EXPANDING", "Watch the boxes"),
    "negative_in": Drawing(("x = -4 … 7 - 3x",), negative_in, 300, "",
                           "SUBSTITUTION", "Watch the brackets"),
    "square_first": Drawing(("n = -6 … 3n²",), square_first, 300, "",
                            "SUBSTITUTION", "Watch the n"),
}
