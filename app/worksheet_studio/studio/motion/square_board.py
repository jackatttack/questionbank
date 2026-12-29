"""Factorising and completing the square with areas, and the quadratic formula.

Role: present · Part of: worksheet_studio/motion · Pure

x is drawn as a length that no number of small squares fits exactly, so it
never looks like one particular number. Units are always the same size.
"""
from studio.card_ink import BLUE, FOREST, GREEN, PAPER
from studio.card_kit import MINT, PEACH, RUST
from .board import CLEAR, Bar, Board, Box, Dot, Drawing, Path, Piece, Slash, Stroke, between
from .figure import SIDE, note
from .moves import smooth

# ---- Settings (editable) ---------------------------------------------
TALL = 345
FOOT = 318              # The check, under the working
SIGN = (-24, 0), (-19, -3), (-12, 18), (-3, -24)     # The start of a long root


def put(clip, name, text, y, caption, colour=FOREST, size=26, wait=1900):
    clip.row.update(note(name, text, y, colour, size))
    clip.pause(caption, wait, [name])


def ends(clip, answer, y, caption, proof, size=30):
    clip.row.update(note("answer", answer, y, RUST, size))
    clip.finish(caption, proof, ["answer"], y=FOOT, x=SIDE)
    return clip


class Tiles:
    """x² with its strips and units. Every place is counted from one corner."""

    def __init__(self, left, top, x, unit):
        self.left, self.top, self.x, self.unit = left, top, x, unit

    def big(self, tint=MINT):
        return Box(self.left+self.x/2, self.top+self.x/2, self.x, self.x, tint)

    def right(self, i, tint=PEACH):
        """A strip standing on the right."""
        return Box(self.left+self.x+self.unit*(i+.5), self.top+self.x/2, self.unit, self.x, tint)

    def under(self, i, tint=PEACH):
        """A strip lying underneath."""
        return Box(self.left+self.x/2, self.top+self.x+self.unit*(i+.5), self.x, self.unit, tint)

    def one(self, i, j, tint=MINT):
        """A small square in the corner."""
        return Box(self.left+self.x+self.unit*(i+.5), self.top+self.x+self.unit*(j+.5),
                   self.unit, self.unit, tint)


# ---- Factorising -------------------------------------------------------
def two_numbers(hand):
    clip = Board(hand, TALL)
    t = Tiles(36, 62, 104, 13)
    clip.row = {"q": t.big(), **{"s%d" % i: t.right(i) for i in range(14)}}
    clip.row.update(note("rule", "x² + 14x + 24", 78, FOREST, 28),
                    q_=Piece("x²", *t.big()[:2], 30))
    clip.pause("One x², and 14 strips that are x long", 2500)
    clip.pause("Make it into a rectangle", 1900)

    def tuck(first, last, said):
        """Take the last strips from the right and lay them underneath."""
        row = dict(clip.row)
        for k, i in enumerate(range(first, last-1, -1)):
            row["s%d" % i] = t.under(14-1-i)
        clip.glide(row, said, steps=11)

    def corner(across, down, tint=PAPER):
        return {"u%d.%d" % (i, j): t.one(i, j, tint) for j in range(down) for i in range(across)}
    tuck(13, 7, "Try 7 on the side and 7 underneath")
    clip.row.update(corner(7, 7))
    clip.pause("The corner needs 7 × 7 = 49", 2100)
    put(clip, "n1", "7 and 7 need 49", 126, "We only have 24, so that is too many", FOREST, 23,
        1900)
    clip.row = {k: v for k, v in clip.row.items() if k[0] != "u"}
    row = dict(clip.row)
    for i in (7, 8, 9):
        row["s%d" % i] = t.right(i)
    clip.glide(row, "Move 3 back up", steps=10)
    clip.row.update(corner(10, 4))
    put(clip, "n2", "10 and 4 need 40", 158, "10 × 4 = 40", FOREST, 23, 1900)
    clip.row = {k: v for k, v in clip.row.items() if k[0] != "u"}
    row = dict(clip.row)
    for i in (10, 11):
        row["s%d" % i] = t.right(i)
    clip.glide(row, "Move 2 more", steps=9)
    clip.row.update(corner(12, 2))
    put(clip, "n3", "12 and 2 need 24", 190, "12 × 2 = 24", RUST, 24, 1700)
    clip.row.update(corner(12, 2, MINT))
    clip.pause("The 24 fits exactly", 2100, ["n3"])
    clip.row.update(e1=Piece("x + 12", t.left+(t.x+156)/2, t.top+t.x+26+20, 23, RUST),
                    e2=Piece("x + 2", t.left+t.x+156+36, t.top+65, 23, RUST))
    clip.pause("Now read the two sides", 2100, ["e1", "e2"])
    return ends(clip, "(x + 12)(x + 2)", 250, "Times to 24, and adds to 14", "12 + 2 = 14", 28)


