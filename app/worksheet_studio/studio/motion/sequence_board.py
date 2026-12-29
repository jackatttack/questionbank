"""Sequences, compared with the times table that they go up by.

Role: clean · Part of: worksheet_studio/motion · Pure

The same four columns stay in place, so each term can be compared with the
number above it. Order of moves: TEACHING_METHODS.txt.
"""
from studio.card_ink import GREEN
from .board import Bar, Board, Drawing, Piece, track

# ---- Settings (editable) ---------------------------------------------
COLUMNS = 190, 290, 390, 490    # The first four terms.
SIDE = 80                       # Names of the lines.
POSITION, TABLE, SHIFT, TERMS, STEPS = 74, 122, 168, 214, 252   # Heights of the lines


def signed(n):
    return "%s %d" % ("−" if n < 0 else "+", abs(n))


def plain(n):
    return str(n).replace("-", "− ")


def nth_term(hand, terms, by, up, table_said):
    """Find the step, write that times table above, and see how far off it is."""
    shift = terms[0] - by
    if any(t != by*(i+1) + shift for i, t in enumerate(terms)):
        raise ValueError("These terms do not go up evenly")
    clip = Board(hand, 340)
    row = {"t%d" % i: Piece(plain(t), x, TERMS) for i, (t, x) in enumerate(zip(terms, COLUMNS))}
    clip.row = dict(row)
    clip.pause("What happens each time?", 2700)
    for i in range(3):
        x = (COLUMNS[i]+COLUMNS[i+1])/2
        clip.row["s%d" % i] = Piece(signed(by), x, STEPS, 22, GREEN)
        clip.pause("It goes %s by %d each time" % (up, abs(by)), 700 if i < 2 else 1900,
                   ["t%d" % i, "t%d" % (i+1)])
    name = plain(by) + "n"
    said = "So compare it with %s" % name
    line = {"rule": Piece(name, SIDE, TABLE), "nn": Piece("n", SIDE, POSITION, 26)}
    line.update({"c%d" % i: Piece(str(i+1), x, POSITION, 26) for i, x in enumerate(COLUMNS)})
    clip.glide({**clip.row, **line}, said, steps=6)
    clip.pause(said, 1900, cover=[["rule"]])
    table = {"m%d" % i: Piece(plain(by*(i+1)), x, TABLE) for i, x in enumerate(COLUMNS)}
    clip.glide({**clip.row, **table}, table_said, start={
        "m%d" % i: line["c%d" % i] for i in range(4)}, steps=9, cover=[["rule"]])
    clip.pause(table_said, 1700, cover=[["rule"]] + [["m%d" % i] for i in range(4)])
    clip.pause("How do we get from %s to the sequence?" % name, 2700, ["m0", "t0"])
    for i, x in enumerate(COLUMNS):
        clip.row["d%d" % i] = Piece(signed(shift), x, SHIFT, 24)
        clip.pause("%s %s = %s" % (plain(by*(i+1)), signed(shift), plain(terms[i])),
                   1700 if i == 0 else 800, ["d%d" % i], [["m%d" % i], ["t%d" % i]])
    said = "It's %s every time" % signed(shift)
    clip.pause(said, 1900, ["d%d" % i for i in range(4)])
    answer = {"a": Piece(name, 262, 300), "b": Piece(signed(shift), 0, 300)}
    answer["b"] = answer["b"]._replace(x=clip.beside(answer["a"], signed(shift)).x)
    landing = {**clip.row, "a": answer["a"],
               **{"b%d" % i: answer["b"] for i in range(4)}}
    clip.glide(landing, said, {"b%d" % i: 0 for i in range(4)},
               {"a": clip.row["rule"], **{"b%d" % i: clip.row["d%d" % i] for i in range(4)}},
               11, ["b%d" % i for i in range(4)], [["a"]])
    for i in range(1, 4):
        del clip.row["b%d" % i]
    clip.pause("The rule is %s %s" % (name, signed(shift)), 2300, ["b0"], [["a"]])
    clip.pause("Check n = 4:  %s × 4 %s = %s" % (plain(by), signed(shift), plain(terms[3])),
               4300, ["b0", "t3"], [["a"]])
    return clip


def line_up(hand):
    return nth_term(hand, (14, 25, 36, 47), 11, "up", "The 11 times table")


def falling(hand):
    return nth_term(hand, (27, 19, 11, 3), -8, "down", "The − 8 times table")


