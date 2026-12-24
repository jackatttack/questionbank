"""Standard form stages 24 to 39: equal products, comparing, sums in full.

Role: generate · Part of: questionbank/standard_form · Pure

The first number and the power can both change while the value stays the same.
That idea is used to compare numbers, then arithmetic is done by writing the
numbers in full. standard_form.py joins these builders to the rest.
"""

from fractions import Fraction as F

from .probability_work import chosen, need, pick
from .standard_form_model import (
    full, is_standard, power, signed, split, standard, ten, times_ten)
from .standard_form_work import (
    adjust, coefficient, digits, ordinary_steps, picture, plural, question)


# ---- G. Equivalent representations -----------------------------------

def does_it_change(shared, rng):
    a, n = shared["same"]
    value = a * ten(n)
    note = ["The first number is 10 times smaller each time and the second is "
            "10 times larger, so the product stays the same."]
    return [question("same_product", "%s × %s" % (full(a * ten(n - i)),
                                                  full(ten(i))),
                     full(value), note if i == n else ())
            for i in (n - 3, n - 2, n - 1, n)]


def opposite(k):
    """What happens to the power when the coefficient changes by 10^k."""
    size = full(ten(abs(k)))
    if k > 0:
        return ("multiplied by " + size, "divide the power by " + size)
    return "divided by " + size, "multiply the power by " + size


def find_exponent(a, n, k):
    """a × 10^n rewritten with the coefficient shifted k places up."""
    changed, undo = opposite(k)
    return question(
        "missing_power",
        "%s = %s × 10^□" % (times_ten(a, n), full(a * ten(k))), signed(n - k),
        ["The coefficient has been %s, so %s." % (changed, undo),
         "%s = %s" % (times_ten(a, n), times_ten(a * ten(k), n - k))])


def find_coefficient(a, n, k):
    changed, undo = opposite(k)
    first = a * ten(-k)
    return question(
        "missing_coefficient",
        "%s = □ × %s" % (times_ten(a, n), power(n + k)), full(first),
        ["The power has been %s, so %s." % (
            changed, undo.replace("the power", "the coefficient")),
         "Both sides equal %s." % full(a * ten(n))])


def keeping_the_value(shared, rng):
    a, n = shared["same"]
    rows = [find_exponent(a, n, k) for k in (1, 2, -1, -2)]
    rows[0]["explanation_figure"] = picture("products", keep=2, rows=[
        [full(a * ten(k)), n - k] for k in (2, 1, 0, -1, -2)])
    return rows


def missing_coefficient(rng):
    a, n = chosen(rng, (F("6.2"), 5), lambda r: (coefficient(r),
                                                 r.randint(3, 8)))
    return [find_coefficient(a, n, k) for k in (-1, -2, 1, 2)]


def across_zero(rng):
    a = chosen(rng, F("3.8"), lambda r: coefficient(r))
    n = pick(rng, 3, range(2, 7))
    return [find_exponent(a, -n, 1), find_exponent(a, -n, -1),
            find_exponent(a, -1, -1), find_coefficient(a, -1, 2)]


def finish_the_form(rng):
    c, n = chosen(rng, (F("3.4"), 5), lambda r: (coefficient(r),
                                                 r.randint(2, 8)))
    return [question("normalise", times_ten(first, m), standard(first * ten(m)),
                     adjust(first, m)[:1])
            for first, m in ((c * 10, n), (c / 10, n), (c * 10, -n),
                             (c / 10, -n))]


