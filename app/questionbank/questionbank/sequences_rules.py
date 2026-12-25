"""Sequences v1: nth terms, practice, quadratic sequences and ratios.

Role: generate · Part of: questionbank/sequences · Pure

Stages 16 to 32 of docs/SEQUENCES.txt. Each builder chooses the rule first
and lists the terms from it, so a question never rests on a guessed pattern.
Constant ratios count the multiplications, one fewer than the position.
"""

from fractions import Fraction as F
from math import isqrt

from .probability_work import chosen, need, pick
from .sequences_work import (
    WORDS, differences, gaps, given, half_rule, high, not_multiple, nth_steps,
    num, picture, plus, quadratic_steps, question, rule, show, terms, value)


HALF = F(1, 2)


# ---- D. The nth term -------------------------------------------------

def nth(code, step, extra, steps=None):
    row = terms((step, extra), 4)
    return question(code, show(row), rule(step, extra),
                    steps or nth_steps(step, row[0], 4))


def finding_nth(rng):
    d, up, down, g, h = chosen(rng, (4, 3, 3, 7, 5), lambda r: (
        r.randint(3, 9), r.randint(1, 9), r.randint(1, 8), r.randint(3, 12),
        r.randint(1, 11)))
    need(down < d and h < g and g != d)
    return [nth("nth_term", d, 0), nth("nth_term", d, up),
            nth("nth_term", d, -down), nth("nth_term", g, -h)]


def falling(rng):
    d, e, a, g, h = chosen(rng, (3, 4, 14, 2, 3), lambda r: (
        r.randint(2, 9), r.randint(3, 9), r.randint(8, 30), r.randint(2, 9),
        r.randint(1, 9)))
    need(e != d and 2 * e < a < 4 * e and a != 3 * e and g != d)
    return [nth("nth_falling", -d, 0), nth("nth_falling", -d, 4 * d),
            nth("nth_falling", -e, a), nth("nth_falling", -g, -h)]


def other_steps(rng):
    s, up, k, a, t = chosen(rng, (HALF, 1, 1, F(9, 2), HALF), lambda r: (
        r.choice((HALF, F(3, 2), F(5, 2))), r.randint(1, 6),
        r.choice((1, 2, 4, 5)), F(r.randint(12, 30), 2),
        r.choice((HALF, F(3, 2), F(5, 2)))))
    need(a > 4 * t)
    third = F(k, 3)
    return [nth("nth_fraction", s, 0), nth("nth_fraction", s, up),
            nth("nth_fraction", third, 0,
                ["The terms go up by %s, so term n is n lots of %s."
                 % (num(third), num(third)),
                 "Check: when n = 3, the term is %d." % k]),
            nth("nth_fraction", -t, a)]


def member(step, extra, target):
    """Is target a term? The reason names what goes wrong."""
    position = F(target - extra) / step
    ask = "Is %s a term of the sequence with nth term %s?" % (
        num(target), rule(step, extra))
    if position.denominator != 1:
        return ask, "No", not_multiple(target, step, extra)
    solved = ["%s = %s, so %s = %s." % (
        rule(step, extra), num(target), rule(step, 0), num(target - extra)),
        "n = %s" % num(position)]
    if position < 1:
        return ask, "No", solved + ["Positions start at 1."]
    return ask, "Yes, position %d" % position, solved


def is_it_a_term(rng):
    d, c, p, q, off = chosen(rng, (5, 2, 7, 2, 1), lambda r: (
        r.randint(3, 9), r.randint(1, 12), r.randint(6, 20), r.randint(1, 5),
        r.randint(1, 8)))
    need(off < d and c != d)
    rows = []
    for target in (value((d, c), p), value((d, c), p) + off, c,
                   value((d, c), -q)):
        place = F(target - c, d)
        _, result, steps = member(d, c, target)
        if place.denominator != 1:
            steps = steps + ["n would be %s, which is not a whole number."
                             % num(place)]
        elif target < 0:
            steps = steps + ["A term can be negative. It is n that rules "
                             "this number out."]
        rows.append(question(
            "is_term", ["The nth term of a sequence is %s." % rule(d, c),
                        "What value of n would give %s? Is %s a term? Explain."
                        % (num(target), num(target))],
            "n = %s, so %s" % (num(place), "yes" if result != "No" else "no"),
            steps))
    return rows


