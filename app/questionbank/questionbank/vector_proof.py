"""Vectors v1, stages 13 to 32: routes, midpoints, ratios and proofs.

Role: generate · Part of: questionbank/transformations · Pure

Built to docs/TRANSFORM_VECTOR.txt. Every point is a pair of exact multiples of
the two named vectors, from vector_work.py, so the diagram, the answer and the
worked lines cannot disagree. A builder is called with rng None for Set A.
"""

from fractions import Fraction as F

from . import vector_plan as plan
from .probability_work import chosen, need, pick
from .transform_work import (
    asker, at, col, num, point, times as stretch, add as move)
from .vector_work import (
    A, B, MIDDLE, O, PARALLELOGRAMS, TRIANGLES, ZERO, add, along, bold, both,
    diagram, gap, lin, names_of, parallelogram, part, scale, take, times,
    triangle, vec)


question = asker(plan)

HALF = F(1, 2)
PAIRS = ("ab", "pq", "uv", "cd")
RATIOS = ((2, 3), (3, 1), (1, 2), (1, 3), (2, 1), (1, 4), (3, 2), (4, 1),
          (3, 5), (2, 5))


def setting(rng, frames=TRIANGLES):
    """The letters and the shape of the diagram."""
    return pick(rng, "ab", PAIRS), pick(rng, frames[0], frames)


def frac(value):
    return str(F(value)).replace("-", "−")


def ask_vector(ends, pair, letters, steps, fig, given="", code="write_route",
               result="", worked=None):
    lines = ([given] if given else []) + ["Write %s in terms of %s." % (
        vec(ends), both(letters))]
    return question(code, lines, result or lin(letters, pair), steps, fig,
                    worked)


def equals(*parts):
    return " = ".join(parts)


def by_way_of(ends, *stops):
    """AB⃗ = AO⃗ + OB⃗"""
    route = ends[0] + "".join(stops) + ends[1]
    return "%s = %s" % (vec(ends), " + ".join(
        vec(route[i:i + 2]) for i in range(len(route) - 1)))


# ---- C. Routes with letters ------------------------------------------

def letters_for_numbers(rng):
    names, frame = setting(rng)
    fig = triangle(frame, names, above=True)
    a, b = names_of(names)

    def ask(ends, pair, steps, route):
        return ask_vector(ends, pair, names, steps, fig,
                          worked=triangle(frame, names, route=route))
    return [
        ask("AO", (-1, 0), ["%s goes the opposite way to %s." % (
            vec("AO"), a)], "AO"),
        ask("BO", (0, -1), ["%s goes the opposite way to %s." % (
            vec("BO"), b)], "BO"),
        ask("AB", (-1, 1), [by_way_of("AB", "O"), "−%s + %s = %s" % (
            a, b, gap(names))], "AOB"),
        ask("BA", (1, -1), [by_way_of("BA", "O"), "−%s + %s = %s" % (
            b, a, lin(names, (1, -1)))], "BOA")]


CHAINS = (
    ((0, 2), (4, 8), (10, 7), (13, 1)), ((0, 7), (5, 9), (9, 4), (13, 6)),
    ((0, 0), (3, 6), (9, 8), (13, 3)), ((0, 5), (4, 0), (10, 1), (13, 7)),
)


def chain(rng):
    names = pick(rng, "pqr", ("pqr", "abc", "uvw"))
    spots = pick(rng, CHAINS[0], CHAINS)

    def draw(route=(), above=False):
        fig = {"kind": "vectors", "study": "plane",
               "points": {n: list(p) for n, p in zip("ABCD", spots)},
               "arrows": [{"from": e[0], "to": e[1], "name": bold(n)}
                          for e, n in zip(("AB", "BC", "CD"), names)]}
        if route:
            fig["route"] = list(route)
        if above:
            fig["above"] = True
        return fig
    fig = draw(above=True)
    return [
        ask_vector("AC", (1, 1, 0), names, [by_way_of("AC", "B")], fig,
                   worked=draw("ABC")),
        ask_vector("BD", (0, 1, 1), names, [by_way_of("BD", "C")], fig,
                   worked=draw("BCD")),
        ask_vector("DA", (-1, -1, -1), names, [
            by_way_of("DA", "C", "B"), "Every arrow is followed backwards."],
            fig, worked=draw("DCBA")),
        question("closed_route", "Simplify %s + %s + %s. Give a reason." % (
            vec("AC"), vec("CD"), vec("DA")),
            "%s. The journey finishes where it started." % ZERO,
            ["It goes from A to C, to D, and back to A."], fig)]


