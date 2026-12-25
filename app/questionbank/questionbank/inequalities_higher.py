"""Inequalities v2: two conditions, regions and quadratic inequalities.

Role: generate · Part of: questionbank/inequalities · Pure

Stages 24 to 33 of docs/INEQUALITIES.txt, after the Foundation route. Regions
are built from their corners and quadratics from their roots, so every answer
is exact. Repeated roots and empty sets are kept as cases of their own.
"""

from fractions import Fraction as F

from .inequalities_work import (
    ans, answer, between, br, describe, drawn, grid, lin, num, number_line, outside,
    picture, plus, question, ray)
from .probability_work import chosen, need, pick


NONE, ALL = "No solutions", "All real numbers"


# ---- G. Two conditions -----------------------------------------------

def double(a, b, low, low_in, high, high_in, prompt="%s", draw=True):
    """low ≤ x < high, asked as three expressions through ax + b."""
    ends = [(a * low + b, low_in), (a * high + b, high_in)]
    if a < 0:
        ends.reverse()
    sign = lambda inside: "≤" if inside else "<"
    (left, left_in), (right, right_in) = ends
    chain = lambda x, y, middle: "%s %s %s %s %s" % (
        num(x), sign(left_in), middle, sign(right_in), num(y))
    lines = []
    if b:
        lines.append("%s %d %s all three parts: %s" % (
            "Subtract" if b > 0 else "Add", abs(b),
            "from" if b > 0 else "to", chain(left - b, right - b, lin(a))))
    turn = {"≤": "≥", "<": ">"}
    if a < 0:
        lines.append("Divide by %s and reverse both signs: %s %s x %s %s" % (
            num(a), num(high), turn[sign(left_in)], turn[sign(right_in)],
            num(low)))
        lines.append("Write the smaller number first.")
    elif a != 1:
        lines.append("Divide all three parts by %d." % a)
    case = low, low_in, high, high_in
    text = prompt % chain(left, right, lin(a, b, a < 0))
    if draw:
        return drawn("double", text, case, lines + [describe(case) + "."],
                     between(*case))
    return question("double", text, between(*case), lines,
                    worked=number_line(case))


def doubles(rng):
    ends = chosen(rng, ((-1, 5), (-2, 4), (-1, 4), (-3, 3)), lambda r: [
        (r.randint(-5, 0), r.randint(1, 5)) for _ in range(4)])
    a, m, n, b, p, c = chosen(rng, (2, 3, 2, 3, 2, 1), lambda r: (
        r.randint(1, 9), r.randint(2, 7), r.randint(2, 5), r.randint(1, 9),
        r.randint(2, 5), r.randint(1, 9)))
    need(len({tuple(e) for e in ends}) == 4)
    (p1, q1), (p2, q2), (p3, q3), (p4, q4) = ends
    return [double(1, a, p1, False, q1, True),
            double(m, 0, p2, True, q2, False),
            double(n, b, p3, False, q3, True),
            double(-p, c, p4, True, q4, False)]


def both_or_either(rng):
    a, b, k = chosen(rng, (-1, 3, 2), lambda r: (
        r.randint(-4, 0), r.randint(1, 4), r.randint(-4, 4)))
    inside = a, False, b, True

    def ask(first, word, second, parts, result, steps):
        return drawn("combine", "%s %s %s" % (answer(*first), word,
                                              answer(*second)), parts, steps,
                     result)
    left, right = ("<", a), ("≥", b)
    return [
        ask((">", a), "and", ("≤", b), [inside], between(*inside),
            ["“And” means that both parts are true.",
             "Set notation: {x : %s}" % between(*inside)]),
        ask(left, "or", right, [ray(*left), ray(*right)],
            "x < %s or x ≥ %s" % (num(a), num(b)),
            ["“Or” means that at least one part is true.",
             "Set notation: {x : x < %s} ∪ {x : x ≥ %s}" % (num(a), num(b))]),
        ask(("<", k), "and", ("≥", k), [], NONE,
            ["No number is below %s and also %s or more." % (num(k), num(k)),
             "Set notation: ∅"]),
        ask(("≤", k), "or", (">", k), [(None, False, None, False)], ALL,
            ["Every number is either %s or less, or more than %s."
             % (num(k), num(k)), "The whole line is marked."])]


