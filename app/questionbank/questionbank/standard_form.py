"""Standard form v2: shifting digits, the notation, and converting.

Role: generate · Part of: questionbank/standard_form · Pure

Stages 1 to 23, and the ladder's public face: KEY, TOPIC and sections(seed).
Built to docs/STANDARD_FORM.txt. The numbers here are the stages of v1, as in
that plan. plan.REPEATS names four that are no longer used. Stages 24 to 39 are in
standard_form_equivalent.py, 40 to 56 in standard_form_indices.py and 57 to 76
in standard_form_context.py. linked(seed) holds the numbers that a later stage
meets again, drawn once from their own random stream.
"""

from fractions import Fraction as F
from functools import partial
from random import Random

from . import ladder_kit
from . import standard_form_context as context
from . import standard_form_equivalent as equivalent
from . import standard_form_indices as indices
from . import standard_form_plan as plan
from .probability_work import chosen, need, pick
from .standard_form_model import (
    commas, full, power, signed, standard, ten, times_ten)
from .standard_form_work import (
    coefficient, convert_steps, digits, picture, plural, question, row,
    shift_step, travelling)


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION
STAGES = plan.STAGES
instruction = plan.instruction
OLDER = True         # shorter_ladders has the ladders to use now
MOVED_STAGES = {1: plan.kept()}     # so verdicts on v1 follow their stage


# ---- Numbers met again in a later stage ------------------------------

def linked(seed):
    """Set A's shared numbers for seed 0, otherwise fresh ones.

    New draws go at the end, so earlier ones keep their values.
    """
    rng = Random("standard_form.linked.%d" % seed) if seed else None

    def pair_for_shift(r):
        a, b = digits(r, 2)
        need(a > 1)
        return a, b

    def steps(r):
        p = r.choice((1, 2, 3))
        return p, r.choice([q for q in (3, 4, 5) if q > p])

    def significant(r):
        return tuple(digits(r, 4))

    def product(low, high):
        def make(r):
            a, b = r.randint(2, 9), r.randint(2, 9)
            need(low <= a * b <= high and (a * b % 10 or a * b == 20))
            return a, r.choice((2, 3)), b, 1
        return make

    def quotient(large):
        def make(r):
            a, b = r.randint(1, 9), r.randint(2, 9)
            value = F(a, b)
            need(value >= 1 if large else F(1, 10) < value < 1)
            need((value * 100).denominator == 1 and value != 1)
            m = r.choice((3, 4)) if large else 2
            return a, m, b, 1
        return make

    def adding(r):
        a, b = digits(r, 2)
        need(a + b < 10)
        return a, b, 2

    def taking(r):
        a, b = digits(r, 2)
        need(a - b >= 2)
        return a, b, r.choice((3, 4))

    return {
        "shift": chosen(rng, (4, 7), pair_for_shift),
        "known": chosen(rng, F("3.7"), lambda r: coefficient(r)),
        "places": chosen(rng, (2, 4), steps),
        "digits": chosen(rng, (5, 3, 7, 2), significant),
        "same": chosen(rng, (F("4.5"), 4), lambda r: (
            coefficient(r), r.choice((4, 5, 6)))),
        "times": chosen(rng, (2, 2, 3, 1), product(4, 9)),
        "times_big": chosen(rng, (4, 2, 5, 1), product(12, 81)),
        "divide": chosen(rng, (8, 3, 2, 1), quotient(True)),
        "divide_small": chosen(rng, (3, 2, 6, 1), quotient(False)),
        "add": chosen(rng, (3, 4, 2), adding),
        "take": chosen(rng, (8, 3, 3), taking),
    }


# ---- A. Why standard form exists -------------------------------------