def four_sides(rng):
    names, frame = setting(rng, PARALLELOGRAMS)
    fig = parallelogram(frame, names, above=True)

    def ask(ends, pair, steps, route):
        return ask_vector(ends, pair, names, steps, fig,
                          worked=parallelogram(frame, names, route=route))
    return [
        ask("AB", (0, 1), ["AB is parallel to OC and the same length."],
            "AB"),
        ask("OB", (1, 1), [by_way_of("OB", "A")], "OAB"),
        ask("AC", (-1, 1), [by_way_of("AC", "O")], "AOC"),
        ask("CA", (1, -1), [by_way_of("CA", "O")], "COA")]


def two_routes(rng):
    names, frame = setting(rng, PARALLELOGRAMS)
    if rng is None:
        names = "pq"
    p, q = names_of(names)
    mid = {"M": (F(1), HALF)}
    fig = parallelogram(frame, names, mid, above=True)

    def draw(route):
        return parallelogram(frame, names, mid, route=route)
    return [
        ask_vector("AM", (0, HALF), names, ["AM is half of AB, and %s = %s."
                                            % (vec("AB"), q)], fig,
                   worked=draw("AM")),
        ask_vector("OM", (1, HALF), names, [by_way_of("OM", "A")], fig,
                   worked=draw("OAM")),
        ask_vector("BM", (0, -HALF), names, ["%s goes the opposite way to %s."
                                             % (vec("BM"), vec("AM"))], fig,
                   worked=draw("BM")),
        question("through_other", "Go from O to M through B. Show that this "
                 "gives the same answer as going through A.",
                 "%s + %s − 1/2%s = %s, the same as going through A." % (
                     p, q, q, lin(names, (1, HALF))),
                 [by_way_of("OM", "B")], fig, draw("OBM"))]


def half_a_side(rng):
    names, frame = setting(rng)
    a, b = names_of(names)
    mid = {"M": (HALF, F(0))}
    fig = triangle(frame, names, mid, above=True, split=["MB"])

    def ask(ends, pair, steps, route):
        return ask_vector(ends, pair, names, steps, fig, worked=triangle(
            frame, names, mid, split=["MB"], route=route))
    return [
        ask("OM", (HALF, 0), ["OM is half of OA."], "OM"),
        ask("MA", (HALF, 0), ["MA is the other half of OA."], "MA"),
        ask("MB", (-HALF, 1), [by_way_of("MB", "O")], "MOB"),
        ask("BM", (HALF, -1), [by_way_of("BM", "O")], "BOM")]


def halfway(rng):
    names, frame = setting(rng)
    a, b = names_of(names)
    mid = {"M": MIDDLE}
    fig = triangle(frame, names, mid, above=True, split=["OM"])

    def draw(route):
        return triangle(frame, names, mid, split=["OM"], route=route)
    back = lin(names, (1, -1))
    total = "1/2(%s)" % lin(names, (1, 1))
    return [
        ask_vector("AB", (-1, 1), names, [by_way_of("AB", "O")], fig,
                   worked=draw("AOB")),
        ask_vector("AM", (-HALF, HALF), names, ["AM is half of AB."], fig,
                   result="1/2(%s)" % gap(names), worked=draw("AM")),
        ask_vector("OM", MIDDLE, names, [
            by_way_of("OM", "A"), "%s + 1/2(%s) = 1/2%s + 1/2%s" % (
                a, gap(names), a, b)], fig, result=total, worked=draw("OAM")),
        question("through_other", "Go from O to M through B. Show that this "
                 "gives the same answer as going through A.",
                 "%s + 1/2(%s) = %s, the same as going through A." % (
                     b, back, total),
                 [by_way_of("OM", "B"), "BM is half of BA."], fig,
                 draw("OBM"))]


# ---- D. Ratios along a line ------------------------------------------

