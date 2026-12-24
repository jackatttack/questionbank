"""Vectors v1, stages 1 to 12: arrows, columns and tests for parallel.

Role: generate · Part of: questionbank/transformations · Pure

This is also the ladder's public face: KEY, TOPIC and sections(seed). Built to
docs/TRANSFORM_VECTOR.txt. Routes and proofs, stages 13 to 32, are in
vector_proof.py. A builder is called with rng None for the authored Set A.
"""

from fractions import Fraction as F

from . import ladder_kit
from . import vector_plan as plan
from . import vector_proof
from .probability_work import chosen, need
from .transform_work import (
    add, arrow, asker, at, col, dot, grid, length, minus, num, point, points,
    take, times, walk, window)
from .vector_work import bold, times as front, vec


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION

question = asker(plan)

O = point(0, 0)
HALF = F(1, 2)
WIDE = dict(wide=20, tall=14)
a_, b_, c_, p_, q_, r_, u_, x_ = (bold(n) for n in "abcpqrux")


def signed(rng, sizes):
    return rng.choice(list(sizes)) * rng.choice((1, -1))


def arrow_of(rng, most=5):
    """A vector with two different sizes and no zero."""
    v = point(signed(rng, range(1, most + 1)), signed(rng, range(1, most + 1)))
    need(abs(v[0]) != abs(v[1]))
    return v


def whole(rng, reach=5):
    return point(rng.randint(-reach, reach), rng.randint(-reach, reach))


def let(**vectors):
    """𝐚 = [3, −2] and 𝐛 = [−5, 4]."""
    found = ["%s = %s" % (bold(n), col(v)) for n, v in vectors.items()]
    if len(found) == 1:
        return found[0] + "."
    return ", ".join(found[:-1]) + " and " + found[-1] + "."


def sums(*pairs):
    """3 + (−5) = −2 and −2 + 4 = 2, from the parts of the vectors."""
    lines = []
    for k in (0, 1):
        parts = [v[k] for v in pairs]
        text = num(parts[0]) + "".join(
            " + %s" % (num(p) if p >= 0 else "(%s)" % num(p))
            for p in parts[1:])
        lines.append("%s = %s" % (text, num(sum(parts))))
    return " and ".join(lines)


def journey(box, start, *moves):
    """Arrows tip to tail, and the single arrow that replaces them."""
    spots = [start]
    for v in moves:
        spots.append(add(spots[-1], v))
    arrows = [arrow(p, q) for p, q in zip(spots, spots[1:])]
    if spots[-1] != start:
        arrows.append(arrow(start, spots[-1], "image"))
    return grid(box, dots=[dot(start, "S")], arrows=arrows)


# ---- A. Arrows and columns -------------------------------------------

def between(name, p, q, fig, code="between_points"):
    v = take(q, p)
    return question(code, "Write %s as a column vector." % vec(name), col(v),
                    ["From %s to %s is %s." % (name[0], name[1], walk(v))],
                    fig)


def agree(rng):
    def make(r):
        v = arrow_of(r, 4)
        a, c = whole(r, 4), whole(r, 4)
        spots = a, add(a, v), c, add(c, v)
        side = (c[0] - a[0]) * v[1] - (c[1] - a[1]) * v[0]
        need(len(set(spots)) == 4 and abs(side) >= 6)
        need(all(abs(k) <= 5 for p in spots for k in p))
        return spots
    a, b, c, d = chosen(rng, points((1, 1), (4, 3), (-2, 0), (1, 2)), make)
    v = take(b, a)
    fig = grid(6, above=True, dots=[dot(p, n) for p, n in zip(
        (a, b, c, d), "ABCD")], arrows=[arrow(a, b), arrow(c, d)])
    return [
        between("AB", a, b, fig), between("CD", c, d, fig),
        question("equal_vectors", "Are %s and %s equal vectors? Give a "
                 "reason." % (vec("AB"), vec("CD")),
                 "Yes. Both are %s." % col(v),
                 ["They start in different places, but the move is the same."],
                 fig),
        question("opposite_vector", "Is %s equal to %s? Give a reason." % (
            vec("DC"), vec("AB")), "No. %s is %s." % (
                vec("DC"), col(minus(v))),
                 ["It has the same length but goes the opposite way."], fig)]


