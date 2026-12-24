"""Standard form stages 40 to 56: index laws, then common powers.

Role: generate · Part of: questionbank/standard_form · Pure

Multiplying and dividing group the coefficients and the powers. Adding and
subtracting need the same power of ten in both numbers. Four calculations from
stage 38 come back here, so one answer is reached by two methods.
"""

from fractions import Fraction as F

from .probability_work import chosen, need, pick
from .standard_form_model import (
    full, power, split, standard, ten, times_ten,
    to_figures)
from .standard_form_work import (
    adjust, coefficient, common_steps, digits, divide_steps,
    multiply_steps, plural, question)


# ---- Building one calculation ----------------------------------------

def times(code, a, m, b, n):
    return question(code, "(%s) × (%s)" % (times_ten(a, m), times_ten(b, n)),
                    standard(F(a) * F(b) * ten(m + n)),
                    multiply_steps(a, m, b, n))


def over(code, a, m, b, n, lead=()):
    return question(code, list(lead) + ["(%s)/(%s)" % (times_ten(a, m),
                                                      times_ten(b, n))],
                    standard(F(a) / F(b) * ten(m - n)),
                    divide_steps(a, m, b, n))


def plus(code, a, m, b, n):
    return question(code, "%s + %s" % (times_ten(a, m), times_ten(b, n)),
                    standard(a * ten(m) + b * ten(n)),
                    common_steps(F(a), m, F(b), n))


def minus(code, a, m, b, n):
    need(a * ten(m) > b * ten(n))
    return question(code, "%s − %s" % (times_ten(a, m), times_ten(b, n)),
                    standard(a * ten(m) - b * ten(n)),
                    common_steps(F(a), m, F(b), n, "−"))


def short(value, places=2):
    """A decimal a student can work with: at most this many places."""
    need((F(value) * 10 ** places).denominator == 1)
    return F(value)


def factor_pair(low, high, decimal=False):
    """Two coefficients whose product lies from low up to, not with, high."""
    def make(r):
        a = coefficient(r) if decimal else F(r.randint(2, 9))
        b = F(r.randint(2, 9))
        need(low <= a * b < high and (a * b) % 10)
        return a, b
    return make


def quotient_pair(low, high, tops=1, bottoms=0):
    """(a, b) with a ÷ b from low up to high. Counts are decimal places."""
    def make(r):
        b = coefficient(r) if bottoms else F(r.randint(2, 9))
        value = F(r.randint(1, 99), r.choice((10, 100, 20)))
        a = short(b * value, tops)
        need(1 <= a < 10 and low <= value < high and value != 1)
        need(a.denominator > 1 or not tops)
        short(value)
        return a, b
    return make


# ---- J. Multiplying and dividing using indices -----------------------

def grouping(rng):
    a, b, c, m, n = chosen(rng, (2, F("2.5"), 4, 3, 5), lambda r: (
        r.randint(2, 9), coefficient(r), r.randint(2, 9), r.randint(3, 7),
        r.randint(3, 8)))
    need(m != n and a != c)

    def group(x, k, sign, steps=()):
        inner = "(%s) %s (%s)" if sign == "×" else "(%s)/(%s)"
        answer = ("(%s × %s) × (%s × %s)" if sign == "×"
                  else "(%s/%s) × (%s/%s)")
        return question("group", inner % (
            (times_ten(x, m), sign, times_ten(c, k)) if sign == "×"
            else (times_ten(x, m), times_ten(c, k))),
            answer % (full(x), full(c), power(m), power(k)), steps)
    return [
        group(a, n, "×", ["Changing the order of a multiplication does not "
                          "change the answer."]),
        group(b, n, "×"), group(b, -n, "×"),
        group(b, -n, "÷", ["Divide coefficient by coefficient and power by "
                           "power."])]


def multiplying(shared, rng):
    b, m, n = chosen(rng, ((2, 4), 5, 3), lambda r: (
        factor_pair(2, 10)(r), r.randint(3, 7), r.randint(2, 6)))
    c, p, q = chosen(rng, ((F("1.5"), 4), 4, 2), lambda r: (
        factor_pair(2, 10, True)(r), r.randint(3, 6), r.randint(2, 5)))
    d, s, t = chosen(rng, ((F("2.4"), 3), 6, 5), lambda r: (
        factor_pair(2, 10, True)(r), r.randint(5, 8), r.randint(5, 8)))
    need(c != d)
    return [times("multiply", *shared["times"]),
            times("multiply", b[0], m, b[1], n),
            times("multiply", c[0], p, c[1], q),
            times("multiply", d[0], s, d[1], t)]


