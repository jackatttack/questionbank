"""Standard form told with digits that slide, blocks of ten and lengths to scale.

Role: clean · Part of: worksheet_studio/motion · Pure

The number in front is green and the power of ten is orange, as on the cards.
The point never moves. The digits do, one column for each multiplication by 10.
"""
from studio.card_ink import BLUE, FOREST, GREEN
from studio.card_kit import MINT, PEACH, RUST
from .board import Bar, Board, Box, Dot, Drawing, Piece, Stroke, between
from .chart import Axes, begin
from .number_line import NumberLine
from .places import Places, ten
from .solid import block, face
from .strip import go, without, write

# ---- Settings (editable) ---------------------------------------------
PARTS = 34              # Size of the two parts of a number in standard form


def parts(clip, front, power, y, names=("f", "p"), x=300, size=PARTS):
    """7.06 × 10⁶, with the number in front green and the power orange."""
    row = clip.line({names[0]: front, names[0]+"x": "×", names[1]: power}, x, y, size=size)
    row[names[0]] = row[names[0]]._replace(colour=GREEN)
    row[names[1]] = row[names[1]]._replace(colour=RUST)
    return row


# ---- Writing them ----------------------------------------------------------
def columns(hand):
    """Multiplying by 10 moves every digit one column. The point stays."""
    clip = begin(hand)
    places = Places(3, -2, 150)
    clip.row = {**places.frame(), **places.digits("d", "638", 0, GREEN, 3),
                **write("sum", "6.38 × 100", 250, FOREST, 34)}
    clip.pause("Work out 6.38 × 100", 2300)
    clip.pause("× 100 is × 10, then × 10 again", 2300)
    go(clip, "What does × 10 do to the 6?", {}, wait=2000, steps=2, hot=["d0"])
    go(clip, "6 ones become 6 tens. Every digit moves", places.digits("d", "638", 1, GREEN, 3),
       wait=2200, steps=13)
    clip.pause("The point didn't move", 1900)
    go(clip, "× 10 again. 6 tens become 6 hundreds", places.digits("d", "638", 2, GREEN, 3),
       wait=2300, steps=13)
    clip.pause("Now the number is 638", 1800, ["d0", "d1", "d2"])
    clip.row.update(write("sum", "6.38 × 100 = 638", 250, RUST, 34))
    clip.finish("Two places to the left", "638 ÷ 100 = 6.38", ["sum"], y=300)
    return clip


def whole_count(hand):
    """Slide the digits until there is one in front of the point, and count."""
    clip = begin(hand)
    places = Places(6, -2, 135)
    clip.row = {**places.frame(), **places.digits("d", "7060000", 6, GREEN, 3)}
    clip.pause("Write 7060000 in standard form", 2300)
    clip.pause("We want one digit in front of the point", 2300)
    go(clip, "So the 7 has to go in the ones", places.lit([0], tint=PEACH), wait=2100, steps=4,
       hot=["d0"])
    for step in range(1, 7):
        go(clip, "Slide the digits. Count the moves", {
            **places.digits("d", "7060000", 6-step, GREEN, 3), "n": Piece(str(step), 300, 215, 40,
                                                                        RUST)},
           ["d%d" % i for i in range(3, 7) if 6-step-i < 0], wait=420, steps=6 if step > 1 else 9)
    clip.pause("6 moves, so we divided by 10 six times", 2400, ["n"])
    clip.pause("What puts it back?", 1900)
    go(clip, "Multiply by 10 six times", parts(clip, "7.06", ten(6), 280), ["n"], wait=2400,
       steps=7, hot=["p"])
    clip.finish("7060000 = 7.06 × 10⁶", "7 digits, then take away one: 7 − 1 = 6", ["p"],
                cover=[["f"]], y=324)
    return clip