def share(rng):
    def make(r):
        m, n = r.choice(RATIOS)
        one = point(r.choice((-3, -2, -1, 1, 2, 3)), r.choice((-3, -2, -1, 1,
                                                              2, 3)))
        need(abs(one[0]) != abs(one[1]))
        return m, n, one, point(r.randint(-5, 5), r.randint(-5, 5))
    m, n, one, a = chosen(rng, (2, 3, point(3, -2), point(1, 3)), make)
    whole, ap = stretch(one, m + n), stretch(one, m)
    k = F(m, m + n)
    fig = {"kind": "vectors", "study": "plane", "above": True,
           "points": {"A": [0, 0], "B": [12, 3], "P": [str(12 * k), str(
               3 * k)]}, "lines": [["A", "B"]]}
    given = "%s = %s and AP : PB = %d : %d." % (vec("AB"), col(whole), m, n)
    return [
        question("count_parts", [given, "How many equal parts does AB have?"],
                 str(m + n), ["%d + %d = %d" % (m, n, m + n)], fig),
        question("one_part", [given, "Find the column vector for one part."],
                 col(one), ["Divide both numbers by %d." % (m + n)], fig),
        question("shared_vector", [given, "Write %s as a column vector."
                                  % vec("AP")], col(ap),
                 ["AP is %d part%s." % (m, "" if m == 1 else "s")], fig),
        question("locate_point", [given, "A is the point %s. Find the "
                                  "coordinates of P." % at(a)],
                 at(move(a, ap)), ["%s + %s = %s" % (at(a), col(ap), at(
                     move(a, ap)))], fig)]


def ratio_letters(rng):
    names, frame = setting(rng)
    m, n = pick(rng, (3, 1), RATIOS)
    k = F(m, m + n)
    spot = {"P": along(A, B, k)}
    fig = triangle(frame, names, spot, dashed=["OP"], above=True)
    given = "AP : PB = %d : %d." % (m, n)
    a, b = names_of(names)

    def ask(ends, pair, steps, result="", route=""):
        return ask_vector(ends, pair, names, steps, fig, given, "divided_route",
                          result, triangle(frame, names, spot, dashed=["OP"],
                                           route=route))
    ab = "%s = %s" % (vec("AB"), gap(names))
    return [
        ask("AP", scale((-1, 1), k), [ab, "AP is %s of AB." % k],
            part(k, gap(names)), "AP"),
        ask("PB", scale((-1, 1), 1 - k), [ab, "PB is %s of AB." % (1 - k)],
            part(1 - k, gap(names)), "PB"),
        ask("OP", spot["P"], [by_way_of("OP", "A"), "%s + %s" % (
            a, part(k, gap(names)))], "", "OAP"),
        ask("BP", scale((1, -1), 1 - k), ["%s = %s" % (
            vec("BA"), lin(names, (1, -1))), "BP is %s of BA." % (1 - k)],
            part(1 - k, lin(names, (1, -1))), "BP")]


def past_end(rng):
    names, frame = setting(rng)
    m, n = pick(rng, (2, 1), ((2, 1), (3, 1), (1, 1), (3, 2), (4, 1), (1, 2)))
    k = F(n, m)
    c = along(A, B, 1 + k)
    fig = triangle(frame, names, {"C": c}, above=True, split=["BC"])
    given = "AB : BC = %d : %d." % (m, n)
    a, b = names_of(names)
    ac, bc = part(1 + k, gap(names)), part(k, gap(names))
    inside = "(%s)" % bc if k == 1 else bc

    def draw(route):
        return triangle(frame, names, {"C": c}, split=["BC"], route=route)
    return [
        ask_vector("AC", take(c, A), names, [
            "%s = %s" % (vec("AB"), gap(names)),
            "AC is %s times as long as AB." % (1 + k)], fig, given,
            "past_the_end", ac, draw("AC")),
        question("past_the_end", [given, "Go from O to C through B. Write %s, "
                                  "but do not simplify it." % vec("OC")],
                 "%s + %s" % (b, inside), [by_way_of("OC", "B"), "%s = %s" % (
                     vec("BC"), bc)], fig, draw("OBC")),
        question("past_the_end", [given, "Write %s in its simplest form."
                                  % vec("OC")], lin(names, c),
                 ["%s + %s" % (b, inside), "Collect the terms in %s and in %s." % (
                     a, b)], fig),
        question("why_negative", [given, "When %s is simplified, the number "
                                  "in front of %s is negative. Why?" % (
                                      vec("OC"), a)],
                 "AC is longer than AB, so %s = %s + %s takes away more than "
                 "one %s." % (vec("OC"), a, vec("AC"), a),
                 ["C is past B on the line from A."], fig)]