BIG_FACTS = (
    ("Light travels approximately %s metres in one second.", 300000000,
     "distance", "metres"),
    ("The Sun is approximately %s kilometres from the Earth.", 150000000,
     "distance", "kilometres"),
    ("Neptune is approximately %s kilometres from the Sun.", 4500000000,
     "distance", "kilometres"),
    ("The distance round the Earth is approximately %s metres.", 40000000,
     "distance", "metres"),
)
LIGHT_YEAR = 9460000000000000
COPY_ERRORS = (("one zero has been lost", F(1, 10), "one tenth of"),
               ("three zeros have been lost", F(1, 1000), "one thousandth of"),
               ("one extra zero has been added", F(10), "ten times"))


def awkward_numbers(rng):
    words, value, noun, unit = pick(rng, BIG_FACTS[0], BIG_FACTS)
    zeros = str(value).count("0")
    reason, factor, size = pick(rng, COPY_ERRORS[0], COPY_ERRORS)
    a, b = chosen(rng, (4, 2), lambda r: digits(r, 2))
    larger = F(a * 10 + b, 10) * ten(-9)
    first = pick(rng, True, (True, False))
    sizes = (larger, larger / 10) if first else (larger / 10, larger)
    return [
        question("write_big",
                 [words % commas(value),
                  "Write this %s in digits without commas. How many zeros does "
                  "it contain?" % noun],
                 "%d %s, with %s" % (value, unit, plural(zeros, "zero")),
                 ["In short: %s %s" % (standard(value), unit)]),
        question("copy_big",
                 ["Light travels approximately %s metres in one year."
                  % commas(LIGHT_YEAR),
                  "A student copies this as %s metres. Has the student copied "
                  "the distance correctly? Explain."
                  % commas(LIGHT_YEAR * factor)],
                 "No, " + reason,
                 ["The copied distance is %s the real one." % size,
                  "In short: %s m" % standard(LIGHT_YEAR)]),
        question("compare_tiny",
                 ["Two particles are %s metres and %s metres wide."
                  % (full(sizes[0]), full(sizes[1])),
                  "Which particle is wider? How many times as wide is it?"],
                 "The %s particle. It is 10 times as wide."
                 % ("first" if first else "second"),
                 ["Its first non-zero digit is one place further left.",
                  "In short: %s m and %s m" % (standard(sizes[0]),
                                               standard(sizes[1]))]),
        question("count_zeros",
                 ["The mass of an electron is approximately",
                  "%s kg" % full(F(911, 100) * ten(-31)),
                  "Count the zeros before the 9, including the one before the "
                  "decimal point. What could go wrong when you write numbers "
                  "like this?"],
                 "31 zeros. It is easy to miss a zero or add one.",
                 ["One zero wrong makes the mass 10 times too large or too "
                  "small.", "In short: 9.11 × 10⁻³¹ kg"]),
    ]


# ---- B. Place value and shifting -------------------------------------

def up_chart(start, n, answer=False):
    """Two rows: the starting number, then the row to fill in."""
    value = start * ten(n)
    band = travelling(start)
    rows = [row(start, full(start), band),
            row(value if answer else None, "× %s" % full(ten(n)),
                travelling(start, n))]
    return picture("places", high=2, low=-2, rows=rows)


def shifting_up(shared, rng):
    a, b = shared["shift"]
    starts = ((F(a), 1), (F(a), 2), (a + F(b, 10), 2), (a + F(b, 100), 2))
    return [question("shift_up", "%s × %s" % (full(x), full(ten(n))),
                     full(x * ten(n)), shift_step(n),
                     figure=up_chart(x, n),
                     worked=up_chart(x, n, True) if i == 3 else None)
            for i, (x, n) in enumerate(starts)]


def shifting_down(shared, rng):
    a, b = shared["shift"]
    start = F(a * 100 + b)

    def chart(answers):
        rows = [row(start, full(start), (2, 0))]
        rows += [row(start / ten(n) if answers else None,
                     "÷ %s" % full(ten(n)), (2 - n, -n)) for n in (1, 2, 3, 4)]
        return picture("places", high=2, low=-4, rows=rows, above=not answers)
    return [question("shift_down", "%s ÷ %s" % (full(start), full(ten(n))),
                     full(start / ten(n)), shift_step(-n),
                     figure=chart(False),
                     worked=chart(True) if n == 1 else None)
            for n in (1, 2, 3, 4)]


