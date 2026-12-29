"""Linear Equations stories that compare two equations or expand a bracket.

Role: clean · Part of: worksheet_studio/motion · Pure

Each story belongs to one approved card and refuses any other example. The
captions use the words on that card. Order of moves: TEACHING_METHODS.txt.
"""
from studio.card_ink import GREEN
from studio.card_kit import RUST
from .board import Bar, Board, Drawing, Piece, track
from .moves import LINE

# ---- Settings (editable) ---------------------------------------------
TALL = 360              # Height of a board that holds two equations.
UPPER, LOWER = 130, 270 # Their two lines.


def named(name, *keys):
    return [name + "." + key for key in keys]


def bar_covers(hand):
    """What is over the 5 decides which move comes first."""
    clip = Board(hand, TALL)
    top = clip.equation({"x": "x", "four": "+ 4"}, {"n": "10"}, 300, UPPER)
    under = {"bar": Bar(top["x"].x, UPPER, 29), "five": Piece("5", top["x"].x, UPPER+27)}
    top["x"] = top["x"]._replace(y=UPPER-27)
    # The bar is wider than x, so stand the fraction clear of the + 4.
    for row in (top, under):
        for key in ("x", "bar", "five"):
            if key in row:
                row[key] = row[key]._replace(x=row[key].x-16)
    top.update(under)
    low = clip.equation({"x": "x", "four": "+ 4"}, {"n": "10"}, 300, LOWER)
    middle = (low["x"].x-clip.wide(low["x"])/2 + low["four"].x+clip.wide(low["four"])/2)/2
    for key in ("x", "four"):
        low[key] = low[key]._replace(y=LOWER-27)
    middle -= 10
    for key in ("x", "four"):
        low[key] = low[key]._replace(x=low[key].x-10)
    low.update(bar=Bar(middle, LOWER, 55), five=Piece("5", middle, LOWER+27))
    a, b = track("a", top), track("b", low)
    upper, lower = list(a), list(b)
    clip.row = {**a, **b}

    clip.pause("What is over the 5?", 2600)
    clip.pause("Only x is over 5", 1700, cover=[["a.x"]], faint=lower)
    clip.pause("All of x + 4 is over 5", 1900, cover=[["b.x", "b.four"]], faint=upper)

    def over(name, key, text, caption, faint, arc, cover=(), settle=None):
        # One term or divisor crosses. Its neighbours do not move.
        after = dict(clip.row, **(settle or {}))
        after[name+"."+key] = clip.beside(clip.row[name+".n"], text)
        if key == "five":
            del after[name+".bar"]
        hot = [name+"."+key]
        clip.pause(caption, 1500, hot, cover, faint)
        clip.glide(after, caption, {hot[0]: arc}, hot=hot, cover=cover, faint=faint)
        clip.pause(caption, 1300, hot, cover, faint)

    def work_out(name, key, left, answer, caption, faint):
        y = clip.row[name+".eq"].y
        after = {k: v for k, v in clip.row.items() if not k.startswith(name+".")}
        new = track(name, clip.equation(left, {"n": answer}, 300, y))
        for part in ("bar", "five"):          # Still over 5 in the first equation.
            if name+"."+part in clip.row and part != key:
                new[name+"."+part] = clip.row[name+"."+part]
                new[name+".x"] = clip.row[name+".x"]
        after.update(new)
        # The total is worked out from two pieces that then leave together.
        total = after.pop(name+".n")
        done = name+".total"
        after[done] = total
        clip.pinch({done: named(name, "n", key)}, after, caption, faint=faint)
        after[name+".n"] = after.pop(done)
        clip.pause(caption, 1100, [name+".n"], faint=faint)

    over("a", "four", "− 4", "Only x is over 5, so move 4 first", lower, 58,
         [["a.x"]])
    work_out("a", "four", {"x": "x"}, "6", "10 − 4 = 6", lower)
    down = clip.equation({"x": "x", "four": "+ 4"}, {}, 300, LOWER)
    over("b", "five", "× 5", "All of x + 4 is over 5, so move 5 first", upper, -44,
         [["b.x", "b.four"]], {"b.x": down["x"], "b.four": down["four"]})
    work_out("b", "five", {"x": "x", "four": "+ 4"}, "50", "10 × 5 = 50", upper)
    clip.pause("Same numbers. A different first move.", 2200)

    level = clip.row["a.x"]._replace(y=UPPER)
    over("a", "five", "× 5", "Now move 5 over", lower, -44, settle={"a.x": level})
    work_out("a", "five", {"x": "x"}, "30", "6 × 5 = 30", lower)
    over("b", "four", "− 4", "Now move 4 over", upper, 58)
    work_out("b", "four", {"x": "x"}, "46", "50 − 4 = 46", upper)
    clip.row.update({"a.check": Piece("30 ÷ 5 + 4 = 10", 470, UPPER, 20, GREEN),
                     "b.check": Piece("50 ÷ 5 = 10", 470, LOWER, 20, GREEN)})
    clip.pause("Look at what the line covers first", 4300, ["a.n", "b.n"])
    return clip