# ---- H. Regions ------------------------------------------------------

def testing_points(rng):
    m, c, p, q = chosen(rng, (2, 1, 1, 2), lambda r: (
        r.choice((1, 2, 3)), r.randint(-3, 3), r.randint(1, 3),
        r.randint(1, 3)))
    sign = pick(rng, "<", "<>")
    need(c)
    line = lambda x: m * x + c
    points = [(p, line(p) - 1), (p, line(p)), (p, line(p) + 1),
              (-q, line(-q) - 1)]
    need(max(abs(v) for point in points for v in point) <= 5)
    rows = []
    for i, (x, y) in enumerate(points):
        value = line(x)
        yes = y < value if sign == "<" else y > value
        # The line at the edges of the grid, for the shaded side.
        rows.append(question(
            "test_point", "Does (%s, %s) satisfy y %s %s?" % (
                num(x), num(y), sign, lin(m, c)), "Yes" if yes else "No",
            ["%s × %s %s = %s" % (num(m), br(x), plus(c), num(value))
             if m != 1 else "%s %s = %s" % (num(x), plus(c), num(value)),
             "%s %s %s is %s." % (num(y), sign, num(value),
                                  "true" if yes else "false")],
            worked=grid([("y", m, c, True)], half_plane(m, c, sign == "<"),
                        points) if i == 0 else None))
    return rows


SIDE = 5                     # the grid runs from −5 to 5 both ways


def clip(corners, inside, cross):
    """Keep the part of a polygon on one side of a line."""
    kept = []
    for a, b in zip(corners, corners[1:] + corners[:1]):
        if inside(a):
            kept.append(a)
        if inside(a) != inside(b):
            kept.append(cross(a, b))
    return kept


def half_plane(m, c, below, corners=None):
    """The part of the grid below or above y = mx + c, as a polygon."""
    corners = corners or [(-SIDE, -SIDE), (SIDE, -SIDE), (SIDE, SIDE),
                          (-SIDE, SIDE)]
    gap = lambda p: (m * p[0] + c - p[1]) * (1 if below else -1)

    def cross(a, b):
        t = F(gap(a)) / (gap(a) - gap(b))
        return a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])
    found = clip(corners, lambda p: gap(p) >= 0, cross)
    return [[float(v) for v in point] for point in found]


def one_side(rng):
    k, v, m, c = chosen(rng, (2, -1, 1, 1), lambda r: (
        r.choice([n for n in range(-3, 4) if n]),
        r.choice([n for n in range(-3, 4) if n]), r.choice((1, 2, -1, -2)),
        r.choice([n for n in range(-3, 4) if n])))
    square = [[v, -SIDE], [SIDE, -SIDE], [SIDE, SIDE], [v, SIDE]]

    def ask(text, bound, shade, result, steps):
        return question("shade_side", text, result, steps, figure=grid(),
                        worked=grid([bound], shade))
    origin = "Test (0, 0): 0 %s %s is %s, so shade the side %s it."
    slope = lin(m, c)

    def tested(sign):
        yes = 0 <= c if sign == "≤" else 0 > c
        return origin % (sign, num(c), "true" if yes else "false",
                         "with" if yes else "without")
    return [
        ask("y < %s" % num(k), ("y", 0, k, True), half_plane(0, k, True),
            "Dashed line y = %s, shaded below" % num(k),
            ["< does not include the line."]),
        ask("x ≥ %s" % num(v), ("x", v, False), square,
            "Solid line x = %s, shaded to the right" % num(v),
            ["≥ includes the line."]),
        ask("y ≤ %s" % slope, ("y", m, c, False), half_plane(m, c, True),
            "Solid line y = %s, shaded below" % slope, [tested("≤")]),
        ask("y > %s" % slope, ("y", m, c, True), half_plane(m, c, False),
            "Dashed line y = %s, shaded above" % slope, [tested(">")])]