def recovering(rng):
    a, d, p, g, b, e, u, v = chosen(rng, (5, 3, 3, 4, 1, 4, 4, 9), lambda r: (
        r.randint(1, 15), r.randint(2, 9), r.randint(3, 6), r.randint(3, 6),
        r.randint(-9, 12), r.randint(3, 12), r.randint(3, 6),
        r.randint(8, 12)))
    need(d != e and b)
    at = lambda n: a + (n - 1) * d
    first, last = value((e, b), u), value((e, b), v)
    need(first > 0)
    known = "Term %d is %d and term %d is %d."
    q = p + g
    return [
        question("step_between", [known % (p, at(p), p + 1, at(p + 1)),
                                  "Find the common difference."], d,
                 ["%d − %d = %d" % (at(p + 1), at(p), d)]),
        question("step_between", [known % (p, at(p), q, at(q)),
                                  "Find the common difference."], d,
                 ["There are %d steps from term %d to term %d." % (g, p, q),
                  "(%d − %d) ÷ %d = %d" % (at(q), at(p), g, d)]),
        question("first_term", ["Term %d is %d and the common difference is "
                                "%d." % (p, at(p), d), "Find term 1."], a,
                 ["Go back %d steps." % (p - 1),
                  "%d − %d × %d = %d" % (at(p), p - 1, d, a)]),
        question("rule_from_two", [known % (u, first, v, last),
                                   "Find the nth term."], rule(e, b),
                 ["Common difference: (%d − %d) ÷ %d = %d" % (
                     last, first, v - u, e),
                  "%d × %d = %d and term %d is %d, so %s %d." % (
                      e, u, e * u, u, first,
                      "add" if b > 0 else "subtract", abs(b)),
                  "Check: when n = %d, %s = %d." % (v, rule(e, b), last)])]


def test_a_claim(rng):
    a, d, s = chosen(rng, (5, 3, 2), lambda r: (
        r.randint(2, 15), r.randint(3, 9), r.randint(1, 9)))
    need(a != d and (rng is None or s != a))
    row = show([a, a + d, a + 2 * d])
    start = "The sequence %s is arithmetic." % row
    says = "A pupil says that its nth term is %s. Is the pupil correct?"
    return [
        question("rule_claim", [start, says % ("%dn + %d" % (d, a))], "No",
                 ["When n = 1 it gives %d, but term 1 is %d." % (a + d, a),
                  "The nth term is %s." % rule(d, a - d)]),
        question("rule_claim", [start, says % ("%d + %d(n − 1)" % (a, d))],
                 "Yes",
                 ["Term n is n − 1 steps after term 1.",
                  "%d + %d(n − 1) = %s" % (a, d, rule(d, a - d))]),
        question("continue_claim", "A sequence starts %s. Could the next term "
                 "be %d? Explain." % (show([s, 2 * s, 3 * s], False), 5 * s),
                 "Yes",
                 ["Add the previous two terms: %d + %d = %d, then "
                  "%d + %d = %d." % (s, 2 * s, 3 * s, 2 * s, 3 * s, 5 * s)]),
        question("continue_claim", "An arithmetic sequence starts %s. Could "
                 "the next term be %d? Explain."
                 % (show([s, 2 * s, 3 * s], False), 5 * s), "No",
                 ["It adds %d each time, so the next term is %d."
                  % (s, 4 * s)])]


# ---- E. Independent practice -----------------------------------------

def practice_one(rng):
    h, d, c, n, a, e, g, k, m, off = chosen(
        rng, (3, 7, 4, 30, 16, 5, 6, 3, 15, 1), lambda r: (
            r.choice((3, 5, 7, 9, 11)), r.randint(3, 12), r.randint(1, 9),
            r.choice((15, 20, 25, 30, 40, 50)), r.randint(12, 40),
            r.randint(3, 9), r.randint(4, 9), r.randint(1, 9),
            r.randint(8, 20), r.randint(1, 8)))
    need(a > 2 * e and off < g and k != g)
    target = value((g, k), m) + off
    ask, answer, why = member(g, k, target)
    return [
        question("multiply", ["%s" % show([16 * h, 8 * h, 4 * h]),
                              "Each term is half the one before. Find the next "
                              "two terms."], show([2 * h, h], False),
                 ["%d ÷ 2 = %d and %d ÷ 2 = %d" % (4 * h, 2 * h, 2 * h, h)]),
        question("substitute", "The nth term of a sequence is %s. Find term "
                 "%d." % (rule(d, -c), n), d * n - c,
                 ["%d × %d − %d = %d" % (d, n, c, d * n - c)]),
        question("nth_falling", "Find the nth term of the arithmetic sequence "
                 "%s" % show(terms((-e, a + e), 4)), rule(-e, a + e),
                 nth_steps(-e, a, 4)),
        question("is_term", ask + " Explain.", answer, why)]