def zero_count(hand):
    """The digits of a small number slide the other way, so the power is negative."""
    clip = begin(hand)
    places = Places(1, -6, 135)
    clip.row = {**places.frame(), **places.zeros("z", -4),
                **places.digits("d", "706", -4, GREEN, 3)}
    clip.pause("Write 0.000706 in standard form", 2300)
    go(clip, "The 7 has to go in the ones", places.lit([0], tint=PEACH), wait=2100, steps=4,
       hot=["d0"])
    for step in range(1, 5):
        go(clip, "Slide the digits. Count the moves", {
            **places.digits("d", "706", step-4, GREEN, 3), "n": Piece(str(step), 300, 215, 40,
                                                                      RUST)},
           ["z%d" % (step-4)], wait=600, steps=7 if step > 1 else 9)
    clip.pause("4 moves to the left", 1900, ["n"])
    clip.pause("We multiplied by 10 four times", 2200)
    clip.pause("How do you undo that?", 1900)
    go(clip, "Divide by 10 four times. That's 10⁻⁴", parts(clip, "7.06", ten(-4), 280), ["n"],
       wait=2600, steps=7, hot=["p"])
    clip.finish("0.000706 = 7.06 × 10⁻⁴", "There are 4 zeros before the 7", ["p"], cover=[["f"]],
                y=324)
    return clip


def trade(hand):
    """Two ways to write one number. Work both out, and they land in the same place."""
    clip = begin(hand, 400)
    one, two = Places(1, -5, 118, 190, 590, 46), Places(1, -5, 206, 190, 590, 46)
    first = {**parts(clip, "83", ten(-5), 118, ("a", "ap"), 90, 28)}
    second = {**parts(clip, "8.3", ten(-4), 206, ("b", "bp"), 90, 28)}
    clip.row = {**one.frame("p"), **two.frame("q", False), **one.digits("s", "83", 1, GREEN, 2),
                **two.digits("t", "83", 0, GREEN, 2), **first, **second}
    clip.pause("Are these two numbers equal?", 2600)
    clip.pause("83 is ten times as big as 8.3", 2200, ["s0", "s1"], [["t0", "t1"]])
    go(clip, "10⁻⁵ moves the digits 5 places", {**one.digits("s", "83", -4, GREEN, 2), **{
        "z%d" % p: Piece("0", one.x(p), one.y, 34) for p in range(0, -4,
                                                                  -1)}}, wait=1900, steps=14,
       hot=["ap"])
    go(clip, "10⁻⁴ moves them only 4 places", {**two.digits("t", "83", -4, GREEN, 2), **{
        "y%d" % p: Piece("0", two.x(p), two.y, 34) for p in range(0, -4,
                                                                  -1)}}, wait=2000, steps=14,
       hot=["bp"])
    clip.pause("They land in the same place. Both are 0.00083", 2500)
    row = parts(clip, "83", ten(-5), 278, ("e", "ep"), 300, 32)
    go(clip, "Now change one into the other", row, wait=1500, steps=5)
    after = parts(clip, "8.3", ten(-4), 352, ("g", "gp"), 300, 32)
    after = {k: v._replace(x=row["e"+k[1:]].x) for k, v in after.items()}
    down = {"l1": Stroke(row["e"].x, 298, after["g"].x, 330, GREEN, 3), "l2": Stroke(
        row["ep"].x, 298, after["gp"].x, 330, RUST, 3), "w1": Piece("÷ 10", row["e"].x-46, 314, 21,
                                                                  GREEN), "w2": Piece(
            "× 10", row["ep"].x+48, 314, 21, RUST)}
    go(clip, "Make one smaller, and the other bigger", {**down, **after}, wait=2500, steps=9)
    clip.pause("÷ 10 and × 10 undo each other", 2100)
    clip.finish("8.3 × 10⁻⁴ is in standard form. 83 is too big", "", ["gp"], [["g"]])
    return clip


