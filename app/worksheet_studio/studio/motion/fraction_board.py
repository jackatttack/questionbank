"""Algebraic fractions, where whole brackets cancel or are handed across.

Role: clean · Part of: worksheet_studio/motion · Pure

A bracket keeps one tile from start to finish, because it cancels or
multiplies as one thing. Method: TEACHING_METHODS.txt.
"""
from .board import Bar, Board, Drawing, Piece, Slash

# ---- Settings (editable) ---------------------------------------------
MID = 150               # The fraction being worked on.
UP, DOWN = MID-27, MID+27


def over(clip, top, bottom, x=300, y=MID, half=None, close=("rupx",), size=32):
    """One fraction. Top and bottom map names to text."""
    row = {**clip.line(top, x, y-27, close=close, size=size),
           **clip.line(bottom, x, y+27, close=close, size=size)}
    edges = [(p.x-clip.wide(p)/2, p.x+clip.wide(p)/2) for p in row.values()]
    half = half or max(max(b-x, x-a) for a, b in edges) + 9
    return row, Bar(x, y, half)


def bracket(name, number):
    return {name+"o": "(", name+"x": "x", name+"n": number, name+"s": ")"}


def names(name):
    return [name+k for k in "oxns"]


def cancel(clip, above, below, after, said, wait=1900):
    """Strike out a bracket above and the same one below, then let both go."""
    pair = [names(above), names(below)]
    clip.pause("The same bracket, top and bottom", 2500, [n for g in pair for n in g])
    marks = {}
    for key, group in zip(("cut1", "cut2"), pair):
        x, y = clip.centre(group)
        marks[key] = Slash(x, y, 56, 13)
    clip.glide({**clip.row, **marks}, said, steps=5, hot=[n for g in pair for n in g])
    clip.pause(said, wait, [n for g in pair for n in g])
    clip.glide(after, said, steps=9)


def cancel_factor(hand):
    """6 comes out of the top, and shows the bracket that was hiding there."""
    clip = Board(hand)
    row, bar = over(clip, {"a": "6x", "b": "+ 54"}, bracket("d", "+ 9"))
    clip.row = {**row, "bar": bar}
    clip.pause("Can anything cancel yet?", 2700)
    clip.pause("What goes into 6x and 54?", 2500, cover=[["a"], ["b"]])
    split, _ = over(clip, {"six1": "6", "x": "x", "plus": "+", "six2": "6", "by": "×",
                           "nine": "9"}, {}, close=("x",))
    after = {**{k: clip.row[k] for k in names("d")}, "bar": Bar(300, MID, 82), **split}
    start = {"six1": row["a"], "x": row["a"], "six2": row["b"], "nine": row["b"]}
    clip.glide(after, "54 is 6 × 9", start=start, hot=["six1", "six2"])
    clip.pause("54 is 6 × 9", 2100, ["six1", "six2"])
    row, bar = over(clip, {"six": "6", **bracket("u", "+ 9")}, bracket("d", "+ 9"))
    landing = {**row, "bar": bar, "six1": row["six"], "six2": row["six"], "x": row["ux"],
               "nine": row["un"]}
    for name in ("six", "ux", "un"):
        del landing[name]
    del clip.row["by"], clip.row["plus"]
    clip.glide(landing, "Pull 6 out of both", {"six1": 40, "six2": 40}, steps=13,
               hot=["six1", "six2"])
    clip.row = {**row, "bar": bar}
    clip.pause("Pull 6 out of both", 1500, ["six"], [names("u")])
    cancel(clip, "u", "d", {"six": Piece("6", 300, MID)}, "Whole brackets cancel")
    clip.pause("Only 6 is left", 1900, ["six"])
    # The version that tempts people, beside it.
    clip.row = {"six": Piece("6", 130, MID)}
    row, bar = over(clip, {"a": "x", "b": "+ 54"}, {"c": "x", "d": "+ 9"}, 415)
    clip.row.update(row, bar=bar)
    clip.pause("What about this one?", 2300, cover=[["a", "b"], ["c", "d"]])
    clip.finish("No. x is added here, not multiplied", "x = 1:  ( 6 + 54 ) ÷ ( 1 + 9 ) = 6",
                ["a", "c"])
    return clip


