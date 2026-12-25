"""Algebraic fractions v2 and v3: establish factors before hiding them.

Role: plan, generate · Part of: questionbank/algebraic_fractions · Pure

Extends the original exact rational engine. Numerical examples lead into
single variables, powers, visible brackets and hidden factors. Operations
restart with familiar numerical denominators before introducing algebraic
ones. Version one remains intact for saved worksheets. Version three added
stage 32 and left stages 1 to 31 exactly as they were in version two.
"""

from fractions import Fraction as F
from math import gcd

from . import algebraic_fractions as old
from . import algebraic_fractions_plan as original
from . import ladder_kit
from .claim_check import judgement
from .expanding_questions import maths, words


TOPIC = original.TOPIC
KEY = original.KEY
VERSION = 3
SAME_STAGES = (2,)       # editions whose stages are all here, unchanged


# ---- Teaching helpers ------------------------------------------------

def numbers(rng, authored=(2, 3, 5, 7)):
    if rng is None:
        return authored
    return tuple(rng.sample(range(2, 12), 4))


def coefficients(rng, authored):
    if rng is None:
        return authored
    p, q = old.coprime(rng, 2, 9)
    k = rng.randint(2, 6)
    return k*p, k*q


def signed_roots(rng, authored):
    if rng is None:
        return authored
    return tuple(rng.sample(old.ROOTS, len(authored)))


