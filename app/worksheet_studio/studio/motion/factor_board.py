"""Factorising stories, where what is shared is pulled out of every term.

Role: clean · Part of: worksheet_studio/motion · Pure

Each term is split into pieces on a line of its own, so matching pieces stand
one above the other. Each match leaves together and lands outside once. What
has not moved is what goes in the bracket.
"""
from studio.card_ink import GREEN
from .board import Board, Drawing, Piece

# ---- Settings (editable) ---------------------------------------------
TALL = 360
QUESTION, RESULT, CHECK = 80, 292, 338  # Lines for the question, answer and check.
ROWS = 150, 218                         # One line for each term.
FIRST, STEP = 272, 64                   # Middle of the first piece, and the spacing.
PULL = 13                               # Samples while the shared pieces leave.
DIP = -48                               # They travel underneath what is left.


def pull(clip, matches, after, caption):
    """Bring matching pieces together. matches maps one name to its copies."""
    landing = dict(after)
    for name, copies in matches.items():
        del landing[name]
        landing.update(dict.fromkeys(copies, after[name]))
    moving = [copy for copies in matches.values() for copy in copies]
    clip.glide(landing, caption, dict.fromkeys(moving, DIP), steps=PULL, hot=moving)
    clip.row = after


def take_out(hand, terms, pieces, shared, inside, outside, says):
    """Split two terms into pieces, then pull out every pair that matches."""
    clip = Board(hand, TALL)
    clip.row = clip.line({"t0": terms[0], "t1": terms[1]}, 300, QUESTION)
    clip.pause("What goes into both?", 2600)
    after, start = dict(clip.row), {}
    for r, y in enumerate(ROWS):
        label = Piece(terms[r], 0, y)
        after["label%d" % r] = label._replace(x=205-clip.wide(label)/2)
        after["eq%d" % r] = Piece("=", 228, y)
        for i, text in enumerate(pieces[r]):
            after["p%d%d" % (r, i)] = Piece(text, FIRST+STEP*i, y)
            if i:
                after["by%d%d" % (r, i)] = Piece("×", FIRST+STEP*(i-.5), y)
        start.update({n: clip.row["t%d" % r] for n in after if n[:-1] == "p%d" % r})
        start["label%d" % r] = clip.row["t%d" % r]
    clip.glide(after, "Split each term into pieces", start=start,
               hot=[n for n in start if n[0] == "p"])
    clip.pause("Split each term into pieces", 2000)
    clip.pause("Which pieces are in both?", 2600)
    pairs = {"o%d" % k: ["p0%d" % i, "p1%d" % i] for k, i in enumerate(shared)}
    clip.pause(says["match"], 2100, cover=[[n] for pair in pairs.values() for n in pair])
    rest = [["p%d%d" % (r, i) for i in range(len(pieces[r])) if i not in shared]
            for r in (0, 1)]
    if "single" in says:
        clip.pause(says["single"], 2300, [rest[0][-1]])

    # Only the shared pieces travel. The rest keep their places.
    bracket = {"open": "(", "a": inside[0], "b": inside[1], "shut": ")"}
    line = clip.line({"o0": pieces[0][shared[0]], "by": "×", "o1": pieces[0][shared[1]],
                      **bracket}, 300, RESULT)
    after = {k: clip.row[k] for k in ["t0", "t1"]+rest[0]+rest[1]}
    after[rest[1][0]] = after[rest[1][0]]._replace(text=inside[1])
    ends = [after[n] for n in rest[0]]
    after["between"] = Piece("×", (ends[0].x+ends[1].x)/2, ROWS[0])
    after.update({k: line[k] for k in ("o0", "by", "o1")})
    pull(clip, pairs, after, "Pull out what they share")
    clip.pause("Each pair goes outside once", 2400, ["o0", "by", "o1"])
    left = [rest[0][0], "between", rest[0][1]]
    clip.pause("This is what is left", 2200, cover=[[n] for n in rest[0]+rest[1]])
    clip.pinch({"a": left, "b": rest[1]}, {**{k: clip.row[k] for k in ("t0", "t1")}, **line},
               "What is left goes inside")
    clip.pause("What is left goes inside", 1800, cover=[["a", "b"]])
    clip.pinch({"out": ["o0", "by", "o1"]}, {**{k: clip.row[k] for k in ("t0", "t1")},
               **clip.line({"out": outside, **bracket}, 300, RESULT)}, says["times"])
    clip.pause(says["times"], 1500, ["out"])
    clip.row["check"] = Piece(says["check"], 300, CHECK, 18, GREEN)
    clip.pause(says["end"], 4300, ["out"], [["a", "b"]])
    return clip


