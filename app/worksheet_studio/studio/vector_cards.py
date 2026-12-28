"""Vector cards: adding, reversing, routes, ratios, two proofs and a crossing.

Role: present · Part of: worksheet_studio/teaching_cards

Every ratio is drawn at its real size. A front has only what is given.
"""
from fractions import Fraction

from questionbank import vector_cards as numbers

from .card_ink import BLUE, GOLD, GREEN, INK, PAPER, RED
from .grid_kit import column
from .vector_kit import Journey, MINTY, band, phrase, squares

ARROW = "\u20d7"


def named(words):
    """OP> is written with its arrow over it."""
    return words.replace(">", ARROW)


def say(c, y, words, size=25, colour=INK):
    phrase(c, 300, y, named(words), size, colour)


# ---- On a grid ---------------------------------------------------------

UNIT = 44


def grid_picture(canvas, answer, back=False):
    """a, then b from its end. back turns b round."""
    (p, q), (u, v) = numbers.COLUMNS
    left, top = 300 - UNIT * 4.5, 150 if answer else 330
    squares(canvas, left, top, 9, 6, UNIT, not answer)
    if back and answer:
        u, v = -u, -v
    place = lambda x, y: (left + UNIT * (1 + x), top + UNIT * (5 - y))
    low = 3 if back and answer else 0
    s = Journey(canvas, answer, S=place(0, low), H=place(p, q + low),
                E=place(p + u, q + v + low) if answer else place(u, v))
    if answer:
        s.go("SH", GREEN, "𝐚", 27 if back else -27)
        s.go("HE", RED, "−𝐛" if back else "𝐛", 48 if back else -30)
        s.go("SE", getattr(canvas, "third", None))
        for name in "SE":
            canvas.circle(*s.points[name], 5, BLUE, BLUE)
        return
    s.go("SH", MINTY, "𝐚", -27)
    s.go("SE", GOLD, "𝐛", 27)
    for x, letter, pair, colour in ((190, "𝐚", (p, q), MINTY),
                                    (390, "𝐛", (u, v), GOLD)):
        phrase(canvas, x - 38, 236, letter + " =", 28, PAPER, (MINTY, GOLD))
        column(canvas, x + 36, 236, *pair, colour, 25)


def added(canvas, back):
    grid_picture(canvas, True, back)
    a, b = numbers.COLUMNS
    if back:
        b = tuple(-value for value in b)
    total = tuple(p + q for p, q in zip(a, b))
    say(canvas, 448, "𝐚 − 𝐛 = 𝐚 + (−𝐛)" if back else
        "Start 𝐛 where 𝐚 finishes.", 24)
    for x, pair, colour in ((160, a, GREEN), (300, b, RED), (440, total,
                                                     getattr(canvas, "third", BLUE))):
        column(canvas, x, 520, *pair, colour, 27)
    for x, sign in ((230, "+"), (370, "=")):
        canvas.text(x, 520, sign, 28, INK, bold=True)
    join = lambda p, q: "%d %s %d" % (p, "+" if q > 0 else "−", abs(q))
    canvas.text(300, 602, "Across: %s = %d     Up: %s = %s" % (
        join(a[0], b[0]), total[0], join(a[1], b[1]),
        str(total[1]).replace("-", "−")), 21, INK, 530)
    canvas.text(300, 677, "The blue arrow goes from the start to the finish.", 18,
                PAPER, 540)
    canvas.text(235, 741, "%d right and %d %s" % (
        total[0], abs(total[1]), "up" if total[1] > 0 else "down"), 32, GOLD, 330,
        True)
    column(canvas, 472, 741, *total, GOLD, 25)
    canvas.text(300, 808, "Turn b round and both of its signs change."
                if back else "Add across, and add up.", 20, PAPER, 540)


# ---- Routes ------------------------------------------------------------

def three(answer):
    top = 182 if answer else 262
    return dict(O=(132, top + 214), A=(176, top), B=(482, top + 58))


ENDS = dict(O=(-23, 2), A=(-6, -24), B=(24, 0))


def route_picture(canvas, answer):
    first, second = numbers.AROUND
    s = Journey(canvas, answer, **three(answer))
    if answer:
        s.go("AO", GREEN, "−%d𝐚" % first, -48)
        s.go("OB", RED, "%d𝐛" % second, -32)
        s.go("AB")
    else:
        s.go("OA", MINTY, "%d𝐚" % first, 32)
        s.go("OB", GOLD, "%d𝐛" % second, -32)
    s.spot(**ENDS)