# ---- E. Compare and prove --------------------------------------------

def signs(k, name):
    """+ 2𝐛 or − 2𝐛, to follow another term."""
    return "%s %s%s" % ("−" if k < 0 else "+", times(abs(k)), name)


def coefficients(rng):
    def make(r):
        def n():
            return r.choice((-5, -4, -3, -2, 2, 3, 4, 5))
        k = r.choice((2, 3))
        return abs(n()), n(), n(), n(), k, abs(n()), n()
    same, x, front, y, k, p, q = chosen(rng, (2, 3, 2, -1, 2, 3, -2), make)
    a, b = names_of("ab")
    return [
        question("one_unknown", "x%s %s = %s%s %s. Find x." % (
            a, signs(same, b), times(x), a, signs(same, b)), "x = " + num(x),
            ["Compare the numbers in front of %s." % a]),
        question("one_unknown", "%s%s + y%s = %s%s %s. Find y." % (
            times(front), a, b, times(front), a, signs(y, b)),
            "y = " + num(y), ["Compare the numbers in front of %s." % b]),
        question("two_unknowns", "%d(p%s + q%s) = %s%s %s. Find p and q." % (
            k, a, b, times(k * p), a, signs(k * q, b)),
            "p = %s and q = %s" % (num(p), num(q)),
            ["%dp = %s" % (k, num(k * p)), "%dq = %s" % (k, num(k * q))]),
        question("why_not_parallel", "You can only compare the numbers in "
                 "front of %s and %s when the two vectors are not parallel. "
                 "Why?" % (a, b), "If they were parallel, different numbers "
                 "could give the same vector.",
                 ["If %s = 2%s, then 4%s and 2%s are the same vector." % (
                     b, a, a, b)])]


def mid_segment(rng):
    names, frame = setting(rng)
    spots = {"M": scale(A, HALF), "N": scale(B, HALF)}
    fig = triangle(frame, names, spots, above=True, split=["MN"])
    ab, mn = vec("AB"), vec("MN")

    def draw(route):
        return triangle(frame, names, spots, split=["MN"], route=route)
    half = "1/2(%s)" % gap(names)
    return [
        ask_vector("AB", (-1, 1), names, [by_way_of("AB", "O")], fig,
                   worked=draw("AOB")),
        ask_vector("MN", (-HALF, HALF), names, [
            by_way_of("MN", "O"), "%s = −1/2%s and %s = 1/2%s" % (
                vec("MO"), bold(names[0]), vec("ON"), bold(names[1]))], fig,
            result=half, worked=draw("MON")),
        question("prove_parallel", "Prove that MN is parallel to AB.",
                 "%s = %s = 1/2%s. One vector is a multiple of the other, so "
                 "MN is parallel to AB." % (mn, half, ab),
                 [by_way_of("MN", "O"), "%s = %s" % (ab, gap(names))], fig),
        question("compare_lengths", "How does the length of MN compare with "
                 "the length of AB?", "MN is half as long as AB.",
                 ["%s = 1/2%s" % (mn, ab)], fig)]