def zoom(hand):
    """Both numbers are close to zero, so get closer and look again."""
    clip = begin(hand)
    left, right, y = 60, 540, 175

    def view(end):
        """The line from 0 to end, with the two numbers on it."""
        def x(v):
            return left+(right-left)*v/end
        row = {"line": Stroke(left-20, y, right+20, y, FOREST, 3)}
        for i in range(0, 11):
            v = i*.0001
            if x(v) <= right+8:
                row["m%d" % i] = Stroke(x(v), y-8, x(v), y+8)
        row["zero"] = Piece("0", left, y+26, 19)
        row["one"] = Piece("0.0001", x(.0001), y+26, 19) if end < .0006 else None
        row["two"] = Piece("0.0002", x(.0002), y+26, 19) if end < .00035 else None
        row["end"] = Piece("0.001", right, y+26, 19) if end > .00099 else None
        row["a"] = Dot(x(.000087), y, GREEN, 16, 16)
        row["b"] = Dot(x(.00013), y, RUST, 16, 16)
        return row
    names = {"ta": Piece("8.7 × 10⁻⁵", 190, 100, 27, GREEN),
             "tb": Piece("1.3 × 10⁻⁴", 410, 100, 27,
                                                                        RUST)}
    clip.row = {**{k: v for k, v in view(.001).items() if v}, **names}
    clip.pause("Which one is greater?", 2500)
    clip.pause("8.7 is bigger than 1.3. But look at the powers", 2600)
    clip.pause("Both are very close to 0. Let's zoom in", 2200)
    clip.drive(lambda t: view(.001*.2**t), "Zoom in near 0", 22, wait=1300)
    go(clip, "Now you can see the gap", {
        "ta": names["ta"]._replace(x=clip.row["a"].x-52, y=128), "tb": names["tb"]._replace(
            x=clip.row["b"].x+36, y=128)}, wait=2200, steps=8)
    go(clip, "10⁻⁴ is ten times as big as 10⁻⁵",
       write("c", "1.3 × 10⁻⁴ = 13 × 10⁻⁵", 245, RUST, 27),
       wait=2600, steps=5)
    go(clip, "Now compare 13 with 8.7", write("d", "0.00013 > 0.000087", 290, FOREST, 27),
       wait=2300,
       steps=5)
    clip.finish("1.3 × 10⁻⁴ is greater", "Check the power first", ["tb"], y=328)
    return clip


# ---- Calculating -------------------------------------------------------------
def ordinary(hand):
    """Write both out in full, so that hundreds of thousands go under each other."""
    clip = begin(hand)
    one, two, three = (Places(5, 0, y, 170, 560, 46) for y in (118, 176, 250))
    clip.row = {**one.frame("p"), **two.frame("q", False), "ta": Piece(
        "5.4 × 10⁵", 92, 118, 25, GREEN), "tb": Piece("2.7 × 10⁴", 92, 176, 25, RUST)}
    clip.pause("Add these two numbers", 2200)
    clip.pause("Is it just 5.4 + 2.7?", 2200)
    go(clip, "Write out 5.4 × 10⁵", one.digits("a", "540000", 5, GREEN, 2), start={
        "a%d" % i: clip.row["ta"] for i in range(6)}, wait=2000, steps=10)
    go(clip, "Write out 2.7 × 10⁴. It starts one column later",
       two.digits("b", "27000", 4, RUST, 2),
       start={"b%d" % i: clip.row["tb"] for i in range(5)}, wait=2400, steps=10)
    clip.pause("So 5 and 2 can't be added", 2300, ["b0"], [["a0"]])
    clip.pause("4 and 2 are both ten thousands", 2200, ["b0"], [["a1"]])
    clip.row["rule"] = Stroke(176, 210, 554, 210, FOREST, 3)
    total = three.digits("c", "567000", 5, FOREST, 3)
    go(clip, "Add each column", total, start={"c%d" % i: clip.row["a%d" % i] for i in range(6)},
       wait=2200, steps=11)
    go(clip, "Then put it in standard form", parts(clip, "5.67", ten(5), 306), wait=2300, steps=5,
       hot=["p"])
    clip.finish("The answer is 5.67 × 10⁵", "", ["p"], [["f"]])
    return clip


