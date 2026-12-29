"""Shape stories, where a length leaves its edge and goes into the working.

Role: clean · Part of: worksheet_studio/motion · Pure

Triangles are drawn the way the cards draw them: the right angle at the bottom
left, and the first marked angle at the bottom right. Orange is opposite and
green is adjacent. In length_top, orange is the unknown and green is known.
"""
from math import atan2, degrees, radians, sin, tan

from studio.card_ink import BLUE, FOREST, GREEN
from studio.card_kit import RUST
from .board import Arc, Bar, Board, Drawing, Piece, Stroke

# ---- Settings (editable) ---------------------------------------------
TALL = 360
THICK = 4           # Width of an edge that has been traced.


class Triangle:
    """Named edges and label places for one right-angled triangle."""

    def __init__(self, left, bottom, across, up):
        self.right, self.top = (left, bottom), (left, bottom-up)
        self.corner = (left+across, bottom)
        self.slope = degrees(atan2(up, across))
        middle = left+across/2, bottom-up/2
        # An edge runs from the end its tracing starts at.
        self.edges = {"up": (self.top, self.right), "along": (self.right, self.corner),
                      "long": (self.corner, self.top)}
        self.outside = {"up": (left-24, middle[1]), "along": (middle[0], bottom+24),
                        "long": (middle[0]+19, middle[1]-22)}
        self.inside = {"up": (left+20, middle[1]+12), "along": (middle[0]-8, bottom-20),
                       "long": (middle[0]-14, middle[1]+16)}

    def drawn(self):
        x, y = self.right
        row = {"edge_"+k: Stroke(*a, *b) for k, (a, b) in self.edges.items()}
        row.update(square1=Stroke(x, y-14, x+14, y-14), square2=Stroke(x+14, y-14, x+14, y))
        return row

    def traced(self, edge, colour):
        a, b = self.edges[edge]
        return Stroke(*a, *b, colour, THICK)

    def low(self, text="θ"):
        """The angle at the bottom right, with its name beside it."""
        x, y = self.corner
        middle = radians(self.slope/2)
        return {"arc": Arc(x, y, 38, 180+self.slope, 180),
                "angle": Piece(text, x-(66 if len(text) > 1 else 54), y-58*tan(middle), 18)}

    def high(self, text="θ"):
        """The angle at the top."""
        x, y = self.top
        return {"arc": Arc(x, y, 38, 90, self.slope),
                "angle": Piece(text, x+21, y+52, 18)}

    def label(self, edge, text, colour=FOREST, size=26, inside=False):
        x, y = (self.inside if inside else self.outside)[edge]
        return Piece(text, x, y, size, colour)


def swap_sides(hand):
    """Move the angle, and O and A change places. H does not."""
    clip = Board(hand, TALL)
    shape = Triangle(165, 300, 270, 180)
    clip.row = {**shape.drawn(), **shape.low(), "P": shape.label("up", "P"),
                "Q": shape.label("along", "Q"), "R": shape.label("long", "R")}
    clip.pause("Which side is across from θ?", 2700)

    def name(role, edge, colour, said):
        after = {**clip.row, "trace_"+role: shape.traced(edge, colour)}
        clip.glide(after, said, steps=9)
        clip.row[role] = shape.label(edge, role, colour, 20, True)
        clip.pause(said, 2000, [role] if role == "O" else [], [[role]] if role != "O" else [])

    name("O", "up", RUST, "P is across from θ, so it is opposite")
    name("A", "along", GREEN, "Q is beside θ, so it is adjacent")
    name("H", "long", FOREST, "R is across from the right angle")
    clip.pause("Now θ goes to the other corner", 1900)
    clip.pause("Which labels will change?", 2700)
    high = shape.high()
    after = {**clip.row, "angle": high["angle"], "arc_top": high["arc"]}
    del after["arc"]                    # One angle closes while the other opens.
    clip.glide(after, "Move θ to the other corner", steps=16)
    clip.pause("What is across from θ now?", 2700, faint=["O", "A"])    # Both are out of date.
    after = dict(clip.row)
    after["O"] = shape.label("along", "O", RUST, 20, True)
    after["A"] = shape.label("up", "A", GREEN, 20, True)
    del after["trace_O"], after["trace_A"]
    after.update(swap_O=shape.traced("along", RUST), swap_A=shape.traced("up", GREEN))
    clip.glide(after, "O and A swap places", {"O": 30, "A": -14}, steps=16, hot=["O"],
               cover=[["A"]])
    clip.pause("O and A swap places", 2400, ["O"], [["A"]])
    rest = [k for k in clip.row if k in ("O", "A", "swap_O", "swap_A", "arc_top", "angle")]
    clip.pause("H stays across from the right angle", 2700, cover=[["H"]], faint=rest)
    clip.pause("Move the angle. Swap O and A. Keep H.", 4300, ["O"], [["A"], ["H"]])
    return clip