def value_and_form(rng):
    c, n = chosen(rng, (F("7.2"), 4), lambda r: (coefficient(r),
                                                 r.randint(3, 6)))
    target = c * ten(n)
    offers = [(c * 10, n - 1), (c, n - 1), (c, n), (c / 10, n + 2)]
    if rng is not None:
        offers = [pick(rng, None, [(c * 10, n - 1), (c / 10, n + 1)]),
                  (c, n + rng.choice((-1, 1))), (c, n),
                  rng.choice([(c / 10, n + 2), (c / 10, n), (c * 10, n)])]
        rng.shuffle(offers)
    rows = []
    for first, m in offers:
        value, right = first * ten(m), first * ten(m) == target
        steps = ["%s = %s" % (times_ten(first, m), full(value))]
        if not is_standard(first):
            steps.append("%s is %s." % (
                full(first), "not less than 10" if first >= 10
                else "less than 1"))
        if not right or not is_standard(first):
            steps.append("Required answer: " + standard(target))
        rows.append(question(
            "value_and_form",
            ["A student is asked to write %s in standard form. The student "
             "writes" % full(target), times_ten(first, m)],
            "%s value. %s form." % (
                "Correct" if right else "Incorrect",
                "Correct" if is_standard(first) else "Incorrect"), steps))
    return rows


# ---- H. Comparing and ordering ---------------------------------------

def compare(a, m, b, n, why, flip=False):
    if flip:
        a, m, b, n = b, n, a, m
    x, y = a * ten(m), b * ten(n)
    sign = "<" if x < y else ">" if x > y else "="
    return question("compare", "%s  □  %s" % (times_ten(a, m), times_ten(b, n)),
                    "%s %s %s" % (times_ten(a, m), sign, times_ten(b, n)), [why])


SAME_POWER = "The powers are the same, so compare the coefficients."
BIGGER_POWER = ("Both are in standard form, so the larger exponent gives the "
                "larger number.")


def flips(rng):
    return [pick(rng, False, (True, False)) for _ in range(4)]


def which_is_greater(rng):
    a, b, n = chosen(rng, (F("3.2"), F("7.1"), 5), lambda r: (
        coefficient(r), coefficient(r), r.randint(3, 8)))
    c, m = chosen(rng, (F("8.4"), 3), lambda r: (coefficient(r),
                                                 r.randint(3, 7)))
    d, e, p = chosen(rng, (F("9.8"), F("1.2"), 4), lambda r: (
        coefficient(r, 1, 7, 9), coefficient(r, 1, 1, 3), r.randint(3, 8)))
    x, y = chosen(rng, (6, 4), lambda r: digits(r, 2))
    q = pick(rng, 7, range(3, 9))
    need(a != b)
    f = flips(rng)
    return [
        compare(a, n, b, n, SAME_POWER, f[0]),
        compare(c, m, c, m - 1, BIGGER_POWER, f[1]),
        compare(d, p, e, p + 1, BIGGER_POWER, f[2]),
        compare(x + F(y, 10), q, x + F(y, 100), q,
                "%s has %d tenths and %s has none." % (
                    full(x + F(y, 10)), y, full(x + F(y, 100))), f[3])]


SCALE = {"high": 4, "low": -8}


def comparing_small(rng):
    a = F(pick(rng, 4, range(2, 10)))
    n = pick(rng, 2, range(2, 7))
    b, c, m = chosen(rng, (F("2.1"), F("8.2"), 5), lambda r: (
        coefficient(r), coefficient(r), r.randint(2, 7)))
    d, e, p = chosen(rng, (F("9.9"), F("1.1"), 5), lambda r: (
        coefficient(r, 1, 7, 9), coefficient(r, 1, 1, 3), r.randint(2, 6)))
    g, q = chosen(rng, (F("7.4"), 3), lambda r: (coefficient(r),
                                                 r.randint(2, 4)))
    need(b != c)
    f = flips(rng)
    rows = [
        compare(a, -n, a, -n - 1,
                "−%d is greater than −%d, so the first power is larger."
                % (n, n + 1) if not f[0] else
                "−%d is less than −%d, so the first power is smaller."
                % (n + 1, n), f[0]),
        compare(b, -m, c, -m, SAME_POWER, f[1]),
        compare(d, -p - 1, e, -p,
                "−%d is greater than −%d, and both numbers are in standard "
                "form." % (p, p + 1), f[2]),
        compare(g, -q, g, q, "%s is less than 1 and %s is greater than 1."
                % (power(-q), power(q)), f[3])]
    for q_ in rows:
        q_["figure"] = picture("scale", shared=True, **SCALE)
    return rows