def mono(top, bottom):
    q = old.monomial("simplify.monomial", top, bottom)
    divisor = gcd(top[0], bottom[0])
    reduced_top = old.mono(top[0] // divisor, top[1], top[2])
    reduced_bottom = old.mono(bottom[0] // divisor, bottom[1], bottom[2])
    intermediate = old.over(reduced_top, reduced_bottom)
    steps = []
    if divisor > 1:
        steps.extend([
            words("Divide both coefficients by %d." % divisor),
            maths(intermediate),
        ])
    if intermediate != q["result"]:
        steps.extend([
            words("Cancel matching factors of x and y."),
            maths(q["result"]),
        ])
    q["teaching_steps"] = steps
    return q


def visible(top, bottom):
    q = old.simplify(
        "simplify.linear", top, bottom, expand=(False, False))
    q["teaching_steps"] = [
        words("Treat each bracket as a single factor."),
        maths(q["expression"]),
        words("Cancel only complete common factors."),
        maths(q["result"]),
    ]
    return q


def combine(first, second, sign=1, code="ops.numeric"):
    return old.combine(code, first, second, sign)


def numeric_term(top, bottom):
    return (top, (bottom, []))


def variable_term(top, scale=1):
    return ((top,), (scale, [old.X]))


def fraction(top, bottom):
    return ((top, []), (bottom, []))


# ---- Cancellation foundations ----------------------------------------

def numerical_coefficients(rng):
    pairs = ((8, 12), (15, 25), (14, 21), (18, 24))
    rows = []
    for index, pair in enumerate(pairs):
        a, b = coefficients(rng, pair)
        if index == 0:
            rows.append(mono((a, 1, 0), (b, 0, 0)))
        elif index == 1:
            rows.append(mono((a, 0, 0), (b, 1, 0)))
        elif index == 2:
            rows.append(mono((a, 0, 1), (b, 0, 0)))
        else:
            rows.append(mono((a, 1, 0), (b, 0, 1)))
    return rows


def matching_letters(rng):
    p, q, r, s = numbers(rng)
    a, b = coefficients(rng, (12, 18))
    c, d = coefficients(rng, (15, 20))
    return [
        mono((p, 1, 0), (1, 1, 0)),
        mono((1, 1, 0), (q, 1, 0)),
        mono((a, 1, 0), (b, 1, 0)),
        mono((c, 0, 1), (d, 0, 1)),
    ]


def powers(rng):
    p, q, r, s = numbers(rng)
    return [
        mono((p, 2, 0), (1, 1, 0)),
        mono((1, 3, 0), (q, 1, 0)),
        mono((r, 1, 0), (1, 2, 0)),
        judgement(
            mono((s, 2, 0), (1, 3, 0)),
            str(s),
            "Two factors of x cancel from each side of the fraction. One x remains underneath.",
            rng, name="Sam"),
    ]


def two_letters(rng):
    p, q, r, s = numbers(rng)
    a, b = coefficients(rng, (8, 12))
    c, d = coefficients(rng, (12, 15))
    return [
        mono((p, 1, 1), (1, 1, 0)),
        mono((q, 1, 1), (1, 0, 1)),
        mono((a, 2, 1), (b, 1, 0)),
        mono((c, 1, 2), (d, 2, 1)),
    ]


def visible_numbers(rng):
    p, q, r, s = numbers(rng, (3, 5, 2, 7))
    a, b, c, d = signed_roots(rng, (4, 2, -3, -5))
    return [
        visible((p, [old.lin(a)]), (p, [])),
        visible((q, []), (q, [old.lin(b)])),
        visible((p*r, [old.lin(c)]), (p, [])),
        visible((q, [old.lin(d)]), (q*s, [])),
    ]


def visible_brackets(rng):
    p, q, r, s = numbers(rng)
    a, b, c, d = signed_roots(rng, (2, 3, -4, 5))
    return [
        visible((p, [old.lin(a)]), (1, [old.lin(a)])),
        judgement(
            visible((1, [old.lin(b)]), (q, [old.lin(b)])),
            str(q),
            "The common bracket cancels. This leaves 1 above the line and %d below it." % q,
            rng, reference=True, name="Priya"),
        visible((r, [old.lin(c)]), (s, [old.lin(c)])),
        visible((1, [old.X, old.lin(d)]), (p, [old.lin(d)])),
    ]


def factored_quadratics(rng):
    a, b, c, d = signed_roots(rng, (2, 3, -4, 5))
    p, q, r, s = numbers(rng)
    return [
        visible((1, [old.lin(a), old.lin(b)]), (1, [old.lin(a)])),
        visible((1, [old.lin(c)]), (1, [old.lin(c), old.lin(d)])),
        visible((1, [old.lin(a), old.lin(b)]),
                (1, [old.lin(a), old.lin(c)])),
        visible((p, [old.lin(b), old.lin(d)]),
                (q, [old.lin(b), old.lin(c)])),
    ]


def hidden_factors(rng):
    a, b, c, d = signed_roots(rng, (6, -5, 7, -3))
    p, q, r, s = numbers(rng, (5, 3, 4, 2))
    code = "simplify.linear"
    return [
        old.simplify(code, (p, [old.lin(a)]), (p, [])),
        old.simplify(code, (q, []), (q, [old.lin(b)])),
        old.simplify(code, (r, [old.lin(c)]), (1, [old.lin(c)])),
        old.simplify(code, (1, [old.lin(d)]), (s, [old.lin(d)])),
    ]


def single_quadratic(rng):
    a, b, c, d = signed_roots(rng, (1, 5, 2, 7))
    if rng is not None:
        old.need(a + b != 0 and c + d != 0)
        old.need(a + c != 0 and b + d != 0)
    code = "simplify.quadratic"
    return [
        old.simplify(code, (1, [old.lin(a), old.lin(b)]),
                     (1, [old.lin(a)])),
        judgement(
            old.simplify(code, (1, [old.lin(c), old.lin(d)]),
                         (1, [old.lin(d)])),
            "1",
            "Factorise the quadratic first. Only one bracket cancels, leaving the other bracket.",
            rng, name="Jo"),
        old.simplify(code, (1, [old.lin(c)]),
                     (1, [old.lin(a), old.lin(c)])),
        old.simplify(code, (1, [old.lin(b)]),
                     (1, [old.lin(b), old.lin(d)])),
    ]


# ---- Operations with deliberately reduced complexity ------------------

def same_numbers(rng):
    p, q, r, s = numbers(rng)
    code = "ops.same_denominator"
    return [
        combine(numeric_term(old.X, p), numeric_term(old.X, p), 1, code),
        combine(numeric_term(old.X, q), numeric_term((r,), q), 1, code),
        combine(numeric_term((p, 0), s),
                numeric_term((1, 0), s), -1, code),
        combine(numeric_term((1, r), q),
                numeric_term((s,), q), -1, code),
    ]


def different_numbers(rng):
    p, q, r, s = numbers(rng)
    return [
        combine(numeric_term(old.X, p), numeric_term(old.X, 2*p)),
        combine(numeric_term(old.X, q), numeric_term((1,), 2*q)),
        combine(numeric_term(old.X, r), numeric_term((1,), s)),
        combine(numeric_term((1, p), q),
                numeric_term((1, r), s)),
    ]


def same_letter_bottom(rng):
    p, q, r, s = numbers(rng)
    code = "ops.same_denominator"
    return [
        combine(variable_term(p), variable_term(q), 1, code),
        judgement(
            combine(variable_term(p+r), variable_term(r), -1, code),
            "%d/(2x)" % p,
            "The denominators already match. Subtract the numerators and keep x underneath.",
            rng, name="Mia"),
        combine(old.over_linear(p, r), old.over_linear(q, r), 1, code),
        combine(old.over_linear(q+s, -p),
                old.over_linear(s, -p), -1, code),
    ]


def simple_different_bottom(rng):
    p, q, r, s = numbers(rng)
    code = "ops.linear"
    return [
        combine(variable_term(1), numeric_term((1,), p), 1, code),
        combine(variable_term(q), numeric_term((1,), r), 1, code),
        combine(variable_term(1), old.over_linear(1, s), 1, code),
        combine(variable_term(p), old.over_linear(q, r), 1, code),
    ]


def straightforward_products(rng):
    p, q, r, s = numbers(rng)
    code = "ops.multiply"
    x = (1, [old.X])
    return [
        old.product(code, (x, (p, [])), fraction(q, r)),
        old.product(code, ((p, []), x), fraction(r, s)),
        old.product(code, (x, (q, [])), ((r, []), x)),
        old.product(code, ((p, [old.X]), (q, [])),
                    ((s, []), (r, [old.X]))),
    ]


def straightforward_division(rng):
    p, q, r, s = numbers(rng)
    code = "ops.divide"
    x = (1, [old.X])
    return [
        old.product(code, (x, (p, [])), fraction(q, r), divide=True),
        old.product(code, ((p, []), x), fraction(r, s), divide=True),
        judgement(
            old.product(code, (x, (q, [])), (x, (r, [])), divide=True),
            "%d/%d" % (q, r),
            "Turn the second fraction upside down and multiply. The two factors of x cancel.",
            rng, reference=True, name="Ali"),
        old.product(code, ((p, [old.X]), (q, [])),
                    ((s, [old.X]), (r, [])), divide=True),
    ]


# ---- Long questions with short answers -------------------------------

def collapsing(given, answer, outside, *lines):
    """outside holds the values of x where the question has no value. They
    come from its own denominators, as the short answer hides some of them."""
    values = [str(v).replace("-", "−") for v in sorted(set(outside))]
    note = "The question has no value when x = %s or %s." % (
        ", ".join(values[:-1]), values[-1])
    return old.item("ops.collapse", ["Simplify fully.", given], answer,
                    {"task": "simplify", "given": given},
                    old.teaching(*lines), solution=note)


def number_left(a, b, c, d):
    """(x + a)(x - b)/(x - b) - (x - c)(x + d)/(x + d) = a + c."""
    old.need(b != d and a != b and c != d)
    tops = [old.poly(old.times(old.lin(p), old.lin(q)))
            for p, q in ((a, -b), (-c, d))]
    bottoms = [old.poly(old.lin(-b)), old.poly(old.lin(d))]
    given = "%s - %s" % tuple(map(old.over, tops, bottoms))
    return collapsing(
        given, str(a + c), (b, -d), "Factorise both quadratics.",
        "((x + %d)(x - %d))/(x - %d) - ((x - %d)(x + %d))/(x + %d)" % (
            a, b, b, c, d, d),
        "Cancel, but keep the brackets because of the minus sign.",
        "(x + %d) - (x - %d)" % (a, c), "Nothing with x is left.",
        str(a + c))


def hidden_bracket(c, d, p, h):
    """The bracket's numerator is x + g, which cancels a factor below.

    1/(x - p) - (c - 1)/(cx - d) = (x + g)/((x - p)(cx - d)).
    """
    g = (c - 1) * p - d
    old.need(g > 0 and gcd(c, d) == 1 and c * p != d and c * h != d
             and h != p and h != g)
    under = old.poly(old.times(old.lin(g), old.lin(-h)))
    given = "(%dx² - %d)/(%s) × (1/(x - %d) - %d/(%dx - %d))" % (
        c * c, d * d, under, p, c - 1, c, d)
    low, high = sorted((h, p))
    answer = "(%dx + %d)/((x - %d)(x - %d))" % (c, d, low, high)
    return collapsing(
        given, answer, (-g, h, p, F(d, c)),
        "Write the bracket as one fraction.",
        "(x + %d)/((x - %d)(%dx - %d))" % (g, p, c, d),
        "Factorise the first fraction.",
        "((%dx - %d)(%dx + %d))/((x + %d)(x - %d))" % (c, d, c, d, g, h),
        "Multiply, then cancel (%dx - %d) and (x + %d)." % (c, d, g), answer)


def one_term_left(a, b, c):
    """(x² - p²) ÷ (ax + b)(x - p)/x - cx leaves only x² when p = bc."""
    old.need(gcd(a, b) == 1)
    p, left = b * c, a * c - 1
    quadratic = old.poly(old.times(old.lin(b, a), old.lin(-p)))
    given = "(x² - %d) ÷ (%s)/x - %dx" % (p * p, quadratic, c)
    answer = "-(%dx²)/(%dx + %d)" % (left, a, b)
    return collapsing(
        given, answer, (0, p, F(-b, a)),
        "Factorise, flip the fraction and cancel (x - %d)." % p,
        "(x(x + %d))/(%dx + %d) - %dx" % (p, a, b, c),
        "Write both parts over %dx + %d." % (a, b),
        "(x² + %dx - %dx² - %dx)/(%dx + %d)" % (p, a * c, b * c, a, b),
        "The terms in x cancel.", answer)


def nearly_nothing(a, b, c, d, p, q):
    """Two fractions multiplied, plus e - ax, leave a number on top."""
    e = a * (p + q) - b
    number = e * p - b * q
    old.need(e > 0 and number > 1 and p != q
             and gcd(a, b) == gcd(c, d) == 1
             and c * q != d and c * p != d)
    first = old.over(old.poly(old.times(old.lin(b, a), old.lin(-p))),
                     old.poly(old.lin(-d, c)))
    second = old.over(old.poly(old.times(old.lin(-d, c), old.lin(-q))),
                      old.poly((1, 0, -p * p)))
    given = "%s × %s + (%d - %dx)" % (first, second, e, a)
    answer = "%d/(x + %d)" % (number, p)
    top = old.poly(old.times(old.lin(b, a), old.lin(-q)))
    return collapsing(
        given, answer, (p, -p, F(d, c)),
        "Factorise and cancel (%dx - %d) and (x - %d)." % (c, d, p),
        "((%dx + %d)(x - %d))/(x + %d) + (%d - %dx)" % (a, b, q, p, e, a),
        "Write both parts over x + %d. The new numerator is:" % p,
        "%s + (%d - %dx)(x + %d)" % (top, e, a, p),
        "The terms in x² and x cancel.", answer)


def settled(rng, authored, build, *highest):
    """One question from Set A's numbers, or from a draw that works.

    highest gives each number's range as (low, high).
    """
    if rng is None:
        return build(*authored)
    for _ in range(300):
        try:
            return build(*(rng.randint(low, high) for low, high in highest))
        except (ValueError, ZeroDivisionError):
            continue
    raise ValueError("No variant found")


def short_answers(rng):
    small, digit = (1, 6), (2, 5)
    return [
        settled(rng, (3, 2, 4, 1), number_left, *[(1, 7)] * 4),
        settled(rng, (3, 2, 3, 1), hidden_bracket, digit, small, (2, 6), small),
        settled(rng, (2, 1, 3), one_term_left, digit, (1, 3), (2, 4)),
        settled(rng, (2, 1, 3, 1, 4, 1), nearly_nothing,
                digit, small, digit, small, (2, 6), small)]


# ---- Authored positions ----------------------------------------------

def inherited(stage):
    title, codes, instruction = original.STAGES[stage-1]
    return title, instruction, old.BUILDERS[stage-1], tuple(codes.split())


def stage(title, instruction, builder, code):
    return title, instruction, builder, (code,) * 4


STAGES = (
    inherited(1),
    stage("Cancelling numbers beside letters",
          "Reduce the numerical fraction. Keep each letter in its place.",
          numerical_coefficients, "simplify.monomial"),
    stage("A common letter",
          "Cancel the matching letter, then simplify the numbers.",
          matching_letters, "simplify.monomial"),
    stage("Cancelling powers",
          "Cancel one matching factor at a time. Check what remains below.",
          powers, "simplify.monomial"),
    stage("Two different letters",
          "Cancel matching factors of each letter separately.",
          two_letters, "simplify.monomial"),
    inherited(2),
    stage("A bracket multiplied by a number",
          "Cancel common numerical factors. Keep the bracket together.",
          visible_numbers, "simplify.linear"),
    stage("A bracket is a factor",
          "Treat the whole bracket as one factor. Simplify fully.",
          visible_brackets, "simplify.linear"),
    stage("Finding a hidden common factor",
          "Look for a common number or bracket. Factorise where needed.",
          hidden_factors, "simplify.linear"),
    inherited(3),
    stage("Products of brackets",
          "Cancel complete common brackets before multiplying anything out.",
          factored_quadratics, "simplify.linear"),
    stage("One quadratic to factorise",
          "Find the two factors of the quadratic, then simplify.",
          single_quadratic, "simplify.quadratic"),
    inherited(4),
    inherited(5),
    inherited(6),
    inherited(7),
    inherited(8),
    inherited(9),
    stage("Keeping a common denominator",
          "Combine the numerators. Keep the denominator unchanged.",
          same_numbers, "ops.same_denominator"),
    stage("Different numerical denominators",
          "Find a common denominator before combining the numerators.",
          different_numbers, "ops.numeric"),
    inherited(10),
    stage("Matching algebraic denominators",
          "Use the common denominator already given.",
          same_letter_bottom, "ops.same_denominator"),
    stage("Building an algebraic denominator",
          "Make the denominators equal, then add the numerators.",
          simple_different_bottom, "ops.linear"),
    inherited(11),
    inherited(12),
    inherited(13),
    stage("Multiplying simple fractions",
          "Multiply the numerators and the denominators. Simplify fully.",
          straightforward_products, "ops.multiply"),
    inherited(14),
    stage("Dividing simple fractions",
          "Multiply by the reciprocal of the second fraction.",
          straightforward_division, "ops.divide"),
    inherited(15),
    inherited(16),
    stage("Mixed algebraic fractions",
          "Simplify fully. Show your working.",
          short_answers, "ops.collapse"),
)


BUILDERS = tuple(row[2] for row in STAGES)


def instruction(stage):
    return STAGES[stage-1][1]


def expected_form(stage, position):
    return original.form_id(STAGES[stage-1][3][position-1])


def sections(seed):
    for title, rows in ladder_kit.vary(
            "algebraic_fractions.v2", BUILDERS, STAGES, seed,
            expected_form, attempts=250,
            retry=(ValueError, ZeroDivisionError)):
        for q in rows:
            q["version"] = VERSION
        yield title, rows