def match_power(hand):
    """Ten of the small blocks make one large one, so 2.7 of them is 0.27."""
    clip = begin(hand)
    left, unit, y, low, high = 32, 92, 112, 222, 56

    def big(count):
        row = {}
        for i in range(int(count+.999)):
            size = min(1, count-i)
            row["b%d" % i] = Box(left+unit*(i+size/2), y, unit*size, high, MINT)
        return row

    def small(count, x, height, name="s"):
        row, wide = {}, unit/10
        for i in range(int(count+.999)):
            size = min(1, count-i)
            row["%s%d" % (name, i)] = Box(x+wide*(i+size/2), height, wide*size, high, PEACH)
        return row
    clip.row = {**big(5.4), "tb": Piece("5.4 × 10⁵", 120, 164, 25, GREEN), **small(2.7, left, low),
                "ts": Piece("2.7 × 10⁴", 120, 274, 25, RUST)}
    for i in range(5):
        clip.row["n%d" % i] = Piece(ten(5), left+unit*(i+.5), y, 22, GREEN)
    clip.pause("Add these two numbers", 2300)
    clip.pause("Is it 5.4 + 2.7? The blocks aren't the same size", 2600)
    ruler = small(10, left, low, "r")
    ruler = {k: v._replace(colour=PEACH) for k, v in ruler.items()}
    go(clip, "How many 10⁴ blocks make a 10⁵ block?", ruler, ["ts"], wait=1900, steps=6)
    go(clip, "10 of them do", {"tr": Piece("10 × 10⁴ = 10⁵", 230, low, 25, RUST)}, wait=2300,
       steps=4)
    clip.row = without(clip.row, "r*", "tr")
    go(clip, "So 2.7 small ones is 0.27 of a big one",
       {"ts": Piece("0.27 × 10⁵", 120, 274, 25, RUST)},
       wait=2700, steps=6, hot=["ts"])
    go(clip, "Now they're the same kind. Put them together", small(2.7, left+unit*5.4, y),
       wait=2000,
       steps=13)
    clip.row = without(clip.row, "tb", "ts")
    go(clip, "Add the numbers in front", {"sum": Piece("(5.4 + 0.27) × 10⁵", 300, 200, 30)},
       wait=2400,
       steps=5)
    go(clip, "5.4 + 0.27 = 5.67", parts(clip, "5.67", ten(5), 254), wait=2300, steps=5, hot=["p"])
    clip.finish("The answer is 5.67 × 10⁵", "540000 + 27000 = 567000", ["p"], [["f"]], y=304)
    return clip