def show(item):
    """An item is a value to write in full, or (coefficient, exponent)."""
    return times_ten(*item) if isinstance(item, tuple) else full(item)


def size(item):
    return item[0] * ten(item[1]) if isinstance(item, tuple) else item


def ordering(code, items, down, why):
    ordered = sorted(items, key=size, reverse=down)
    need(len({size(i) for i in items}) == len(items))
    need(items not in (ordered, ordered[::-1]))
    way = "descending order, largest" if down else "ascending order, smallest"
    return question(code, ["Write these in %s first." % way,
                           ",  ".join(show(i) for i in items)],
                    ",  ".join(show(i) for i in ordered), [why])


def put_in_order(rng):
    def mixed(rng, items):
        if rng is None:
            return items
        rng.shuffle(items)
        return items

    def same(r):
        a, b, c = digits(r, 3)
        return [(a + F(b, 10), 0), (a + F(b, 100), 0), (b + F(a, 10), 0),
                (a + F(c, 10) + F(b, 100), 0)]
    first = chosen(rng, [(F("4.7"), 0), (F("4.07"), 0), (F("7.4"), 0),
                         (F("4.17"), 0)], same)
    n = pick(rng, 5, range(3, 9))
    first = [(a, n) for a, _ in first]
    second = chosen(
        rng, [(F("1.2"), 6), (F("8.4"), 4), (F("3.5"), 5), (F("9.1"), 3)],
        lambda r: [(coefficient(r), p) for p in r.sample(range(2, 9), 4)])

    def negative(r):
        p, q, s = r.sample(range(2, 8), 3)
        return [(coefficient(r), -p), (coefficient(r), -q),
                (coefficient(r), -s), (coefficient(r), -p)]
    third = chosen(
        rng, [(F("6.1"), -4), (F("2.7"), -2), (F("9.5"), -5), (F("1.3"), -4)],
        negative)

    def both(r):
        m = r.choice((3, 4))
        a, b = r.randint(2, 8), r.randint(1, 9)
        return [(a + F(b, 10)) * ten(-m), (F(a + 1), -m),
                (coefficient(r), -m - 1), coefficient(r) * ten(-m - 1)]
    fourth = chosen(rng, [F("0.0035"), (F(4), -3), (F("3.8"), -4), F("0.00042")],
                    both)
    downs = [pick(rng, False, (False, False, True)) for _ in range(4)]
    return [
        ordering("order", mixed(rng, first), downs[0], SAME_POWER),
        ordering("order", mixed(rng, second), downs[1],
                 "All are in standard form, so compare the exponents."),
        ordering("order", mixed(rng, third), downs[2],
                 "Compare the exponents first. Where they are equal, compare "
                 "the coefficients."),
        ordering("order", mixed(rng, fourth), downs[3],
                 "Write them all the same way, for example %s = %s." % (
                     full(size(fourth[0])), standard(size(fourth[0])))),
    ]


def times_as_large(rng):
    a = F(pick(rng, 3, range(2, 10)))
    m = pick(rng, 5, range(4, 8))
    gap = pick(rng, 3, (2, 3))
    n = pick(rng, 2, (1, 2, 3))
    p, q = pick(rng, (2, 2), [(p, q) for p in (1, 2, 3) for q in (1, 2, 3)
                              if p + q >= 3])

    def ask(high, low):
        return question("times_as_large", "%s and %s" % (
            times_ten(a, high), times_ten(a, low)),
            "%s times as large" % full(ten(high - low)),
            ["From %s up to %s is %s, so %s." % (
                power(low), power(high), plural(high - low, "place"),
                full(ten(high - low)))])
    return [ask(m, m - 1), ask(m, m - gap), ask(-n, -n - gap), ask(p, -q)]


