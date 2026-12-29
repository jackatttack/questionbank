"""Simultaneous equations: make a letter match, lose it, then put the other back.

Role: clean · Part of: worksheet_studio/motion · Pure

Order of moves: TEACHING_METHODS.txt, under SIMULTANEOUS EQUATIONS.
Both equations keep the same columns, so each letter can be seen to line up.
"""
from studio.card_ink import GREEN
from .board import Bar, Board, Drawing, Piece

# ---- Settings (editable) ---------------------------------------------
TALL = 340                      # Height of the board.
COLUMNS = {"x": 215, "y": 300, "eq": 372, "n": 438}
FACTOR = 105                    # Where a multiplier waits, left of its equation.
FIRST, SECOND, RESULT = 88, 140, 216    # Heights of the two equations and their answer
APART = 114, 206                # Heights while an equation is being multiplied


def columns(name, x, y, n, height):
    """One equation, laid in the shared columns."""
    texts = {"x": x, "y": y, "eq": "=", "n": n}
    return {name+k: Piece(texts[k], COLUMNS[k], height) for k in COLUMNS}


def multiply(clip, factors, products):
    """Send each multiplier over every term of its equation, then close them up."""
    heights = dict(zip("ab", APART))
    outside = {n+"times": Piece("× %s" % f, FACTOR, heights[n], 26) for n, f in factors.items()}
    clip.row = {**clip.row, **outside}
    caption = ("Multiply every term by %s" % factors["a"] if len(factors) == 1 else
               "Multiply the first by %s and the second by %s" % (factors["a"], factors["b"]))
    clip.pause(caption, 2100, outside)
    copies, start, pairs, after = dict(clip.row), {}, {}, {
        k: v for k, v in clip.row.items() if k not in outside}
    for name in factors:
        for k, product in zip("xyn", products[name]):
            copy, height = name+k+"*", heights[name]
            copies[copy] = Piece(outside[name+"times"].text, COLUMNS[k], height-39, 26)
            start[copy] = outside[name+"times"]
            pairs[name+k+"2"] = [copy, name+k]
            after[name+k+"2"] = Piece(product, COLUMNS[k], height)
            del after[name+k]
    clip.glide(copies, caption, dict.fromkeys(start, 6), start, hot=[*outside, *start])
    clip.pause("Even the number at the end", 1700, list(start))
    clip.pinch(pairs, after, caption)
    # The products carry on under the plain names.
    clip.row = {k[:-1] if k.endswith("2") else k: v for k, v in after.items()}
    clip.pause(caption, 1100)


def together(clip, lost, sign, zero, result, caption):
    """Add or subtract down the columns. The matching letter leaves nothing."""
    kept = "y" if lost == "x" else "x"
    clip.pause(caption, 2300, ["a"+lost, "b"+lost])
    line = {"rule": Bar(318, 179, 190), "sign": Piece(sign, 120, SECOND)}
    clip.glide({**clip.row, **line}, caption, steps=5, hot=["a"+lost, "b"+lost])
    copies, pairs = {}, {}
    for k in "xyn":
        for name in "ab":
            copies[name+k+"*"] = clip.row[name+k]
        pairs["r"+k] = ["a"+k+"*", "b"+k+"*"]
    base = dict(clip.row)
    clip.row = {**base, **copies}
    texts = {kept: result[0], lost: "0", "n": result[1]}
    after = {**base, "req": Piece("=", COLUMNS["eq"], RESULT),
             **{"r"+k: Piece(t, COLUMNS[k], RESULT) for k, t in texts.items()}}
    clip.pinch(pairs, after, zero, faint=list(base))
    clip.pause(zero, 2100, ["r"+lost])
    gone = {k: v for k, v in clip.row.items() if k != "r"+lost}
    clip.glide(gone, "%s has gone" % lost, steps=5)
    clip.pause("%s has gone" % lost, 1500, cover=[["r"+kept]])