def no_middle(hand):
    """A square with a smaller one cut out can always be made into a rectangle."""
    clip = Board(hand, TALL)
    x, left, top, small = 212, 40, 66, 62
    rest = x-small
    clip.row = {"all": Box(left+x/2, top+x/2, x, x, MINT),
                **note("rule", "x² − 900", 78, FOREST, 30)}
    clip.row["lx"] = Piece("x", left+x/2, top+x+18, 23, GREEN)
    clip.pause("This square is x by x", 1900)
    clip.row["hole"] = Box(left+x-small/2, top+x-small/2, small, small, PEACH)
    clip.row["n9"] = Piece("900", left+x-small/2, top+x-small/2, 22, RUST)
    clip.pause("900 is a square too. 30 × 30 = 900", 2500, ["n9"])
    clip.glide({**{k: v for k, v in clip.row.items() if k not in ("n9", "hole", "lx")},
                "hole": Box(left+x-small/2, top+x-small/2, small, small,
                            PAPER)}, "Take it away", steps=7)
    clip.row = {"p": Box(left+x/2, top+rest/2, x, rest, MINT),
                "r": Box(left+rest/2, top+rest+small/2, rest, small, PEACH),
                **note("rule", "x² − 900", 78, FOREST, 30)}
    clip.pause("What is left isn't a rectangle yet", 2100)
    clip.row.update(a=Piece("30", left+rest+20, top+rest+small/2, 21, RUST),
                    b=Piece("x − 30", left+rest/2, top+x+17, 21, RUST))
    clip.pause("Cut this strip off. It is 30 wide", 2300, ["a"])
    clip.row = {k: v for k, v in clip.row.items() if k not in "ab"}
    clip.glide({**clip.row, "r": Box(left+x+small/2, top+rest/2, small, rest, PEACH)},
               "Turn it, and put it on the end", steps=15)
    clip.pause("It fits, because both are x − 30 tall", 2300)
    clip.row.update(w1=Piece("x", left+x/2, top+rest+18, 23, GREEN),
                    w2=Piece("+ 30", left+x+small/2, top+rest+18, 23, RUST),
                    h=Piece("x − 30", left+x/2, top+rest/2, 23, GREEN))
    clip.pause("How long is it, and how tall?", 2300, ["w2"], [["w1"], ["h"]])
    clip.row.update(note("n1", "+ 30x and − 30x", 200, FOREST, 22))
    clip.pause("That is why there is no x term", 2100, ["n1"])
    return ends(clip, "(x + 30)(x − 30)", 250, "Same number, one plus and one minus",
                "30 × 30 = 900", 27)


def opposite_signs(hand):
    clip = Board(hand, TALL)
    left, right = 60, 540

    def at(v):
        return left + (right-left)*(v+45)/50
    row = {"line": Stroke(34, 262, 566, 262)}
    for v in range(-45, 6, 5):
        row["m%d" % v] = Stroke(at(v), 256, at(v), 268)
        row["t%d" % v] = Piece(str(v).replace("-", "−"), at(v), 286, 17)
    row.update(clip.line({"sq": "x²", "mid": "− 7x", "end": "− 44"}, 300, 80))
    clip.row = row
    clip.pause("What times to − 44 and adds to − 7?", 2500, ["mid", "end"])
    clip.pause("− 44 means one plus and one minus", 2300, ["end"])
    clip.row["goal"] = Stroke(at(-7), 150, at(-7), 262, BLUE, 2, 1, 6)
    clip.row["goal_"] = Piece("− 7", at(-7), 138, 21, BLUE)
    clip.pause("So we go back, then forwards. Land on − 7", 2500)

    def hop(name, a, b, y, colour):
        def make(t):
            tip, way = between(at(a), at(b), t), 1 if b > a else -1
            r = {name: Stroke(at(a), y, tip, y, colour, 3)}
            if abs(tip-at(a)) > 8:
                for key, side in (("a", 1), ("b", -1)):
                    r[name+key] = Stroke(tip, y, tip-way*8, y+side*5, colour, 3)
            return r
        return make
    for k, (back, on) in enumerate(((44, 1), (22, 2), (11, 4))):
        said = "Try − %d and + %d" % (back, on)
        clip.row["pair"] = Piece("− %d × %d = − 44" % (back, on), 200, 126, 27)
        clip.pause(said, 1100, ["pair"])
        clip.drive(hop("back", 0, -back, 236, RUST), "Back %d" % back, 10 if k < 2 else 8)
        clip.drive(hop("on", -back, on-back, 216, GREEN), "On %d" % on, 6)
        clip.row["land"] = Dot(at(on-back), 262, RUST if k < 2 else GREEN, 16, 16)
        if k < 2:
            clip.pause("That lands on − %d. Too far back" % (back-on), 1700)
            clip.row = {n: p for n,
                        p in clip.row.items() if n[:4] != "back" and n not in ("on", "ona", "onb",
                                                                               "land")}
    clip.pause("− 11 + 4 = − 7", 2300, ["pair"])
    clip.row = {n: p for n, p in clip.row.items() if n not in ("pair", "goal_", "goal")}
    clip.row["answer"] = Piece("(x − 11)(x + 4)", 300, 146, 34, RUST)
    clip.finish("The bigger number takes the minus", "− 11 × 4 = − 44  and  − 11 + 4 = − 7",
                ["answer"], y=324)
    return clip