def too_large(shared, rng):
    tens = pick(rng, (2, 5), ((2, 5), (5, 2), (F("2.5"), 4), (4, F("2.5"))))
    m, n = chosen(rng, (4, 3), lambda r: (r.randint(3, 6), r.randint(2, 6)))
    a, p, q = chosen(rng, ((3, 7), 6, 2), lambda r: (
        factor_pair(11, 82)(r), r.randint(3, 7), r.randint(2, 6)))
    b, s, t = chosen(rng, ((F("2.5"), 6), 5, 4), lambda r: (
        factor_pair(11, 82, True)(r), r.randint(3, 7), r.randint(3, 7)))
    return [times("renormalise", *shared["times_big"]),
            times("renormalise", tens[0], m, tens[1], n),
            times("renormalise", a[0], p, a[1], q),
            times("renormalise", b[0], s, b[1], t)]


def negative_powers(rng):
    a, b = chosen(rng, (2, 3), factor_pair(4, 10))
    m, p, q = chosen(rng, (5, 2, 7), lambda r: (
        r.randint(4, 6), r.randint(1, 3), r.randint(7, 9)))
    return [times("multiply", a, m, b, -p), times("multiply", a, m, b, -m),
            times("multiply", a, m, b, -q), times("multiply", a, -m, b, -q)]


def combining(rng):
    a, b = chosen(rng, (4, 3), factor_pair(11, 82))
    m, n = chosen(rng, (6, 2), lambda r: (r.randint(5, 8), r.randint(2, 3)))
    tens = pick(rng, (F("2.5"), 4), ((F("2.5"), 4), (2, 5), (5, 2),
                                     (4, F("2.5")), (8, F("1.25"))))
    p = pick(rng, 3, range(2, 8))
    c, s, t = chosen(rng, ((F("4.5"), 6), 3, 5), lambda r: (
        factor_pair(11, 82, True)(r), r.randint(2, 6), r.randint(3, 7)))
    return [times("renormalise", a, m, b, -n), times("renormalise", a, n, b, -m),
            times("renormalise", tens[0], -p - 1, tens[1], p),
            times("renormalise", c[0], -s, c[1], -t)]


PREFIXES = (("millisecond", -3, "1 millisecond = 10⁻³ seconds."),
            ("microsecond", -6, "1 microsecond = 10⁻⁶ seconds."),
            ("nanosecond", -9, "1 nanosecond = 10⁻⁹ seconds."))
LIGHT = 299792458


def light(rng):
    counts = [pick(rng, 1, range(1, 10)) for _ in PREFIXES]
    minutes = pick(rng, 1, range(1, 10))
    rows = []
    for (unit, n, fact), k in zip(PREFIXES, counts):
        distance = 3 * k * ten(8 + n)
        steps = ["(3 × 10⁸) × (%s) = %s" % (times_ten(k, n),
                                             times_ten(3 * k, 8 + n))]
        steps += adjust(F(3 * k), 8 + n)[1:]
        if n == -9:
            steps.append("That is %d cm%s." % (
                distance * 100, ", about as long as a school ruler"
                if k == 1 else ""))
        how = "one " + unit if k == 1 else "%d %ss" % (k, unit)
        rows.append(question("light", [
            fact, "How far does light travel in %s? Give your answer in "
            "metres, in standard form." % how],
            "Approximately %s m" % standard(distance), steps))
    distance = F(LIGHT * 60 * minutes)
    rows.append(question("calculator", [
        "The exact speed of light in a vacuum is %d metres per second. Use "
        "this value and a calculator to find how far light travels in %s."
        % (LIGHT, plural(minutes, "minute")),
        "Give your answer in standard form to three significant figures."],
        to_figures(distance, 3) + " m",
        ["%d × %d = %d m" % (LIGHT, 60 * minutes, distance),
         "%s ≈ %s" % (standard(distance), to_figures(distance, 3))]))
    return rows


AGAIN = ("Divide the coefficients and divide the powers of ten.",)


def dividing(shared, rng):
    a, m, n = chosen(rng, ((9, 3), 8, 4), lambda r: (
        quotient_pair(F(11, 10), 10, 0)(r), r.randint(6, 9), r.randint(2, 5)))
    b, p, q = chosen(rng, ((F("7.2"), 3), 6, 2), lambda r: (
        quotient_pair(F(11, 10), 10)(r), r.randint(5, 8), r.randint(2, 4)))
    c, s, t = chosen(rng, ((F("6.3"), F("2.1")), 9, 5), lambda r: (
        quotient_pair(F(11, 10), 10, 1, 1)(r), r.randint(6, 9),
        r.randint(2, 5)))
    if rng is not None:
        need(F(a[0]) / a[1] * ten(m - n) != F(c[0]) / c[1] * ten(s - t))
    return [over("divide", *shared["divide"], AGAIN),
            over("divide", a[0], m, a[1], n), over("divide", b[0], p, b[1], q),
            over("divide", c[0], s, c[1], t)]