def go_back(rng):
    def make(r):
        x, y = r.choice(((3, 4), (4, 3), (6, 8), (8, 6), (5, 12), (12, 5)))
        v = point(x * r.choice((1, -1)), y * r.choice((1, -1)))
        b = whole(r, 4)
        need(take(b, v)[0] * take(b, v)[1])
        return v, b
    v, b = chosen(rng, (point(-4, 3), point(1, 1)), make)
    a = take(b, v)
    size = length(O, v)
    given = "%s = %s." % (vec("AB"), col(v))
    x, y = (int(abs(k)) for k in v)
    pythagoras = "%d² + %d² = %d and √%d = %s" % (x, y, x * x + y * y,
                                                  x * x + y * y, size)
    return [
        question("reverse_vector", [given, "Write %s." % vec("BA")],
                 col(minus(v)), ["%s goes the opposite way." % vec("BA")]),
        question("find_start", [given, "B is the point %s. Find the "
                                "coordinates of A." % at(b)], at(a),
                 ["Start at B and use %s." % vec("BA"),
                  "Go %s from %s." % (walk(minus(v)), at(b))]),
        question("vector_length", [given, "Find the length of AB."], size,
                 [pythagoras]),
        question("vector_length", [given, "Find the length of BA."], size,
                 ["Going back does not change the length."])]


def build_arrow(rng):
    def make(r):
        a, b = arrow_of(r, 3), arrow_of(r, 3)
        need(a[0] * b[1] != a[1] * b[0])
        for moves in ((a, b), (b, a), (a, a), (a, minus(b))):
            spot = O
            for v in moves:
                spot = add(spot, v)
                need(all(abs(k) <= 5 for k in spot))
            need(spot != O)
        return a, b
    a, b = chosen(rng, points((2, 1), (-1, 3)), make)
    given = let(a=a, b=b)
    blank = grid(5, dots=[dot(O, "S")])

    def ask(text, first, second, step):
        return question(
            "draw_journey", [given, "Draw %s. Write the single vector from "
                             "start to finish." % text],
            col(add(first, second)), [step], blank,
            journey(5, O, first, second))
    return [
        ask("%s, then %s" % (a_, b_), a, b, sums(a, b)),
        ask("%s, then %s" % (b_, a_), b, a, "The order does not change the "
            "finish."),
        ask("%s twice" % a_, a, a, sums(a, a)),
        ask("%s, then the reverse of %s" % (a_, b_), a, minus(b),
            "The reverse of %s is %s." % (b_, col(minus(b))))]


def add_up(rng):
    def make(r):
        a, b, c = (arrow_of(r, 6) for _ in range(3))
        total = add(add(a, b), c)
        need(add(a, b) != O and add(b, c) != O and total != O)
        need(len({add(a, b), add(b, c), total}) == 3)
        return a, b, c
    a, b, c = chosen(rng, points((3, -2), (-5, 4), (1, -1)), make)
    given = let(a=a, b=b, c=c)
    total = add(add(a, b), c)
    return [
        question("add_columns", [given, "Work out %s + %s." % (a_, b_)],
                 col(add(a, b)), [sums(a, b)]),
        question("add_columns", [given, "Work out %s + %s." % (b_, c_)],
                 col(add(b, c)), [sums(b, c)]),
        question("add_columns", [given, "Work out %s + %s + %s." % (
            a_, b_, c_)], col(total), [sums(a, b, c)]),
        question("close_journey", [given, "A journey is %s, then %s, then %s. "
                                   "Which vector goes straight back to the "
                                   "start?" % (a_, b_, c_)],
                 col(minus(total)), ["The journey ends %s from the start."
                                     % walk(total)])]