def letters(clip, chosen, colours, x=458, first=112, step=58):
    """SOH, CAH and TOA in a column, with a colour for each side we have."""
    row = {}
    for i, word in enumerate(("SOH", "CAH", "TOA")):
        for j, letter in enumerate(word):
            row["%s%d" % (word, j)] = Piece(letter, x+38*(j-1), first+step*i, 30,
                                            colours.get(letter, FOREST) if j else FOREST)
    return row


def pick_ratio(hand):
    """Name the two sides we have, and only one of the three words holds both."""
    clip = Board(hand, TALL)
    shape = Triangle(88, 288, 236, 176)
    clip.row = {**shape.drawn(), **shape.low(), "p": shape.label("up", "p"),
                "q": shape.label("along", "q")}
    clip.pause("Which two sides have you got?", 2700)
    for role, edge, colour, said in (("O", "up", RUST, "p is across from θ, so it is opposite"),
                                     ("A", "along", GREEN, "q is beside θ, so it is adjacent")):
        clip.glide({**clip.row, "trace_"+role: shape.traced(edge, colour)}, said, steps=9)
        clip.row[role] = shape.label(edge, role, colour, 20, True)
        clip.pause(said, 2000, [role] if role == "O" else [], [["A"]] if role == "A" else [])
    clip.row.update(letters(clip, "TOA", {"O": RUST, "A": GREEN}))
    clip.pause("Which one has O and A?", 3000)
    others = [w+str(j) for w in ("SOH", "CAH") for j in range(3)]
    clip.pause("TOA has them both", 2200, cover=[["TOA0", "TOA1", "TOA2"]], faint=others)

    # T O A opens into the ratio, then each letter is replaced from the triangle.
    kept = {k: v for k, v in clip.row.items() if k[:3] not in ("SOH", "CAH", "TOA")}
    line = 176
    ratio = {"tan": Piece("tan θ", 420, line), "eq": Piece("=", 484, line),
             "bar": Bar(536, line, 26), "top": Piece("O", 536, line-27, 32, RUST),
             "bottom": Piece("A", 536, line+27, 32, GREEN)}
    clip.glide({**kept, **ratio}, "T is for tan, then O over A",
               start={"tan": clip.row["TOA0"], "top": clip.row["TOA1"],
                      "bottom": clip.row["TOA2"]}, steps=13)
    clip.pause("T is for tan, then O over A", 2300)
    for slot, side, colour, said in (("top", "p", RUST, "O is p"), ("bottom", "q", GREEN, "A is q")):
        place = clip.row[slot]
        after = {k: v for k, v in clip.row.items() if k != slot}
        after["in_"+slot] = place._replace(text=side)
        warm = [side, "in_"+slot] if slot == "top" else []
        cool = [["q"], ["in_bottom"]] if slot == "bottom" else []
        clip.glide(after, said, {"in_"+slot: 26 if slot == "top" else -44},
                   {"in_"+slot: clip.row[side]}, 13, warm, cool)
        clip.pause(said, 1500, warm, cool)
    clip.pause("The hypotenuse isn't needed", 4300, ["in_top"], [["in_bottom"]])
    return clip