def starting_with_a_decimal(rng):
    a, b = chosen(rng, (3, 6), lambda r: digits(r, 2))
    start = F(a * 10 + b, 100)
    return [question("shift_up" if n > 0 else "shift_down",
                     "%s %s %s" % (full(start), "×" if n > 0 else "÷",
                                   full(ten(abs(n)))),
                     full(start * ten(n)), shift_step(n))
            for n in (1, 2, -1, -2)]


def how_far(shared, rng):
    a = shared["known"]
    p, q = shared["places"]
    rows = []
    for start, sign, n in ((a, "×", p), (a, "×", q), (a, "÷", p),
                           (a / ten(p), "×", 2 * p)):
        end = start * ten(n if sign == "×" else -n)
        rows.append(question(
            "shift_missing", "%s %s □ = %s" % (full(start), sign, full(end)),
            full(ten(n)),
            ["The digits move %s to the %s." % (
                plural(n, "place"), "left" if sign == "×" else "right")]))
    rows[-1]["teaching_steps"].insert(0, {"kind": "text", "value": " → ".join(
        full(a / ten(p) * ten(i)) for i in range(2 * p + 1))})
    return rows


def understanding_places(rng):
    a, b, c = chosen(rng, (6, 2, 5), lambda r: digits(r, 3))
    number = F(a * 100 + b * 10 + c)
    p = pick(rng, 2, (1, 2, 3))
    x, y, z = chosen(rng, (3, 4, 7), lambda r: digits(r, 3))
    wrong = F(x * 100 + y * 10 + z, 100)
    m = pick(rng, 2, (1, 2, 3))
    k = pick(rng, 2, (2, 3))
    other = pick(rng, True, (True, False))
    shown = full(wrong)
    # The larger number of the pair has the digit in the tens column.
    big, small = number / 10, number / 10 / ten(p)
    return [
        question("digit_value",
                 ["What is the value of the digit %d in each number?" % a,
                  "%s,  %s,  %s" % tuple(full(number / ten(n))
                                             for n in (2, 1, 0))],
                 "%d, %d and %d" % (a, a * 10, a * 100)),
        question("digit_times",
                 "How many times as large is the value of the digit %d in %s "
                 "as it is in %s?" % (a, full(big), full(small)),
                 "%s times" % full(ten(p)),
                 ["The values are %s and %s." % (full(F(a * 10)),
                                                 full(a * 10 / ten(p)))]),
        question("shift_rule",
                 ["A student says, “Multiplying by %s means adding %s to the "
                  "end.”" % (full(ten(m)), plural(m, "zero")),
                  "Use %s to explain why this does not always work." % shown],
                 "%s × %s = %s" % (shown, full(ten(m)), full(wrong * ten(m))),
                 ["%s is still %s, because zeros at the end of a decimal do "
                  "not move the digits." % (shown + "0" * m, shown)]),
        question("shift_rule",
                 ["Another student says, “When I %s by %s, every digit moves "
                  "%s to the %s.”" % ("multiply" if other else "divide",
                                      full(ten(k)), plural(k, "place"),
                                      "left" if other else "right"),
                  "Is the student correct? Explain using an example."],
                 "Yes",
                 ["For example, 3.47 %s %s = %s." % (
                     "×" if other else "÷", full(ten(k)),
                     full(F("3.47") * ten(k if other else -k))),
                  "Each digit is now worth %s." % (
                      "%s times as much" % full(ten(k)) if other else
                      "1/%s as much" % full(ten(k)))]),
    ]


# ---- C. Describing shifts using powers -------------------------------

