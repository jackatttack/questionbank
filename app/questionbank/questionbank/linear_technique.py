"""The technique stages of the Linear equations teaching ladder.

Role: clean · Part of: questionbank/linear · Pure

Questions within a stage deliberately share values or structure.
Each stage introduces a small number of mathematical changes.
"""

from fractions import Fraction

from .linear_questions import (
    problem, term, linear, bracket, fraction, check_candidate,
)


def one(key, left, right, expected=None):
    return problem("one_step", key, left, right, expected)


def two(key, left, right, expected=None):
    return problem("two_step", key, left, right, expected)


def balance(key, left, right, expected=None):
    return problem("balance", key, left, right, expected)


def brackets(key, left, right, expected=None):
    return problem("brackets", key, left, right, expected)


def fractional(key, left, right, expected=None, **fields):
    return problem("fractions", key, left, right, expected, **fields)


# ---- Part A: inverse operations ---------------------------------------


def foundations(r):
    pick = r.randint
    a, b = sorted(r.sample(range(2, 13), 2))
    total = a + b

    yield "Addition and subtraction", [
        one("addition", linear(1, a), total, b),
        one("subtraction", linear(1, -a), total, total + a),
        one("reversed_sum", "%d + x" % a, total, b),
        one("reversed_equality", b, linear(1, -a), total),
    ]

    k, m = r.sample(range(2, 10), 2)
    n = pick(3, 12)
    yield "Multiplication and division", [
        one("multiply", term(k), k * n, n),
        one("divide", fraction("x", k), n, k * n),
        one("multiply", m * n, term(m), n),
        one("divide", n, fraction("x", m), m * n),
    ]

    k = pick(2, 9)
    x = pick(2, 12)
    yield "Negative numbers and zero", [
        one("negative_result", linear(1, x + k), k, -x),
        one("negative_coefficient", term(-k), k * x, -x),
        one("negative_coefficient", term(-k), -k * x, x),
        one("zero", linear(1, x + k), x + k, 0),
    ]

    k = pick(2, 7)
    x = pick(3, 10)
    a = pick(2, 9)
    target = k * x + a
    candidate = x + r.choice([0, -1, 1])
    yield "Check a solution, then undo two steps", [
        check_candidate(k, x, candidate),
        two("add", linear(k, a), target, x),
        two("subtract", linear(k, -a), k * (x + 2) - a, x + 2),
        two("constant_first", "%d + %s" % (a, term(k)),
            k * (x - 1) + a, x - 1),
    ]

    k = pick(2, 7)
    a = pick(2, 9)
    x = pick(2, 9)
    target = a + k * x
    yield "When subtraction changes direction", [
        two("add", linear(k, a), target, x),
        two("reversed_difference", "%d - %s" % (a, term(k)), target, -x),
        two("negative", linear(-k, a), a - k * (x + 1), x + 1),
        two("signed_constants", linear(-k, -a),
            k * (x + 2) - a, -(x + 2)),
    ]

    k = pick(2, 8)
    a = pick(2, 10)
    n = pick(3, 9)
    yield "What is being divided?", [
        two("divide_first", fraction("x", k) + " + %d" % a,
            n + a, k * n),
        two("grouped_division", fraction(linear(1, a), k),
            n + a, k * (n + a) - a),
        two("divide_first", fraction("x", k) + " - %d" % a,
            n, k * (n + a)),
        two("grouped_division", fraction(linear(1, -a), k),
            n, k * n + a),
    ]


# ---- Part B: collecting and balancing ---------------------------------