def too_small(shared, rng):
    a, m, n = chosen(rng, ((2, 8), 7, 3), lambda r: (
        quotient_pair(F(11, 100), 1, 0)(r), r.randint(6, 9), r.randint(2, 4)))
    b, p, q = chosen(rng, ((F("3.6"), 6), 8, 2), lambda r: (
        quotient_pair(F(11, 100), 1)(r), r.randint(6, 9), r.randint(2, 4)))
    c, s = chosen(rng, ((F("1.8"), F("7.2")), 5), lambda r: (
        quotient_pair(F(11, 100), 1, 1, 1)(r), r.randint(3, 8)))
    return [over("renormalise", *shared["divide_small"], AGAIN),
            over("renormalise", a[0], m, a[1], n),
            over("renormalise", b[0], p, b[1], q),
            over("renormalise", c[0], s, c[1], s)]


def taking_away_negatives(rng):
    a, b = chosen(rng, (8, 2), quotient_pair(F(11, 10), 10, 0))
    m, n = chosen(rng, (5, 3), lambda r: sorted(r.sample(range(2, 9), 2),
                                                reverse=True))
    return [over("divide", a, m, b, n), over("divide", a, m, b, -n),
            over("divide", a, -m, b, n), over("divide", a, -m, b, -n)]


def division_practice(rng):
    a, m, n = chosen(rng, ((F("4.8"), F("1.2")), 7, 3), lambda r: (
        quotient_pair(F(11, 10), 10, 1, 1)(r), r.randint(4, 8),
        r.randint(2, 5)))
    b, p, q = chosen(rng, ((F("3.6"), 9), 5, 2), lambda r: (
        quotient_pair(F(11, 100), 1)(r), r.randint(3, 7), r.randint(2, 5)))
    c, s, t = chosen(rng, ((F("2.4"), 6), 8, 3), lambda r: (
        quotient_pair(F(11, 100), 1)(r), r.randint(6, 9), r.randint(2, 4)))
    d, u, v = chosen(rng, ((F("1.5"), F("7.5")), 4, 7), lambda r: (
        quotient_pair(F(11, 100), 1, 1, 1)(r), r.randint(2, 4),
        r.randint(6, 9)))
    need(len({a, b, c, d}) == 4)
    return [over("divide", a[0], m, a[1], -n),
            over("renormalise", b[0], -p, b[1], q),
            over("renormalise", c[0], -s, c[1], -t),
            over("renormalise", d[0], -u, d[1], -v)]


def checking_calculations(rng):
    def two(r):
        return factor_pair(11, 82)(r)
    a, m, n = chosen(rng, ((6, 4), 4, 3), lambda r: (
        two(r), r.randint(3, 6), r.randint(2, 6)))
    b, p, q = chosen(rng, ((8, 2), 4, 3), lambda r: (
        r.choice(((8, 2), (9, 3), (6, 2), (8, 4), (6, 3), (4, 2))),
        r.randint(4, 7), r.randint(2, 3)))
    c, s, t = chosen(rng, ((3, 5), 2, 4), lambda r: (
        (lambda x: (need(x[0] * x[1] < 40), x)[1])(two(r)), r.randint(2, 4),
        r.randint(3, 6)))
    d, u, v = chosen(rng, ((2, 8), 6, 2), lambda r: (
        r.choice(((2, 8), (1, 4), (3, 4), (2, 5), (3, 5), (1, 5), (4, 5),
                  (3, 6), (4, 8))), r.randint(5, 8), r.randint(2, 3)))
    need(len({tuple(sorted(x)) for x in (a, c)}) == 2)
    raw_a, quotient, raw_c = a[0] * a[1], F(b[0], b[1]), c[0] * c[1]
    raw_d = F(d[0], d[1])
    first, k = split(raw_d * ten(u - v))
    rows = [
        question("check_working",
                 ["A student works out (%s) × (%s) and stops here."
                  % (times_ten(a[0], m), times_ten(a[1], n)),
                  "= %s" % times_ten(raw_a, m + n)],
                 "Unfinished. " + standard(raw_a * ten(m + n)),
                 ["The value is correct, but %d is not less than 10." % raw_a]),
        question("check_working",
                 ["A student works out (%s) ÷ (%s)." % (
                     times_ten(b[0], p), times_ten(b[1], -q)),
                  "= %s × 10^(%d − %d)" % (full(quotient), p, q),
                  "= %s" % times_ten(quotient, p - q)],
                 "The first line is wrong. " + standard(quotient * ten(p + q)),
                 ["The second exponent is −%d, and %d − (−%d) = %d." % (
                     q, p, q, p + q)]),
        question("check_working",
                 ["A student works out (%s) × (%s)." % (
                     times_ten(c[0], -s), times_ten(c[1], -t)),
                  "= %s" % times_ten(raw_c, -s - t),
                  "= %s" % standard(raw_c * ten(-s - t))],
                 "Correct. " + standard(raw_c * ten(-s - t)),
                 ["The coefficient was divided by 10, so the exponent goes up "
                  "by 1."]),
        question("check_working",
                 ["A student works out (%s) ÷ (%s)." % (
                     times_ten(d[0], u), times_ten(d[1], v)),
                  "= %s" % times_ten(raw_d, u - v),
                  "= %s" % times_ten(first, u - v + 1)],
                 "The second line is wrong. " + times_ten(first, k),
                 ["The coefficient was multiplied by 10, so the exponent must "
                  "go down by 1."]),
    ]
    if rng is not None:
        rng.shuffle(rows)
    return rows