def first_answer(clip, letter, coefficient, number, answer, quick=False):
    """The coefficient goes under the number, and the fraction closes up.

    Quick leaves the move out, for a pupil who has already watched it.
    """
    row = {k: v for k, v in clip.row.items() if not k.startswith("r")}
    row["rule"] = clip.row["rule"]
    whole, eq, n = (clip.row["r"+k] for k in (letter, "eq", "n"))
    edge = whole.x - clip.wide(whole)/2
    said = "%s ÷ %s = %s" % (number, coefficient, answer)
    if quick:
        small = Piece(letter, edge + clip.wide(whole) - clip.wide(Piece(letter, 0))/2, RESULT)
        clip.pinch({"letter": ["r"+letter], "answer": ["rn"]},
                   {**row, "letter": small, "req": eq, "answer": Piece(answer, n.x, RESULT)}, said)
        clip.pause("%s = %s" % (letter, answer), 1500, ["answer"])
        return
    split = {"factor": Piece(coefficient, edge + clip.wide(Piece(coefficient, 0))/2, RESULT),
             "letter": Piece(letter, whole.x + clip.wide(whole)/2
                             - clip.wide(Piece(letter, 0))/2, RESULT)}
    clip.row = {**row, **split, "req": eq, "rn": n}
    y = RESULT + 14
    after = {**row, "letter": split["letter"]._replace(y=y), "req": eq._replace(y=y),
             "rn": n._replace(y=y-25), "bar": Bar(n.x, y, 30),
             "factor": Piece(coefficient, n.x, y+27)}
    clip.step("Move %s over as a division" % coefficient, after, {"factor": -50}, ["factor"],
              before=1000, wait=900)
    clip.pinch({"answer": ["rn", "bar", "factor"]},
               {**row, "letter": split["letter"], "req": eq,
                "answer": Piece(answer, n.x, RESULT)}, said)
    clip.pause("%s = %s" % (letter, answer), 1500, ["answer"])


def put_back(clip, rows, into, letter, value, worked, other, answer, rest, proof):
    """Bring back the two we started with, and drop the value into the easier one."""
    row = {**columns("a", *rows[0], FIRST), **columns("b", *rows[1], SECOND),
           "letter": clip.row["letter"], "req": clip.row["req"], "value": clip.row["answer"]}
    clip.row["value"] = clip.row.pop("answer")
    faint = [k for k in row if k[0] == "ab".replace(into, "")]
    clip.glide(row, "Go back to the two we started with", steps=6)
    caption = "Put %s = %s into the %s equation" % (
        letter, value, {"a": "first", "b": "second"}[into])
    clip.pause(caption, 2100, ["value", into+letter], faint=faint)
    # The letter leaves a gap after its number, and the value lands in it.
    old, number = clip.row[into+letter], clip.row["value"]
    after = {k: v for k, v in clip.row.items() if k != into+letter}
    after.update(clip.line({"times": old.text[:-1]+" ×", "put": value}, old.x, old.y, 8))
    clip.row = {**clip.row, into+letter: old}
    clip.glide(after, caption, {"put": 0}, {"put": number}, hot=["value", "put"], faint=faint)
    clip.pause(caption, 1300, ["put"], faint=faint)
    after = {k: v for k, v in after.items() if k not in ("times", "put")}
    after["worked"] = Piece(worked, old.x, old.y)
    said = "%s × %s = %s" % (old.text[:-1].strip("+ "), value, worked.strip("+ "))
    clip.pinch({"worked": ["times", "put"]}, after, said, faint=faint)
    clip.pause(said, 1500, ["worked"], faint=faint)
    after = {**after, "other": Piece(other, clip.row["letter"].x, 264),
             "oeq": Piece("=", COLUMNS["eq"], 264), "last": Piece(answer, COLUMNS["n"], 264)}
    clip.glide(after, rest, steps=6, faint=faint)
    clip.pause(rest, 2100, ["last"], faint=faint)
    clip.row["proof"] = Piece(proof, 300, 312, 18, GREEN)
    clip.pause("Check in the other one", 4300, ["last", "value"])