def collecting(r):
    pick = r.randint
    a, b = r.sample(range(2, 8), 2)
    c, d = r.sample(range(2, 12), 2)
    x = pick(2, 8)
    yield "Collect before solving", [
        balance(
            "collect_unknown",
            "%s + %s" % (term(a), term(b)), (a + b) * x, x
        ),
        balance(
            "collect_constants",
            "%s + %d - %d" % (term(a), c, d),
            a * (x + 2) + c - d, x + 2
        ),
        balance(
            "collect_unknown",
            "%s + %d + %s" % (term(a), c, term(b)),
            (a + b) * (x + 1) + c, x + 1
        ),
        balance(
            "collect_unknown",
            "%s + %d + %s - %d" % (term(a), c, term(b), d),
            (a + b) * (x + 3) + c - d, x + 3
        ),
    ]

    smaller = pick(2, 6)
    difference = pick(2, 6)
    larger = smaller + difference
    x = pick(2, 9)
    c = pick(2, 10)
    d = c + difference * x

    yield "Unknowns on both sides – one constant", [
        balance(
            "one_constant",
            linear(larger, -difference * x),
            term(smaller), x,
        ),
        balance(
            "one_constant",
            linear(larger, difference * x),
            term(smaller), -x,
        ),
        balance(
            "one_constant",
            linear(smaller + difference + 1, (difference + 1) * (x + 1)),
            term(smaller), -(x + 1),
        ),
        balance(
            "one_constant",
            term(smaller + 1),
            linear(larger + 1, -difference * (x + 2)),
            x + 2,
        ),
    ]

    yield "Unknowns on both sides – two constants", [
        balance("both_sides", linear(larger, c), linear(smaller, d), x),
        balance("larger_right", linear(smaller, d + 1),
                linear(larger, c + 1), x),
        balance("negative_answer", linear(larger, d),
                linear(smaller, c), -x),
        balance("signed", linear(larger, c),
                linear(-smaller, c + (larger + smaller) * x), x),
    ]

    k = pick(2, 7)
    b = pick(2, 9)
    x = pick(2, 8)
    n = k * x + 1
    a = pick(2, 6)
    yield "Exact answers and decimals", [
        two("fraction_answer", linear(k, b), n + b,
            Fraction(n, k)),
        balance(
            "collect_both",
            "%s + %d + %s" % (term(k), b, term(a)),
            "%s + %d - %d" % (term(a), b, n),
            Fraction(-n, k),
        ),
        balance("fraction_answer", linear(k + a, b),
                linear(a, b + n), Fraction(n, k)),
        two("decimal", "0.%d*x + 0.%d" % (k, b),
            "%d.%d" % divmod(k * x + b, 10), x),
    ]


# ---- Part B: brackets -------------------------------------------------


def expanding(r):
    pick = r.randint
    k = pick(2, 6)
    b = pick(2, 9)
    x = pick(2, 8)
    m = pick(2, 5)
    c = pick(2, 10)

    yield "One bracket", [
        brackets("single", bracket(k, 1, b), k * (x + b), x),
        brackets("inside_coefficient", bracket(k, m, b),
                 k * (m * (x - 1) + b), x - 1),
        brackets("outside_constant", bracket(k, m, b) + " + %d" % c,
                 k * (m * (x + 1) + b) + c, x + 1),
        brackets("outside_unknown", bracket(k, m, b) + " + " + term(c),
                 k * (m * (x + 2) + b) + c * (x + 2), x + 2),
    ]

    a, b = sorted(r.sample(range(2, 8), 2))
    x = pick(2, 8)
    c = pick(2, 9)
    d = pick(2, 8)

    yield "Brackets and unknowns on both sides", [
        brackets("both_sides", bracket(b, 1, c),
                 linear(a, (b - a) * x + b * c), x),
        brackets("two_sides", bracket(b, 1, a),
                 bracket(a, 1, b + (b - a)), a),
        brackets("two_left", bracket(a, 1, c) + " + " + bracket(b, 1, -d),
                 a * (x + 2 + c) + b * (x + 2 - d), x + 2),
        brackets("two_sides", bracket(a, 1, c),
                 "%d*(%d - x)" % (b, a + b - c),
                 b - c),
    ]

    k = pick(2, 6)
    a = pick(2, 7)
    b = pick(2, 9)
    x = pick(2, 9)
    c = pick(5, 16)

    yield "Subtracting brackets", [
        brackets("subtract", "%d - (x + %d)" % (c, b),
                 c - (x + b), x),
        brackets("subtract", "%d - (x - %d)" % (c, b),
                 c - (x + 1 - b), x + 1),
        brackets("negative", bracket(-k, a, -b),
                 -k * (a * (x - 1) - b), x - 1),
        brackets("negative", "%d - %s" % (c, bracket(k, a, -b)),
                 c - k * (a * (x + 2) - b), x + 2),
    ]

    a, b = r.sample(range(2, 6), 2)
    c = pick(1, 8)
    d = pick(2, 9)
    x = pick(2, 7)

    yield "Brackets within brackets", [
        brackets("nested", "%d*(%s + %d)" % (a, bracket(b, 1, c), d),
                 a * (b * (x + c) + d), x),
        brackets("nested", "%d*(%s - %d)" % (a, bracket(b, 1, c), d),
                 a * (b * (x + 1 + c) - d), x + 1),
        brackets("nested", "%d*(%d - %s)" % (a, d, bracket(b, 1, c)),
                 a * (d - b * (x - 1 + c)), x - 1),
        brackets("nested", "%d*(%d - %s)" % (a, d, bracket(b, 1, -c)),
                 linear(1, a * (d - b * (x + 2 - c)) - (x + 2)),
                 x + 2),
    ]