# (a place with rows, what fills them)
PLACES = (
    ("A hall", "seats"), ("A theatre", "seats"), ("A stadium stand", "seats"),
    ("A garden", "plants"), ("A car park", "spaces"),
)


def practice_two(rng):
    squares = pick(rng, 20, (15, 18, 20, 24, 25, 30, 35, 40, 50))
    place, things = pick(rng, PLACES[0], PLACES)
    s, g, n, m, off = chosen(rng, (12, 2, 15, 20, 1), lambda r: (
        r.randint(8, 30), r.randint(2, 6), r.randint(10, 18),
        r.randint(19, 28), r.randint(1, 5)))
    need(off < g)
    line = "row"
    size = lambda at: s + (at - 1) * g
    story = ("%s has %d %s in %s 1. Every %s after that has %s more %s than "
             "the one before." % (place, s, things, line, line, WORDS[g],
                                  things))
    full, odd = size(m), size(m) + off
    return [
        question("later_picture", "Matchsticks are used to make a row of %d "
                 "squares. Squares next to each other share a side. How many "
                 "matchsticks are needed?" % squares, 3 * squares + 1,
                 ["4 for the first square, then 3 for each of the other %d."
                  % (squares - 1),
                  "4 + %d × 3 = %d" % (squares - 1, 3 * squares + 1)]),
        question("row_size", [story, "How many %s are in %s %d?" % (
            things, line, n)], size(n),
                 ["%s %d is %d steps after %s 1." % (
                     line.capitalize(), n, n - 1, line),
                  "%d + %d × %d = %d" % (s, n - 1, g, size(n))]),
        question("row_position", [story, "Which %s has %d %s?" % (
            line, full, things)], "%s %d" % (line.capitalize(), m),
                 ["(%d − %d) ÷ %d = %d steps after %s 1" % (
                     full, s, g, m - 1, line), "%d + 1 = %d" % (m - 1, m)]),
        question("row_possible", [story, "Could a %s have %d %s? Explain." % (
            line, odd, things)], "No",
                 ["%d − %d = %d" % (odd, s, odd - s),
                  "%d is not a multiple of %d." % (odd - s, g)])]


def practice_three(rng):
    a, r1, t, p, d, e, c, n = chosen(
        rng, (5, 2, 6, 6, 4, 8, 3, 20), lambda r: (
            r.randint(2, 9), r.choice((2, 3)), r.randint(2, 15),
            r.randint(5, 9), r.randint(3, 9), r.randint(3, 12),
            r.randint(1, 11), r.randint(12, 30)))
    b, d1, d2, at = chosen(rng, (4, 5, 4, 5), lambda r: (
        r.randint(2, 9), r.randint(4, 9), r.randint(2, 8), r.randint(4, 9)))
    need(d1 > d2 and c != e)
    other = b + (d1 - d2) * (at - 1)
    row = [a * (-r1) ** i for i in range(5)]
    late = t + (p - 1) * d
    one, two = rule(d1, b - d1), rule(d2, other - d2)
    meet = b + (at - 1) * d1
    return [
        question("multiply", "A sequence starts %s. Each term is multiplied by "
                 "−%d to get the next. Find the next two terms."
                 % (show(row[:3], False), r1), show(row[3:], False),
                 ["%d × (−%d) = %s" % (row[2], r1, num(row[3])),
                  "%s × (−%d) = %d" % (num(row[3]), r1, row[4])]),
        question("first_term", "Term %d of an arithmetic sequence is %d. The "
                 "common difference is %d. Find term 1." % (p, late, d), t,
                 ["Go back %d steps." % (p - 1),
                  "%d − %d × %d = %d" % (late, p - 1, d, t)]),
        question("is_term", "The nth term of a sequence is %s. Which term is "
                 "%d?" % (rule(e, -c), e * n - c), "Term %d" % n,
                 ["%s = %d, so %dn = %d." % (rule(e, -c), e * n - c, e, e * n),
                  "%d ÷ %d = %d" % (e * n, e, n)]),
        question("terms_match", "One arithmetic sequence starts %s and another "
                 "starts %s. At which position are their terms equal?" % (
                     show([b, b + d1, b + 2 * d1], False),
                     show([other, other + d2, other + 2 * d2], False)),
                 "Position %d, where both are %d" % (at, meet),
                 ["The nth terms are %s and %s." % (one, two),
                  "%s = %s" % (one, two),
                  "Subtract %s from both sides: %s = %s" % (
                      rule(d2, 0), rule(d1 - d2, b - d1), num(other - d2)),
                  "n = %d" % at])]