def length_top(hand):
    """The 19 leaves the triangle, goes underneath x, then moves up."""
    clip = Board(hand, TALL)
    across = 226
    shape = Triangle(84, 286, across, across*tan(radians(37)))
    clip.row = {**shape.drawn(), **shape.low("37°"), "x": shape.label("up", "x"),
                "known": shape.label("long", "19")}
    clip.pause("Which two sides have you got?", 2600)
    for role, edge, colour, said in (("O", "up", RUST, "x is opposite"),
                                     ("H", "long", GREEN, "19 is the hypotenuse")):
        clip.glide({**clip.row, "trace_"+role: shape.traced(edge, colour)}, said, steps=9)
        clip.row[role] = shape.label(edge, role, colour, 20, True)
        clip.pause(said, 1500, [role] if role == "O" else [], [["H"]] if role == "H" else [])
    line = 176
    word = {"S": Piece("S", 440, 92, 30), "Oh": Piece("O", 478, 92, 30, RUST),
            "Ha": Piece("H", 516, 92, 30, GREEN)}
    kept = dict(clip.row)
    clip.row.update(word)
    clip.pause("O and H, so use SOH", 2000)
    ratio = {"sine": Piece("sin 37°", 410, line, 28), "eq": Piece("=", 484, line),
             "bar": Bar(536, line, 26)}
    slots = {"top": Piece("O", 536, line-27, 32, RUST), "bottom": Piece("H", 536, line+27, 32, GREEN)}
    clip.glide({**kept, **word, **ratio, **slots}, "S is for sin, then O over H",
               start={"sine": word["S"], "top": word["Oh"], "bottom": word["Ha"]})
    clip.pause("S is for sin, then O over H", 1900)
    for slot, name, source, text, said, lift in (
            ("top", "unknown", "x", "x", "x goes in for O", 26),
            ("bottom", "nineteen", "known", "19", "19 goes in for H", -62)):
        after = {k: v for k, v in clip.row.items() if k != slot}
        after[name] = slots[slot]._replace(text=text)
        warm = [source, name] if slot == "top" else []
        cool = [[source], [name]] if slot == "bottom" else []
        clip.glide(after, said, {name: lift}, {name: kept[source]}, 12, warm, cool)
        clip.pause(said, 1200, warm, cool)
    clip.pause("What is underneath x?", 2600, ["nineteen"])
    # The 19 crosses the equals sign and multiplies.
    up = {**kept, **word, "eq": Piece("=", 502, line), "unknown": Piece("x", 538, line, 32, RUST),
          "sine": Piece("sin 37°", 435, line, 28), "times": Piece("×", 371, line, 26),
          "nineteen": Piece("19", 338, line, 32, GREEN)}
    clip.glide(up, "Move 19 up. It multiplies.", {"nineteen": -52}, hot=["nineteen"], steps=14)
    clip.pause("Move 19 up. It multiplies.", 2200, ["nineteen"])
    clip.row["answer"] = Piece("x = 11.4", 450, line+58, 32, RUST)
    clip.row["places"] = Piece("to 1 d.p.", 450, line+98, 20)
    clip.pause("Work it out in degrees", 2200, ["answer"])
    after = {k: v for k, v in clip.row.items() if k != "x"}
    after["back"] = shape.label("up", "11.4", RUST, 24)._replace(x=48)
    clip.glide(after, "Put it back on the triangle", start={"back": clip.row["answer"]},
               steps=13, hot=["back"])
    clip.pause("Is it shorter than the hypotenuse?", 4300, ["back"], [["known"]])
    return clip