def powers_of_ten(rng):
    last = pick(rng, 6, range(4, 10))
    return [question("power_value", power(n), full(ten(n)),
                     ["One 10 on its own is 10."] if n == 1 else
                     ["%s = %s" % (" × ".join(["10"] * n), full(ten(n)))]
                     if n <= 6 else ["%s tens multiplied together, so 1 "
                                     "followed by %s." % (
                                         plural(n, "")[:-1].strip()
                                         .capitalize(), plural(n, "zero"))])
            for n in (1, 2, 3, last)]


def continuing_the_pattern(rng):
    def chart(answers):
        return picture("powers", above=not answers, rows=[
            [n, full(ten(n)) if n > 0 or answers else None]
            for n in range(3, -4, -1)])
    notes = {0: "10 ÷ 10 = 1, so 10⁰ = 1.",
             -1: "1 ÷ 10 = 0.1",
             -2: "0.1 ÷ 10 = 0.01",
             -3: "0.01 ÷ 10 = 0.001. The power is small, but it is still "
                 "positive."}
    return [question("power_pattern", "%s = □" % power(n), full(ten(n)),
                     [notes[n]], figure=chart(False),
                     worked=chart(True) if n == 0 else None)
            for n in (0, -1, -2, -3)]


def applying_a_shift(shared, rng):
    a = shared["known"]
    p, q = shared["places"]

    def step(n):
        if n == 0:
            return "%s × 1 = %s" % (full(a), full(a))
        return "%s %s %s = %s" % (full(a), "×" if n > 0 else "÷",
                                  full(ten(abs(n))), full(a * ten(n)))
    return [question("power_shift", times_ten(a, n), full(a * ten(n)),
                     [step(n)]) for n in (p, q, -p, 0)]


def checking_the_shift(rng):
    a, m, n = chosen(rng, (F("6.2"), 3, 2), lambda r: (
        coefficient(r), r.randint(2, 5), r.randint(2, 4)))
    b, p = chosen(rng, (F("4.8"), 3), lambda r: (coefficient(r),
                                                 r.randint(2, 4)))
    c, q = chosen(rng, (F("5.2"), 4), lambda r: (coefficient(r),
                                                 r.randint(2, 5)))
    need(m != n and len({a, b, c}) == 3)
    return [
        question("power_missing", "%s × 10^□ = %s" % (full(a), full(a * ten(m))),
                 m, ["The digits move %s to the left." % plural(m, "place")]),
        question("power_missing",
                 "%s × 10^□ = %s" % (full(a), full(a * ten(-n))),
                 signed(-n),
                 ["The digits move %s to the right." % plural(n, "place")]),
        question("power_error",
                 ["A student writes", "%s = −%s" % (times_ten(b, -p),
                                                    full(b * ten(p))),
                  "Explain what the negative exponent means. Give the correct "
                  "answer."],
                 "%s = %s" % (times_ten(b, -p), full(b * ten(-p))),
                 ["It means divide %s by %s." % (full(b), full(ten(p))),
                  "The negative exponent does not make the number negative."]),
        question("power_error",
                 ["A student writes", "%s = %s ÷ %s" % (
                     times_ten(c, -q), full(c), full(ten(q))),
                  "Is this correct? Explain."],
                 "Yes",
                 ["%s = 1/%s, so multiplying by it is the same as dividing by "
                  "%s." % (power(-q), full(ten(q)), full(ten(q))),
                  "Both sides equal %s." % full(c * ten(-q))]),
    ]


# ---- D. Large numbers ------------------------------------------------