def regroup(hand):
    """Everything is multiplied, so the order can change."""
    clip = Board(hand)
    order = {"b1": "(", "six": "6", "x1": "×", "t4": ten(4), "b2": ")", "x2": "×", "b3": "(",
             "eight": "8", "x3": "×", "t3": ten(3), "b4": ")"}

    def dress(row):
        for name, colour in (("six", GREEN), ("eight", GREEN), ("t4", RUST), ("t3", RUST)):
            if name in row:
                row[name] = row[name]._replace(colour=colour)
        return row
    y = 130
    clip.row = dress(clip.line(order, 300, y, 9))
    clip.pause("Which parts go together?", 2400)
    clip.pause("It's all multiplying, so you can change the order", 2600)
    plain = dress(clip.line({k: v for k, v in order.items() if v not in "()"}, 300, y, 13))
    clip.glide(plain, "Take off the brackets", steps=6)
    after = dress(clip.line({"six": "6", "x1": "×", "eight": "8", "x2": "×", "t4": ten(4),
                             "x3": "×",
                             "t3": ten(3)}, 300, y, 13))
    clip.step("Bring the 8 next to the 6", after, {"eight": 48, "t4": -48}, ["eight"], wait=1800,
              steps=13)
    clip.pause("Numbers together. Powers of ten together", 2300, ["t4", "x3", "t3"], [["six", "x1",
                                                                                    "eight"]])
    row = dress(clip.line({"six": "48", "x2": "×", "t4": ten(4), "x3": "×", "t3": ten(3)}, 300, y))
    clip.close(["six", "x1", "eight"], "f", {**without(row, "six"), "f": row["six"]}, "6 × 8 = 48")
    clip.close(["t4", "x3", "t3"], "p", {"f": clip.row["f"], "x2": clip.row["x2"], "p": Piece(
        ten(7), clip.row["x2"].x+46, y, PARTS, RUST)}, "Add the powers: 4 + 3 = 7", 2200)
    clip.pause("Is that standard form?", 2000)
    clip.pause("No. 48 is too big to go in front", 2300, ["f"])
    f, p = clip.row["f"], clip.row["p"]
    down = {"l1": Stroke(f.x, y+24, f.x, y+62, GREEN, 3),
            "l2": Stroke(p.x, y+24, p.x, y+62, RUST, 3),
            "w1": Piece("÷ 10", f.x-44, y+43, 21, GREEN), "w2": Piece("× 10", p.x+46, y+43, 21,
                                                                      RUST),
            "g": Piece("4.8", f.x, y+90, PARTS, GREEN), "gx": Piece("×", clip.row["x2"].x, y+90,
                                                                    PARTS),
            "gp": Piece(ten(8), p.x, y+90, PARTS, RUST)}
    go(clip, "Make one smaller, and the other bigger", down, wait=2600, steps=8)
    clip.finish("The answer is 4.8 × 10⁸", "60000 × 8000 = 480000000", ["gp"], [["g"]])
    return clip


def whole_index(hand):
    """Taking away a negative power is a move up the number line."""
    clip = begin(hand)
    y = 108

    def fraction(top, bottom, x, half):
        return {**top, **bottom, "bar%d" % x: Bar(x, y, half)}
    one = parts(clip, "9.6", ten(-4), y-24, ("a", "ap"), 300, 30)
    two = parts(clip, "3", ten(-7), y+24, ("b", "bp"), 300, 30)
    clip.row = {**one, **two, "bar": Bar(300, y, 82)}
    clip.pause("Split it into two divisions", 2300)
    after = {"a": one["a"]._replace(x=200), "b": two["b"]._replace(x=200),
             "ap": one["ap"]._replace(
        x=380), "bp": two["bp"]._replace(x=380), "bar": Bar(200, y, 32), "bar2": Bar(380, y, 42),
        "x": Piece("×", 288, y, 32)}
    clip.glide(after, "Split it into two divisions", start={"bar2": Bar(300, y, 82)}, steps=12)
    clip.pause("Numbers on one side, powers on the other", 2100)
    go(clip, "9.6 ÷ 3 = 3.2", {"f": Piece("3.2", 200, y, PARTS, GREEN)}, ["a", "b", "bar"],
       wait=1900,
       steps=7, hot=["f"])
    clip.pause("To divide powers, subtract them", 2100, ["ap", "bp"])
    go(clip, "Take away the whole of −7", write("s", "− 4 − (− 7)", 180, RUST, 31), wait=2400,
       steps=5,
       hot=["s"])
    line = NumberLine("n", -8, 4, 262)
    start = {"n": Dot(line.x(-4), 262, RUST, 17, 17)}
    go(clip, "Start at −4", {**line.pieces(), **start}, wait=1500, steps=6)
    clip.pause("Taking away −7 is the same as adding 7", 2300)
    for i in range(1, 8):
        clip.row["h%d" % i] = Stroke(line.x(-5+i), 244, line.x(-4+i), 244, RUST, 4)
        clip.row["n"] = Dot(line.x(-4+i), 262, RUST, 17, 17)
        clip.pause("Go up 7", 300 if i < 7 else 1100)
    clip.row = without(clip.row, "ap", "bp", "bar2")
    clip.row["p"] = Piece(ten(3), 380, y, PARTS, RUST)
    clip.row["s"] = clip.row["s"]._replace(text="− 4 − (− 7) = 3")
    clip.pause("So the power is 3", 2300, ["p"])
    clip.finish("The answer is 3.2 × 10³", "3.2 × 3 = 9.6 and 3 + (− 7) = − 4", ["p"], [["f"]],
                y=322)
    return clip


