"""Inequalities v1: symbols, number lines, and solving with a positive step.

Role: generate · Part of: questionbank/inequalities · Pure

Stages 1 to 14, and the ladder's public face: KEY, TOPIC and sections(seed).
Built to docs/INEQUALITIES.txt. Stages 15 to 23 are in inequalities_solving.py
and the Higher stages in inequalities_higher.py. The signs, solving and
pictures they share are in inequalities_work.py.
"""

from fractions import Fraction as F

from . import inequalities_higher as higher
from . import inequalities_plan as plan
from . import inequalities_solving as solving
from . import ladder_kit
from .inequalities_work import (
    FLIP, MEANS, answer, between, br, drawn, integers, interval, lin, num,
    picture, question, ray, solve)
from .probability_work import chosen, need, pick


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION
SAME_STAGES = plan.SAME_STAGES


# ---- A. What the symbols say -----------------------------------------

def which_is_larger(rng):
    a, b = chosen(rng, (3, 7), lambda r: sorted(r.sample(range(1, 21), 2)))

    def ask(left, right):
        sign = "=" if left == right else "<" if left < right else ">"
        why = ("Both numbers are the same." if left == right else
               "%s is further left on the number line." % num(min(left,
                                                                  right)))
        return question("compare", "%s □ %s" % (num(left), num(right)),
                        "%s %s %s" % (num(left), sign, num(right)),
                        [why])
    return [ask(a, b), ask(b, a), ask(-b, -a), ask(-a, -a)]


def does_it_fit(rng):
    k = pick(rng, 4, [n for n in range(-12, 21) if n])
    rows = []
    for sign in "<≤>≥":
        fits = sign in "≤≥"
        rows.append(question(
            "test_value", "Does x = %s satisfy x %s %s?" % (num(k), sign,
                                                            num(k)),
            "Yes" if fits else "No",
            ["%s %s %s is %s, because %s %s equal." % (
                num(k), sign, num(k), "true" if fits else "false", sign,
                "allows" if fits else "does not allow")]))
    return rows


PLACES = ("on a bus", "in a lift", "in a club", "at a party", "in a queue",
          "on a boat", "in a theatre", "at a meeting")


def words_and_symbols(rng):
    k = pick(rng, 12, range(5, 41))
    place = pick(rng, PLACES[0], PLACES)

    def ask(phrase, sign, note):
        return question("from_words", "There are %s %d people %s." % (
            phrase, k, place), "x %s %d" % (sign, k), [note % k])
    return [ask("fewer than", "<", "%d is not allowed."),
            ask("at most", "≤", "%d is allowed, and it is the most."),
            ask("at least", "≥", "%d is allowed, and it is the least."),
            ask("more than", ">", "%d is not allowed.")]


def reading_backwards(rng):
    a, b = chosen(rng, (7, -2), lambda r: (r.randint(1, 15),
                                           -r.randint(1, 15)))

    def ask(value, sign):
        back = FLIP[sign]
        return question("turn_round", "%s %s x" % (num(value), sign),
                        "x %s %s" % (back, num(value)),
                        ["%s is %s x, so x is %s %s." % (
                            num(value), MEANS[sign], MEANS[back], num(value))])
    return [ask(a, ">"), ask(a, "≥"), ask(b, "<"), ask(b, "≤")]


def one_or_all(rng):
    k = pick(rng, 3, range(2, 21))
    near = F(10 * k - 1, 10)
    middle = (near + k) / 2
    ask = "Write %s value of x that satisfies x < %d."
    return [
        question("one_solution", ask % ("one integer", k),
                 "Any integer below %d, such as %d" % (k, k - 1),
                 ["%d < %d is true." % (k - 1, k)]),
        question("one_solution", ask % ("one negative", k),
                 "Any negative number, such as −5",
                 ["Every negative number is less than %d." % k]),
        question("one_solution", "Write one value of x that satisfies x < %d "
                 "and is not an integer." % k,
                 "Any such number below %d, such as %s" % (k, num(near)),
                 ["%s < %d is true." % (num(near), k)]),
        question("no_largest", "Is there a largest number that satisfies "
                 "x < %d? Explain." % k, "No",
                 ["Halfway between any solution and %d is a larger solution."
                  % k, "For example, %s is larger than %s." % (
                      num(middle), num(near))])]