# ---- F. Quadratic sequences ------------------------------------------

def two_differences(rng):
    c = pick(rng, 1, range(1, 25))
    row = terms((1, 0, c), 6)
    seen = differences(row[:5] + [""], [""] * 5, [""] * 3, above=True)
    first, second = gaps(row), gaps(gaps(row))
    return [
        question("first_differences", "Write the first four differences "
                 "between the terms.", show(first[:4], False),
                 ["%d − %d = %d, and so on." % (row[1], row[0], first[0])],
                 figure=seen),
        question("second_differences", "Write the differences between those "
                 "answers. These are the second differences.",
                 show(second[:3], False), ["5 − 3 = 2, 7 − 5 = 2, 9 − 7 = 2"],
                 figure=seen),
        question("next_difference", "What is the next first difference?",
                 first[4], ["9 + 2 = 11"], figure=seen),
        question("next_term", "What is the next term of the sequence?", row[5],
                 ["%d + 11 = %d" % (row[4], row[5])], figure=seen,
                 worked=differences(row, first, second))]


def with_squares(rng):
    c, a, b, e = chosen(rng, (3, 2, 2, 1), lambda r: (
        r.randint(2, 15), r.randint(2, 6), r.randint(2, 5), r.randint(1, 9)))

    def ask(square, extra, steps, worked=None):
        return question("square_rule", show(terms((square, 0, extra), 4)),
                        rule(square, 0, extra), steps, worked=worked)

    def compare(square, extra):
        return picture("table", rows=[
            ["Position", "1", "2", "3", "4"],
            [rule(square, 0, 0)] + [num(t) for t in terms((square, 0, 0), 4)],
            ["Term"] + [num(t) for t in terms((square, 0, extra), 4)]])
    return [
        ask(1, 0, ["These are the square numbers: 1², 2², 3², 4²."]),
        ask(1, c, ["Each term is %d more than a square number." % c],
            compare(1, c)),
        ask(a, 0, ["Each term is %d lots of a square number: %s" % (
            a, ", ".join("%d × %d" % (a, n * n) for n in (1, 2, 3)))]),
        ask(b, -e, ["The second difference is %d, so compare with %dn²."
                    % (2 * b, b),
                    "Each term is %d less than %dn²." % (e, b)],
            compare(b, -e))]


def remove_square(rng):
    a, b, c = chosen(rng, (2, 2, 1), lambda r: (
        r.randint(2, 5), r.choice((-3, -2, -1, 1, 2, 3, 4, 5)),
        r.randint(-6, 9)))
    need(c)
    row = terms((a, b, c), 5)
    seen = given(show(row))
    squares, left = terms((a, 0, 0), 5), terms((b, c), 5)
    first = gaps(row)
    return [
        question("second_differences", "Find the second difference.", 2 * a,
                 ["First differences: %s" % show(first, False)], figure=seen,
                 worked=differences(row, first, gaps(first))),
        question("square_coefficient", "What is the coefficient of n² in the "
                 "nth term?", a,
                 ["n² has second difference 2, so halve: %d ÷ 2 = %d"
                  % (2 * a, a)], figure=seen),
        question("remove_square", "Take the n² part away from each of the five "
                 "terms. Write what is left.", show(left, False),
                 ["The n² part is %dn²: %s" % (a, show(squares, False)),
                  "%s − %d = %s, and so on." % (num(row[0]), a, num(left[0]))],
                 figure=seen),
        question("quadratic_rule", "Find the nth term of the sequence.",
                 rule(a, b, c),
                 ["What is left goes %s by %d, so its nth term is %s."
                  % ("up" if b > 0 else "down", abs(b), rule(b, c)),
                  "Check: when n = 2, %s = %s." % (rule(a, b, c), num(row[1]))],
                 figure=seen)]


def quadratic(code, a, b, c, count=5, lead=None):
    row = terms((a, b, c), count)
    return question(code, (lead or "%s") % show(row), rule(a, b, c),
                    quadratic_steps(row, a, b, c))