def cancel_quadratic(hand):
    clip = Board(hand)
    row, bar = over(clip, {"sq": "x²", "mid": "+ 11x", "end": "+ 24"}, bracket("d", "+ 3"))
    clip.row = {**row, "bar": bar}
    clip.pause("Can anything cancel yet?", 2700)
    clip.pause("Put the top into brackets", 2100, cover=[["sq", "mid", "end"]])
    said = "3 × 8 = 24 and 3 + 8 = 11"
    clip.pause(said, 2700, ["mid", "end"])
    row, bar = over(clip, {**bracket("u", "+ 3"), **bracket("v", "+ 8")}, bracket("d", "+ 3"))
    clip.glide({**row, "bar": bar}, said, steps=9)
    clip.pause("Two brackets on top", 1700, cover=[names("u"), names("v")])
    after = clip.line({"vx": "x", "vn": "+ 8"}, 300, MID)
    cancel(clip, "u", "d", after, "Whole brackets cancel")
    clip.finish("x + 8 is left", "x = 1:  ( 1 + 11 + 24 ) ÷ ( 1 + 3 ) = 9  and  1 + 8 = 9",
                cover=[["vx", "vn"]])
    return clip


def opposite(hand):
    """Taking out − 1 changes both signs, and then the brackets match."""
    clip = Board(hand)
    row, bar = over(clip, {"n": "12", "x": "− x"}, bracket("d", "− 12"))
    clip.row = {**row, "bar": bar}
    clip.pause("Are these the same?", 2500, cover=[["n", "x"], names("d")])
    clip.pause("Same pieces, opposite signs", 2300, ["n", "dn"], [["x"], ["dx"]])
    first = {"minus": "− 1", "uo": "(", "n": "− 12", "x": "+ x", "us": ")"}
    row, bar = over(clip, first, bracket("d", "− 12"))
    clip.glide({**row, "bar": bar}, "Take − 1 out of the top", steps=12)
    clip.pause("Both signs change", 2500, ["n", "x"])
    row, bar = over(clip, {"minus": "− 1", **bracket("u", "− 12")}, bracket("d", "− 12"))
    clip.row["ux"], clip.row["un"] = clip.row.pop("x"), clip.row.pop("n")
    clip.glide({**row, "bar": bar}, "Write x first", {"ux": 34, "un": -8}, steps=12, hot=["ux"])
    clip.pause("Write x first", 1300, ["ux"])
    cancel(clip, "u", "d", {"minus": Piece("− 1", 300, MID)}, "Now they match, so they cancel")
    clip.finish("Backwards brackets make − 1", "x = 13:  ( 12 − 13 ) ÷ ( 13 − 12 ) = − 1",
                ["minus"])
    return clip