def changed_division(rng):
    names, frame = setting(rng)
    def make(r):
        k, g = r.sample((F(1, 3), F(1, 4), F(2, 3), F(3, 4), F(2, 5),
                         HALF), 2)
        need(k != HALF)
        return k, g
    k, g = chosen(rng, (F(1, 3), HALF), make)
    a, b = names_of(names)
    ab, mn = vec("AB"), vec("MN")

    def draw(n, route=()):
        return triangle(frame, names, {"M": scale(A, k), "N": scale(B, n)},
                        split=["MN"], route=route)
    good = "%s = %s%s and %s = %s%s." % (vec("OM"), k, a, vec("ON"), k, b)
    bad = "%s = %s%s and %s = %s%s." % (vec("OM"), k, a, vec("ON"), g, b)
    wrong = lin(names, (-k, g))
    return [
        ask_vector("MN", (-k, k), names, [by_way_of("MN", "O"), "−%s%s + %s%s"
                                          % (k, a, k, b)], draw(k), good,
                   result=part(k, gap(names)), worked=draw(k, "MON")),
        question("compare_lengths", [good, "Compare the direction and the "
                                     "length of MN with AB."],
                 "MN is parallel to AB and %s of its length." % k,
                 ["%s = %s%s" % (mn, k, ab)], draw(k)),
        question("parallel_reason", [bad, "Is MN parallel to AB? Give a "
                                     "reason."],
                 "No. %s = %s, which is not a multiple of %s." % (
                     mn, wrong, gap(names)),
                 ["The two numbers are different sizes."], draw(g)),
        question("restore_parallel", ["%s = %s%s and %s = t%s." % (
            vec("OM"), k, a, vec("ON"), b), "Find the value of t that makes "
            "MN parallel to AB."], "t = %s" % k,
            ["%s = t%s − %s%s" % (mn, b, k, a), "The two numbers must be the "
             "same size."], draw(HALF if k != HALF else F(1, 3)))]


def one_straight_line(rng):
    names, frame = setting(rng)
    m, n = pick(rng, (2, 1), RATIOS)
    k = F(m, m + n)
    p = along(A, B, k)
    fig = triangle(frame, names, above=True)
    given = "%s = %s." % (vec("OP"), lin(names, p))
    ap, ab = vec("AP"), vec("AB")
    return [
        ask_vector("AP", take(p, A), names, [
            by_way_of("AP", "O"), "Collect the terms and take out %s." % k],
            fig, given, result=part(k, gap(names))),
        ask_vector("AB", (-1, 1), names, [by_way_of("AB", "O")], fig,
                   given),
        question("prove_collinear", [given, "Prove that A, P and B are on one "
                                     "straight line."],
                 "%s = %s%s, so AP is parallel to AB. Both start at A, so A, P "
                 "and B are on one straight line." % (ap, k, ab),
                 ["%s = %s" % (ap, part(k, gap(names))), "%s = %s" % (
                     ab, gap(names))], fig,
                 triangle(frame, names, {"P": p}, dashed=["OP"])),
        question("find_division", [given, "Find AP : PB."], "%d : %d" % (m, n),
                 ["AP is %s of AB, so PB is %s of AB." % (k, 1 - k)], fig)]


def outside_point(rng):
    names, frame = setting(rng)
    n = pick(rng, 3, (2, 3, 4, 5))
    q = along(A, B, n)
    fig = triangle(frame, names, above=True)
    given = "%s = %s." % (vec("OQ"), lin(names, q))
    aq, bq, ab = vec("AQ"), vec("BQ"), vec("AB")
    return [
        ask_vector("AQ", take(q, A), names, [by_way_of("AQ", "O")], fig,
                   given, result=part(n, gap(names))),
        ask_vector("BQ", take(q, B), names, [by_way_of("BQ", "O")], fig,
                   given, result=part(n - 1, gap(names))),
        question("prove_beyond", [given, "Prove that Q is on the line AB "
                                  "extended past B."],
                 "%s = %d%s. Both start at A, so Q is on the line AB. AQ is "
                 "longer than AB, so Q is past B." % (aq, n, ab),
                 ["%s = %s" % (aq, part(n, gap(names)))], fig,
                 triangle(frame, names, {"Q": q}, dashed=["BQ"])),
        question("find_division", [given, "Find AB : BQ."], "1 : %d" % (n - 1),
                 ["%s = %s%s" % (bq, times(n - 1), ab)], fig)]