def quadratic_sequences(rng):
    b, a, d, up, e, c = chosen(rng, (2, 2, 1, 5, 2, 11), lambda r: (
        r.randint(1, 8), r.randint(2, 5), r.randint(1, 4), r.randint(2, 12),
        r.randint(1, 5), r.randint(4, 20)))
    return [quadratic("quadratic_rule", 1, b, 0),
            quadratic("quadratic_rule", a, -d, 0),
            quadratic("quadratic_rule", a, -d, up),
            quadratic("quadratic_rule", -1, e, c)]


def fractional(rng):
    """Whole-number multiples of n(n − 1)/2 with a linear part added."""
    up, m, p, k, c, top = chosen(rng, (0, 2, 3, 1, 1, 15), lambda r: (
        r.randint(1, 9), r.randint(2, 7), r.choice((3, 5)), r.randint(1, 4),
        r.randint(1, 6), r.randint(12, 40)))

    def ask(times, linear, extra):
        a, b = F(times, 2), linear - F(times, 2)
        row = terms((a, b, extra), 5)
        second = gaps(gaps(row))[0]
        square = (rule(abs(times), 0, 0) + "/2" if abs(times) == 1
                  else "(%s)/2" % rule(abs(times), 0, 0))
        left = [t - a * n * n for n, t in enumerate(row, 1)]
        check = value((a, b, extra), 6)
        return question(
            "quadratic_half", show(row), half_rule(times, 2 * b, 2 * extra),
            ["The second difference is %s, so the n² part is %s%s." % (
                num(second), "−" if times < 0 else "", square),
             "Taking it away leaves %s" % show(left[:4]),
             "The nth term of what is left is %s." % rule(b, extra),
             "Check: when n = 6 the rule gives %s, and %s %s = %s." % (
                 num(check), num(row[4]), plus(check - row[4]), num(check))])
    return [ask(1, 1, up), ask(1, m, 0), ask(p, k, c), ask(-1, 0, top)]


# ---- G. Constant ratios and Higher practice --------------------------

