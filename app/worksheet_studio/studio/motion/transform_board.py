"""Transformations, where the shape makes the real journey.

Role: clean · Part of: worksheet_studio/motion · Pure

A reflection folds over its line, a rotation turns about its pin and a
negative enlargement goes through its centre. Green is where it starts and
orange is where it ends. Methods: TEACHING_METHODS.txt.
"""
from studio.card_ink import BLUE, FOREST, GREEN
from studio.card_kit import RUST
from .board import Board, Drawing, Piece
from .grid import Grid, folded, scaled, slid, turned

# ---- Settings (editable) ---------------------------------------------
TALL = 350
USUAL = Grid(38, 58, 25, -7, 7, -5, 5)      # The axes on most of these cards
WIDE = Grid(38, 70, 22, -8, 8, -5, 5)       # For enlargements
SIDE = 500                                  # Middle of the notes beside the axes
ROOM = 325                                  # Text size times letters, for one note
LONG = 16                                   # Samples for one journey


def start(hand, grid=USUAL):
    clip = Board(hand, TALL)
    grid.lay(clip)
    return clip, grid


def note(row, text, y, colour=FOREST, size=26):
    """One line of working beside the axes, small enough to fit there."""
    return {row: Piece(text, SIDE, y, min(size, ROOM//len(text)), colour)}


def vector(top, bottom, y):
    """A column vector in the notes."""
    return {"open": Piece("(", SIDE-22, y, 58), "vx": Piece(top, SIDE, y-17, 27, RUST),
            "vy": Piece(bottom, SIDE, y+18, 27, RUST), "shut": Piece(")", SIDE+22, y, 58)}


def journey(clip, grid, name, corners, move, caption, wait=1500, colour=RUST, steps=LONG,
            label="", way=(1, 1), first=0):
    """A copy of the shape leaves the original and makes the whole journey.

    move(points, t) is one of the four transformations. The label follows the
    first corner.
    """
    def make(t):
        points = move(corners, t)
        row = grid.shape(name, points, colour)
        if label:
            row.update(grid.point(name+"p", points[first], colour, label if t == 1 else "", way))
        return row
    clip.drive(make, caption, steps)
    clip.pause(caption, wait)


# ---- Translation -------------------------------------------------------
def slide(hand):
    clip, g = start(hand)
    corners, move = [(-5, -3), (-5, -1), (-2, -3)], (7, 5)
    clip.row = {**g.shape("from", corners), **g.point("a", corners[0], GREEN, "A", (-1, 1))}
    clip.pause("Move it 7 right and 5 up", 2300)
    a = corners[0]
    across, up = (a[0]+7, a[1]), (a[0]+7, a[1]+5)
    clip.pause("Start with one corner", 1500, ["a_"])
    clip.drive(lambda t: g.arrow("right", a, across, t), "7 right", 11)
    clip.row.update(note("n1", "7 right", 104, RUST))
    clip.pause("7 right", 1100)
    clip.drive(lambda t: g.arrow("up", across, up, t), "5 up", 9)
    clip.row.update(note("n2", "5 up", 138, RUST))
    clip.pause("5 up. This is where A goes", 1700)
    clip.row = {k: v for k, v in clip.row.items() if not k.startswith(("right", "up"))}
    clip.pause("Every corner gets the same arrow", 1700)

    def make(t):
        row = g.shape("to", slid(corners, move, t), RUST)
        for i, c in enumerate(corners):
            row.update(g.arrow("go%d" % i, c, (c[0]+7, c[1]+5), t, BLUE, 2))
        return row
    clip.drive(make, "Every corner gets the same arrow", LONG)
    clip.row.update(g.point("b", up, RUST, "A′", (0.3, 1.1)))
    clip.pause("The shape has not turned or changed size", 2300)
    clip.row.update(vector("7", "5", 206))
    clip.finish("A′ is (2, 2)", "", ["b_"])
    return clip


# ---- Reflection --------------------------------------------------------
def hinge(hand):
    clip, g = start(hand)
    corners = [(-5, -1), (0, -2), (0, 3)]
    clip.row = {**g.shape("from", corners), **g.point("a", corners[0], GREEN, "A", (-1, 1)),
                **g.point("b", corners[1], GREEN, "B", (1, 1)),
                **g.point("c", corners[2], GREEN, "C", (1, -1))}
    clip.pause("The mirror is the y-axis", 1900)
    clip.glide({**clip.row, **g.upright("mirror", 0, BLUE, 3, 8)}, "The mirror is the y-axis",
               steps=8)
    clip.pause("Which corners will not move?", 2700)
    journey(clip, g, "to", corners, lambda p, t: folded(p, (0, 0), (0, 1), t),
            "Fold the paper along the mirror", label="A′")
    clip.pause("B and C are on the fold, so they stay", 2500, ["b_", "c_"])
    foot = (0, -1)
    clip.drive(lambda t: g.arrow("d1", corners[0], foot, t, FOREST, 2), "A was 5 from the fold", 9)
    clip.row.update(note("n1", "5 to the mirror", 128))
    clip.pause("A was 5 from the fold", 1300)
    clip.drive(lambda t: g.arrow("d2", foot, (5, -1), t, RUST, 2), "A′ is 5 from it too", 9)
    clip.row.update(note("n2", "then 5 more", 162, RUST))
    clip.finish("A′ is (5, −1)", "", ["top_"])
    return clip


def fold(hand):
    clip, g = start(hand)
    corners = [(-4, 2), (-1, 2), (-4, -2)]
    clip.row = {**g.shape("from", corners), **g.point("a", corners[0], GREEN, "A"),
                **g.upright("mirror", 1, BLUE, 3, 8), "m_": Piece("x = 1", 290, 72, 20, BLUE)}
    clip.pause("The mirror is x = 1, not the y-axis", 2700, ["m_"])
    low = corners[2]
    clip.pause("How far is this corner from the mirror?", 2100)
    for i in range(1, 6):
        clip.row.update(g.arrow("d1", low, (low[0]+i, low[1]), 1, FOREST))
        clip.add(clip.show("Count the squares: %d" % i, clip.row), 420)
    clip.row.update(note("n1", "5 to the mirror", 128))
    clip.pause("5 to the mirror", 1300)
    for i in range(1, 6):
        clip.row.update(g.arrow("d2", (1, low[1]), (1+i, low[1]), 1, RUST))
        clip.add(clip.show("Then the same again: %d" % i, clip.row), 420)
    clip.row.update(note("n2", "then 5 more", 162, RUST))
    clip.pause("Then 5 more", 1500)
    journey(clip, g, "to", corners, lambda p, t: folded(p, (1, 0), (0, 1), t),
            "The whole shape folds over", label="A′", way=(1, -1))
    clip.finish("A′ is (6, 2)", "", ["top_"])
    return clip


def hidden_fold(hand):
    clip, g = start(hand)
    a, b, m = (-2, 4), (4, -2), (1, 1)
    clip.row = {**g.point("a", a, GREEN, "A"), **g.point("b", b, RUST, "A′", (1, 1))}
    clip.pause("Where was the mirror?", 2500)
    clip.glide({**clip.row, **g.join("ab", a, b, FOREST, 2, 7)}, "Join A to A′", steps=9)
    clip.pause("Join A to A′", 1300)
    clip.row.update(note("n1", "6 right, 6 down", 116))
    clip.pause("The mirror is halfway", 2100)
    clip.row.update(g.point("m", m, BLUE), **note("n2", "halfway is (1, 1)", 150, BLUE))
    clip.pause("3 right and 3 down is halfway", 2300)
    clip.row.update(g.corner("sq", m, b, 11, BLUE))
    clip.drive(lambda t: {**g.join("m1", m, (1+4*t, 1+4*t), BLUE, 3, 8),
                          **g.join("m2", m, (1-6*t, 1-6*t), BLUE, 3, 8)},
               "It crosses at right angles", 12)
    clip.pause("It crosses at right angles", 1900)
    clip.drive(lambda t: g.point("c", folded([a], (0, 0), (1, 1), t)[0], RUST),
               "Fold to check. A lands on A′", LONG)
    clip.pause("Fold to check. A lands on A′", 1700)
    clip.row.update(note("n3", "y = x", 204, BLUE, 34))
    clip.finish("The mirror is y = x", "", ["n3"])
    return clip


# ---- Rotation ----------------------------------------------------------
def trace_arrow(hand):
    clip, g = start(hand)
    corners, pin = [(4, 0), (2, 0), (4, 2)], (0, 0)
    clip.row = {**g.shape("from", corners), **g.point("a", corners[0], GREEN, "A", (1, 1)),
                **g.point("o", pin, FOREST, "O", (-1, 1))}
    clip.pause("Turn it 90° clockwise about O", 2300)
    clip.row.update(g.arrow("arrow", pin, (0, 2), 1, FOREST))
    clip.pause("Draw an arrow pointing up", 2100)
    clip.pause("Where will it point after 90° clockwise?", 2300)

    def make(t):
        row = g.shape("to", turned(corners, pin, 90, t), RUST)
        row.update(g.arrow("arrow", pin, turned([(0, 2)], pin, 90, t)[0], 1, FOREST))
        row.update(g.sweep("sweep", pin, (0, 1), 90*t, 34))
        return row
    clip.drive(make, "Hold it still at O and turn", 20)
    clip.pause("The arrow points right. Stop", 2100)
    clip.row.update(g.point("b", (0, -4), RUST, "A′", (-1, .6)))
    clip.row.update(note("n1", "A was 4 from O", 128, GREEN),
                    **note("n2", "A′ is 4 from O", 162, RUST))
    clip.finish("A′ is (0, −4)", "", ["b_"])
    return clip


def turn_pin(hand):
    clip, g = start(hand)
    corners, pin = [(-2, 3), (-2, 1), (-4, 1)], (-2, -1)
    clip.row = {**g.shape("from", corners), **g.point("a", corners[0], GREEN, "A", (0, -1)),
                **g.point("o", pin, FOREST, "O", (-1, 1))}
    clip.pause("The pin is at O, not at the origin", 2700, ["o_"])
    clip.glide({**clip.row, **g.join("arm", pin, corners[0], FOREST, 2, 7)}, "A is 4 up from O",
               steps=8)
    clip.row.update(note("n1", "4 up from O", 128, GREEN))
    clip.pause("A is 4 up from O", 1700)

    def make(t):
        points = turned(corners, pin, 90, t)
        row = g.shape("to", points, RUST)
        row.update(g.join("arm2", pin, points[0], RUST, 2, 7),
                   **g.sweep("sweep", pin, (-2, 1), 90*t))
        return row
    clip.drive(make, "Turn 90° clockwise about O", 20)
    clip.pause("Turn 90° clockwise about O", 1300)
    clip.row.update(note("n2", "4 right of O", 162, RUST),
                    **g.point("b", (2, -1), RUST, "A′", (1, 1)))
    clip.pause("4 up has become 4 right", 2300)
    clip.finish("A′ is (2, −1)", "", ["b_"])
    return clip


def two_joins(hand):
    clip, g = start(hand)
    a, b, a2, b2, o = (2, -2), (1, 3), (2, 4), (-3, 3), (-1, 1)
    clip.row = {**g.join("ab", a, b, GREEN, 3), **g.join("ab2", a2, b2, RUST, 3),
                **g.point("a", a, GREEN, "A", (1, 1)), **g.point("b", b, GREEN, "B", (1, 0)),
                **g.point("a2", a2, RUST, "A′", (1, 0)), **g.point("b2", b2, RUST, "B′", (-1, 0))}
    clip.pause("What point did it turn about?", 2500)
    clip.glide({**clip.row, **g.join("j1", a, a2, FOREST, 2, 7)}, "Join A to A′", steps=8)
    clip.row.update(g.corner("s1", (2, 1), a, 10, BLUE))
    clip.drive(lambda t: g.join("p1", (2+5*t, 1), (2-9*t, 1), BLUE, 3, 8),
               "Halfway, at right angles", 10)
    clip.pause("O is the same distance from A and A′", 2500, ["a_", "a2_"])
    clip.glide({**clip.row, **g.join("j2", b, b2, FOREST, 2, 7)}, "Do it again for B", steps=8)
    clip.row.update(g.corner("s2", (-1, 3), b, 10, BLUE))
    clip.drive(lambda t: g.join("p2", (-1, 3+2*t), (-1, 3-8*t), BLUE, 3, 8),
               "Halfway, at right angles", 10)
    clip.row.update(g.point("o", o, BLUE, "O", (-1, 1)), **note("n1", "(−1, 1)", 128, BLUE, 32))
    clip.pause("They cross at the centre", 2300, ["o_"])

    def make(t):
        p, q = turned([a, b], o, -90, t)
        return {**g.join("ab3", p, q, RUST, 3), **g.point("p", p, RUST), **g.point("q", q, RUST)}
    clip.drive(make, "Turn it about O to check", 18)
    clip.row.update(note("n2", "90° anticlockwise", 166, FOREST, 22))
    clip.finish("The centre is (−1, 1)", "", ["n1"])
    return clip


def half_pin(hand):
    clip, g = start(hand)
    a, b, o = (-4, 3), (5, -2), (.5, .5)
    clip.row = {**g.point("a", a, GREEN, "A"), **g.point("b", b, RUST, "A′", (1, 1))}
    clip.pause("A makes a half turn to get to A′", 2300)
    clip.pause("Where is the centre?", 2100)
    clip.glide({**clip.row, **g.join("ab", a, b, FOREST, 2, 7)}, "It is exactly halfway", steps=9)
    clip.pause("It is exactly halfway", 1500)
    corner = (5, 3)
    clip.drive(lambda t: g.arrow("x", a, corner, t, FOREST, 2), "9 right", 9)
    clip.drive(lambda t: g.arrow("y", corner, b, t, FOREST, 2), "5 down", 7)
    clip.row.update(note("n1", "9 right, 5 down", 116))
    clip.pause("9 right and 5 down", 1500)
    clip.row.update(note("n2", "4.5 right, 2.5 down", 150, BLUE, 23))
    clip.pause("Halve both", 1900, ["n2"])
    half = {**g.point("o", o, BLUE, "O", (.8, -1))}
    clip.glide({**{k: v for k, v in clip.row.items() if k[0] not in "xy"}, **half},
               "It can be between the grid lines", start={"o": clip.row["a"]}, steps=11)
    clip.pause("It can be between the grid lines", 2100, ["o_"])

    def make(t):
        p = turned([a], o, -180, t)[0]
        return {**g.join("arm", o, p, RUST, 2, 7), **g.point("p", p, RUST)}
    clip.drive(make, "Half a turn to check", 20)
    clip.row.update(note("n3", "(0.5, 0.5)", 204, BLUE, 32))
    clip.finish("The centre is (0.5, 0.5)", "", ["n3"])
    return clip


# ---- Enlargement -------------------------------------------------------
SMALL, PIN = [(1, 2), (0, -2), (2, -2)], (-1, 0)


def enlarge(hand, factor, ask, one, two, words, height, answer, way):
    """Measure from O to one corner, multiply, then every corner does the same."""
    clip, g = start(hand, WIDE)
    a = SMALL[0]
    clip.row = {**g.shape("from", SMALL), **g.point("a", a, GREEN, "A", (1, -.5)),
                **g.point("o", PIN, FOREST, "O", (-1, -.7) if factor > 0 else (-.3, 1.2))}
    clip.pause(ask, 2500)
    clip.drive(lambda t: g.arrow("oa", PIN, a, t, GREEN), "Start at O, and go to A", 9)
    clip.row.update(note("n1", one, 120, GREEN, 23))
    clip.pause("Start at O, and go to A", 1700)
    end = scaled([a], PIN, factor)[0]
    clip.row.update(note("n2", words, 158, FOREST, 24))
    clip.pause(words, 1900, ["n2"])
    clip.drive(lambda t: g.arrow("ob", PIN, end, t), "Start at O again", 12)
    clip.row.update(note("n3", two, 196, RUST, 23))
    clip.pause("Start at O again", 1700, ["n3"])

    def make(t):
        points = scaled(SMALL, PIN, factor, t)
        row = g.shape("to", points, RUST)
        for i in (1, 2):
            row.update(g.join("ray%d" % i, SMALL[i] if factor < 0 else PIN, points[i], FOREST, 1,
                              6))
        return row
    said = "Every corner does the same"
    clip.drive(make, said if factor > 0 else "In to O, and out of the other side", 22)
    clip.pause(said, 1700)
    clip.row.update(g.point("b", end, RUST, "A′", way))
    clip.row.update(note("n4", height, 246, FOREST, 21))
    clip.finish(answer, "", ["b_"])
    return clip


def twice(hand):
    return enlarge(hand, 2, "Make it twice as big, from O", "2 right, 2 up", "4 right, 4 up",
                   "Double it", "height 4, now 8", "A′ is (3, 4)", (-1, -.4))


def reverse_ray(hand):
    return enlarge(hand, -2, "What does the minus do?", "2 right, 2 up", "4 left, 4 down",
                   "times − 2", "height 4, now 8", "A′ is (−5, −4)", (-1, .6))


def reverse_half(hand):
    return enlarge(hand, -.5, "Will it be bigger or smaller?", "2 right, 2 up", "1 left, 1 down",
                   "times − 1/2", "height 4, now 2", "A′ is (−2, −1)", (-1, .8))


def extend(hand):
    clip, g = start(hand, WIDE)
    small, big, o = [(-3, 1), (-3, -1), (-2, -1)], [(3, 3), (3, -3), (6, -3)], (-6, 0)
    clip.row = {**g.shape("from", small), **g.shape("big", big, RUST),
                **g.point("a", small[0], GREEN, "A", (0, -1)), **g.point("b", small[1], GREEN,
                                                                         "B", (0, 1)),
                **g.point("a2", big[0], RUST, "A′", (0, -1)), **g.point("b2", big[1], RUST, "B′",
                                                                        (0, 1))}
    clip.pause("Where is the centre?", 2300)
    for name, p, said in (("r1", big[0], "From A′ back through A"),
                          ("r2", big[1], "From B′ back through B")):
        clip.drive(lambda t: g.arrow(name, p, (o[0]-1.5, p[1]*-1.5/9), t, BLUE, 2),
                   said, 14)
        clip.pause(said, 1100)
    clip.row.update(g.point("o", o, BLUE, "O", (0, -1.7)), **note("n1", "(−6, 0)", 116, BLUE, 30))
    clip.pause("The lines meet at the centre", 2100, ["o_"])
    clip.row.update(note("n2", "AB is 2 tall", 164, GREEN, 23),
                    **note("n3", "A′B′ is 6 tall", 196, RUST, 23))
    clip.pause("How many times as tall?", 2300, ["n3"], [["n2"]])
    clip.row.update(note("n4", "scale factor 3", 240, FOREST, 25))
    clip.pause("6 ÷ 2 = 3", 1700, ["n4"])
    clip.drive(lambda t: g.shape("grow", scaled(small, o, 3, t), RUST), "Grow it from O to check",
               20)
    clip.finish("Centre (−6, 0) and scale factor 3", "", ["o_", "n4"])
    return clip


# ---- Two in a row ------------------------------------------------------
def order(hand):
    clip, g = start(hand)
    p, route = (2, 2), {}
    clip.row = {**g.point("p", p, GREEN, "P", (0, -1)), **g.upright("mirror", 0, BLUE, 3, 8)}
    clip.pause("Move 3 right, and reflect in the y-axis", 2500)
    clip.pause("Does the order matter?", 2300)

    def hop(name, a, said, move, colour):
        clip.drive(lambda t: {**g.point(name, move(t), colour),
                              **g.join(name+"way", a, move(t), colour, 2)}, said, 13)
        clip.pause(said, 1100)
    clip.row.update(note("n1", "Move, then reflect", 104, RUST, 21))
    hop("a1", p, "Move 3 right first", lambda t: slid([p], (3, 0), t)[0], RUST)
    hop("a2", (5, 2), "Then reflect", lambda t: folded([(5, 2)], (0, 0), (0, 1), t)[0], RUST)
    clip.row.update(note("n2", "(−5, 2)", 136, RUST, 28))
    clip.pause("It ends at (−5, 2)", 1700, ["n2"])
    kept = {k: v for k, v in clip.row.items() if not k.startswith("a")}
    clip.row = {**kept, **g.point("end1", (-5, 2), RUST)}
    clip.row.update(note("n3", "Reflect, then move", 194, BLUE, 21))
    clip.pause("Now the other order", 1700)
    hop("b1", p, "Reflect first", lambda t: folded([p], (0, 0), (0, 1), t)[0], BLUE)
    hop("b2", (-2, 2), "Then move 3 right", lambda t: slid([(-2, 2)], (3, 0), t)[0], BLUE)
    clip.row.update(note("n4", "(1, 2)", 226, BLUE, 28))
    clip.finish("The order matters. Do the first one first", "", ["n2", "n4"])
    return clip


def mirror_gap(hand):
    clip, g = start(hand)
    a = (-5, 1)
    clip.row = {**g.point("a", a, GREEN, "A", (0, -1)), **g.upright("m1", -3, BLUE, 3, 8),
                **g.upright("m2", 2, BLUE, 3, 8), "l1": Piece("x = −3", 176, 72, 18, BLUE),
                "l2": Piece("x = 2", 292, 72, 18, BLUE)}
    clip.pause("Two mirrors, one after the other", 2300)
    for name, p, x, label, said in (("b", a, -3, "A′", "Reflect in x = −3"),
                                    ("c", (-1, 1), 2, "A″", "Then in x = 2")):
        def make(t):
            q = folded([p], (x, 0), (0, 1), t)[0]
            return {**g.point(name, q, RUST), **g.join(name+"way", p, q, RUST, 2)}
        clip.drive(make, said, LONG)
        clip.row.update(g.point(name, (2*x-p[0], 1), RUST, label, (0, -1)))
        clip.pause(said, 1500, [name+"_"])
    clip.pause("One move would do the same. Which?", 2700)
    clip.drive(lambda t: g.arrow("ten", (-5, -3), (5, -3), t), "10 right altogether", 14)
    clip.row.update(note("n1", "10 right", 128, RUST))
    clip.pause("10 right altogether", 1700)
    clip.drive(lambda t: g.arrow("five", (-3, -2), (2, -2), t, BLUE), "The mirrors are 5 apart",
               10)
    clip.row.update(note("n2", "5 apart", 166, BLUE))
    clip.pause("The mirrors are 5 apart", 1900)
    clip.finish("It moves twice the gap. 2 × 5 = 10", "", ["n1"], [["n2"]])
    return clip


def mirrors_meet(hand):
    clip, g = start(hand)
    a, o = (-5, 3), (-3, 1)
    clip.row = {**g.point("a", a, GREEN, "A"), **g.upright("m1", -3, BLUE, 3, 8),
                **g.line("m2", 0, 1, BLUE, 3, 8), "l1": Piece("x = −3", 102, 294, 18, BLUE),
                "l2": Piece("y = 1", 364, 140, 18, BLUE)}
    clip.pause("These two mirrors cross", 2300)
    for name, p, on, along, label, way, said in (
            ("b", a, (-3, 0), (0, 1), "A′", (1, -1), "Reflect in x = −3"),
            ("c", (-1, 3), (0, 1), (1, 0), "A″", (1, 1), "Then in y = 1")):
        def make(t):
            q = folded([p], on, along, t)[0]
            return {**g.point(name, q, RUST), **g.join(name+"way", p, q, RUST, 2)}
        clip.drive(make, said, LONG)
        clip.row.update(g.point(name, folded([p], on, along)[0], RUST, label, way))
        clip.pause(said, 1500, [name+"_"])
    clip.pause("One turn would do the same. Where is its pin?", 2700)
    clip.row.update(g.point("o", o, FOREST, "O", (-1, 1)),
                    **note("n1", "O is (−3, 1)", 128, FOREST, 24))
    clip.pause("The pin is where the mirrors cross", 2100, ["o_"])

    def spin(t):
        p = turned([a], o, 180, t)[0]
        return {**g.join("arm", o, p, GREEN, 3), **g.point("p", p, GREEN)}
    clip.drive(spin, "Half a turn about O", 22)
    clip.row.update(note("n2", "180°", 166, RUST, 32))
    clip.finish("Two mirrors at 90° make a half turn", "", ["n2"])
    return clip


def last_first(hand):
    clip, g = start(hand)
    p2, p1, p = (6, 4), (3, 2), (-2, 2)
    clip.row = {**g.point("e", p2, RUST, "P″", (0, -1)), **g.point("o", (0, 0), FOREST)}
    clip.row.update(note("n1", "1.  5 right", 96, FOREST, 24),
                    **note("n2", "2.  times 2 from (0, 0)", 130, FOREST, 19))
    clip.pause("We know the end. Where did P start?", 2700, ["e_"])
    clip.pause("What was the last thing to happen?", 2300, ["n2"])
    clip.glide({**clip.row, **g.join("ray", (0, 0), p2, FOREST, 2, 7)},
               "It was doubled from (0, 0)",
               steps=9)
    clip.pause("So undo that first. Halve it", 2100, ["n2"])
    clip.drive(lambda t: {**g.point("h", scaled([p2], (0, 0), .5, t)[0], RUST),
                          **g.join("back", p2, scaled([p2], (0, 0), .5, t)[0], RUST, 3)},
               "Halve (6, 4) to get (3, 2)", 13)
    clip.row.update(g.point("h", p1, RUST, "P′", (.8, 1)))
    clip.pause("Halve (6, 4) to get (3, 2)", 1900, ["h_"])
    clip.pause("Now undo 5 right", 1900, ["n1"])
    clip.drive(lambda t: g.arrow("left", p1, (3-5*t, 2), 1, GREEN), "5 left", 12)
    clip.row.update(g.point("p", p, GREEN, "P", (0, -1)),
                    **note("n3", "P is (−2, 2)", 190, GREEN, 28))
    clip.finish("Undo the last one first", "", cover=[["n3"]])
    return clip


def pass_on(hand):
    clip, g = start(hand)
    corners, pin, move = [(-4, 1), (-4, 3), (-2, 1)], (0, 0), (2, -6)
    clip.row = {**g.shape("from", corners), **g.point("a", corners[0], GREEN, "A", (-1, 1)),
                **g.point("o", pin, FOREST, "O", (-1, 1))}
    clip.pause("Turn it 90° clockwise, then move the image", 2500)
    middle = turned(corners, pin, 90)

    def spin(t):
        return {**g.shape("mid", turned(corners, pin, 90, t), BLUE, False, 6),
                **g.join("arm", pin, turned(corners[:1], pin, 90, t)[0], BLUE, 1, 6)}
    clip.drive(spin, "Turn first", 18)
    del clip.row["arm"]
    clip.row.update(g.point("m", middle[0], BLUE, "A′", (-1, 0)),
                    **note("n1", "A′ is (1, 4)", 104, BLUE, 25))
    clip.pause("Turn first", 1500, ["m_"])
    clip.pause("Which triangle moves next?", 2500)
    clip.pause("The dashed one. It is the image", 2100, ["m_"])
    clip.row.update(note("n2", "2 right, 6 down", 142, RUST, 24))

    def drop(t):
        return {**g.shape("to", slid(middle, move, t), RUST),
                **g.arrow("go", middle[0], slid(middle[:1], move)[0], t, RUST, 2)}
    clip.drive(drop, "2 right and 6 down from there", LONG)
    clip.row.update(g.point("b", (3, -2), RUST, "A″", (-1, .8)))
    clip.pause("2 right and 6 down from there", 1700)
    clip.finish("A″ is (3, −2)", "", ["b_"])
    return clip


def drawing(example, make, title):
    return Drawing((example,), make, TALL, "", "TRANSFORMATIONS", title, BLUE)


STORIES = {
    "slide": drawing("(-5, -3) … [7, 5]", slide, "Watch it slide"),
    "hinge": drawing("(-5, -1) … y-axis", hinge, "Watch it fold"),
    "fold": drawing("(-4, 2) … line x = 1", fold, "Watch it fold"),
    "hidden_fold": drawing("(-2, 4) was reflected to … (4, -2)", hidden_fold, "Find the mirror"),
    "trace_arrow": drawing("(4, 0) … 90° clockwise about (0, 0)", trace_arrow, "Watch it turn"),
    "turn_pin": drawing("(-2, 3) … 90° clockwise about (-2, -1)", turn_pin, "Watch the pin"),
    "two_joins": drawing("(2, -2) … (2, 4) … (1, 3) … (-3, 3)", two_joins, "Find the centre"),
    "half_pin": drawing("half turn … (-4, 3) … (5, -2)", half_pin, "Find the centre"),
    "twice": drawing("(1, 2) … centre (-1, 0) and scale factor 2", twice, "Watch it grow"),
    "extend": drawing("(-3, 1) … (3, 3) … (-3, -1) … (3, -3)", extend, "Find the centre"),
    "reverse_ray": drawing("(1, 2) … centre (-1, 0) and scale factor -2", reverse_ray,
                           "Watch the other side"),
    "reverse_half": drawing("(1, 2) … centre (-1, 0) and scale factor -1/2", reverse_half,
                            "Watch the other side"),
    "order": drawing("(2, 2) … [3, 0] … y-axis", order, "Try both orders"),
    "mirror_gap": drawing("line x = -3, then in the line x = 2", mirror_gap, "Two mirrors"),
    "mirrors_meet": drawing("line x = -3, then in the line y = 1", mirrors_meet, "Two mirrors"),
    "last_first": drawing("[5, 0], then enlarged with centre (0, 0) and scale factor 2",
                          last_first, "Work backwards"),
    "pass_on": drawing("(-4, 1) … 90° clockwise about (0, 0), then translate the image by [2, -6]",
                       pass_on, "Two moves"),
}