# ---- K. Adding and subtracting using common powers -------------------

def what_can_we_collect(rng):
    a, b = chosen(rng, (3, 4), lambda r: (
        lambda x, y: (need(x + y < 10), (x, y))[1])(r.randint(2, 7),
                                                   r.randint(2, 7)))
    m = pick(rng, 2, (2, 3))
    n = pick(rng, 6, range(3, 9))
    s = a + b

    def collect(prompt, result, steps=()):
        return question("collect", prompt, result, steps)
    return [
        collect("%dx + %dx" % (a, b), "%dx" % s,
                ["%d lots of x and %d more lots of x" % (a, b)]),
        collect("%d × %s + %d × %s" % (a, full(ten(m)), b, full(ten(m))),
                full(s * ten(m)),
                ["%d hundreds and %d hundreds make %d hundreds." % (a, b, s)
                 if m == 2 else "%d thousands and %d thousands make %d "
                 "thousands." % (a, b, s)]),
        collect("%d × %s + %d × %s = □ × %s" % (a, power(m), b, power(m),
                                               power(m)), s,
                ["(%d + %d) × %s = %s" % (a, b, power(m), times_ten(s, m))]),
        collect("%d × %s + %d × %s = □ × %s" % (a, power(-n), b, power(-n),
                                               power(-n)), s,
                ["(%d + %d) × %s = %s" % (a, b, power(-n), times_ten(s, -n)),
                 "The power stays the same. Only the coefficients are "
                 "added."])]


def two_ways(rng):
    def make(r):
        a, b = coefficient(r, 1, 2), coefficient(r)
        need(a + b / 10 < 10)
        return a, b, r.randint(4, 8)
    a, b, n = chosen(rng, (F("3.2"), F("4.6"), 5), make)
    shown = "%s + %s" % (times_ten(a, n), times_ten(b, n - 1))
    low, high = a * 10 + b, a + b / 10
    answer = standard(a * ten(n) + b * ten(n - 1))
    first = "%s + %s" % (times_ten(a * 10, n - 1), times_ten(b, n - 1))
    second = "%s + %s" % (times_ten(a, n), times_ten(b / 10, n))
    return [
        question("match_powers",
                 [shown, "Rewrite both numbers as multiples of %s."
                  % power(n - 1)], first),
        question("match_powers",
                 [shown, "Rewrite both numbers as multiples of %s." % power(n)],
                 second),
        question("match_powers",
                 [shown, "Work this out by writing both numbers as multiples "
                  "of %s. Give the answer in standard form." % power(n - 1)],
                 answer,
                 [first, "= (%s + %s) × %s" % (full(a * 10), full(b),
                                               power(n - 1)),
                  "= %s = %s" % (times_ten(low, n - 1), answer)]),
        question("match_powers",
                 [shown, "Work this out by writing both numbers as multiples "
                  "of %s. Give the answer in standard form." % power(n)],
                 answer,
                 [second, "= (%s + %s) × %s" % (full(a), full(b / 10),
                                               power(n)),
                  "= " + times_ten(high, n)]),
    ]