# ---- Using them ------------------------------------------------------------------
def pulse(hand):
    """The time is for both ways. Halfway through it, the pulse is at the target."""
    clip = begin(hand)
    near, far, y = 80, 520, 150
    clip.row = {"r": Stroke(near-14, 96, near-14, 204, FOREST, 4),
                "t": Stroke(far+14, 96, far+14, 204,
                                                                             FOREST, 4),
                "tr": Piece("Radar", near-10, 78, 20), "tt": Piece("Target", far+6, 78, 20),
                "dot": Dot(near, y, RUST, 18, 18), "time": Piece("0.0 seconds", 300, 230, 27)}
    clip.pause("The pulse comes back after 4.8 seconds", 2500)
    clip.pause("It travels at 3 × 10⁵ km per second", 2200)
    clip.pause("How far away is the target?", 2000)

    def out(t):
        return {"go": Stroke(near, y-14, between(near, far, t), y-14, GREEN, 4), "dot": Dot(
            between(near, far, t), y, RUST, 18, 18), "time": Piece("%.1f seconds" % (2.4*t), 300,
                                                                   230,
                                                                 27)}

    def home(t):
        return {"come": Stroke(far, y+16, between(far, near, t), y+16, RUST, 4), "dot": Dot(
            between(far, near, t), y, RUST, 18, 18), "time": Piece("%.1f seconds" % (
                2.4+2.4*t), 300, 230, 27)}
    clip.drive(out, "It goes out", 18, wait=1900)
    clip.drive(home, "And it comes back", 18, wait=1900)
    clip.pause("4.8 seconds is both ways", 2100, ["time"])
    go(clip, "We only want one way, so halve it",
       {"g2": Piece("2.4 seconds", 300, y-32, 21, GREEN),
       "c2": Piece("2.4 seconds", 300, y+36, 21, RUST)}, ["time", "dot"], wait=2400, steps=5)
    go(clip, "Distance = speed × time", write("a", "3 × 10⁵ × 2.4", 246, FOREST, 29), wait=2300,
       steps=5)
    go(clip, "3 × 2.4 = 7.2", write("b", "7.2 × 10⁵ km", 292, RUST, 32), wait=2200, steps=5,
       hot=["b"])
    clip.finish("The target is 7.2 × 10⁵ km away", "That's 720000 km", ["b"], y=330)
    return clip


def same_unit(hand):
    """Compare lengths in one unit, or the numbers mean nothing."""
    clip = begin(hand)
    left, y = 60, 100
    clip.row = {"cell": Box(left+3, y, 6, 26, PEACH), "tc": Piece("Cell: 6 µm", 160, y, 24, RUST),
                "not": Piece("not to scale", 480, y, 17)}
    clip.pause("A cell is 6 µm long", 2000)

    def grow(t):
        wide = between(6, 480, t)
        return {"image": Box(left+wide/2, 160, wide, 42, MINT)}
    clip.drive(grow, "The microscope makes it look 4.8 cm long", 15)
    go(clip, "How many times as long is that?",
       {"ti": Piece("Image: 4.8 cm", 300, 160, 24, GREEN)},
       wait=2400, steps=5)
    clip.pause("Is it 4.8 ÷ 6? The units are different", 2500, ["tc", "ti"])
    go(clip,
       "Change them both to metres", {"ti": Piece("Image: 4.8 × 10⁻² m", 300, 160, 24, GREEN),
       "tc": Piece("Cell: 6 × 10⁻⁶ m", 190, y, 24, RUST)}, wait=2700, steps=6)
    top = parts(clip, "4.8", ten(-2), 226, ("a", "ap"), 120, 26)
    low = parts(clip, "6", ten(-6), 266, ("b", "bp"), 120, 26)
    go(clip, "Then divide image by actual", {**top, **low, "bar": Bar(120, 246, 72)}, wait=2300,
       steps=5)
    go(clip,
       "4.8 ÷ 6 = 0.8", {"eq": Piece("=", 218, 246, 28), "f": Piece("0.8", 266, 246, 30, GREEN)},
       wait=2100, steps=5, hot=["f"])
    go(clip, "− 2 − (− 6) = 4", {"fx": Piece("×", 308, 246, 28), "p": Piece(ten(4), 350, 246, 30,
                                                                         RUST)}, wait=2300, steps=5,
       hot=["p"])
    go(clip, "10⁴ is 10000", {"d": Piece("= 8000", 460, 246, 34, RUST)}, wait=2200, steps=5,
       hot=["d"])
    clip.finish("It's 8000 times as long", "6 µm × 8000 = 48000 µm = 4.8 cm", ["d"], y=318)
    return clip