def x_goes(hand):
    """The same moves on both. x leaves, and what is left decides."""
    clip = Board(hand, TALL)
    lanes = (("a", "12", UPPER), ("b", "17", LOWER))

    def both(left, right):
        row = {}
        for name, number, y in lanes:
            sides = [{k: v.replace("#", number) for k, v in s.items()} for s in (left, right)]
            row.update(track(name, clip.equation(*sides, 320, y)))
        return row

    def keys(*names):
        return [n for name in "ab" for n in named(name, *names)]

    clip.row = both({"three": "3", "open": "(", "x": "x", "four": "+ 4", "shut": ")"},
                    {"y": "3x", "n": "+ #"})
    clip.pause("What is different?", 2600)
    clip.pause("Expand both", 1100, keys("three"))
    # Two copies of 3 leave together, one for each term in the bracket.
    after = both({"x": "3x", "four": "+ 12"}, {"y": "3x", "n": "+ #"})
    clip.expand([(n+".three", {n+".x": n+".made", n+".four": n+".twelve"}) for n in "ab"],
                {(k[:2]+{"x": "made", "four": "twelve"}.get(k[2:], k[2:])): v
                 for k, v in after.items()}, "Expand both", "3 × x and 3 × 4")
    clip.row = after
    clip.pause("Now move 3x over", 1700, keys("y"))

    # The 3x lands beside its match. Only the number moves up to make room.
    after = both({"x": "3x", "y": "− 3x", "four": "+ 12"}, {"n": "#"})
    clip.glide(after, "Now move 3x over", {k: 46 for k in keys("y")}, hot=keys("y"))
    clip.pause("Now move 3x over", 1500, keys("y"))
    clip.pause("What does 3x − 3x make?", 1900, keys("x", "y"))
    after = both({"zero": "0", "four": "+ 12"}, {"n": "#"})
    clip.pinch({n+".zero": named(n, "x", "y") for n in "ab"}, after, "3x − 3x = 0")
    clip.pause("3x − 3x = 0", 1500, keys("zero"))
    after = both({"four": "12"}, {"n": "#"})
    clip.glide(after, "x has gone from both", steps=8)
    clip.pause("x has gone. Read what is left.", 2800, cover=[named(n, "four", "eq", "n")
                                                             for n in "ab"])
    for name, verdict, meaning, tested, y in (
            ("a", "Always true", "Every x works", "x = 1:  15 = 15", UPPER),
            ("b", "Never true", "No x works", "x = 1:  15 is not 20", LOWER)):
        clip.row[name+".verdict"] = Piece(verdict, 485, y-30, 22, RUST)
        clip.row[name+".meaning"] = Piece(meaning, 485, y, 22)
        clip.row[name+".tested"] = Piece(tested, 485, y+29, 17, GREEN)
        other = [k for k in clip.row if not k.startswith(name)]
        clip.pause("12 = 12 every time" if name == "a" else "12 is never 17", 2200,
                   cover=[named(name, "four", "eq", "n")], faint=other)
    clip.pause("The x's cancel. Read what is left.", 4300,
               cover=[named(n, "four", "eq", "n") for n in "ab"])
    return clip