def a_region(rng):
    s, p, q, t = chosen(rng, (4, 1, 1, 4), lambda r: (
        r.randint(2, 5), r.randint(1, 3), r.randint(-3, 2), r.randint(1, 5)))
    need(p < s and q + 1 < t)

    def ask(texts, bounds, corners, note):
        return question(
            "shade_region", "%s, %s and %s" % texts,
            "Triangle with corners %s, %s and %s" % tuple(
                "(%s, %s)" % (num(x), num(y)) for x, y in corners), [note],
            figure=grid(), worked=grid(bounds, corners))
    axes = ("x", 0, False), ("y", 0, 0, False)
    everything = "All three edges are included."
    return [
        ask(("x ≥ 0", "y ≥ 0", "x + y ≤ %d" % s), (*axes, ("y", -1, s, False)),
            ((0, 0), (s, 0), (0, s)), everything),
        ask(("x ≥ 0", "y ≥ 0", "x + y < %d" % s), (*axes, ("y", -1, s, True)),
            ((0, 0), (s, 0), (0, s)),
            "The sloping edge is not included, and nor are its two ends."),
        ask(("x ≥ %d" % p, "y ≥ 0", "x + y ≤ %d" % s),
            (("x", p, False), axes[1], ("y", -1, s, False)),
            ((p, 0), (s, 0), (p, s - p)), everything),
        ask(("y ≥ %s" % num(q), "y ≤ x", "x ≤ %d" % t),
            (("y", 0, q, False), ("y", 1, 0, False), ("x", t, False)),
            ((q, q), (t, q), (t, t)), everything)]


# ---- I. Quadratic inequalities ---------------------------------------

def factor(root):
    return "(x %s)" % plus(-root) if root else "x"


def product(p, q):
    return factor(p) + factor(q) if p else "x" + factor(q)


def square(a, b, c):
    """x² + x − 6 or 6 − x − x²."""
    x = lambda v: "" if abs(v) == 1 else num(abs(v))
    if a < 0:
        text = num(c)
        if b:
            text += " %s %sx" % ("−" if b < 0 else "+", x(b))
        return text + " − x²"
    text = "x²"
    if b:
        text += " %s %sx" % ("−" if b < 0 else "+", x(b))
    return text + (" " + plus(c) if c else "")


def solution(p, q, sign, up=True):
    """The set where a quadratic with roots p < q has this sign."""
    equal, low = sign in "≤≥", sign in "<≤"
    if low == up:
        case = p, equal, q, equal
        return between(*case), [case]
    return outside(p, q, equal), [(None, False, p, equal),
                                  (q, equal, None, False)]


def curve_line(p, q, sign, up=True):
    parts = solution(p, q, sign, up)[1]
    return number_line(*parts)


def positive_graph(rng):
    p, q = chosen(rng, (-2, 3), lambda r: (-r.randint(1, 4), r.randint(1, 4)))
    need(rng is None or p != -q)
    seen = picture("curve", True, rule=[1, -p - q, p * q], roots=[p, q])
    text = product(p, q)
    rows = []
    for sign in "><≥≤":
        result, parts = solution(p, q, sign)
        above = sign in ">≥"
        rows.append(question(
            "read_graph", "%s %s 0" % (text, sign), result,
            ["The graph is %s the x-axis %s." % (
                "above" if above else "below",
                "outside the two roots" if above else "between the two roots"),
             "At the roots y = 0, so they are %sincluded." % (
                 "" if sign in "≤≥" else "not ")], figure=seen,
            worked=number_line(*parts)))
    return rows