def equal_edges(hand):
    """One expression for each perimeter, then an equals sign between them."""
    clip = Board(hand, 340)
    middle, line, below = 131, 214, 268
    row, traces, words = {}, {}, {}
    for name, x, wide, high, texts, colour in (
            ("a", 158, 148, 70, ("2x", "− 1", "9"), GREEN),
            ("b", 430, 125, 94, ("x", "+ 6", "12"), RUST)):
        l, r, t, b = x-wide/2, x+wide/2, middle-high/2, middle+high/2
        corners = [(l, t), (r, t), (r, b), (l, b)]
        for i in range(4):
            edge = Stroke(*corners[i], *corners[(i+1) % 4])
            row["edge%s%d" % (name, i)] = edge
            traces["trace%s%d" % (name, i)] = edge._replace(colour=colour, width=THICK)
        label = clip.line({name+"x": texts[0], name+"n": texts[1]}, x, t-19, 8, size=24)
        label[name+"h"] = Piece(texts[2], r+20, middle, 24)
        row.update({k: p._replace(colour=colour) for k, p in label.items()})
        words[name] = clip.line({"two": "2", "open": "(", "x": texts[0], "n": texts[1],
                                 "h": "+ "+texts[2], "shut": ")"}, x, line, 8, size=28)
        words[name] = {name+"_"+k: p._replace(colour=colour) for k, p in words[name].items()}
    clip.row = row
    clip.pause("How far is it around each one?", 2700)
    after = dict(row)
    for name, said in (("a", "Go along, then down"), ("b", "Do the same on the other one")):
        after = dict(after)
        after.update({"trace%s%d" % (name, i): traces["trace%s%d" % (name, i)] for i in (0, 1)})
        after.update({name+"_"+k: words[name][name+"_"+k] for k in ("x", "n", "h")})
        clip.glide(after, said, start={name+"_"+k: row[name+k] for k in ("x", "n", "h")})
        clip.pause(said, 1500)
    clip.pause("What about the other two sides?", 2400)
    after = {**after, **traces, **words["a"], **words["b"]}
    clip.glide(after, "They are the same, so double it")
    clip.pause("They are the same, so double it", 2300,
               ["b_two"], [["a_two"]])

    def write(name, texts, x):
        made = clip.line({name+"_"+k: v for k, v in texts.items()}, x, line, 9, size=28)
        return {k: p._replace(colour=GREEN if name == "a" else RUST) for k, p in made.items()}

    figure = {k: v for k, v in after.items() if "_" not in k}
    inner = {**write("a", {"two": "2", "open": "(", "x": "2x", "s": "+ 8", "shut": ")"}, 158),
             **write("b", {"two": "2", "open": "(", "x": "x", "s": "+ 18", "shut": ")"}, 430)}
    clip.pinch({"a_s": ["a_n", "a_h"], "b_s": ["b_n", "b_h"]}, {**figure, **inner},
               "− 1 + 9 = 8 and 6 + 12 = 18", green=["a_s"])
    clip.pause("− 1 + 9 = 8 and 6 + 12 = 18", 1700, ["b_s"], [["a_s"]])
    outer = {**write("a", {"t": "4x", "c": "+ 16"}, 158), **write("b", {"t": "2x", "c": "+ 36"}, 430)}
    clip.pinch({"a_t": ["a_two", "a_open", "a_x"], "a_c": ["a_s", "a_shut"],
                "b_t": ["b_two", "b_open", "b_x"], "b_c": ["b_s", "b_shut"]},
               {**figure, **outer}, "Multiply both terms by 2", green=["a_t", "a_c"])
    clip.pause("One expression for each perimeter", 2300, ["b_t", "b_c"], [["a_t", "a_c"]])
    equation = clip.equation({"a_t": "4x", "a_c": "+ 16"}, {"b_t": "2x", "b_c": "+ 36"}, 300, below)
    clip.glide({**figure, **equation}, "The perimeters are equal", steps=9)
    clip.pause("The perimeters are equal", 2300, ["eq"])
    moved = clip.equation({"a_t": "4x", "b_t": "− 2x"}, {"b_c": "36", "a_c": "− 16"}, 300, below)
    said = "Move 16 and 2x over"
    clip.pause(said, 1500, ["a_c", "b_t"])
    clip.glide({**figure, **moved}, said, {"a_c": 46, "b_t": -40}, hot=["a_c", "b_t"])
    clip.pause(said, 1700, ["a_c", "b_t"])
    clip.pinch({"left": ["a_t", "b_t"], "right": ["b_c", "a_c"]}, {**figure, **clip.equation(
               {"left": "2x"}, {"right": "20"}, 300, below)}, "Combine like terms")
    before, after = clip.under("2", "20", below)
    clip.row = {**figure, **before}
    clip.pause("Move 2 over as a division", 1500, ["factor"])
    clip.glide({**figure, **after}, "Move 2 over as a division", {"factor": -34},
               hot=["factor"], steps=9)
    clip.pause("Simplify the fraction", 1300, ["factor"])
    clip.pinch({"right": ["total", "bar", "factor"]}, {**figure, **clip.equation(
               {"x": "x"}, {"right": "10"}, 300, below)}, "20 ÷ 2 = 10")
    clip.row["check"] = Piece("2 × ( 19 + 9 ) = 56  and  2 × ( 16 + 12 ) = 56", 300, 318, 19, GREEN)
    clip.pause("Both perimeters are 56 cm", 4300, ["right"])
    return clip


STORIES = {
    "equal_edges": Drawing(("2x - 1 by 9 … x + 6 by 12",), equal_edges, 340, "",
                           "PERIMETER", "Watch the lengths", BLUE),
    "pick_ratio": Drawing(("connects p and q",), pick_ratio, TALL, "",
                          "TRIGONOMETRY", "Watch the sides", BLUE),
    "length_top": Drawing(("sin(37°) = x/19",), length_top, TALL, "",
                          "TRIGONOMETRY", "Watch the 19", BLUE),
    "swap_sides": Drawing(("Label P, Q and R",), swap_sides, TALL, "",
                          "TRIGONOMETRY", "Watch the angle", BLUE),
}