def multiply(rng):
    def make(r):
        a = point(signed(r, (2, 4, 6)), signed(r, (2, 4, 6)))
        need(abs(a[0]) != abs(a[1]))
        return a, F(r.choice((2, 3))), HALF, F(-1), F(-3, 2)
    a, *ks = chosen(rng, (point(6, -4), F(2), HALF, F(-1), F(-3, 2)), make)
    rows = []
    for i, k in enumerate(ks):
        steps = ["Change both signs."] if k == -1 else [
            "%s × %s = %s and %s × %s = %s" % (
                front(k), num(a[0]) if a[0] > 0 else "(%s)" % num(a[0]),
                num(a[0] * k), front(k),
                num(a[1]) if a[1] > 0 else "(%s)" % num(a[1]),
                num(a[1] * k))]
        end = times(a, k)
        box = window([a, end], wide=24, tall=22)
        rows.append(question(
            "multiply_column" if i < 2 else "negative_column",
            [let(a=a), "Work out %s%s." % (front(k), a_)], col(end), steps,
            None, grid(box, arrows=[arrow(O, end, "image"), arrow(O, a)]
                       if abs(k) > 1 or k < 0 else
                       [arrow(O, a), arrow(O, end, "image")])))
    return rows


def subtract(rng):
    def make(r):
        a, b = arrow_of(r, 5), arrow_of(r, 5)
        need(a[0] * b[1] != a[1] * b[0])
        return a, b
    a, b = chosen(rng, points((2, -3), (-1, 4)), make)
    given = let(a=a, b=b)

    def less(first, second, name, other):
        end = add(first, minus(second))
        box = window([first, end], wide=24, tall=22)
        return question(
            "subtract_columns", [given, "Work out %s − %s." % (name, other)],
            col(end), ["The reverse of %s is %s." % (other, col(minus(
                second))), sums(first, minus(second))], None,
            journey(box, O, first, minus(second)))
    return [
        question("negative_column", [given, "Work out −%s." % b_],
                 col(minus(b)), ["Change both signs."]),
        less(a, b, a_, b_), less(b, a, b_, a_),
        question("zero_column", [given, "Work out %s − %s." % (a_, a_)],
                 "[0, 0]", ["Going there and back ends at the start."])]


def missing_move(rng):
    def make(r):
        a, b, c = (whole(r, 5) for _ in range(3))
        need(all(all(take(p, q)) for p, q in ((b, a), (c, b), (c, a))))
        u, v = take(b, a), take(c, a)
        need(abs(u[0] * v[1] - u[1] * v[0]) >= 6)
        return a, b, c
    a, b, c = chosen(rng, points((-2, 1), (3, 2), (4, -1)), make)
    fig = grid(6, above=True, dots=[dot(p, n) for p, n in zip((a, b, c),
                                                              "ABC")])
    ab, bc, ac = vec("AB"), vec("BC"), vec("AC")
    return [
        between("AB", a, b, fig), between("BC", b, c, fig),
        between("AC", a, c, fig),
        question("missing_move", "You know %s and %s. How can you work out %s "
                 "without using the grid?" % (ac, ab, bc),
                 "%s = %s − %s" % (bc, ac, ab),
                 ["%s + %s = %s" % (ab, bc, ac)], fig)]


def columns_alone(rng):
    def make(r):
        p, q = arrow_of(r, 6), arrow_of(r, 6)
        need(add(p, q) != O and add(p, minus(q)) != O)
        return p, q
    p, q = chosen(rng, points((-3, 5), (2, -1)), make)
    given = let(p=p, q=q)
    r = take(q, p)
    return [
        question("add_columns", [given, "Work out %s + %s." % (p_, q_)],
                 col(add(p, q)), [sums(p, q)]),
        question("subtract_columns", [given, "Work out %s − %s." % (p_, q_)],
                 col(take(p, q)), [sums(p, minus(q))]),
        question("subtract_columns", [given, "Work out 2%s − %s." % (
            q_, p_)], col(take(times(q, 2), p)),
            ["2%s = %s" % (q_, col(times(q, 2))),
             sums(times(q, 2), minus(p))]),
        question("solve_simple", [given, "%s + %s = %s. Find %s." % (
            p_, r_, q_, r_)], col(r),
            ["%s = %s − %s" % (r_, q_, p_), sums(q, minus(p))])]