def constant_ratio(rng):
    a, r1, n = chosen(rng, (3, 2, 8), lambda r: (
        r.randint(2, 9), r.choice((2, 3)), r.randint(6, 9)))
    s, power = chosen(rng, (3, 4), lambda r: (r.choice((2, 3, 4, 5)),
                                              r.randint(3, 6)))
    m = pick(rng, 1, (1, 3, 7, 11))
    need(a % r1 or rng is None)
    need(m * s ** power <= 2000 and (rng is None or s != r1))
    start = "A sequence starts %s. Each term is multiplied by %d to get the " \
        "next." % (show([a, a * r1, a * r1 ** 2], False), r1)
    b = m * s ** power
    last = a * r1 ** (n - 1)
    return [
        question("jump_count", [start, "How many times do you multiply by %d to "
                                "get from term 1 to term %d?" % (r1, n)], n - 1,
                 ["Term 2 needs one, so term %d needs %d − 1 = %d." % (
                     n, n, n - 1)]),
        question("geometric_term", [start, "Find term %d." % n], last,
                 ["%d × %d%s = %d" % (a, r1, high(n - 1), last)]),
        question("geometric_rule", [start, "Find the nth term."],
                 "%d × %d^(n − 1)" % (a, r1),
                 ["Term n is n − 1 multiplications after term 1."]),
        question("geometric_rule", "Find the nth term of the geometric "
                 "sequence %s" % show([b, b // s, b // s ** 2]),
                 "%d × (1/%d)^(n − 1)" % (b, s),
                 ["%d ÷ %d = %d, so each term is multiplied by 1/%d." % (
                     b, s, b // s, s),
                  "Term n is n − 1 multiplications after term 1."])]


def practice_four(rng):
    a, b, c, k, n, off = chosen(rng, (2, 1, 1, 1, 9, 0), lambda r: (
        r.randint(2, 4), r.choice((-3, -2, -1, 1, 2, 3, 4)), r.randint(1, 9),
        r.randint(1, 5), r.randint(7, 14), r.choice((0, 0, 1, 2, -1, -2))))
    g, s, t = chosen(rng, (5, 2, 7), lambda r: (
        r.randint(2, 9), r.choice((2, 3)), r.randint(6, 8)))
    u, v = chosen(rng, (2, 3), lambda r: (r.randint(1, 9), r.randint(2, 9)))
    need(rng is None or u != v)
    target = n * (n + k) + off
    square = rule(1, k, 0)
    if off:
        low = n if off > 0 else n - 1
        result = "No"
        why = ["%s = n(n + %d)" % (square, k)] + [
            "When n = %d it is %d × %d = %d." % (x, x, x + k, x * (x + k))
            for x in (low, low + 1)] + [
            "%d is between them, and the terms keep growing." % target]
    else:
        result = "Yes, position %d" % n
        why = ["%s = n(n + %d)" % (square, k),
               "%d × %d = %d, so n = %d." % (n, n + k, target, n)]
    row = [u, v]
    while len(row) < 7:
        row.append(row[-1] + row[-2])
    final = g * (-s) ** (t - 1)
    return [
        quadratic("quadratic_rule", a, b, c, lead="Find the nth term of the "
                  "quadratic sequence %s"),
        question("quadratic_member", "Is %d a term of the sequence with nth "
                 "term %s? Explain." % (target, square), result, why),
        question("geometric_term", "A geometric sequence starts %s. Find term "
                 "%d." % (show([g, -g * s, g * s * s], False), t), num(final),
                 ["Each term is multiplied by −%d." % s,
                  "%d × (−%d)%s = %s" % (g, s, high(t - 1), num(final))]),
        question("add_two_later", "A sequence starts %s. After that, each term "
                 "is the sum of the previous two. Find term 7."
                 % show(row[:2], False), row[6],
                 ["The first seven terms are %s." % show(row, False)])]


def practice_five(rng):
    p, q, c = chosen(rng, (1, 3, 2), lambda r: (
        r.randint(1, 4), r.randint(2, 9), r.randint(1, 12)))
    need(p < q)
    e, n, off = chosen(rng, (1, 7, 0), lambda r: (
        r.randint(1, 9), r.randint(6, 13), r.choice((0, 0, 1, 2, 3))))
    b, f, late = chosen(rng, (2, -1, 10), lambda r: (
        r.randint(1, 5), r.choice((-4, -3, -2, -1, 1, 2, 3, 4)),
        r.choice((10, 12, 15, 20))))
    k, m, miss = chosen(rng, (3, 8, 0), lambda r: (
        r.randint(2, 6), r.randint(6, 12), r.choice((0, 0, 1, 2, -1, -2))))
    line = rule(p + q, c - p * q)
    curve = rule(1, 0, c)
    target = n * n + e + off
    root = isqrt(target - e)
    row = terms((1, b, f), 5)
    area = m * (m + k) + miss
    if miss:
        low = m if miss > 0 else m - 1
        verdict, why = "No", [
            "%d × %d = %d and %d × %d = %d" % (
                low, low + k, low * (low + k), low + 1, low + 1 + k,
                (low + 1) * (low + 1 + k)),
            "%d is between them, so n is not a whole number." % area]
    else:
        verdict, why = "Yes, when n = %d" % m, [
            "n(n + %d) = %d" % (k, area),
            "%d × %d = %d" % (m, m + k, area),
            "A number of tiles cannot be negative, so n = %d." % m]
    return [
        question("equal_terms", ["Two sequences have nth terms %s and %s."
                                 % (curve, line),
                                 "For which positions n do they have the same "
                                 "nth term?"], "n = %d and n = %d" % (p, q),
                 ["%s = %s" % (curve, line),
                  "%s = 0" % rule(1, -p - q, p * q),
                  "(n − %d)(n − %d) = 0" % (p, q),
                  "Both are positive whole numbers, so both count.",
                  "The terms must match at the same position. A number that is "
                  "in both sequences at different positions does not count."]),
        question("quadratic_member", "Is %d a term of the sequence with nth "
                 "term %s? Explain." % (target, rule(1, 0, e)),
                 "No" if off else "Yes, position %d" % n,
                 ["%s = %d, so n² = %d." % (rule(1, 0, e), target, target - e)]
                 + (["%d² = %d and %d² = %d, so n is not a whole number." % (
                     root, root ** 2, root + 1, (root + 1) ** 2)]
                    if off else ["n = %d" % n])),
        question("quadratic_later", "Find term %d of the quadratic sequence %s"
                 % (late, show(row)), num(value((1, b, f), late)),
                 quadratic_steps(row, 1, b, f)
                 + ["When n = %d, %s = %s." % (
                     late, rule(1, b, f), num(value((1, b, f), late)))]),
        question("area_possible", "A growing rectangle is n tiles wide and "
                 "n + %d tiles long. Can it be made with exactly %d tiles? "
                 "Explain." % (k, area), verdict, why)]


BUILDERS = (
    finding_nth, falling, other_steps, is_it_a_term, recovering, test_a_claim,
    practice_one, practice_two, practice_three,
    two_differences, with_squares, remove_square, quadratic_sequences,
    fractional, constant_ratio, practice_four, practice_five)