def explain(p, q, sign, up=True):
    low = sign in "<≤"
    test = (p + q) // 2 if q - p > 1 else F(p + q, 2)
    value = (test - p) * (test - q) * (1 if up else -1)
    return ["The roots are %s and %s." % (num(p), num(q)),
            "x² has a %s coefficient, so the graph is %s 0 between them." % (
                "positive" if up else "negative", "below" if up else "above"),
            "Check: x = %s gives %s, so it is %s solution." % (
                num(test), num(value),
                "a" if (value < 0) == low else "not a")]


def solving_quadratics(rng):
    p, q, u, v = chosen(rng, (1, 4, -3, 2), lambda r: (
        r.randint(-3, 3), r.randint(2, 6), r.randint(-6, -1),
        r.randint(1, 5)))
    need(p < q - 1 and p and u != -v and (p, q) != (u, v))
    b, c = -u - v, u * v

    def ask(text, sign, roots, up=True, steps=()):
        return question("quadratic", "%s %s 0" % (text, sign),
                        solution(*roots, sign, up)[0],
                        list(steps) + explain(*roots, sign, up),
                        worked=curve_line(*roots, sign, up)
                        if max(map(abs, roots)) <= 5 else None)
    return [
        ask(product(p, q), "<", (p, q)), ask(product(p, q), "≥", (p, q)),
        ask(square(1, b, c), "≤", (u, v), True,
            ["Factorise: %s" % product(u, v)]),
        ask(square(-1, -b, -c), ">", (u, v), False,
            ["%s = −%s" % (square(-1, -b, -c), product(u, v))])]


def touching(rng):
    k = pick(rng, 2, [n for n in range(-9, 10) if n])
    text = factor(k) + "²"
    rows = []
    for sign, result, why in (
            ("<", NONE, "A square is never negative."),
            ("≤", "x = %s" % num(k), "A square is 0 only when x = %s."
             % num(k)),
            (">", "All real numbers except %s" % num(k),
             "A square is positive, except when x = %s." % num(k)),
            ("≥", ALL, "A square is always 0 or more.")):
        rows.append(question(
            "repeated_root", "%s %s 0" % (text, sign), result, [why],
            worked=picture("curve", rule=[1, -2 * k, k * k], roots=[k],
                           sketch=True) if sign == "<" else None))
    return rows


def practice_three(rng):
    low, high, a, b = chosen(rng, (-2, 2, 3, 4), lambda r: (
        r.randint(-5, 0), r.randint(1, 5), r.randint(2, 5),
        r.randint(1, 12)))
    p, q = chosen(rng, (-1, 6), lambda r: (-r.randint(1, 6),
                                           r.randint(1, 9)))
    s = pick(rng, 4, range(3, 9))
    k, j = chosen(rng, (3, 5), lambda r: (r.randint(1, 7), r.randint(3, 9)))
    need(p != -q)
    first = double(-a, b, low, False, high, True, "Solve %s.", draw=False)
    side = square(1, -p - q, 0)
    counts = list(range(s, 0, -1))
    area = j * (j + k)
    return [
        first,
        question("quadratic", "Solve %s > %d." % (side, -p * q),
                 outside(p, q, False),
                 ["Make one side 0: %s > 0" % square(1, -p - q, p * q),
                  "Factorise: %s > 0" % product(p, q)]
                 + explain(p, q, ">")[:2]),
        question("count_pairs", "x and y are integers. How many pairs (x, y) "
                 "satisfy x ≥ 0, y ≥ 0 and x + y < %d?" % s, sum(counts),
                 ["When x = 0, y can be 0 to %d. That is %d pairs."
                  % (s - 1, s), "Each time x goes up by 1 there is one fewer.",
                  "%s = %d" % (" + ".join(map(str, counts)), sum(counts))]),
        question("quadratic_context", "A rectangle is x cm wide and x + %d cm "
                 "long. Its area is at most %d cm². Find all the possible "
                 "values of x." % (k, area), "0 < x ≤ %d" % j,
                 ["x(x + %d) ≤ %d" % (k, area),
                  "%s ≤ 0" % square(1, k, -area),
                  "%s ≤ 0, so −%d ≤ x ≤ %d." % (product(-k - j, j), k + j, j),
                  "A width must be positive, so x > 0."])]