def arrangements(hand):
    clip = Board(hand, TALL)
    clip.row = clip.line({"sq": "5x²", "mid": "+ 17x", "end": "+ 6"}, 300, 78)
    clip.pause("5x² has to be 5x and x", 2300, cover=[["sq"]])
    names = ["o1", "five", "a", "s1", "o2", "one", "b", "s2"]
    top, y = dict(clip.row), 158

    def pair(a, b):
        row = clip.line(dict(zip(names, ("(", "5x", "+ %d" % a, ")", "(", "x", "+ %d" % b, ")"))),
                        300, y)
        return row
    clip.row = {**top, **pair(1, 6)}
    clip.pause("6 could be 1 × 6 or 2 × 3", 2300, ["a", "b"])
    clip.pause("Which way round? Only check the x terms", 2500, cover=[["mid"]])
    tried = []
    for k, (a, b) in enumerate(((1, 6), (6, 1), (3, 2), (2, 3))):
        if k:
            swap = k in (1, 3)
            clip.glide({**top, **tried_row(tried), **pair(a, b)},
                       "Swap them" if swap else "Now try 2 and 3",
                       steps=9, hot=["a", "b"])
            clip.pause("Swap them" if swap else "Now try 2 and 3", 700, ["a", "b"])
        row = dict(clip.row)
        # Each number multiplies the x term in the other bracket.
        row.update(clip.line({"p": "%dx" % (5*b), "plus": "+ %dx" % a if a > 1 else "+ x",
                              "is": "=", "t": "%dx" % (5*b+a)}, 300, 224))
        start = {"p": clip.row["five"], "plus": clip.row["one"]}
        clip.glide(row, "5x × %d and x × %d" % (b, a), start=start, steps=9, hot=["p", "plus"])
        good = 5*b+a == 17
        said = "%d + %d = %d" % (5*b, a, 5*b+a)
        clip.pause(said, 1900 if k < 2 or good else 1500, ["t"])
        if not good:
            tried.append("%dx" % (5*b+a))
            clip.row = {**top, **{n: clip.row[n] for n in names}, **tried_row(tried)}
    clip.pause("17x is the one we want", 1900, ["t"], [["mid"]])
    clip.finish("Swapping the numbers changes the middle",
                "( 5 + 2 ) × ( 1 + 3 ) = 28  and  5 + 17 + 6 = 28",
                ["a", "b"], y=326)
    return clip


def tried_row(tried):
    """The middles that were wrong, crossed out along the bottom."""
    row = {}
    for i, text in enumerate(tried):
        x = 210 + 90*i
        row["w%d" % i] = Piece(text, x, 284, 23)
        row["cut%d" % i] = Slash(x, 284, 24, 8)
    return row