def edge(hand):
    """The 3 and the 10⁻³ are both used once for each direction."""
    clip = begin(hand)
    unit, flat, solid = 40, (50, 216), (336, 216)
    clip.row = {**face("s", flat, 3, 3, unit, MINT), "e": Piece("3 × 10⁻³ m", 109, 236, 21)}
    clip.pause("Each side is 3 × 10⁻³ m. Find the area", 2500)
    clip.pause("Each little edge is 10⁻³ m", 2200)
    one = {"one": Box(flat[0]+unit/2, flat[1]-unit/2, unit, unit, PEACH)}
    go(clip, "So a little square is 10⁻³ × 10⁻³ = 10⁻⁶", one, wait=2700, steps=5)
    clip.row = without(clip.row, "one")
    go(clip, "There are 3 × 3 of them", {"a": Piece("9 × 10⁻⁶ m²", 109, 276, 26, GREEN)},
       wait=2300,
       steps=5, hot=["a"])
    for back in (1, 2, 3):
        clip.row = {**without(clip.row, "k*"), **block("k", solid, 3, 3, back, unit)}
        clip.pause("Now make it a cube", 500 if back < 3 else 1700)
    clip.pause("3 × 3 × 3 = 27 little cubes", 2300)
    clip.pause("Each one is 10⁻³ × 10⁻³ × 10⁻³ = 10⁻⁹", 2700)
    go(clip, "So the volume is 27 × 10⁻⁹", {"v": Piece("27 × 10⁻⁹ m³", 420, 252, 26, RUST)},
       wait=2200,
       steps=5, hot=["v"])
    clip.pause("27 is too big to go in front", 2100, ["v"])
    go(clip, "Make one smaller, and the other bigger", {"w": Piece("2.7 × 10⁻⁸ m³", 420, 292, 28,
                                                                RUST)}, wait=2500, steps=6, hot=["w"])
    clip.finish("Two directions for area. Three for volume", "27 ÷ 10 = 2.7", ["a", "w"], y=326)
    return clip