def what_counts(rng):
    a, n = chosen(rng, (F("3.4"), 5), lambda r: (coefficient(r),
                                                 r.randint(3, 9)))
    m, p = chosen(rng, (6, 3), lambda r: r.sample(range(2, 10), 2))
    return [
        question("is_standard", times_ten(a, n), "Yes",
                 ["%s is at least 1 and less than 10." % full(a)]),
        question("is_standard", times_ten(a * 10, n - 1), "No",
                 ["%s is not less than 10." % full(a * 10)]),
        question("is_standard", times_ten(1, m), "Yes",
                 ["The coefficient can be 1."]),
        question("is_standard", times_ten(10, p), "No",
                 ["The coefficient must be less than 10, so 10 is too large."]),
    ]


def counted(number, marks, boxes=False):
    """A number in cells. marks counts cells from the left; boxes are blank."""
    return picture("count", number=number, marks=marks, boxes=boxes)


def convert(code, value, figure=None, worked=None):
    return question(code, full(value), standard(value), convert_steps(value),
                    figure=figure, worked=worked)


def counting_the_digits(rng):
    def make(r):
        first = r.sample(range(2, 10), 3)
        powers = sorted(r.sample(range(3, 8), 3)) + [r.choice((8, 9))]
        need(powers[0] <= 4)
        return first, powers
    first, powers = chosen(rng, ((5, 7, 3), (3, 4, 6, 8)), make)
    values = [F(a) * ten(n) for a, n in zip(list(first) + [1], powers)]
    text = [full(v) for v in values]
    return [
        convert("large", values[0], counted(text[0], 0, True),
                counted(text[0], len(text[0]))),
        convert("large", values[1], counted(text[1], 0)),
        convert("large", values[2]), convert("large", values[3])]


def more_digits(shared, rng):
    a, b, c, d = shared["digits"]
    more = pick(rng, 3, (2, 3, 4, 5))
    whole = a * 1000 + b * 100 + c * 10 + d
    return [convert("large", F(value)) for value in (
        a * 1000 + b * 100, a * 1000 + b * 100 + c * 10, whole,
        whole * 10 ** more)]


def zeros_inside(rng):
    a, b = chosen(rng, (5, 3), lambda r: digits(r, 2))
    c, d = chosen(rng, (7, 3), lambda r: digits(r, 2))
    more = pick(rng, 2, (2, 3, 4))
    last = pick(rng, 3, (2, 3, 4))
    need(a != c)
    base = a * 1000 + b
    end = (c * 1000 + d) * 10 ** last
    return [convert("internal_zeros", F(a * 1000 + b * 10)),
            convert("internal_zeros", F(base)),
            convert("internal_zeros", F(base * 10 ** more)),
            convert("internal_zeros", F(end),
                    worked=counted(str(end), len(str(end))))]


def decimal_already(shared, rng):
    a, b, c, d = shared["digits"]
    whole = F(a * 1000 + b * 100 + c * 10 + d)
    x, y, z = chosen(rng, (7, 6, 4), lambda r: digits(r, 3))
    return [convert("large", whole / 10), convert("large", whole / 100),
            convert("large", whole / 1000),
            convert("large", x * 100 + y + F(z, 100))]


# ---- E. Small numbers ------------------------------------------------

def back_steps(first, n):
    """From standard form to an ordinary number."""
    value = first * ten(n)
    if n < 0:
        return ["%s ÷ %s, so every digit moves %s to the right." % (
                    full(first), full(ten(-n)), plural(-n, "place")),
                "Check: %s before the first non-zero digit." % plural(-n, "zero")]
    return ["%s × %s, so every digit moves %s to the left." % (
                full(first), full(ten(n)), plural(n, "place")),
            "Check: %s in %s, and %d − 1 = %d." % (
                plural(n + 1, "digit"), full(value), n + 1, n)]


def write_out(first, n, code="ordinary_small"):
    return question(code, times_ten(first, n), full(first * ten(n)),
                    back_steps(first, n))


def shifting_below_one(rng):
    a = F(pick(rng, 3, range(2, 10)))
    last = pick(rng, -6, (-5, -6, -7, -8))
    return [write_out(a, n) for n in (-1, -2, -3, last)]