def eliminate(hand):
    clip = Board(hand, TALL)
    clip.row = {**columns("a", "2x", "+ 5y", "24", FIRST),
                **columns("b", "3x", "− 5y", "11", SECOND)}
    clip.pause("Is there a matching pair?", 2500)
    together(clip, "y", "+", "+ 5y and − 5y make 0", ("5x", "35"), "Different signs, so add")
    first_answer(clip, "x", "5", "35", "7")
    put_back(clip, (("2x", "+ 5y", "24"), ("3x", "− 5y", "11")), "a", "x", "7", "14", "y", "2", "5y = 10, so y = 2",
             "3 × 7 − 5 × 2 = 21 − 10 = 11")
    return clip


def scaled(hand, a, b, factors, products, lost, zero, result, first, back):
    """Multiply until a letter matches, then subtract and put the answer back."""
    clip = Board(hand, TALL)
    clip.row = {**columns("a", *a, APART[0]), **columns("b", *b, APART[1])}
    clip.pause("Does anything match yet?", 2300)
    clip.pause("Make the %s's match" % lost, 1900, ["a"+lost, "b"+lost])
    multiply(clip, factors, products)
    after = {name+k: p._replace(y=y) for name, y in (("a", FIRST), ("b", SECOND))
             for k, p in ((k, clip.row[name+k]) for k in COLUMNS)}
    clip.glide(after, "Now they match", steps=6, hot=["a"+lost, "b"+lost])
    together(clip, lost, "−", zero, result, "Same signs, so subtract")
    first_answer(clip, *first, quick=True)
    put_back(clip, (a, b), *back)
    return clip


def make_match(hand):
    return scaled(hand, ("3x", "+ y", "21"), ("5x", "+ 3y", "43"), {"a": 3},
                  {"a": ("9x", "+ 3y", "63")}, "y", "3y − 3y = 0", ("4x", "20"),
                  ("x", "4", "20", "5"),
                  ("a", "x", "5", "15", "y", "6", "15 + 6 = 21, so y = 6",
                   "5 × 5 + 3 × 6 = 25 + 18 = 43"))


def scale_pair(hand):
    return scaled(hand, ("3x", "+ 7y", "36"), ("2x", "+ 3y", "19"), {"a": 2, "b": 3},
                  {"a": ("6x", "+ 14y", "72"), "b": ("6x", "+ 9y", "57")}, "x",
                  "6x − 6x = 0", ("5y", "15"), ("y", "5", "15", "3"),
                  ("b", "y", "3", "+ 9", "x", "5", "2x = 10, so x = 5",
                   "3 × 5 + 7 × 3 = 15 + 21 = 36"))