def interval(hand):
    """Try numbers on each side until one rounds to something else."""
    clip = begin(hand)
    y, scale = 160, Axes(60, 100, 540, 160, 6.7, 6.9, 0, 1)

    def x(v):
        return scale.at(v, 0)[0]
    line = {"line": Stroke(40, y, 560, y, FOREST, 3)}
    for i, v in enumerate((6.7, 6.8, 6.9)):
        line.update({"m%d" % i: Stroke(x(v), y-11, x(v), y+11),
                     "n%d" % i: Piece(str(v), x(v), y+30, 23)})
    clip.row = {**line, "say": Piece("Every number here is × 10⁻³ m", 300, 76, 19)}
    clip.pause("L is 6.8 × 10⁻³, to 2 significant figures", 2700)
    clip.pause("Which numbers round to 6.8?", 2100)
    tries = (6.81, 1), (6.83, 1), (6.84, 1), (6.86, 0), (6.79, 1), (6.77, 1), (6.76, 1), (6.74, 0)
    for v, inside in tries:
        clip.row["t%g" % v] = Dot(x(v), y, GREEN if inside else RUST, 13, 13)
        clip.row["now"] = Piece("%g rounds to %s" % (v, "6.8" if inside else "6.9" if v > 6.8 else
                                                      "6.7"), 300, 240, 26, GREEN if inside else RUST)
        clip.pause("Try some", 950 if v in (6.81, 6.86, 6.74) else 700)
    clip.row = without(clip.row, "now")
    half = {"h1": Stroke(x(6.75), y-22, x(6.75), y+12, GREEN, 3),
            "h2": Stroke(x(6.85), y-22, x(6.85),
            y+12, RUST, 3), "a": Piece("6.75", x(6.75), y+30, 23, GREEN), "b": Piece(
                "6.85", x(6.85), y+30, 23, RUST)}
    go(clip, "It changes halfway to the next mark", half, wait=2300, steps=6)
    ends = {"o1": Dot(x(6.75), y, GREEN, 20, 20), "o2": Dot(x(6.85), y, RUST, 20, 20, True)}
    clip.row = without(clip.row, "t*")
    go(clip, "6.75 rounds up to 6.8, so it's included", {"o1": ends["o1"], "span": Stroke(
        x(6.75), y, x(6.85), y, GREEN, 6)}, wait=2500, steps=7, hot=["a"])
    go(clip, "6.85 rounds up to 6.9, so it isn't", {"o2": ends["o2"]}, wait=2500, steps=4,
       hot=["b"])
    go(clip,
       "Put × 10⁻³ back on both ends", write("d", "6.75 × 10⁻³ ≤ L < 6.85 × 10⁻³", 262, RUST, 27),
       wait=2600, steps=6, hot=["d"])
    clip.finish("That's the error interval", "0.05 × 10⁻³ each side", ["d"], y=312)
    return clip


def form(example, make, title, height=345):
    return Drawing(example, make, height, "", "STANDARD FORM", title, BLUE)


ADDING = "5.4 × 10⁵ + 2.7 × 10⁴", "2.7 × 10⁴ + 5.4 × 10⁵"
STORIES = {
    "whole_count": form(("7060000", "7.06 × 10⁶"), whole_count, "Slide the digits"),
    "columns": form(("6.38 × 100", "6.38 × 10²", "6.38 × □ = 638", "Use 6.38 to",
                     "6.38,  63.8,  638", "638 ÷ 100"), columns, "The digits move"),
    "zero_count": form(("0.000706", "7.06 × 10⁻⁴"), zero_count, "Slide them the other way"),
    "trade": form(("83 × 10⁻⁵", "8.3 × 10⁻⁴ = …", "0.00083"), trade, "See where they land", 400),
    "zoom": form(("8.7 × 10⁻⁵  □  1.3 × 10⁻⁴", "1.3 × 10⁻⁴  □  8.7 × 10⁻⁵"), zoom, "Get closer"),
    "ordinary": form(ADDING, ordinary, "Line up the columns"),
    "regroup": form(("(6 × 10⁴) × (8 × 10³)", "(8 × 10³) × (6 × 10⁴)"), regroup,
                    "Put them in groups", 300),
    "whole_index": form(("(9.6 × 10⁻⁴)/(3 × 10⁻⁷)", "(9.6 × 10⁻⁴) ÷ (3 × 10⁻⁷)"), whole_index,
                        "Go up the line"),
    "match_power": form(ADDING, match_power, "Make the blocks match"),
    "pulse": form(("returns after 4.8 seconds",), pulse, "There and back"),
    "same_unit": form(("6 µm cell appears 4.8 cm long",), same_unit, "Use the same unit"),
    "edge": form(("sides of 3 × 10⁻³ m", "edges of 3 × 10⁻³ m"), edge, "Once for each direction"),
    "interval": form(("bound … 6.8 × 10⁻³ m", "is 6.8 × 10⁻³ m … error interval"), interval,
                     "Try some numbers"),
}