# ---- B. Combine, and test for parallel -------------------------------

def combine(rng):
    def make(r):
        a, b = arrow_of(r, 5), arrow_of(r, 6)
        need(all(v % 2 == 0 for v in b))
        need(all((y - x) % 2 == 0 for x, y in zip(a, b)))
        need(b != a and add(a, b) != O)
        return a, b, r.choice((2, 3, 4)), -r.choice((2, 3))
    a, b, k, m = chosen(rng, (point(2, -4), point(6, 2), 3, -2), make)
    given = let(a=a, b=b)
    many = "%s%s" % (front(k), a_)
    ka, half, both = times(a, k), times(b, HALF), add(a, b)
    x = times(take(b, a), HALF)
    return [
        question("combine_columns", [given, "Work out %s + %s." % (
            many, b_)], col(add(ka, b)), ["%s = %s" % (many, col(ka)),
                                          sums(ka, b)]),
        question("combine_columns", [given, "Work out 1/2%s − %s." % (
            b_, a_)], col(take(half, a)), ["1/2%s = %s" % (b_, col(half)),
                                           sums(half, minus(a))]),
        question("combine_columns", [given, "Work out %s(%s + %s)." % (
            front(m), a_, b_)], col(times(both, m)),
            ["%s + %s = %s" % (a_, b_, col(both)),
             "Multiply both numbers by %s." % num(m)]),
        question("solve_column", [given, "2%s + %s = %s. Find %s." % (
            x_, a_, b_, x_)], col(x),
            ["2%s = %s − %s = %s" % (x_, b_, a_, col(take(b, a))),
             "Halve both numbers."])]


def parallels(rng):
    def make(r):
        u = arrow_of(r, 5)
        need(abs(u[0]) > 1 and abs(u[1]) > 1)
        ks = [F(r.choice((2, 3, 4))), F(-r.choice((2, 3))), HALF]
        w = times(u, 2)
        bad = r.choice(((w[0], w[1] + signed(r, (1, 2))),
                        (w[0] + signed(r, (1, 2)), w[1])))
        need(all(bad))
        need(bad[0] * u[1] != bad[1] * u[0])
        rows = ks + [None]
        r.shuffle(rows)
        return u, rows, bad
    u, ks, bad = chosen(rng, (point(2, -3), [F(3), F(-2), HALF, None],
                              point(4, -5)), make)
    rows = []
    for k in ks:
        v = times(u, k) if k else bad
        line = [let(u=u), "Is %s a multiple of %s? If it is, write the "
                "multiple. If not, explain why." % (col(v), u_)]
        if k:
            rows.append(question(
                "parallel_multiple", line, "Yes. It is %s%s." % (front(k),
                                                                 u_),
                ["%s ÷ %s = %s and %s ÷ %s = %s" % (
                    num(v[0]), wrap(u[0]), num(k), num(v[1]), wrap(u[1]),
                    num(k))]))
        else:
            x, y = F(v[0]) / u[0], F(v[1]) / u[1]
            rows.append(question(
                "parallel_multiple", line, "No. The top number is multiplied "
                "by %s but the bottom number by %s." % (frac(x), frac(y)),
                ["Both numbers must have the same multiplier."]))
    return rows


def wrap(value):
    return num(value) if value >= 0 else "(%s)" % num(value)


def frac(value):
    return str(F(value)).replace("-", "−")