def diagonals(rng):
    names, frame = setting(rng, PARALLELOGRAMS)
    a, b = names_of(names)
    fig = parallelogram(frame, names, dashed=("OB", "AC"), above=True)
    total = "1/2(%s)" % lin(names, (1, 1))
    m_, n_ = "M is the midpoint of OB.", "N is the midpoint of AC."
    mid = MIDDLE

    def draw(extra, route, dashed=("OB", "AC")):
        return parallelogram(frame, names, extra, dashed, route)
    return [
        ask_vector("OB", (1, 1), names, [by_way_of("OB", "A")], fig,
                   worked=draw({}, "OAB", ())),
        ask_vector("OM", mid, names, ["OM is half of OB."], fig, m_,
                   result=total),
        question("through_other", [n_, "Write %s by going through A. Simplify "
                                   "your answer." % vec("ON")], total,
                 ["%s + 1/2%s" % (a, vec("AC")), "%s + 1/2(%s) = 1/2%s + "
                  "1/2%s" % (a, gap(names), a, b)], fig,
                 draw({"N": mid}, "OAN", ("AC",))),
        question("same_midpoint", [m_[:-1] + " and " + n_, "%s = %s. What does "
                                   "this prove about the diagonals of the "
                                   "parallelogram?" % (vec("OM"), vec("ON"))],
                 "M and N are the same point, so the diagonals cut each other "
                 "in half.", ["Two points with the same vector from O are the "
                              "same point."], fig, draw({"M": mid}, ()))]


# ---- F. Lines that cross ---------------------------------------------

def meeting(k):
    """How far along OM and AN they cross, when ON is k of OB.

    t is the fraction of OM and s the fraction of AN, from t/2 = 1 − s = ks.
    """
    s = 1 / (1 + F(k))
    t = 2 * (1 - s)
    assert scale(MIDDLE, t) == along(A, scale(B, k), s)
    return t, s


def ratio_of(part_, whole=1):
    """2 : 1 for a point 2/3 of the way along."""
    part_ = F(part_) / whole
    return "%d : %d" % (part_.numerator, part_.denominator
                        - part_.numerator)


def crossing(rng, k, last):
    names, frame = setting(rng)
    a, b = names_of(names)
    t, s = meeting(k)
    spots = {"M": MIDDLE, "N": scale(B, k), "X": scale(MIDDLE, t)}
    fig = triangle(frame, names, spots, above=True, split=["OM", "AN"])
    on = [] if k == HALF else ["%s = %s%s." % (vec("ON"), k, b)]
    ks = "%ss%s" % (k, b)
    first = "1/2t(%s)" % lin(names, (1, 1))
    second = "(1 − s)%s + %s" % (a, ks)
    ox, om, ax, an = map(vec, ("OX", "OM", "AX", "AN"))
    return [
        question("unknown_route", on + ["%s = t%s. Write %s in terms of t, %s "
                                        "and %s." % (ox, om, ox, a, b)],
                 first, ["%s = 1/2(%s)" % (om, lin(names, (1, 1)))], fig),
        question("unknown_route", on + ["%s = s%s. Write %s in terms of s, %s "
                                        "and %s." % (ax, an, ox, a, b)],
                 second, [by_way_of("OX", "A"), "%s = %s%s − %s" % (
                     an, k, b, a), "%s + s(%s%s − %s)" % (a, k, b, a)], fig),
        question("compare_routes", on + [
            "%s = t%s and %s = s%s. Find t and s by comparing two expressions "
            "for %s." % (ox, om, ax, an, ox)],
            "t = %s and s = %s" % (t, s),
            ["%s = %s" % (first, second),
             "Numbers in front of %s: 1/2t = 1 − s" % a,
             "Numbers in front of %s: 1/2t = %ss" % (b, k),
             "So 1 − s = %ss, which gives s = %s and t = %s." % (k, s, t)],
            fig),
        question("find_division", on + ["Find %s : %s." % last],
                 ratio_of(t if last[0] == "OX" else s),
                 ["t = %s" % t if last[0] == "OX" else "s = %s" % s,
                  "%s is %s of %s." % (
                      last[0], t if last[0] == "OX" else s,
                      "OM" if last[0] == "OX" else "AN")], fig)]


def lines_cross(rng):
    return crossing(rng, HALF, ("OX", "XM"))


def new_crossing(rng):
    return crossing(rng, pick(rng, F(1, 3), (F(1, 3), F(2, 3), F(1, 4),
                                            F(2, 5), F(3, 4))), ("AX", "XN"))