def common(hand, left, right, sign, steps, proof, size=32):
    """Give each fraction the bottom that it hasn't got, then make it one fraction.

    left and right are (top, {name: text of the bottom}). Steps carry on from
    the single fraction: (caption, {result: names}, new top, wait). Size is
    for the wide line, where both fractions are side by side.
    """
    clip = Board(hand, 320)
    a, b = 145, 455
    y = MID

    def pair(extra=()):
        row = {"sign": Piece(sign, 300, y)}
        for x, top, own, other, key, was in ((a, *left, right[1], "l", "r"),
                                             (b, *right, left[1], "r", "l")):
            above, below = {key+"top": top}, {key+n: t for n, t in own.items()}
            if extra:
                above.update({key+"up"+n: t for n, t in other.items()})
                below.update({key+"dn"+n: t for n, t in other.items()})
            part, bar = over(clip, above, below, x, y, size=size)
            row.update(part)
            row[key+"bar"] = bar
        return row

    clip.row = pair()
    own = {"l": ["l"+n for n in left[1]], "r": ["r"+n for n in right[1]]}
    clip.pause("Are the bottoms the same?", 2700, own["r"], [own["l"]])
    clip.pause("Give each one the part it's missing", 2300, own["r"], [own["l"]])
    after = pair(True)
    start = {}
    for key, other, terms in (("l", "r", right[1]), ("r", "l", left[1])):
        for n in terms:
            start[key+"up"+n] = start[key+"dn"+n] = clip.row[other+n]
    orange = [k for k in start if k[0] == "l"]
    said = "The same on the top as on the bottom"
    green = [["r"+w+n for n in left[1]] for w in ("up", "dn")]
    clip.glide({k: v for k, v in after.items() if k in clip.row or k in orange}, said,
               start=start, hot=orange)
    clip.pause(said, 900, orange)
    clip.glide(after, said, start=start, hot=orange, cover=green)
    clip.pause(said, 2300, orange, green)
    clip.pause("Now the bottoms match", 1900,
               cover=[own["l"]+["ldn"+n for n in right[1]], own["r"]+["rdn"+n for n in left[1]]])
    # Everything on top comes together over one bottom.
    top = {"ltop": left[0], **{"lup"+n: t for n, t in right[1].items()},
           "rtop": sign+" "+right[0], **{"rup"+n: t for n, t in left[1].items()}}
    below = {**{"l"+n: t for n, t in left[1].items()}, **{"ldn"+n: t for n, t in right[1].items()}}
    row, bar = over(clip, top, below)
    clip.row["rtop"] = clip.row["rtop"]._replace(text=sign+" "+right[0])
    del clip.row["sign"]
    landing = {**row, "lbar": bar, "rbar": bar}
    # The second bottom fades, because it is the same as the first.
    clip.glide(landing, "Write it as one fraction")
    clip.row = {**row, "bar": bar}
    clip.pause("Write it as one fraction", 1900)
    for caption, jobs, new_top, wait in steps:
        row, bar = over(clip, new_top, below)
        if "times" in jobs:
            clip.expand(jobs["times"], {**row, "bar": bar}, caption, wait)
            clip.pause(wait, 1500)
        else:
            clip.pinch(jobs, {**row, "bar": bar}, caption)
            clip.pause(caption, wait, list(jobs))
    clip.finish("One fraction", proof, cover=[list(steps[-1][2])])
    return clip


def common_bottom(hand):
    return common(hand, ("4", {"x": "x"}), ("5", {"o": "(", "p": "x", "n": "+ 2", "s": ")"}), "+", [
        ("Expand the top", {"times": [("ltop", {"lupp": "t1", "lupn": "t2"})]},
         {"t1": "4x", "t2": "+ 8", "rtop": "+ 5", "rupx": "x"}, "4 × x = 4x and 4 × 2 = 8"),
        ("4x + 5x = 9x", {"nine": ["t1", "rtop", "rupx"]}, {"nine": "9x", "t2": "+ 8"}, 1500)],
        "x = 1:  4 + 5 ÷ 3 = 17 ÷ 3")


def take_away(hand):
    def part(k, n):
        return {k+"o": "(", k+"p": "x", k+"n": n, k+"s": ")"}
    return common(hand, ("8", part("a", "+ 1")), ("3", part("b", "+ 2")), "−", [
        ("Expand the first part", {"times": [("ltop", {"lupbp": "t1", "lupbn": "t2"})]},
         {"t1": "8x", "t2": "+ 16", "rtop": "− 3", "rupao": "(", "rupap": "x", "rupan": "+ 1",
          "rupas": ")"}, "8 × x = 8x and 8 × 2 = 16"),
        ("− 3 multiplies both", {"times": [("rtop", {"rupap": "t3", "rupan": "t4"})]},
         {"t1": "8x", "t2": "+ 16", "t3": "− 3x", "t4": "− 3"},
         "− 3 × x = − 3x and − 3 × 1 = − 3"),
        ("Put like terms together", {"five": ["t1", "t3"], "last": ["t2", "t4"]},
         {"five": "5x", "last": "+ 13"}, 1500)],
        "x = 1:  8 ÷ 2 − 3 ÷ 3 = 3  and  18 ÷ 6 = 3", 23)


def drawing(example, make, height=300):
    return Drawing(example, make, height, "", "ALGEBRAIC FRACTIONS", "Watch the brackets")


STORIES = {
    "cancel_factor": drawing(("(6x + 54)/(x + 9)",), cancel_factor),
    "cancel_quadratic": drawing(("(x² + 11x + 24)/(x + 3)",), cancel_quadratic),
    "opposite": drawing(("(12 - x)/(x - 12)",), opposite),
    "common_bottom": drawing(("4/x + 5/(x + 2)", "5/(x + 2) + 4/x"), common_bottom, 320),
    "take_away": drawing(("8/(x + 1) - 3/(x + 2)",), take_away, 320),
}