def checking_comparisons(rng):
    def beats(r):
        n = r.randint(3, 7)
        a, b = r.randint(21, 98), coefficient(r)
        need(a % 10 and F(a, 10) > b)
        return a, b, n
    a, b, n = chosen(rng, (78, F("2.1"), 3), beats)
    c, m = chosen(rng, (F("6.3"), 5), lambda r: (coefficient(r),
                                                 r.randint(3, 8)))
    d, e, p = chosen(rng, (F("9.99"), F("1.001"), 6), lambda r: (
        F(r.randint(991, 999), 100), 1 + F(r.randint(1, 9), 1000),
        r.randint(4, 9)))
    g = F(pick(rng, 6, range(2, 10)))
    s, t = chosen(rng, (8, 5), lambda r: sorted(r.sample(range(3, 10), 2),
                                                reverse=True))
    swap = pick(rng, False, (True, False))
    pair = [times_ten(d, p), times_ten(e, p + 1)]
    if swap:
        pair.reverse()
    return [
        question("compare_claim",
                 "A student says that %s is smaller than %s, because %d is "
                 "smaller than %d. Is the student correct? Explain."
                 % (times_ten(a, n), times_ten(b, n + 1), n, n + 1), "No",
                 ["%s = %s, which is greater than %s." % (
                     times_ten(a, n), standard(a * ten(n)),
                     times_ten(b, n + 1)),
                  "Exponents can only be compared like this when both numbers "
                  "are in standard form."]),
        question("compare_claim",
                 "A student says that %s and %s have the same value. Is the "
                 "student correct? Explain."
                 % (times_ten(c / 10, m + 1), times_ten(c, m)), "Yes",
                 ["Both equal %s." % full(c * ten(m))]),
        question("compare_claim",
                 ["Which is greater, %s or %s?" % tuple(pair),
                  "Explain without writing out both numbers in full."],
                 times_ten(e, p + 1),
                 ["%s is less than %s, and %s is greater than %s." % (
                     times_ten(d, p), power(p + 1), times_ten(e, p + 1),
                     power(p + 1))]),
        question("compare_claim",
                 "A student says that %s is greater than %s, because %d is "
                 "greater than %d. Explain the mistake."
                 % (times_ten(g, -s), times_ten(g, -t), s, t),
                 "−%d is less than −%d, so %s is smaller." % (
                     s, t, times_ten(g, -s)),
                 ["%s is %s times as large." % (times_ten(g, -t),
                                                full(ten(s - t)))]),
    ]


# ---- I. Arithmetic through ordinary numbers --------------------------

def total(code, a, m, b, n):
    x, y = a * ten(m), b * ten(n)
    return question(code, "%s + %s" % (times_ten(a, m), times_ten(b, n)),
                    standard(x + y), ordinary_steps(x, "+", y, x + y))


def difference(code, a, m, b, n):
    x, y = a * ten(m), b * ten(n)
    need(x > y)
    return question(code, "%s − %s" % (times_ten(a, m), times_ten(b, n)),
                    standard(x - y), ordinary_steps(x, "−", y, x - y))


def adding(shared, rng):
    a, b, n = shared["add"]
    c, d, p = chosen(rng, (F("3.2"), F("4.5"), 3), lambda r: (
        coefficient(r), coefficient(r), r.choice((3, 4))))

    def carrying(r):
        e, f = coefficient(r), coefficient(r)
        need(e + f > 10 and e != f)
        return e, f, r.choice((3, 4, 5))
    e, f, q = chosen(rng, (F("7.8"), F("3.4"), 4), carrying)
    need(split(c * ten(p) + d * ten(p - 1))[1] == p)
    return [total("add", F(a), n, F(b), n), total("add", F(a), n, F(b), n + 1),
            total("add", c, p, d, p - 1), total("add", e, q, f, q)]