def missing_argument(rng):
    def make(r):
        x, y = r.choice(((2, -1), (3, -1), (1, -2), (3, 2), (1, 3), (2, 3),
                         (3, -2), (1, 2)))
        return x, y, r.choice((2, 3)), r.choice((3, 4, 5))
    x, y, m, j = chosen(rng, (2, -1, 2, 3), make)
    names = pick(rng, "ab", PAIRS)
    base = (F(x), F(y))
    ab, cd, ac, ad = map(vec, ("AB", "CD", "AC", "AD"))
    text = {n: lin(names, scale(base, k)) for n, k in (
        ("AB", 1), ("CD", m), ("AC", j), ("AD", j + m))}
    given = "%s = %s and %s = %s." % (ab, text["AB"], cd, text["CD"])
    more = "%s = %s, %s = %s and %s = %s." % (
        ab, text["AB"], cd, text["CD"], ac, text["AC"])
    size = "twice" if m == 2 else "%d times" % m
    return [
        question("what_follows", [given, "What do these vectors tell you "
                                  "about the lines AB and CD?"],
                 "They are parallel, and CD is %s as long as AB." % size,
                 ["%s = %d%s" % (cd, m, ab)]),
        question("same_line_why", [given, "Must A, B, C and D be on one "
                                   "straight line? Give a reason."],
                 "No. C might not be on the line through A and B.",
                 ["Parallel lines can be apart."]),
        question("prove_collinear", [more, "Prove that A, B, C and D are on "
                                     "one straight line."],
                 "%s = %d%s and both start at A, so C is on the line AB. %s = "
                 "%d%s starts at C, so D is on the line too." % (
                     ac, j, ab, cd, m, ab),
                 ["Show that the lines are parallel and share a point."]),
        question("write_route", [more, "Write %s in terms of %s." % (
            ad, both(names))], text["AD"], [by_way_of("AD", "C"), "%d%s + %d%s"
                                            " = %d%s" % (j, ab, m, ab, j + m,
                                                         ab)])]


# ---- G. Practice -----------------------------------------------------

def exam_one(rng):
    def make(r):
        m, n = r.choice(((1, 4), (2, 5), (3, 4), (1, 5), (4, 3), (5, 1)))
        return m, n, r.choice((F(3, 4), F(2, 3), F(3, 5), F(4, 5))), r.choice(
            (F(2, 5), F(1, 4), F(3, 7), F(5, 6), F(3, 8)))
    names, frame = setting(rng)
    m, n, f, g = chosen(rng, (1, 4, F(3, 4), F(2, 5)), make)
    k = F(m, m + n)
    p, q = along(A, B, k), along(B, A, 2)
    fig = triangle(frame, names, above=True)
    a, b = names_of(names)
    ab = vec("AB")
    back = lin(names, (1, -1))
    return [
        question("exam_divided", ["P divides AB so that AP : PB = %d : %d." % (
            m, n), "Find %s in terms of %s." % (vec("OP"), both(names))],
            lin(names, p), [by_way_of("OP", "A"), "%s + %s" % (
                a, part(k, gap(names)))], fig,
            triangle(frame, names, {"P": p}, dashed=["OP"])),
        question("exam_proof", ["%s = %s." % (vec("OQ"), lin(names, q)),
                                "Prove that A is the midpoint of BQ."],
                 "%s = %s and %s = %s. The vectors are equal, so A is halfway "
                 "from B to Q." % (vec("BA"), back, vec("AQ"), back),
                 [by_way_of("BA", "O"), by_way_of("AQ", "O")], fig,
                 triangle(frame, names, {"Q": q}, dashed=["AQ"])),
        question("exam_proof", ["%s = %s%s and %s = %s%s." % (
            vec("OM"), f, a, vec("ON"), f, b), "Prove that MN is parallel to "
            "AB."], "%s = %s = %s%s. One vector is a multiple of the other, so "
            "MN is parallel to AB." % (vec("MN"), part(f, gap(names)), f, ab),
            [by_way_of("MN", "O")], fig,
            triangle(frame, names, {"M": scale(A, f), "N": scale(B, f)},
                     split=["MN"])),
        question("point_on_line", ["%s = %s%s + k%s, and R is on the line AB."
                                   % (vec("OR"), g, a, b), "Find the value of "
                                   "k."], "k = %s" % (1 - g),
                 ["%s = k%s − %s%s" % (vec("AR"), b, 1 - g, a),
                  "This must be a multiple of %s." % gap(names)], fig)]