def leading_zeros(rng):
    a = F(pick(rng, 7, range(2, 10)))
    m = pick(rng, 4, (3, 4, 5))
    n = pick(rng, 7, (6, 7, 8, 9))
    values = [a / 10, a / 100, a * ten(-m), ten(-n)]
    text = [full(v) for v in values]
    return [
        convert("small", values[0], counted(text[0], 0, True)),
        convert("small", values[1], counted(text[1], 0), counted(text[1], 2)),
        convert("small", values[2]), convert("small", values[3])]


def small_digits(rng):
    a, b, c, d = chosen(rng, (4, 2, 7, 3), lambda r: digits(r, 4))
    n = pick(rng, 3, (2, 3, 4))
    more = pick(rng, 2, (2, 3))
    whole = a * 1000 + b * 100 + c * 10 + d
    return [convert("small", F(value, 1000) * ten(-power_)) for value, power_ in (
        (a * 1000 + b * 100, n), (a * 1000 + b * 100 + c * 10, n), (whole, n),
        (whole, n + more))]


def two_kinds_of_zero(rng):
    a, b = chosen(rng, (3, 7), lambda r: digits(r, 2))
    c, d = chosen(rng, (5, 2), lambda r: digits(r, 2))
    n = pick(rng, 4, (3, 4, 5))
    need((a, b) != (c, d))
    first = F(a, 1000) + F(b, 100000)
    return [
        convert("internal_zeros", first, worked=counted(full(first), 3)),
        convert("internal_zeros", F(a, 100) + F(b, 100000)),
        convert("internal_zeros", F(a, 10) + F(b, 100000)),
        convert("internal_zeros", (c + F(d, 1000)) * ten(-n))]


def writing_small(rng):
    a, b = chosen(rng, (6, 4), lambda r: digits(r, 2))
    c = pick(rng, 8, range(2, 10))
    n = pick(rng, 2, (2, 3))
    m = pick(rng, 5, (4, 5, 6))
    p = pick(rng, 7, (6, 7, 8))
    return [write_out(a + F(b, 10), -n), write_out(a + F(b, 100), -n),
            write_out(a + F(b, 100), -m), write_out(1 + F(c, 1000), -p)]


# ---- F. Mixed conversion ---------------------------------------------

def check_the_working(rng):
    a, m = chosen(rng, (F("7.2"), 4), lambda r: (coefficient(r),
                                                 r.randint(3, 7)))
    b, n = chosen(rng, (F("5.6"), 4), lambda r: (coefficient(r),
                                                 r.randint(3, 6)))
    c, d = chosen(rng, (4, 8), lambda r: digits(r, 2))
    p = pick(rng, 3, (2, 3, 4))
    e, f = chosen(rng, (8, 3), lambda r: digits(r, 2))
    lost, kept = c + F(d, 10), c + F(d, 100)
    last = e + F(f, 100)
    need(len({a, b, lost}) == 3)

    def claim(value, first, power_, answer, steps):
        return question("mistake", "%s = %s" % (full(value),
                                                times_ten(first, power_)),
                        answer, steps)
    big = a * ten(m)
    return [
        claim(big, a, m - 1, "Incorrect. %s = %s" % (full(big), standard(big)),
              ["%s = %s" % (times_ten(a, m - 1), full(a * ten(m - 1))),
               "There are %s, so the exponent is %d − 1 = %d." % (
                   plural(m + 1, "digit"), m + 1, m)]),
        claim(b * ten(-n), b, -n, "Correct",
              ["Shifting %s down %s gives %s." % (
                  full(b), plural(n, "place"), full(b * ten(-n)))]),
        claim(kept * ten(-p), lost, -p,
              "Incorrect. %s = %s" % (full(kept * ten(-p)),
                                      times_ten(kept, -p)),
              ["The zero between %d and %d has been lost." % (c, d)]),
        claim(last, last, 0, "Correct", ["10⁰ = 1"]),
    ]