def close_pair(r):
    """Two close numbers either side of a power of ten."""
    x, y = r.randint(1, 8), r.randint(2, 9)
    need(x < y)
    return 1 + F(x, 100), 9 + F(y, 10), r.choice((3, 4, 5))


def subtracting(shared, rng):
    a, b, n = shared["take"]
    c, d, p = chosen(rng, (F("8.2"), F("3.7"), 3), lambda r: (
        coefficient(r, 1, 2), coefficient(r), r.choice((3, 4))))
    e, f, q = chosen(rng, (F("1.02"), F("9.8"), 4), close_pair)
    return [difference("subtract", F(a), n, F(b), n),
            difference("subtract", F(a), n, F(b), n - 1),
            difference("subtract", c, p, d, p - 1),
            difference("subtract", e, q, f, q - 1)]


def small_quantities(shared, rng):
    a, b, _ = shared["add"]
    c, d, _ = shared["take"]
    n = pick(rng, 2, (2, 3))
    e, f, p = chosen(rng, (F("1.2"), 9, 2), lambda r: (
        1 + F(r.randint(1, 5), 10), r.randint(6, 9), r.choice((2, 3))))
    return [total("add", F(a), -n, F(b), -n),
            total("add", F(a), -n, F(b), -n - 1),
            difference("subtract", F(c), -n, F(d), -n - 1),
            difference("subtract", e, -p, F(f), -p - 1)]


def in_full(code, a, m, b, n, times):
    """A product or quotient worked out with ordinary numbers."""
    x, y = a * ten(m), b * ten(n)
    answer = x * y if times else x / y
    return question(
        code, ("(%s)(%s)" if times else "(%s)/(%s)") % (times_ten(a, m),
                                                       times_ten(b, n)),
        standard(answer), ordinary_steps(x, "×" if times else "÷", y, answer))


def products_and_quotients(shared, rng):
    return [in_full("multiply", *shared["times"], True),
            in_full("renormalise", *shared["times_big"], True),
            in_full("divide", *shared["divide"], False),
            in_full("renormalise", *shared["divide_small"], False)]


def mixed_arithmetic(rng):
    a, b, n = chosen(rng, (F("4.6"), 7, 3), lambda r: (
        coefficient(r, 1, 1, 8), r.randint(2, 9), r.choice((3, 4))))

    def big(r):
        c, d = r.randint(2, 9), r.randint(2, 9)
        need(c * d > 10 and c * d % 10)
        return c, d, r.choice((2, 3)), r.choice((1, 2))
    c, d, m, p = chosen(rng, (6, 4, 2, 1), big)
    e, f, q = chosen(rng, (F("5.2"), 8, 2), lambda r: (
        coefficient(r, 1, 2), r.randint(2, 9), r.choice((2, 3))))

    def exact(r):
        h = r.randint(2, 6)
        k = F(r.randint(12, 48), 10)
        need((k * 10) % 10 and 1 <= h * k < 10 and h * k * 10 % 10)
        return h * k, h
    g, h = chosen(rng, (F("7.2"), 3), exact)
    return [total("add", a, n, F(b), n - 1),
            in_full("renormalise", F(c), m, F(d), p, True),
            difference("subtract", e, -q, F(f), -q - 1),
            in_full("divide", g, 3, F(h), 2, False)]


LINKED = {does_it_change, keeping_the_value, adding, subtracting,
          small_quantities, products_and_quotients}

BUILDERS = (
    does_it_change, keeping_the_value, missing_coefficient, across_zero,
    finish_the_form, value_and_form, which_is_greater, comparing_small,
    put_in_order, times_as_large, checking_comparisons, adding, subtracting,
    small_quantities, products_and_quotients, mixed_arithmetic)