def minus_bracket(hand):
    """− 3 leaves with its sign, once for each term in the bracket."""
    clip = Board(hand)
    high, low = 100, 206
    question = clip.equation({"twenty": "20", "three": "− 3", "open": "(", "x": "x",
                              "two": "− 2", "shut": ")"}, {"n": "5"}, 415, high)
    clip.row = question
    clip.pause("What does − 3 multiply?", 2600)
    products = clip.equation({"tx": "− 3x", "six": "+ 6"}, {}, 372, low)

    clip.product("three", "x", "tx", products["tx"], 250, "− 3 multiplies x",
                 "− 3 × x = − 3x", 1000)
    clip.product("three", "two", "six", products["six"], 390, "− 3 multiplies − 2 as well",
                 "− 3 × − 2 = + 6", 1700)

    line = clip.equation({"twenty": "20", "tx": "− 3x", "six": "+ 6"}, {"n": "5"}, 340)
    clip.glide(line, "Both terms have been multiplied", steps=8)
    clip.pause("Combine the numbers", 1500, ["twenty", "six"])
    # + 6 passes over the x term to stand beside 20.
    beside = clip.beside(line["twenty"], "+ 6")
    after = dict(line, six=beside)
    after["tx"] = clip.beside(beside, "− 3x")
    clip.glide(after, "Combine the numbers", {"six": 48}, hot=["twenty", "six"], steps=9)
    final = clip.equation({"total": "26", "tx": "− 3x"}, {"n": "5"})
    clip.pinch({"total": ["twenty", "six"]}, final, "20 + 6 = 26")
    clip.pause("Move 26 over", 1500, ["total"])
    after = dict(final, total=clip.beside(final["n"], "− 26"))
    clip.glide(after, "Move 26 over", {"total": 62}, hot=["total"])
    clip.pause("Move 26 over", 1100, ["total"])
    clip.pinch({"right": ["n", "total"]}, clip.equation({"tx": "− 3x"}, {"right": "− 21"}),
               "5 − 26 = − 21")
    clip.divide("− 3", "− 21", "7", "20 − 3 × ( 7 − 2 ) = 20 − 15 = 5")
    return clip


def whole_term(hand):
    """The sign in front of 15 decides what it becomes on the other side."""
    clip = Board(hand, TALL)
    clip.row = {**track("a", clip.equation({"n": "15", "x": "− 2x"}, {"seven": "7"}, 300, UPPER)),
                **track("b", clip.equation({"x": "2x", "n": "− 15"}, {"seven": "7"}, 300, LOWER))}
    upper, lower = ([k for k in clip.row if k[0] == n] for n in "ab")
    clip.pause("Which sign is in front of 15?", 2600)
    clip.pause("No sign in front means + 15", 2000, ["a.n"], faint=lower)
    clip.pause("Here it is − 15", 1700, ["b.n"], faint=upper)
    for name, text, caption, faint in (("a", "− 15", "Move + 15 over. It becomes − 15.", lower),
                                       ("b", "+ 15", "Move − 15 over. It becomes + 15.", upper)):
        key = name + ".n"
        clip.pause(caption, 1500, [key], faint=faint)
        clip.glide(dict(clip.row, **{key: clip.beside(clip.row[name+".seven"], text)}),
                   caption, {key: 58}, hot=[key], faint=faint)
        clip.pause(caption, 1500, [key], faint=faint)
    clip.pause("Combine the numbers", 1500, ["a.seven", "a.n", "b.seven", "b.n"])

    def both(first, second):
        return {**track("a", first), **track("b", second)}

    top, low = clip.under("− 2", "− 8", UPPER), clip.under("2", "22", LOWER)
    after = both(clip.equation({"x": "− 2x"}, {"total": "− 8"}, 300, UPPER),
                 clip.equation({"x": "2x"}, {"total": "22"}, 300, LOWER))
    clip.pinch({n+".total": named(n, "seven", "n") for n in "ab"}, after, "Combine the numbers")
    clip.pause("7 − 15 = − 8 and 7 + 15 = 22", 1700, ["a.total", "b.total"])
    clip.row = both(top[0], low[0])
    factors = ["a.factor", "b.factor"]
    clip.pause("The sign goes with this move as well", 1700, factors)
    clip.glide(both(top[1], low[1]), "Move − 2 and 2 over as a division",
               dict.fromkeys(factors, -40), hot=factors)
    clip.pause("Simplify the fractions", 1700, factors)
    after = both(clip.equation({"x": "x"}, {"answer": "4"}, 300, UPPER),
                 clip.equation({"x": "x"}, {"answer": "11"}, 300, LOWER))
    clip.pinch({n+".answer": named(n, "total", "bar", "factor") for n in "ab"}, after,
               "− 8 ÷ − 2 = 4 and 22 ÷ 2 = 11")
    clip.row.update({"a.check": Piece("15 − 2 × 4 = 7", 470, UPPER, 20, GREEN),
                     "b.check": Piece("2 × 11 − 15 = 7", 470, LOWER, 20, GREEN)})
    clip.pause("The sign moves with its term", 4300, ["a.answer", "b.answer"])
    return clip