def swap_expression(hand):
    """y is worth 2x + 3, so all of 2x + 3 goes where y was."""
    clip = Board(hand, 280)
    top, y = 84, 168
    rule = clip.equation({"y": "y"}, {"two": "2x", "three": "+ 3"}, 262, top)
    rule = {"t."+k: v for k, v in rule.items()}
    clip.row = {**rule, **clip.line({"four": "4x", "plus": "+", "times": "3", "y": "y",
                                     "eq": "=", "n": "49"}, 300, y, close=("y",))}
    clip.pause("What is y worth?", 2300, ["t.y", "y"])
    clip.pause("y is the same as 2x + 3", 2100, ["t.y", "y"], [["t.two", "t.three"]])
    after = {**rule, **clip.line({"four": "4x", "plus": "+", "times": "3", "open": "(",
                                  "two": "2x", "three": "+ 3", "shut": ")", "eq": "=",
                                  "n": "49"}, 300, y)}
    said = "Put all of it where y was"
    clip.glide(after, said, {"two": 0, "three": 0},
               {"two": rule["t.two"], "three": rule["t.three"]}, 13,
               cover=[["t.two", "t.three"], ["two", "three"]])
    clip.pause("It needs a bracket", 2300, cover=[["open", "two", "three", "shut"]])
    line = {**rule, **clip.line({"four": "4x", "six": "+ 6x", "nine": "+ 9", "eq": "=",
                                 "n": "49"}, 300, y)}
    clip.row.pop("plus")
    clip.row["times"] = clip.row["times"]._replace(text="+ 3", x=clip.row["times"].x-14)
    copies, start = {"two*": "two", "three*": "three"}, {}
    lifted = dict(clip.row)
    for copy, term in copies.items():
        lifted[copy] = Piece("3 ×", clip.row[term].x, y-40, 26)
        start[copy] = clip.row["times"]
    clip.glide(lifted, "The 3 multiplies both terms", {"two*": 10, "three*": 26}, start,
               hot=["times", *start])
    said = "3 × 2x = 6x and 3 × 3 = 9"
    clip.pause(said, 1700, list(start))
    clip.pinch({"six": ["two*", "two"], "nine": ["three*", "three"]}, line, said)
    clip.pause("Now there is only x", 1900)
    said = "4x + 6x = 10x"
    clip.pinch({"ten": ["four", "six"]}, {**rule, **clip.line(
        {"ten": "10x", "nine": "+ 9", "eq": "=", "n": "49"}, 300, y)}, said)
    clip.pause(said, 1300, ["ten"])
    clip.step("Move 9 over", {**rule, **clip.line(
        {"ten": "10x", "eq": "=", "n": "49", "nine": "− 9"}, 300, y)}, {"nine": -46}, ["nine"],
              before=700, wait=900)
    said = "49 − 9 = 40"
    clip.pinch({"n40": ["n", "nine"]}, {**rule, **clip.line(
        {"ten": "10x", "eq": "=", "n40": "40"}, 300, y)}, said)
    clip.pause(said, 1100, ["n40"])
    said = "40 ÷ 10 = 4"
    clip.pinch({"x": ["ten"], "four": ["n40"]}, {**rule, **clip.line(
        {"x": "x", "eq": "=", "four": "4"}, 300, y)}, said)
    clip.pause("x = 4", 1500, ["four"])
    # Back to the top line, to find y.
    after = {**clip.row, **{"t."+k: p for k, p in clip.equation(
        {"y": "y"}, {"put": "2 ×", "value": "4", "three": "+ 3"}, 262, top).items()}}
    del after["t.two"]
    clip.step("Put 4 back in place of x", after, {"t.value": 0}, ["four", "t.value"],
              start={"t.value": clip.row["four"]}, before=1300, wait=1500)
    after = {k: v for k, v in clip.row.items() if k not in ("t.put", "t.value", "t.three")}
    said = "2 × 4 + 3 = 11"
    clip.pinch({"t.eleven": ["t.put", "t.value", "t.three"]},
               {**after, "t.eleven": clip.equation({}, {"n": "11"}, 262, top)["n"]}, said)
    clip.pause(said, 1500, ["t.eleven"])
    clip.row["proof"] = Piece("4 × 4 + 3 × 11 = 16 + 33 = 49", 300, 250, 18, GREEN)
    clip.pause("x = 4 and y = 11", 4300, ["four", "t.eleven"])
    return clip


def drawing(example, make, height=TALL):
    return Drawing(example, make, height, "", "SIMULTANEOUS EQUATIONS    /    MOVES")


STORIES = {
    "eliminate": drawing(("2x + 5y = 24 … 3x - 5y = 11",), eliminate),
    "make_match": drawing(("3x + y = 21 … 5x + 3y = 43",), make_match),
    "scale_pair": drawing(("3x + 7y = 36 … 2x + 3y = 19",), scale_pair),
    "swap_expression": drawing(("y = 2x + 3 … 4x + 3y = 49",), swap_expression, 280),
}