# ---- J. A number in front of x² --------------------------------------

def leading_text(a, b, c):
    """2x² + 5x − 3, or 2 + 5x − 3x² when a is negative."""
    middle = " %s %s" % ("−" if b < 0 else "+", lin(abs(b))) if b else ""
    if a < 0:
        return "%s%s − %dx²" % (num(c), middle, -a)
    return "%dx²%s%s" % (a, middle, " " + plus(c) if c else "")


def two_ends(low, high, sign, up=True):
    """The solutions as text, with exact ends."""
    equal, less = sign in "≤≥", sign in "<≤"
    if less == up:
        mark = "≤" if equal else "<"
        return "%s %s x %s %s" % (ans(low), mark, mark, ans(high))
    return "x %s %s or x %s %s" % ("≤" if equal else "<", ans(low),
                                    "≥" if equal else ">", ans(high))


def leading(rng):
    """Brackets given, the same quadratic expanded, rearranged, negative."""
    def draw(r):
        a, b, c = r.randint(2, 5), r.randint(1, 9), r.randint(1, 6)
        d, e, f = r.choice((2, 3, 5)), r.randint(1, 7), r.randint(1, 6)
        g, h, k = r.choice((2, 3, 4, 5)), r.randint(1, 7), r.randint(1, 5)
        return a, b, c, d, e, f, g, h, k
    a, b, c, d, e, f, g, h, k = chosen(rng, (2, 1, 3, 3, 2, 4, 3, 1, 2), draw)
    # (ax − b)(x + c), (dx + e)(x − f) and (gx + h)(x − k), no common factor.
    need(b % a and e % d and h % g)
    need(all(F(p, q).denominator == q for p, q in ((b, a), (e, d), (h, g))))
    need(a * c != b and d * f != e and g * k != h)
    need((d, e, f) != (g, h, k))
    first = "(%s)(%s)" % (lin(a, -b), lin(1, c))
    opened = leading_text(a, a * c - b, -b * c)
    second = "(%s)(%s)" % (lin(d, e), lin(1, -f))
    third = "(%s)(%s)" % (lin(g, h), lin(1, -k))
    zero = lambda low, high: "The brackets are zero at x = %s and x = %s." % (
        ans(low), ans(high))
    shape = ("The number in front of x² is %s, so the graph is %s 0 between "
             "them.")
    up, down = shape % ("positive", "below"), shape % ("negative", "above")
    ends1 = F(-c), F(b, a)
    ends2 = F(-e, d), F(f)
    ends3 = F(-h, g), F(k)
    move = e - d * f
    return [
        question("leading", "%s < 0" % first, two_ends(*ends1, "<"),
                 [zero(*ends1), up]),
        question("leading", "%s ≥ 0" % opened, two_ends(*ends1, "≥"),
                 ["Factorise: %s ≥ 0" % first, zero(*ends1), up]),
        question("leading", "%s ≤ %d" % (leading_text(d, move, 0), e * f),
                 two_ends(*ends2, "≤"),
                 ["Make one side 0: %s ≤ 0" % leading_text(d, move, -e * f),
                  "Factorise: %s ≤ 0" % second, zero(*ends2), up]),
        question("leading", "%s > 0" % leading_text(-g, g * k - h, h * k),
                 two_ends(*ends3, ">", False),
                 ["Factorise: −%s > 0" % third, zero(*ends3), down])]


BUILDERS = (
    doubles, both_or_either, testing_points, one_side, a_region,
    positive_graph, solving_quadratics, touching, practice_three, leading)