def via_o(canvas):
    route_picture(canvas, True)
    first, second = numbers.AROUND
    say(canvas, 456, "AB> = AO> + OB>", 28, BLUE)
    say(canvas, 512, "= −%d𝐚 + %d𝐛" % (first, second), 29, BLUE)
    canvas.text(300, 560, "A to O goes against the arrow, so it is minus.", 21, INK,
                530)
    canvas.text(300, 600, "O to B goes with the arrow, so it is plus.", 21, INK, 530)
    band(canvas, "Go back to O, then out to B.",
         named("AB> = −%d𝐚 + %d𝐛" % (first, second)),
         "From B to A, both signs change.")


# ---- Ratios ------------------------------------------------------------

def ratio_picture(canvas, answer, past):
    many, more = numbers.PARTS
    top = 196 if answer else 290
    end = (516, top + 48)
    s = Journey(canvas, answer, O=(118, top + 212), A=(124, top))
    first, last = ("B", "C") if past else ("P", "B")
    s.points[last] = end
    s.put(first, "A", last, Fraction(many, many + more))
    s.side("A" + last)
    s.go("OA", s.colours[0], "𝐚", 27)
    s.go("OB", s.colours[1], "𝐛", 27 if past else -27, middle=.62)
    if answer:
        s.cuts("A", last, many + more)
        s.go("BC" if past else "AP", at=.8 if past else .5)
        s.go("O" + ("C" if past else "P"), width=2.6, at=.6)
    s.spot(O=(-23, 0), A=(-6, -25), **{first: (2, -27), last: (14, -25)})
    canvas.text(300, 146 if answer else 208, "%s = %d : %d" % (
        "AB : BC" if past else "AP : PB", many, more), 20 if answer else 27, s.ink,
        400, True)


def part(canvas):
    ratio_picture(canvas, True, False)
    many, more = numbers.PARTS
    whole = many + more
    canvas.text(300, 456, "AB has %d parts, and AP is %d of them." % (whole, many),
                22, INK, 530, True)
    say(canvas, 508, "OP> = OA> + %d/%dAB>" % (many, whole), 26, BLUE)
    say(canvas, 580, "= 𝐚 + %d/%d(𝐛 − 𝐚)" % (many, whole), 26, BLUE)
    band(canvas, "Go to A first, then along to P.", named(
        "OP> = %d/%d𝐚 + %d/%d𝐛" % (more, whole, many, whole)),
        "%d/%d + %d/%d = 1, so P is on the line AB." % (more, whole, many, whole))


def past(canvas):
    ratio_picture(canvas, True, True)
    many, more = numbers.PARTS
    canvas.text(300, 456, "AB has %d parts, and BC is %d more." % (many, more), 22,
                INK, 530, True)
    say(canvas, 508, "OC> = OB> + %d/%dAB>" % (more, many), 26, BLUE)
    say(canvas, 580, "= 𝐛 + %d/%d(𝐛 − 𝐚)" % (more, many), 26, BLUE)
    band(canvas, "Go to B first, then keep going to C.", named(
        "OC> = %d/%d𝐛 − %d/%d𝐚" % (many + more, many, more, many)),
        "%d/%d − %d/%d = 1, so C is on the line AB too." % (
            many + more, many, more, many))


# ---- Two proofs --------------------------------------------------------

def parallel_picture(canvas, answer):
    many, more = numbers.SAME
    s = Journey(canvas, answer, **three(answer))
    for name, end in (("M", "A"), ("N", "B")):
        s.put(name, "O", end, Fraction(many, many + more))
    s.go("OA", s.colours[0], "𝐚", 27, at=.35, middle=.3)
    s.go("OB", s.colours[1], "𝐛", -28, at=.35, middle=.35)
    for names in ("AB", "MN"):
        if answer:
            s.go(names)
        else:
            s.side(names)
    s.spot(M=(-23, -8), N=(10, 24), **ENDS)
    words = "OM : MA = ON : NB = %d : %d" % numbers.SAME
    canvas.text(380 if answer else 300, 138 if answer else 188, words, 18 if answer else 26, s.ink,
                500, True)


def multiple(canvas):
    parallel_picture(canvas, True)
    many, whole = numbers.SAME[0], sum(numbers.SAME)
    f = "%d/%d" % (many, whole)
    say(canvas, 452, "AB> = 𝐛 − 𝐚", 26, BLUE)
    say(canvas, 516, "MN> = −%s𝐚 + %s𝐛" % (f, f), 26, BLUE)
    say(canvas, 588, "= %s(𝐛 − 𝐚)" % f, 26, BLUE)
    band(canvas, "One vector is a number times the other.",
         named("MN> = %sAB>" % f), "So MN is parallel to AB.")