def under_ten(gap, decimals=(1, 1)):
    """Two coefficients whose sum, gap powers apart, stays below ten."""
    def make(r):
        a = coefficient(r) if decimals[0] else F(r.randint(2, 9))
        b = coefficient(r) if decimals[1] else F(r.randint(2, 9))
        need(a + b / 10 ** gap < 10)
        return a, b
    return make


def over_ten(r):
    a, b = 9 + F(r.randint(3, 9), 10), coefficient(r, 1, 2)
    need(a + b / 10 > 10)
    return a, b


def different_powers(rng):
    a, m = chosen(rng, ((F("4.1"), F("3.2")), 8), lambda r: (
        under_ten(1)(r), r.randint(6, 9)))
    b, n = chosen(rng, ((F("2.5"), 6), 7), lambda r: (
        under_ten(1, (1, 0))(r), r.randint(6, 9)))
    c, p = chosen(rng, ((F("7.3"), F("4.2")), 9), lambda r: (
        under_ten(2)(r), r.randint(7, 10)))
    d, q = chosen(rng, ((F("9.7"), F("6.5")), 8), lambda r: (
        over_ten(r), r.randint(6, 9)))
    need(len({a, c, d}) == 3)
    return [plus("add", a[0], m, a[1], m - 1), plus("add", b[1], n - 1, b[0], n),
            plus("add", c[0], p, c[1], p - 2), plus("add", d[0], q, d[1], q - 1)]


def different_negatives(rng):
    a, m = chosen(rng, ((3, 4), 5), lambda r: (
        under_ten(1, (0, 0))(r), r.randint(4, 7)))
    b, n = chosen(rng, ((2, 7), 6), lambda r: (
        under_ten(1, (0, 0))(r), r.randint(4, 8)))
    c, p = chosen(rng, ((F("6.2"), F("3.5")), 4), lambda r: (
        under_ten(2)(r), r.randint(3, 7)))
    d, q = chosen(rng, ((F("9.8"), F("4.5")), 6), lambda r: (
        over_ten(r), r.randint(4, 8)))
    need(a != b)
    return [plus("add", a[0], -m, a[1], -m - 1),
            plus("add", b[1], -n - 1, b[0], -n),
            plus("add", c[0], -p, c[1], -p - 2),
            plus("add", d[0], -q, d[1], -q - 1)]


def different_subtractions(rng):
    a, b, m = chosen(rng, (6, 2, 8), lambda r: (
        r.randint(3, 9), r.randint(2, 9), r.randint(6, 9)))
    c, d, n = chosen(rng, (F("4.2"), 3, 5), lambda r: (
        coefficient(r, 1, 2), r.randint(2, 9), r.randint(4, 7)))
    e, f, p = chosen(rng, (F("1.2"), 8, 9), lambda r: (
        1 + F(r.randint(1, 6), 10), r.randint(4, 9), r.randint(6, 9)))
    need(split(e - F(f, 10))[1] == -1)

    def near(r):
        x, y = r.randint(1, 5), r.randint(91, 99)
        need(y % 10)
        return 1 + F(x, 100), 9 + F(y, 100), r.randint(5, 8)
    g, h, q = chosen(rng, (F("1.02"), F("9.98"), 6), near)
    need(split(g - h / 10)[1] <= -2)
    return [minus("subtract", F(a), m, F(b), m - 1),
            minus("subtract", c, -n, F(d), -n - 1),
            minus("subtract", e, p, F(f), p - 1),
            minus("subtract", g, q, h, q - 1)]


def mixed_methods(rng):
    def both(r):
        a, b = digits(r, 2)
        need(a + b < 10 and a * b < 10 and min(a, b) > 1)
        return max(a, b), min(a, b), r.randint(5, 9)
    a, b, n = chosen(rng, (3, 2, 8), both)
    c, p, q = chosen(rng, ((F("4.8"), 8), 5, 3), lambda r: (
        quotient_pair(F(11, 100), 1)(r), r.randint(4, 8), r.randint(2, 3)))
    d, e, m = chosen(rng, (F("3.4"), 7, 6), lambda r: (
        coefficient(r), r.randint(2, 9), r.randint(4, 7)))
    return [plus("add", F(a), n, F(b), n), times("multiply", a, n, b, n),
            over("renormalise", c[0], -p, c[1], -q),
            minus("subtract", d, -m, F(e), -m - 2)]


LINKED = {multiplying, too_large, dividing, too_small}

BUILDERS = (
    grouping, multiplying, too_large, negative_powers, combining, light,
    dividing, too_small, taking_away_negatives, division_practice,
    checking_calculations, what_can_we_collect, two_ways, different_powers,
    different_negatives, different_subtractions, mixed_methods)