def negative_quantities(rng):
    a, m, n = chosen(rng, (F("6.4"), 4, 3), lambda r: (
        coefficient(r), r.randint(3, 6), r.randint(2, 5)))
    b, p = chosen(rng, (F("3.2"), 5), lambda r: (coefficient(r),
                                                 r.randint(3, 6)))
    need(a != b)
    keep = "The number is negative, so keep its sign."
    write, say = ("Write %s in standard form.",
                  "Write %s as an ordinary number.")
    return [
        question("negative", write % full(-a * ten(m)), times_ten(-a, m),
                 [keep] + convert_steps(a * ten(m))[:1]),
        question("negative", write % full(-a * ten(-n)), times_ten(-a, -n),
                 [keep] + convert_steps(a * ten(-n))[:1]),
        question("negative", say % times_ten(-b, p), full(-b * ten(p)),
                 [keep] + back_steps(b, p)[:1]),
        question("negative", say % times_ten(-b, -p), full(-b * ten(-p)),
                 [keep, "The negative exponent means divide by %s."
                  % full(ten(p))]),
    ]


def mixed_conversion(rng):
    a, m = chosen(rng, (F("8.06"), 7), lambda r: (
        r.randint(1, 9) + F(r.randint(1, 9), 100), r.randint(6, 8)))
    b, n = chosen(rng, (F("7.25"), 5), lambda r: (coefficient(r, 2),
                                                  r.randint(4, 7)))
    c, p = chosen(rng, (F("9.004"), 6), lambda r: (
        r.randint(1, 9) + F(r.randint(1, 9), 1000), r.randint(5, 8)))
    d, q = chosen(rng, (F("2.51"), 7), lambda r: (coefficient(r, 2),
                                                  r.randint(5, 8)))
    need(len({a, b, c, d}) == 4 and max(m, n, p, q) >= 7)
    write, say = ("Write %s in standard form.",
                  "Write %s as an ordinary number.")
    return [
        question("large", write % full(a * ten(m)), times_ten(a, m),
                 convert_steps(a * ten(m))),
        question("small", write % full(b * ten(-n)), times_ten(b, -n),
                 convert_steps(b * ten(-n))),
        question("ordinary_large", say % times_ten(c, p), full(c * ten(p)),
                 back_steps(c, p)),
        question("ordinary_small", say % times_ten(d, -q), full(d * ten(-q)),
                 back_steps(d, -q)),
    ]


# ---- The whole ladder ------------------------------------------------

# Builders that meet linked numbers take them first.
LINKED = {shifting_up, shifting_down, how_far, applying_a_shift, more_digits,
          decimal_already} | equivalent.LINKED | indices.LINKED

BUILDERS = (
    awkward_numbers, shifting_up, shifting_down, starting_with_a_decimal,
    how_far, understanding_places, powers_of_ten, continuing_the_pattern,
    applying_a_shift, checking_the_shift, what_counts, counting_the_digits,
    more_digits, zeros_inside, decimal_already, shifting_below_one,
    leading_zeros, small_digits, two_kinds_of_zero, writing_small,
    check_the_working, negative_quantities, mixed_conversion,
) + equivalent.BUILDERS + indices.BUILDERS + context.BUILDERS


def authored(seed):
    """All 76 stages of v1. Each question keeps its place in the draw."""
    shared = linked(seed)
    builders = [partial(build, shared) if build in LINKED else build
                for build in BUILDERS]
    yield from ladder_kit.vary(
        "standard_form", builders, plan.AUTHORED, seed,
        partial(plan.expected_form, stages=plan.AUTHORED))


def sections(seed):
    """The stages of this version, without the repeats."""
    places = plan.kept()
    for number, (_, rows) in enumerate(authored(seed), 1):
        if number in places:
            yield plan.STAGES[places[number] - 1][0], rows