def line_picture(canvas, answer):
    first, second = numbers.STRAIGHT
    s = Journey(canvas, answer, **three(answer))
    s.put("P", "A", "B", second)
    s.go("OA", s.colours[0], "𝐚", 27)
    s.go("OB", s.colours[1], "𝐛", -28)
    s.go("OP", s.found, width=2.6)
    if answer:
        s.go("AB", width=2.4, at=.8)
        s.go("AP", at=.6)
    s.spot(P=(6, -25), **ENDS)
    if not answer:
        phrase(canvas, 300, 566, named("OP> = %s𝐚 + %s𝐛" % (first, second)), 29,
               PAPER, s.colours)


def shared(canvas):
    line_picture(canvas, True)
    first, second = numbers.STRAIGHT
    say(canvas, 446, "AP> = AO> + OP> = −𝐚 + %s𝐚 + %s𝐛" % (first, second), 24, BLUE)
    say(canvas, 516, "= −%s𝐚 + %s𝐛" % (1 - first, second), 25, BLUE)
    say(canvas, 588, "= %s(𝐛 − 𝐚)" % second, 25, BLUE)
    band(canvas, "AP is parallel to AB, and they share the point A.",
         named("AP> = %sAB>" % second), "So A, P and B are on one straight line.")


# ---- Two routes to one point -------------------------------------------

def crossing_values():
    """t is how far X is along OM, and s is how far along AN."""
    n = Fraction(numbers.CROSSING[0], sum(numbers.CROSSING))
    s = 1 / (1 + n)
    t = 2 * (1 - s)
    assert t / 2 == n * s
    return n, t, s


def crossing_picture(canvas, answer):
    n, t, _ = crossing_values()
    top, tall = (144, 200) if answer else (206, 224)
    s = Journey(canvas, answer, O=(74, top + tall), A=(150, top),
                B=(520, top + tall))
    s.put("M", "A", "B", Fraction(1, 2))
    s.put("N", "O", "B", n)
    s.put("X", "O", "M", t)
    s.side("AB")
    s.go("OA", s.colours[0], "𝐚", 27)
    s.go("OB", s.colours[1], "𝐛", -27, at=.3, middle=.3)
    for names in ("OM", "AN"):
        s.side(names)
    if answer:
        s.go("OX")
        s.go("AX")
    s.spot(O=(-22, 14), A=(-20, -10), B=(24, 4), M=(12, -22), N=(2, 25), X=(26, 6))
    if not answer:
        canvas.text(300, 528, "M is the midpoint of AB.", 26, PAPER, 500, True)
        canvas.text(300, 586, "ON : NB = %d : %d" % numbers.CROSSING, 26, PAPER, 500,
                    True)


def crossing(canvas):
    crossing_picture(canvas, True)
    n, t, s = crossing_values()
    say(canvas, 436, "OX> = tOM> = 1/2t𝐚 + 1/2t𝐛", 23, BLUE)
    say(canvas, 494, "OX> = 𝐚 + sAN> = (1 − s)𝐚 + %ss𝐛" % n, 23, BLUE)
    phrase(canvas, 170, 552, "1/2t = 1 − s", 22, GREEN)
    phrase(canvas, 430, 552, "1/2t = %ss" % n, 22, RED)
    phrase(canvas, 300, 608, "1 − s = %ss gives s = %s, so t = %s" % (n, s, t), 22,
           INK)
    rest = 1 - t
    unit = rest.denominator
    band(canvas, "Two routes to X, so the numbers of a and of b match.",
         "OX : XM = %d : %d" % (t * unit, rest * unit),
         "OX is %s of OM, so XM is the other %s." % (t, rest))


FRONTS = {
    "join": lambda c: grid_picture(c, False),
    "turn_b": lambda c: grid_picture(c, False),
    "via_o": lambda c: route_picture(c, False),
    "part": lambda c: ratio_picture(c, False, False),
    "past": lambda c: ratio_picture(c, False, True),
    "multiple": lambda c: parallel_picture(c, False),
    "shared": lambda c: line_picture(c, False),
    "crossing": lambda c: crossing_picture(c, False),
}
BACKS = {
    "join": ("One after the other", lambda c: added(c, False)),
    "turn_b": ("Turn b round", lambda c: added(c, True)),
    "via_o": ("Go through O", via_o),
    "part": ("%s parts make AB" % {7: "Seven"}[sum(numbers.PARTS)], part),
    "past": ("Now %s parts make AB" % {5: "five"}[numbers.PARTS[0]], past),
    "multiple": ("Look for the same number", multiple),
    "shared": ("Start both arrows at A", shared),
    "crossing": ("Two routes to X", crossing),
}
SECOND = {}
