"""Algebraic fractions v2: establish factors before hiding them.

Role: plan, generate · Part of: questionbank/algebraic_fractions · Pure

Extends the original exact rational engine. Numerical examples lead into
single variables, powers, visible brackets and hidden factors. Operations
restart with familiar numerical denominators before introducing algebraic
ones. Version one remains intact for saved worksheets.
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
VERSION = 2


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