# ---- Completing the square --------------------------------------------
def corner_gap(hand):
    clip = Board(hand, TALL)
    t = Tiles(40, 60, 122, 17)
    ones = {"u%d" % n: Box(372+17*(n % 7), 160+17*(n//7), 17, 17, MINT) for n in range(21)}
    clip.row = {"q": t.big(), "q_": Piece("x²", *t.big()[:2], 32),
                **{"s%d" % i: t.right(i) for i in range(10)}, **ones,
                **note("rule", "x² + 10x + 21", 78, FOREST, 28)}
    clip.pause("One x², 10 strips and 21 small squares", 2700)
    clip.pause("Can we make one big square?", 2300)
    row = {**clip.row, **{"s%d" % i: t.under(9-i) for i in range(5, 10)}}
    clip.glide(row, "Put half of the strips underneath", steps=14)
    clip.pause("5 on the side and 5 underneath", 1900)
    gaps = {"g%d" % n: t.one(n % 5, n//5, PAPER) for n in range(25)}
    clip.row = {**clip.row, **gaps, **{k: clip.row[k] for k in ones}}
    clip.row = {**{k: v for k, v in clip.row.items() if k not in ones}, **ones}
    clip.pause("The corner is 5 × 5 = 25", 2300)
    for part, last in ((0, 10), (10, 21)):
        row = dict(clip.row)
        for n in range(part, last):
            row["u%d" % n] = t.one(n % 5, n//5)
        clip.glide(row, "Fill it with the 21", steps=9)
    clip.pause("Is that enough?", 1900)
    for n in range(21, 25):
        clip.row["g%d" % n] = clip.row["g%d" % n]._replace(colour=PEACH)
    put(clip, "n1", "21 − 25 = − 4", 150, "It is 4 short", RUST, 28, 2300)
    far = t.left+t.x+85
    clip.row.update(e1=Piece("x + 5", (t.left+far)/2, t.top+t.x+85+18, 23, GREEN),
                    e2=Piece("x + 5", far+38, t.top+100, 23, GREEN))
    clip.pause("The whole square is x + 5 each way", 2300, cover=[["e1"], ["e2"]])
    return ends(clip, "(x + 5)² − 4", 226, "A full square, with 4 missing", "25 − 4 = 21")


def signed_corner(hand):
    clip = Board(hand, TALL)
    x, left, top, six = 218, 40, 60, 66
    rest = x-six
    far, foot = left+x, top+x
    rule = note("rule", "x² − 12x + 41", 78, FOREST, 28)
    clip.row = {"q": Box(left+x/2, top+x/2, x, x, MINT),
                "lx": Piece("x", left+x/2, foot+18, 23, GREEN), **rule}
    clip.pause("Start with x². This time we take strips off", 2500)
    clip.pause("Half of 12 is 6, so 6 off each side", 2300, ["rule"])
    first = Box(far-six/2, top+x/2, six, x, PEACH)
    second = Box(left+x/2, foot-six/2, x, six, PEACH)
    clip.glide({**clip.row, "a": first, "a_": Piece("− 6x", far-six/2, top+rest/2, 22, RUST)},
               "Take 6x off this side",
               start={"a": first._replace(x=far+six)}, steps=9)
    clip.pause("Take 6x off this side", 1300)
    clip.glide({**clip.row, "b": second, "b_": Piece("− 6x", left+rest/2, foot-six/2, 22, RUST)},
               "and 6x off this one",
               start={"b": second._replace(y=foot+six*.6)}, steps=9)
    clip.pause("and 6x off this one", 1300)
    corner = Box(far-six/2, foot-six/2, six, six, RUST)
    clip.row["c"] = corner
    clip.pause("But the corner has gone twice", 2500)
    clip.row["c"] = corner._replace(colour=MINT)
    clip.row["c_"] = Piece("+ 36", far-six/2, foot-six/2, 22, GREEN)
    put(clip, "n1", "− 6 × − 6 = 36", 128, "So put one back. 6 × 6 = 36", GREEN, 26, 2500)
    clip.row.update(note("n2", "(x − 6)²", 176, FOREST, 28),
                    note3=Piece("= x² − 12x + 36", SIDE, 208, 23))
    clip.row["in"] = Piece("x − 6", left+rest/2, top+rest/2, 25, GREEN)
    clip.pause("The square that is left is x − 6 each way", 2700, ["n2"], [["in"]])
    clip.pause("That uses 36. We want 41", 2300, ["rule"])
    clip.row = {k: v for k, v in clip.row.items() if k != "note3"}
    clip.row.update(note("n3", "41 − 36 = 5", 216, RUST, 27))
    clip.pause("41 − 36 = 5", 1900, ["n3"])
    return ends(clip, "(x − 6)² + 5", 264, "The minus stays with the 6", "36 + 5 = 41")


def two_corners(hand):
    clip = Board(hand, 360)
    size, u = 84, 13
    pair = [Tiles(34, 60, size, u), Tiles(206, 60, size, u)]
    side = size + 5*u
    clip.row = dict(note("rule", "2x² + 20x + 41", 78, FOREST, 27))
    for name, t in zip("ab", pair):
        clip.row.update({name+"q": t.big(), name+"q_": Piece("x²", *t.big()[:2], 27)})
        clip.row[name+"r"] = Box(t.left+size+5*u/2, t.top+size/2, 5*u, size, PEACH)
        clip.row[name+"d"] = Box(t.left+size/2, t.top+size+5*u/2, size, 5*u, PEACH)
        clip.row[name+"r_"] = Piece("5x", *clip.row[name+"r"][:2], 21, RUST)
        clip.row[name+"d_"] = Piece("5x", *clip.row[name+"d"][:2], 21, RUST)
    ones = {"u%d" % n: Box(40+u*(n % 25+.5), 262+u*(n//25+.5), u, u, MINT) for n in range(41)}
    clip.row.update(ones)
    clip.pause("2x² is two squares. 20x is 10x each", 2700)
    clip.pause("And there are 41 small squares", 1900)
    gaps = {}
    for name, t in zip("ab", pair):
        gaps.update({"g%s%d" % (name, n): t.one(n % 5, n//5, PAPER) for n in range(25)})
    clip.row = {**{k: v for k, v in clip.row.items() if k not in ones}, **gaps, **ones}
    put(clip, "n1", "2 × 25 = 50", 124, "Two corners to fill, not one", FOREST, 27, 2700)
    row = {**clip.row, **{"u%d" % n: pair[0].one(n % 5, n//5) for n in range(25)}}
    clip.glide(row, "25 fill the first corner", steps=13)
    clip.pause("25 fill the first corner", 1100)
    row = {**clip.row, **{"u%d" % n: pair[1].one((n-25) % 5, (n-25)//5) for n in range(25, 41)}}
    clip.glide(row, "The other 16 go in the second", steps=12)
    clip.pause("41 − 25 = 16", 1500)
    for n in range(16, 25):
        clip.row["gb%d" % n] = clip.row["gb%d" % n]._replace(colour=PEACH)
    put(clip, "n2", "41 − 50 = − 9", 168, "We are 9 short", RUST, 27, 2500)
    for name, t in zip("ab", pair):
        clip.row["e"+name] = Piece("x + 5", t.left+side/2, t.top+side+18, 23, GREEN)
    clip.pause("Both squares are x + 5 each way", 2300, cover=[["ea"], ["eb"]])
    clip.row.update(note("answer", "2(x + 5)² − 9", 236, RUST, 29))
    clip.finish("Two full squares, with 9 missing", "2 × 25 − 9 = 41", ["answer"], y=300, x=SIDE)
    return clip


def photo_frame(hand):
    clip = Board(hand, TALL)
    k, cx, cy = 14.2, 146, 176
    photo = Box(cx, cy, 13*k, 8*k, MINT)

    def frame(x):
        return Box(cx, cy, (13+2*x)*k, (8+2*x)*k, PEACH)

    def sizes(x):
        w, h = frame(x).wide, frame(x).high
        return {"w": Piece("%d" % (13+2*x), cx, cy+h/2+18, 23, RUST),
                "h": Piece("%d" % (8+2*x), cx+w/2+24, cy, 23, RUST)}
    clip.row = {"p": photo, "p_": Piece("13 by 8", cx, cy, 25, GREEN)}
    clip.pause("The photo is 13 cm by 8 cm", 1900)
    keep = dict(clip.row)

    def make(a, b, said):
        for i in range(1, 10):          # The frame goes first, to stay behind the photo
            clip.row = {"f": frame(between(a, b, smooth(i/9))), **keep}
            clip.pause(said, 45)
    make(0, 1, "Add a border of 1 cm")
    clip.row.update(sizes(1))
    clip.pause("It goes on both ends, so 13 + 2 = 15", 2500, ["w"])
    clip.pause("8 + 2 = 10", 1500, ["h"])
    put(clip, "n1", "15 × 10 = 150", 84, "We need 204, so go wider", FOREST, 25, 2100)
    keep.update(n1=clip.row["n1"])
    make(1, 2, "Now 2 cm")
    clip.row.update(sizes(2))
    clip.pause("13 + 4 = 17 and 8 + 4 = 12", 2100, ["w", "h"])
    put(clip, "n2", "17 × 12 = 204", 118, "That is the one", RUST, 26, 2100)
    clip.row.update(w=Piece("13 + 2x", cx, clip.row["w"].y, 23, RUST),
                    h=Piece("8 + 2x", clip.row["h"].x+16, cy, 20, RUST))
    clip.pause("If the numbers are awkward, call it x", 2300, ["w", "h"])
    clip.row = {k_: v for k_, v in clip.row.items() if k_ not in ("n1", "n2")}
    lines = (("a", "(13 + 2x)(8 + 2x) = 204", "Multiply the two sides"),
             ("b", "4x² + 42x + 104 = 204", "13 × 8 = 104 and 26 + 16 = 42"),
             ("c", "4x² + 42x − 100 = 0", "104 − 204 = − 100"),
             ("d", "2x² + 21x − 50 = 0", "Halve all of it"),
             ("e", "(x − 2)(2x + 25) = 0", "− 4 + 25 = 21 and − 2 × 25 = − 50"))
    for i, (name, text, said) in enumerate(lines):
        clip.row["l"+name] = Piece(text, 468, 84+29*i, 19, FOREST)
        clip.pause(said, 2100, ["l"+name])
    clip.row["answer"] = Piece("x = 2", 468, 244, 31, RUST)
    clip.finish("2x + 25 = 0 would make x negative, so leave it out", "17 × 12 = 204", ["answer"],
                y=288, x=468)
    return clip


# ---- The formula -------------------------------------------------------
def formula(clip, front, inside, below, y, x=322, size=26, name="", gap=7):
    """One big fraction: what is outside the root, what is inside it, and the bottom.

    front, inside and below map names to text, so a slot can be filled later.
    An empty inside leaves the root out.
    """
    space = 26 if inside else 0
    rows = [clip.line(texts, 0, y-27, gap, (), size) if texts else {} for texts in (front, inside)]
    widths = [max((p.x+clip.wide(p)/2 for p in r.values()), default=0) -
              min((p.x-clip.wide(p)/2 for p in r.values()), default=0) for r in rows]
    whole = sum(widths) + space
    row, edge = {}, x-whole/2
    for part, wide, extra in zip(rows, widths, (0, space)):
        edge += extra
        row.update({n: p._replace(x=p.x+edge+wide/2) for n, p in part.items()})
        edge += wide
    if inside:
        start = x-whole/2 + widths[0] + space
        points = tuple((start+u, y-27+v) for u, v in SIGN) + ((x+whole/2+5, y-51),)
        row["root"] = Path(points, FOREST, 3, "", False)
    row["bar"] = Bar(x, y, whole/2+12)
    row.update(clip.line(below, x, y+28, gap, (), size))
    row["ex"] = Piece("x =", x-whole/2-12-34, y, size+2)
    return {name+n: p for n, p in row.items()}


def letters(clip, terms, values, y, caption, sizes=30):
    """Read a, b and c off the equation, and let each take its sign with it."""
    start, row = {}, {}
    for (term, letter), value, x in zip(terms, values, (140, 300, 460)):
        row[letter+"="] = Piece(letter+" =", x-26, y, 25)
        row[letter] = Piece(value, x+26, y, 27, RUST)
        start[letter] = clip.row[term]
    clip.glide({**clip.row, **row}, caption, start=start, steps=12, hot=["a", "b", "c"])
    clip.pause(caption, 2300, ["a", "b", "c"])


def sign_slots(hand):
    clip = Board(hand, TALL)
    clip.row = clip.line({"t1": "3x²", "t2": "− 8x", "t3": "− 2", "eq": "=", "z": "0"}, 300, 80)
    clip.pause("Each number takes the sign in front of it", 2500, ["t2", "t3"])
    letters(clip, (("t1", "a"), ("t2", "b"), ("t3", "c")), ("3", "− 8", "− 2"), 130,
            "Read off a, b and c")
    keep = dict(clip.row)
    y = 226
    plain = formula(clip, {"m": "−", "fb": "b", "pm": "±"},
                    {"rb": "b²", "four": "− 4", "ra": "a", "rc": "c"},
                    {"two": "2", "da": "a"}, y, name="f.")
    clip.glide({**keep, **plain}, "Now fill in the formula", steps=9)
    clip.pause("Now fill in the formula", 2100)
    # The slots open up first, then the numbers drop in.
    full = formula(clip, {"m": "−", "fb": "( − 8 )", "pm": "±"},
                   {"rb": "( − 8 )²", "four": "− 4", "ra": "( 3 )", "rc": "( − 2 )"}, {"two": "2",
                                                                                       "da": "( 3 )"},
                   y, size=24, gap=5, name="f.")
    empty = {n: p for n, p in full.items() if n[2:] not in ("fb", "rb", "ra", "rc", "da")}
    clip.glide({**keep, **empty}, "Leave a space for each one", steps=7)
    for names, source, said in ((("f.fb", "f.rb"), "b", "− 8 goes in both places, with its sign"),
                                (("f.ra", "f.da"), "a", "3 goes in twice as well"),
                                (("f.rc",), "c", "and − 2 goes in once")):
        clip.pause(said, 500, [source])
        clip.glide({**clip.row, **{n: full[n] for n in names}}, said,
                   start=dict.fromkeys(names, clip.row[source]),
                   steps=11, hot=[source, *names])
        clip.pause(said, 1700, list(names))
    clip.pause("Why do we need the brackets?", 2300, ["f.rb"])
    clip.row["w1"] = Piece("( − 8 )² = 64", 180, 296, 24, GREEN)
    clip.row["w2"] = Piece("− ( − 8 ) = 8", 430, 296, 24, GREEN)
    clip.finish("They keep every minus safe", "", ["f.fb", "f.rb"], [["w1"], ["w2"]])
    return clip


def split(clip, keep, tops, below, answers, y, sign, says, name="", size=27):
    """The ± becomes one fraction with + and one with −, side by side."""
    row, start = dict(keep), {}
    source = {n: p for n, p in clip.row.items() if n not in keep}
    for key, x, top in zip("lr", (165, 455), tops):
        part = formula(clip, {"top": top}, {}, {"low": below}, y, x, size, key+".")
        row.update(part)
        for n, old in ((key+".top", "top"), (key+".low", "low"), (key+".ex", "ex"),
                       (key+".bar", "bar")):
            if name+old in source and not isinstance(source[name+old], Bar):
                start[n] = source[name+old]
    row["or"] = Piece("or", 292, y, 24)
    clip.glide(row, says[0], start=start, steps=13, hot=["l.top", "r.top"])
    clip.pause(says[0], 2300, ["l.top", "r.top"])
    after = {n: p for n, p in clip.row.items() if n[2:] not in ("top", "bar", "low")}
    for key, answer in zip("lr", answers):
        ex = clip.row[key+".ex"]
        ex = ex._replace(text="x " + sign, x=ex.x+10)
        after[key+".ex"] = ex
        after[key+".ans"] = clip.beside(ex, answer)._replace(size=32, colour=RUST)
    clip.pinch({key+".ans": [key+".top", key+".bar", key+".low"] for key in "lr"}, after, says[1])
    clip.pause(says[1], 1900, ["l.ans", "r.ans"])


def two_entries(hand):
    clip = Board(hand, TALL)
    clip.row = clip.line({"t1": "2x²", "t2": "− 9x", "t3": "+ 4", "eq": "=", "z": "0"}, 300, 78)
    clip.pause("a is 2, b is − 9 and c is 4", 2300, ["t2"], [["t1"], ["t3"]])
    keep, y = dict(clip.row), 170
    row = formula(clip, {"m": "−", "b": "( − 9 )", "pm": "±"},
                  {"sq": "( − 9 )²", "four": "− 4", "a": "( 2 )",
                   "c": "( 4 )"}, {"low": "2 ( 2 )"}, y)
    clip.glide({**keep, **row}, "Put them into the formula", steps=9)
    clip.pause("Put them into the formula", 2300)
    row = formula(clip, {"nine": "9", "pm": "±"}, {"e1": "81", "e2": "− 32"}, {"four_": "4"}, y)
    clip.pinch({"nine": ["m", "b"], "e1": ["sq"], "e2": ["four", "a", "c"], "four_": ["low"]},
               {**keep, **row},
               "− ( − 9 ) = 9 and 4 × 2 × 4 = 32")
    clip.pause("− ( − 9 ) = 9 and 4 × 2 × 4 = 32", 2300, ["nine", "e2"], [["e1"], ["four_"]])
    row = formula(clip, {"nine": "9", "pm": "±"}, {"in": "49"}, {"four_": "4"}, y)
    clip.pinch({"in": ["e1", "e2"]}, {**keep, **row}, "81 − 32 = 49")
    clip.pause("81 − 32 = 49", 1500, ["in"])
    row = formula(clip, {"top": "9 ± 7"}, {}, {"low": "4"}, y)
    clip.pinch({"top": ["nine", "pm", "in"], "low": ["four_"]}, {**keep, **row}, "√49 = 7")
    clip.pause("√49 = 7", 1900, ["top"])
    clip.pause("± means do it twice", 2100, ["top"])
    split(clip, {**keep, **{n: p for n, p in clip.row.items() if n in keep}}, ("9 + 7", "9 − 7"),
          "4", ("4", "0.5"), 178,
          "=", ("Once with + and once with −", "16 ÷ 4 = 4 and 2 ÷ 4 = 0.5"))
    clip.finish("One fraction, two answers", "2 × 16 − 36 + 4 = 0  and  0.5 − 4.5 + 4 = 0",
                ["l.ans", "r.ans"], y=262)
    return clip


def keep_root(hand):
    clip = Board(hand, 320)
    clip.row = clip.line({"t1": "2x²", "t2": "− 6x", "t3": "+ 1", "eq": "=", "z": "0"}, 300, 78)
    keep, y = dict(clip.row), 172
    clip.pause("What goes under the root?", 1900)
    clip.row["w"] = Piece("36 − 4 × 2 × 1 = 28", 300, 126, 26, GREEN)
    clip.pause("36 − 4 × 2 × 1 = 28", 2300, cover=[["w"]])

    def fraction(top, low):
        return {**formula(clip, dict(top), {}, {"low": low}, y+30)}
    row = fraction({"six": "6", "pm": "±", "root": "√28"}.items(), "4")
    clip.glide({**keep, **row}, "Not a square number, so keep the root", steps=8)
    clip.pause("Not a square number, so keep the root", 2300, ["root"])
    clip.row["w"] = Piece("√28 = √4 × √7 = 2√7", 300, 126, 26, GREEN)
    clip.pause("28 = 4 × 7, and 4 is a square", 2500, ["root"], [["w"]])
    row = fraction({"six": "6", "pm": "±", "two": "2", "seven": "√7"}.items(), "4")
    clip.pinch({"two": ["root"]}, {**keep, "w": clip.row["w"], **row}, "√28 = 2√7")
    clip.pause("√28 = 2√7", 1700, ["two", "seven"])
    clip.row = {k: v for k, v in clip.row.items() if k != "w"}
    clip.pause("What goes into 6, 2 and 4?", 2500, ["six", "two", "low"])
    clip.pause("Halve all three. √7 stays as it is", 2100, ["six", "two", "low"], [["seven"]])
    marks = {"c%d" % i: Slash(clip.row[n].x, clip.row[n].y, 13) for i,
             n in enumerate(("six", "two", "low"))}
    clip.glide({**clip.row, **marks}, "Halve all three. √7 stays as it is", steps=5,
               hot=["six", "two", "low"])
    row = fraction({"three": "3", "pm": "±", "seven": "√7"}.items(), "2")
    row["half"] = row.pop("low")
    clip.pinch({"three": ["six", "c0"], "half": ["low", "c2"]}, {**keep, **row},
               "6 ÷ 2 = 3 and 2 ÷ 2 = 1 and 4 ÷ 2 = 2")
    clip.pause("6 ÷ 2 = 3 and 2 ÷ 2 = 1 and 4 ÷ 2 = 2", 2300, ["three", "half"])
    clip.finish("Never halve the number inside the root", "That is about 2.82 or 0.18",
                ["three", "half"], [["seven"]], y=288)
    return clip


def zero_then_read(hand):
    clip = Board(hand, TALL)
    top = 78
    clip.row = clip.line({"t1": "3x²", "t3": "+ 1", "eq": "=", "t2": "8x"}, 300, top)
    clip.pause("Can we read off a, b and c yet?", 2500)
    clip.pause("No. We need 0 on one side", 2100, ["t2"])
    clip.step("Move 8x over",
              clip.line({"t1": "3x²", "t2": "− 8x", "t3": "+ 1", "eq": "=", "z": "0"}, 300, top),
              {"t2": CLEAR}, ["t2"], before=700, wait=1500, steps=12)
    letters(clip, (("t1", "a"), ("t2", "b"), ("t3", "c")), ("3", "− 8", "1"), 126,
            "Now read them, with their signs")
    keep, y = dict(clip.row), 206
    row = formula(clip, {"m": "−", "b_": "( − 8 )", "pm": "±"},
                  {"sq": "( − 8 )²", "four": "− 4", "a_": "( 3 )", "c_": "( 1 )"},
                  {"low": "2 ( 3 )"}, y)
    clip.glide({**keep, **row}, "Put them into the formula",
               start={"b_": keep["b"], "sq": keep["b"], "a_": keep["a"],
                                                                   "c_": keep["c"]}, steps=12)
    clip.pause("Put them into the formula", 2300)
    row = formula(clip, {"top": "8 ± √52"}, {}, {"low6": "6"}, y)
    clip.pinch({"top": ["m", "b_", "pm", "sq", "four", "a_", "c_"], "low6": ["low"]},
               {**keep, **row}, "64 − 12 = 52")
    clip.pause("64 − 12 = 52", 2100, ["top"], [["low6"]])
    clip.row["low"] = clip.row.pop("low6")
    split(clip, keep, ("8 + √52", "8 − √52"), "6", ("2.54", "0.13"), 210, "≈",
          ("Once with + and once with −", "Round only at the very end"))
    clip.finish("Get 0 on one side before you read a, b and c",
                "x = 2.5352:  3x² + 1 and 8x are both 20.28", ["l.ans", "r.ans"], y=286)
    return clip


def areas(example, make, heading, title="Watch the area", height=TALL):
    return Drawing(example, make, height, "", heading, title)


STORIES = {
    "two_numbers": areas(("x² + 14x + 24",), two_numbers, "FACTORISING", "Build a rectangle"),
    "no_middle": areas(("x² - 900",), no_middle, "FACTORISING", "Cut and turn"),
    "opposite_signs": areas(("x² - 7x - 44",), opposite_signs, "FACTORISING",
                            "Back, then forwards"),
    "arrangements": areas(("5x² + 17x + 6",), arrangements, "FACTORISING", "Try each way round"),
    "corner_gap": areas(("x² + 10x + 21",), corner_gap, "COMPLETING THE SQUARE",
                        "Fill the corner"),
    "signed_corner": areas(("x² - 12x + 41",), signed_corner, "COMPLETING THE SQUARE",
                           "Watch the corner"),
    "two_corners": areas(("2x² + 20x + 41",), two_corners, "COMPLETING THE SQUARE",
                         "Fill both corners", 360),
    "photo_frame": areas(("photograph is 13 cm by 8 cm",), photo_frame, "QUADRATIC PROBLEMS",
                         "Watch both ends"),
    "sign_slots": areas(("3x² - 8x - 2 = 0",), sign_slots, "THE QUADRATIC FORMULA",
                        "Fill in the spaces"),
    "two_entries": areas(("2x² - 9x + 4 = 0",), two_entries, "THE QUADRATIC FORMULA",
                         "One becomes two"),
    "keep_root": areas(("2x² - 6x + 1 = 0",), keep_root, "THE QUADRATIC FORMULA",
                       "Watch the root", 320),
    "zero_then_read": areas(("3x² + 1 = 8x",), zero_then_read, "THE QUADRATIC FORMULA",
                            "Move, then read"),
}