def number(hand):
    return take_out(hand, ("8x", "+ 28"), (("2", "2", "2", "x"), ("2", "2", "7")), (0, 1),
                    ("2x", "+ 7"), "4", {
                        "match": "2 × 2 is in both",
                        "times": "2 × 2 = 4",
                        "check": "Expand it:  4 × 2x + 4 × 7 = 8x + 28",
                        "end": "4 is the biggest number that goes into both"})


def letter(hand):
    return take_out(hand, ("14x²", "+ 21x"), (("2", "7", "x", "x"), ("3", "7", "x")), (1, 2),
                    ("2x", "+ 3"), "7x", {
                        "match": "7 and one x are in both",
                        "single": "The other x has no match",
                        "times": "7 × x = 7x",
                        "check": "Expand it:  7x × 2x + 7x × 3 = 14x² + 21x",
                        "end": "Take out 7, and every x they share"})


def split_middle(hand):
    """The thing in common can be a whole bracket."""
    clip = Board(hand, TALL)
    question = clip.line({"a": "2x²", "mid": "+ 13x", "c": "+ 15"}, 300, QUESTION)
    clip.row = question
    clip.pause("There is a number in front of x²", 2000)
    clip.pause("2 × 15 = 30", 1900, ["a", "c"])
    clip.pause("What times to 30 and adds to 13?", 2700)
    clip.pause("10 × 3 = 30 and 10 + 3 = 13", 2400, ["mid"])
    halves = {**clip.line({"xx": "2x²", "ten": "+ 10x"}, 300, ROWS[0]),
              **clip.line({"three": "+ 3x", "fifteen": "+ 15"}, 300, ROWS[1])}
    clip.glide({**question, **halves}, "Split 13x into 10x and 3x",
               start={"xx": question["a"], "ten": question["mid"],
                      "three": question["mid"], "fifteen": question["c"]}, hot=["ten", "three"])
    clip.pause("Split 13x into 10x and 3x", 2000, ["ten", "three"])
    clip.pause("What goes into each half?", 2400, cover=[["xx", "ten"], ["three", "fifteen"]])

    # Both terms of a half give up the same thing, so two copies land as one.
    after, start = dict(question), {}
    for r, (text, first, second) in enumerate((("2x", "xx", "ten"), ("+ 3", "three", "fifteen"))):
        names = ["%s%d" % (n, r) for n in ("open", "x", "five", "shut")]
        after.update(clip.line(dict(zip(names, ("(", "x", "+ 5", ")"))), 335, ROWS[r]))
        front, piece = after[names[0]], Piece(text, 0, ROWS[r])
        piece = piece._replace(x=front.x-clip.wide(front)/2-13-clip.wide(piece)/2)
        after.update({"out%d" % r: piece, "same%d" % r: piece})
        start.update({"out%d" % r: halves[first], "same%d" % r: halves[second],
                      names[1]: halves[first], names[2]: halves[second]})
    clip.glide(after, "Pull 2x out of one, and 3 out of the other",
               {"same0": 34, "same1": -34}, start, steps=PULL,
               hot=["out0", "same0", "out1", "same1"])
    del clip.row["same0"], clip.row["same1"]
    clip.pause("2x out of one, and 3 out of the other", 2300, ["out0", "out1"])
    names = ["open", "x", "five", "shut"]
    clip.pause("The same bracket is in both", 2500, cover=[[n+str(r) for n in names] for r in (0, 1)])
    line = clip.line({"open": "(", "x": "x", "five": "+ 5", "shut": ")",
                      "open2": "(", "two": "2x", "plus": "+ 3", "shut2": ")"}, 300, RESULT)
    left = {**question, "out0": clip.row["out0"], "out1": clip.row["out1"]}
    pull(clip, {n: [n+"0", n+"1"] for n in names}, {**left, **{n: line[n] for n in names}},
         "Pull out the whole bracket")
    clip.pause("It goes outside once", 1900, cover=[names])
    clip.pause("This is what is left", 2200, ["out0", "out1"])
    clip.glide({**question, **line}, "What is left makes the other bracket",
               start={"two": left["out0"], "plus": left["out1"]}, hot=["two", "plus"])
    clip.pause("What is left makes the other bracket", 2100, ["two", "plus"])
    clip.row["check"] = Piece("Expand it:  2x² + 3x + 10x + 15", 300, CHECK, 18, GREEN)
    clip.pause("If the brackets don't match, check your pair", 4300, cover=[names],
               hot=["two", "plus"])
    return clip


def drawing(example, make):
    return Drawing(example, make, TALL, "", "FACTORISING", "Watch what comes out")


STORIES = {
    "take_out": drawing(("8x + 28",), number),
    "take_out_x": drawing(("14x² + 21x",), letter),
    "split_middle": drawing(("2x² + 13x + 15",), split_middle),
}