def one_line(rng):
    def make(r):
        v = point(signed(r, (1, 2, 3)), signed(r, (1, 2, 3)))
        need(abs(v[0]) != abs(v[1]))
        a, k = whole(r, 4), r.choice((2, 3))
        b, c = add(a, v), add(a, times(v, k))
        m = r.choice([n for n in (2, 3) if n != k] + [4])
        d = add(add(a, times(v, m)), r.choice(points((0, 1), (0, -1), (1, 0),
                                                    (-1, 0))))
        w = take(d, a)
        need(w[0] * v[1] != w[1] * v[0] and len({a, b, c, d}) == 4)
        window([a, b, c, d], **WIDE)
        return a, b, c, d, k
    a, b, c, d, k = chosen(rng, points((1, 2), (3, 5), (7, 11), (5, 9))
                           + (3,), make)
    fig = grid(window([a, b, c, d], **WIDE), above=True, dots=[
        dot(p, n) for p, n in zip((a, b, c, d), "ABCD")])
    ab, ac = vec("AB"), vec("AC")
    return [
        between("AB", a, b, fig), between("AC", a, c, fig),
        question("collinear_test", "Are A, B and C on one straight line? Use "
                 "vectors to give a reason.",
                 "Yes. %s = %d%s, and both vectors start at A." % (ac, k, ab),
                 ["The vectors are parallel and share the point A."], fig),
        question("off_the_line", "Is D on the line through A and B? Use "
                 "vectors to give a reason.", "No. %s = %s, which is not a "
                 "multiple of %s." % (vec("AD"), col(take(d, a)), ab),
                 ["%s = %s" % (ab, col(take(b, a)))], fig)]


def not_enough(rng):
    def make(r):
        v = point(signed(r, (1, 2, 3)), signed(r, (1, 2, 3)))
        need(abs(v[0]) != abs(v[1]))
        a, k = whole(r, 3), r.choice((2, 3))
        gap = signed(r, (2, 3))
        c = add(a, r.choice((point(0, gap), point(gap, 0))))
        d = add(c, times(v, k))
        b = add(a, v)
        need(b != c and d not in (a, b))
        window([a, b, c, d], **WIDE)
        return a, b, c, d, k
    a, b, c, d, k = chosen(rng, points((0, 0), (2, 1), (0, 2), (4, 4))
                           + (2,), make)
    v, w = take(b, a), take(d, c)
    back = take(a, c)
    fig = grid(window([a, b, c, d], **WIDE), above=True, dots=[
        dot(p, n) for p, n in zip((a, b, c, d), "ABCD")])
    ab, cd, ac = vec("AB"), vec("CD"), vec("AC")
    return [
        question("both_vectors", "Write %s and %s as column vectors." % (
            ab, cd), "%s and %s" % (col(v), col(w)),
            ["From A to B is %s. From C to D is %s." % (walk(v), walk(w))],
            fig),
        question("parallel_test", "Is CD parallel to AB? Give a reason.",
                 "Yes. %s = %d%s." % (cd, k, ab),
                 ["One vector is a multiple of the other."], fig),
        question("same_line_test", "Are A, B, C and D all on one straight "
                 "line? Give a reason.", "No. %s = %s, which is not a "
                 "multiple of %s." % (ac, col(take(c, a)), ab),
                 ["Parallel lines can be apart."], fig),
        question("slide_to_line", "CD is translated so that C lands on A. "
                 "Write the vector of the translation. Is D now on the line "
                 "through A and B?", "%s. Yes." % col(back),
                 ["%s is a multiple of %s and now starts at A." % (cd, ab)],
                 fig, grid(window([a, b, c, d], [add(d, back)], **WIDE),
                           arrows=[arrow(a, add(d, back), "image"),
                                   arrow(a, b)],
                           dots=[dot(a, "A"), dot(b, "B"), dot(c, "C"),
                                 dot(d, "D"), dot(add(d, back), "D′",
                                                  "image")],
                           ))]


# ---- The ladder ------------------------------------------------------

BUILDERS = (
    agree, go_back, build_arrow, add_up, multiply, subtract, missing_move,
    columns_alone, combine, parallels, one_line, not_enough,
) + vector_proof.BUILDERS


def sections(seed):
    yield from ladder_kit.vary(
        "vector.full", BUILDERS, plan.STAGES, seed, plan.expected_form,
        attempts=400)