# ---- B. Number lines -------------------------------------------------

def reading_rays(rng):
    k, m = chosen(rng, (2, -2), lambda r: (r.randint(-2, 3),
                                           r.randint(-3, 2)))
    need(k != m)
    cases = (("<", k), ("≤", k), ("≥", k), (">", m))
    seen = picture("lines", True, low=-4, high=4, lines=[
        {"name": name, "parts": [interval(ray(*case))]}
        for name, case in zip("ABCD", cases)])
    return [question(
        "read_ray", "Write the inequality shown on line %s." % name,
        answer(sign, end),
        ["The circle is %s, so %s is %s." % (
            ("closed", num(end), "included") if sign in "≤≥" else
            ("open", num(end), "not included")),
         "The arrow points to the %s numbers." % (
             "smaller" if sign in "<≤" else "larger")], figure=seen)
        for name, (sign, end) in zip("ABCD", cases)]


def show(text):
    return "Show %s on the number line." % text


def drawing_rays(rng):
    a, b, c = chosen(rng, (1, -3, 5), lambda r: r.sample(range(-4, 6), 3))
    need(rng is None or b < 0 < c)

    def ask(sign, end, text=None, steps=()):
        return drawn("draw_ray", show(text or answer(sign, end)),
                     ray(sign, end), steps)
    return [ask(">", a), ask("≥", a), ask("≤", b),
            ask("<", c, "%d > x" % c, ["%d > x means x < %d." % (c, c)])]


def between_two(rng):
    a, b, half, over = chosen(rng, (-2, 3, F(1, 2), F(1, 10)), lambda r: (
        -r.randint(1, 9), r.randint(1, 9), F(r.randint(1, 9), 10),
        F(r.randint(1, 5), 10)))
    text = between(a, False, b, True)

    def ask(value):
        low, high = a < value, value <= b
        if low and high:
            why = "%s < %s and %s ≤ %s are both true." % (
                num(a), num(value), num(value), num(b))
        elif not low:
            why = "%s < %s is false." % (num(a), num(value))
        else:
            why = "%s ≤ %s is false." % (num(value), num(b))
        return question("test_between", "Is %s a solution of %s?" % (
            num(value), text), "Yes" if low and high else "No", [why])
    return [ask(a), ask(a + half), ask(b), ask(b + over)]


def drawing_intervals(rng):
    a, b, c, d = chosen(rng, (1, 5, -4, -1), lambda r: (
        r.randint(-1, 2), r.randint(3, 5), r.randint(-5, -3),
        r.randint(-2, 0)))
    need(c + 1 < d)
    cases = ((a, False, b, False), (a, True, b, False), (a, True, b, True),
             (c, False, d, True))
    return [drawn("draw_interval", show(between(*case)), case)
            for case in cases]


def integer_solutions(rng):
    a, b, h = chosen(rng, (-2, 3, F(5, 2)), lambda r: (
        -r.randint(1, 6), r.randint(1, 5), F(2 * r.randint(1, 4) + 1, 2)))

    def ask(*case):
        low, low_in, high, high_in = case
        found = integers(*case)
        if F(low).denominator == 1:
            why = "%s is %s and %s is %s." % (
                num(low), "included" if low_in else "not included", num(high),
                "included" if high_in else "not included")
        else:
            why = "The first integer above %s is %s." % (num(low),
                                                         num(found[0]))
        text = "%s %s x %s %s" % (num(low), "≤" if low_in else "<",
                                  "≤" if high_in else "<", num(high))
        return question("list_integers", text,
                        ", ".join(num(n) for n in found), [why])
    return [ask(a, False, b, False), ask(a, True, b, False),
            ask(a, True, b, True), ask(-h, False, h, True)]


# ---- C. Solving ------------------------------------------------------