def is_term(hand):
    """Solve both. A position has to be a whole number."""
    clip = Board(hand)
    y, eqs = 140, (150, 440)
    ends = ("50", "70")

    def rows(build):
        return {k: p for name, eq, end in zip("ab", eqs, ends)
                for k, p in track(name, build(eq, end)).items()}
    clip.row = rows(lambda eq, end: clip.equation({"nine": "9n", "four": "− 4"}, {"end": end},
                                                  eq, y))
    clip.pause("Which position would give 50? Or 70?", 2900, ["a.end", "b.end"])
    clip.step("Move − 4 over in both", rows(lambda eq, end: clip.equation(
        {"nine": "9n"}, {"end": end, "four": "+ 4"}, eq, y)), {"a.four": -46, "b.four": -46},
        ["a.four", "b.four"], wait=1100)
    sums = {"50": "54", "70": "74"}
    said = "50 + 4 = 54 and 70 + 4 = 74"
    clip.pinch({n+".sum": [n+".end", n+".four"] for n in "ab"}, rows(
        lambda eq, end: clip.equation({"nine": "9n"}, {"sum": sums[end]}, eq, y)), said)
    clip.pause(said, 1500, ["a.sum", "b.sum"])

    def split(eq, end):
        row = clip.equation({"n": "n"}, {"sum": sums[end]}, eq, y)
        n = row["n"]
        width = clip.wide(Piece("9", 0))
        row["factor"] = Piece("9", n.x-clip.wide(n)/2-width/2-3, y)
        return row

    def under(eq, end):
        row = split(eq, end)
        x = row["sum"].x + 6
        return {**row, "sum": Piece(sums[end], x, y-27), "bar": Bar(x, y, 28),
                "factor": Piece("9", x, y+27)}
    clip.row = rows(split)
    clip.step("Move 9 over as a division", rows(under), {"a.factor": -46, "b.factor": -46},
              ["a.factor", "b.factor"], wait=1100)
    values = {"50": "6", "70": "8.2..."}
    clip.pinch({n+".value": [n+".sum", n+".bar", n+".factor"] for n in "ab"}, rows(
        lambda eq, end: clip.equation({"n": "n"}, {"value": values[end]}, eq, y)),
        "54 ÷ 9 and 74 ÷ 9")
    clip.pause("Which one can be a position?", 2700, ["a.value", "b.value"])
    clip.row["yes"] = Piece("50 is the 6th term", eqs[0], 200, 23, GREEN)
    clip.pause("6 is a whole number", 2100, cover=[["a.value"]])
    clip.row["no"] = Piece("70 is not a term", eqs[1], 200, 23, GREEN)
    clip.finish("There is no position 8.2...", "9 × 8 − 4 = 68  and  9 × 9 − 4 = 77",
                ["b.value"], [["a.value"]])
    return clip


def second_difference(hand):
    """Take away the n² part, and an ordinary sequence is left."""
    clip = Board(hand, 350)
    xs = [180+84*i for i in range(5)]
    terms, squares, left = (9, 20, 37, 60, 89), (3, 12, 27, 48, 75), (6, 8, 10, 12, 14)
    if any(t-s != r or s != 3*(i+1)**2 for i, (t, s, r) in enumerate(zip(terms, squares, left))):
        raise ValueError("Check the subtraction")
    row = {"t%d" % i: Piece(str(t), x, 84, 30) for i, (t, x) in enumerate(zip(terms, xs))}
    clip.row = dict(row)
    clip.pause("Does it go up evenly?", 2500)
    steps = [b-a for a, b in zip(terms, terms[1:])]
    first = {"s%d" % i: Piece("+ %d" % s, (xs[i]+xs[i+1])/2, 130, 25)
             for i, s in enumerate(steps)}
    clip.glide({**row, **first}, "The steps are different", steps=6)
    clip.pause("The steps are different", 2100)
    second = {"r%d" % i: Piece("+ %d" % (b-a), xs[i+1], 172, 25)
              for i, (a, b) in enumerate(zip(steps, steps[1:]))}
    clip.glide({**row, **first, **second}, "But the steps grow by 6 each time", steps=6)
    clip.pause("But the steps grow by 6 each time", 2300, list(second))
    half = {"half": Piece("half of 6 is 3, so start with 3n²", 300, 226, 25, GREEN)}
    clip.row.update(half)
    clip.pause("Halve it. That is how many n² there are", 2900, list(second))
    # Clear the steps away and write 3n² under the sequence.
    name = {"three": Piece("3n²", 76, 132, 30)}
    clip.glide({**row, **name}, "Write 3n² underneath", start={"three": half["half"]}, steps=9)
    under = {"q%d" % i: Piece(str(s), x, 132, 30) for i, (s, x) in enumerate(zip(squares, xs))}
    clip.glide({**row, **name, **under}, "3 × 1², 3 × 2², 3 × 3² and so on", steps=6)
    clip.pause("3 × 1², 3 × 2², 3 × 3² and so on", 2100, cover=[["three"]])
    clip.row.update(minus=Piece("−", 128, 132, 30), line=Bar(330, 158, 220))
    clip.pause("What is left if we take 3n² away?", 2300)
    kept = dict(clip.row)
    result = {"l%d" % i: Piece(str(v), x, 186, 30) for i, (v, x) in enumerate(zip(left, xs))}
    clip.row = {**kept, **{k+"*": v for k, v in {**row, **under}.items()}}
    clip.pinch({"l%d" % i: ["t%d*" % i, "q%d*" % i] for i in range(5)}, {**kept, **result},
               "9 − 3 = 6 and 20 − 12 = 8", faint=list(kept))
    clip.pause("9 − 3 = 6 and 20 − 12 = 8", 2100, list(result))
    clip.row["ordinary"] = Piece("goes up in 2s, so it is 2n + 4", 330, 232, 25, GREEN)
    clip.pause("This part is an ordinary sequence", 2500, list(result))
    clip.row["answer"] = Piece("3n² + 2n + 4", 330, 280, 32)
    clip.finish("Put both parts together", "n = 5:  3 × 25 + 2 × 5 + 4 = 89", ["answer", "t4"],
                y=326)
    return clip


def drawing(example, make, height=300, title="Compare the two lines"):
    return Drawing(example, make, height, "", "SEQUENCES", title)


STORIES = {
    "line_up": drawing(("14, 25, 36, 47",), line_up, 340),
    "falling": drawing(("27, 19, 11, 3",), falling, 340),
    "is_term": drawing(("9n - 4 … 50", "9n - 4 … 70"), is_term, title="Which position?"),
    "second_difference": drawing(("9, 20, 37, 60, 89",), second_difference, 350,
                                 "Take away the n² part"),
}