def exam_two(rng):
    def make(r):
        return (r.choice(((2, 3), (1, 2), (3, 1), (3, 4), (2, 5))),
                r.choice((3, 4, 5, 6)), r.choice((F(1, 4), F(1, 5), F(1, 7),
                                                  F(1, 9), F(2, 3))))
    names, frame = setting(rng)
    (m, n), far, k = chosen(rng, ((2, 3), 4, F(1, 4)), make)
    a, b = names_of(names)
    ab = vec("AB")
    f = F(m, m + n)
    inner = {"M": scale(A, f), "N": scale(B, f)}
    p = along(A, B, far)
    x = scale(MIDDLE, F(2, 3))
    third = {"M": MIDDLE, "X": x}
    t, s = meeting(k)
    cross = {"M": MIDDLE, "N": scale(B, k), "Y": scale(MIDDLE, t)}
    ax, an, ay = vec("AX"), vec("AN"), vec("AY")
    outside = "twice" if far == 3 else "%d times" % (far - 1)
    on, nb = k.numerator, k.denominator - k.numerator
    return [
        question("exam_proof", [
            "M is on OA with OM : MA = %d : %d. N is on OB with ON : NB = %d : "
            "%d." % (m, n, m, n), "Prove that MN is parallel to AB."],
            "%s = %s = %s%s. One vector is a multiple of the other, so MN is "
            "parallel to AB." % (vec("MN"), part(f, gap(names)), f, ab),
            ["%s = %s%s and %s = %s%s" % (vec("OM"), f, a, vec("ON"), f, b)],
            triangle(frame, names, inner, split=["MN"])),
        question("exam_proof", [
            "%s = %s." % (vec("OP"), lin(names, p)), "P is on the line through "
            "A and B. Prove this, and say exactly where P is."],
            "%s = %s = %d%s and both start at A, so P is on the line AB. It is "
            "past B, and BP is %s as long as AB." % (
                vec("AP"), part(far, gap(names)), far, ab, outside),
            [by_way_of("AP", "O")], triangle(frame, names),
            triangle(frame, names, {"P": p}, dashed=["BP"])),
        question("exam_midpoint", [
            "M is the midpoint of AB. X is on OM with OX : XM = 2 : 1.",
            "Prove that the line AX goes through the midpoint of OB."],
            "Call the midpoint N. %s = 1/2%s − %s and %s = 1/3%s − 2/3%s = "
            "2/3%s. Both start at A, so A, X and N are on one line." % (
                an, b, a, ax, b, a, an),
            ["%s = 1/2(%s)" % (vec("OM"), lin(names, (1, 1))),
             "%s = 1/3(%s)" % (vec("OX"), lin(names, (1, 1))),
             by_way_of("AX", "O")],
            triangle(frame, names, third, split=["OM", "AX"]),
            triangle(frame, names, {**third, "N": scale(B, HALF)},
                     split=["OM"], dashed=["AN"])),
        question("exam_crossing", [
            "M is the midpoint of AB. N is on OB with ON : NB = %d : %d. OM "
            "and AN cross at Y." % (on, nb), "Find OY : YM. Show all your "
            "working."], ratio_of(t),
            ["Let %s = t%s and %s = s%s." % (vec("OY"), vec("OM"), ay, an),
             "1/2t(%s) = (1 − s)%s + %ss%s" % (lin(names, (1, 1)), a, k, b),
             "1/2t = 1 − s and 1/2t = %ss" % k,
             "So s = %s and t = %s." % (s, t)],
            triangle(frame, names, cross, split=["OM", "AN"]))]


BUILDERS = (
    letters_for_numbers, chain, four_sides, two_routes, half_a_side, halfway,
    share, ratio_letters, past_end, coefficients, mid_segment,
    changed_division, one_straight_line, outside_point, diagonals,
    lines_cross, new_crossing, missing_argument, exam_one, exam_two,
)