def keeping_order(rng):
    p, q, up, down, by, share = chosen(rng, (2, 5, 3, 7, 3, 2), lambda r: (
        r.randint(1, 9), r.randint(3, 15), r.randint(2, 9), r.randint(6, 20),
        r.randint(2, 9), r.choice((2, 4, 5))))
    need(p < q < down)

    def ask(words, symbol, value, left, right):
        return question("keep_order", ["%d < %d" % (p, q), words + "."],
                        "%s < %s" % (num(left), num(right)),
                        ["%d %s %d = %s and %d %s %d = %s" % (
                            p, symbol, value, num(left), q, symbol, value,
                            num(right))])
    return [ask("Add %d to both sides" % up, "+", up, p + up, q + up),
            ask("Subtract %d from both sides" % down, "−", down, p - down,
                q - down),
            ask("Multiply both sides by %d" % by, "×", by, p * by, q * by),
            ask("Divide both sides by %d" % share, "÷", share, F(p, share),
                F(q, share))]


def solved(code, a, b, sign, c, first=False):
    way, end, lines = solve(a, b, sign, c)
    return question(code, "%s %s %s" % (lin(a, b, first), sign, num(c)),
                    answer(way, end), lines)


def one_step(rng):
    a, c, m, k = chosen(rng, (4, 11, 4, 3), lambda r: (
        r.randint(2, 12), r.randint(3, 20), r.randint(2, 9), r.randint(2, 9)))
    need(a != c)
    return [solved("one_step", 1, a, "<", c), solved("one_step", 1, -a, "≥", c),
            solved("one_step", m, 0, "≤", m * k),
            question("one_step", "x/%d > %d" % (m, k), "x > %d" % (m * k),
                     ["Multiply by %d: x > %d" % (m, m * k)])]


def two_steps(rng):
    m, a, k, j, n, e, low, p, f, t = chosen(
        rng, (3, 2, 5, 6, 4, 7, -1, 5, 3, 12), lambda r: (
            r.randint(2, 9), r.randint(1, 12), r.randint(2, 9),
            r.randint(2, 9), r.randint(2, 9), r.randint(3, 20),
            -r.randint(1, 6), r.randint(3, 9), r.randint(1, 9),
            r.randint(4, 40)))
    need(t % p and t > f and k != j)
    return [solved("two_step", m, a, "<", m * k + a),
            solved("two_step", m, -a, "<", m * j - a),
            solved("two_step", n, e, "≥", n * low + e),
            solved("two_step", p, -f, "≤", t - f)]


# ---- D. The reflection -----------------------------------------------

def reflecting(rng):
    p, q, m = chosen(rng, (2, 5, 3), lambda r: (
        r.randint(1, 4), r.randint(2, 6), r.randint(2, 5)))
    need(p < q and q * m <= 15 and p * m != q)

    def ask(a, b, symbol, by, figure=None):
        left = F(a) * by if symbol == "×" else F(a) / by
        right = F(b) * by if symbol == "×" else F(b) / by
        sign = "<" if left < right else ">"
        lines = ["%s %s %s" % (num(left), sign, num(right))]
        if by < 0:
            lines.append("%s by a negative number reverses the order." % (
                "Multiplying" if symbol == "×" else "Dividing"))
        text = "%s %s %s %s %s %s %s"
        parts = lambda middle: (num(a), symbol, br(by), middle, num(b),
                                symbol, br(by))
        return question("reverse_order", text % parts("□"), text % parts(sign),
                        lines, worked=figure)
    return [ask(p, q, "×", m),
            ask(p, q, "×", -m, picture("reflect", pair=[p, q], by=-m)),
            ask(-m * p, -m * q, "÷", m), ask(-m * p, -m * q, "÷", -m)]


# ---- The ladder ------------------------------------------------------

BUILDERS = (
    which_is_larger, does_it_fit, words_and_symbols, reading_backwards,
    one_or_all, reading_rays, drawing_rays, between_two, drawing_intervals,
    integer_solutions, keeping_order, one_step, two_steps, reflecting,
    *solving.BUILDERS, *higher.BUILDERS)


def sections(seed):
    yield from ladder_kit.vary("inequalities", BUILDERS, plan.STAGES, seed,
                               plan.expected_form)