def both_bottoms(hand):
    """A bottom that moves over multiplies all of the other top."""
    clip = Board(hand)

    def middle(row, *names):
        left, right = row[names[0]], row[names[-1]]
        return (left.x-clip.wide(left)/2 + right.x+clip.wide(right)/2)/2

    # Work back from the later lines, so that each top stays where it is.
    one = clip.line({"five": "5", "open": "(", "x": "x", "two": "+ 2", "shut": ")"}, 172, LINE-27)
    flat = clip.equation({}, {"rx": "x", "ten": "+ 10"})
    here, there = middle(one, "x", "two"), middle(flat, "rx", "ten")+10
    raised = {k: flat[k]._replace(x=flat[k].x+10, y=LINE-27) for k in ("rx", "ten")}
    clip.row = {"eq": flat["eq"], "x": one["x"], "two": one["two"], **raised,
                "bar": Bar(here, LINE, 55), "three": Piece("3", here, LINE+27),
                "bar2": Bar(there, LINE, 62), "five": Piece("5", there, LINE+27)}
    clip.pause("What will each bottom multiply?", 2600)
    clip.pause("Move 5 over. It multiplies.", 1500, ["five"], [["x", "two"]])
    after = {**flat, **one, "bar": Bar(middle(one, "five", "shut"), LINE, 101)}
    after["three"] = Piece("3", after["bar"].x, LINE+27)
    clip.glide(after, "Move 5 over. It multiplies.", {"five": -70}, hot=["five"],
               cover=[["x", "two"]])
    clip.pause("5 multiplies all of x + 2", 2300, ["five"], [["open", "x", "two", "shut"]])
    clip.pause("Move 3 over. It multiplies.", 1500, ["three"], [["rx", "ten"]])
    after = clip.equation({k: one[k].text for k in one},
                          {"three": "3", "ropen": "(", "rx": "x", "ten": "+ 10", "rshut": ")"})
    clip.glide(after, "Move 3 over. It multiplies.", {"three": -60}, hot=["three"],
               cover=[["rx", "ten"]])
    clip.pause("3 multiplies all of x + 10", 2300, ["three"], [["ropen", "rx", "ten", "rshut"]])
    after = clip.equation({"fx": "5x", "fn": "+ 10"}, {"tx": "3x", "tn": "+ 30"})
    clip.expand([("five", {"x": "fx", "two": "fn"}), ("three", {"rx": "tx", "ten": "tn"})],
                after, "Expand both", "Every term is multiplied")
    clip.pause("Move 10 over", 1500, ["fn"])
    clip.glide(dict(after, fn=clip.beside(after["tn"], "− 10")), "Move 10 over",
               {"fn": 62}, hot=["fn"])
    clip.pause("Move 3x over", 1500, ["tx"])
    clip.glide(clip.equation({"fx": "5x", "tx": "− 3x"}, {"tn": "30", "fn": "− 10"}),
               "Move 3x over", {"tx": 62}, hot=["tx"])
    clip.pause("Combine like terms", 1500, ["fx", "tx", "tn", "fn"])
    clip.pinch({"x2": ["fx", "tx"], "n": ["tn", "fn"]},
               clip.equation({"x2": "2x"}, {"n": "20"}), "Combine like terms")
    clip.divide("2", "20", "10", "12 ÷ 3 = 4  and  20 ÷ 5 = 4")
    return clip


STORIES = {
    "bar_covers": Drawing(("x/5 + 4 = 10", "(x + 4)/5 = 10"), bar_covers, TALL),
    "x_goes": Drawing(("3(x + 4) = 3x + 12", "3(x + 4) = 3x + 17"), x_goes, TALL),
    "minus_bracket": Drawing(("20 - 3(x - 2) = 5",), minus_bracket, 300, "20 - 3(x - 2) = 5"),
    "whole_term": Drawing(("15 - 2x = 7", "2x - 15 = 7"), whole_term, TALL),
    "both_bottoms": Drawing(("(x + 2)/3 = (x + 10)/5", "(x + 10)/5 = (x + 2)/3"), both_bottoms),
}