# ---- Part C: fractional equations -------------------------------------


def fractions(r):
    pick = r.randint
    a, b = r.sample(range(2, 9), 2)
    k = pick(2, 6)
    x = pick(2, 8)
    n = pick(2, 7)
    first_answer = k * n - b
    second_answer = k * (n + 1) - b

    yield "Clear a single denominator", [
        fractional("single", fraction(linear(1, b), k),
                   n, first_answer),
        fractional("outside", fraction(linear(1, b), k) + " + %d" % x,
                   n + x + 1, second_answer),
        fractional("coefficient", "%d/%d*x" % (k - 1, k),
                   (k - 1) * x, k * x),
        fractional("both_sides", fraction(linear(1, b), k),
                   fraction(linear(1, b + x), k + 1), k * x - b),
    ]

    p, q = sorted(r.sample(range(2, 8), 2))
    a = pick(1, 8)
    b = pick(1, 8)
    n = pick(2, 8)
    first_answer = p * n + a
    second_answer = p * q - a
    third_answer = p * q + b

    first = fraction(linear(1, -a), p)
    second = fraction(linear(1, a), p)
    third = fraction(linear(1, -b), p)

    yield "Two fractions", [
        fractional(
            "same_denominator",
            first + " + " + fraction(linear(1, p - a), p),
            2 * n + 1, first_answer,
        ),
        fractional(
            "different_denominators",
            second + " + " + fraction(linear(1, a + q), q),
            q + p + 1, second_answer,
        ),
        fractional(
            "subtract",
            third + " - " + fraction(linear(1, -b - q), q),
            q - p + 1, third_answer,
        ),
        fractional(
            "three_terms",
            fraction(linear(1, a), p) + " + "
            + fraction(linear(1, -b), q),
            fraction("x", p) + " + %d" % n,
        ),
    ]

    p, q = r.sample(range(2, 7), 2)
    x = pick(2, 6)
    k = pick(1, 3)
    m = pick(1, 3)
    a = p * k + 1
    b = q * m + 1
    solution = p * q * x
    delta = (a * q - b * p) * x

    first = "%d/%d*x" % (a, p)
    second = "%d/%d*x" % (b, q)

    yield "Improper fractions and mixed numbers", [
        fractional("improper", first, a * x, p * x),
        fractional("improper", first + " + %d" % q,
                   a * (x + 2) + q, p * (x + 2)),
        fractional(
            "mixed", "(%d + 1/%d)*x" % (k, p),
            a * (x + 1), p * (x + 1),
            mixed_numbers=[[k, 1, p]],
        ),
        fractional(
            "mixed", "(%d + 1/%d)*x" % (k, p),
            "(%d + 1/%d)*x" % (m, q)
            + (" + %d" % delta if delta > 0 else " - %d" % -delta),
            solution,
            mixed_numbers=[[k, 1, p], [m, 1, q]],
        ),
    ]


def sections(random):
    yield from foundations(random)
    yield from collecting(random)
    yield from expanding(random)
    yield from fractions(random)