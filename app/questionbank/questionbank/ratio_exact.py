"""Ratio stages 75-76: Standard form and surd connections.

Role: clean · Part of: questionbank/ratio · Pure

Standard form: write both parts with the same power of ten, divide it
out, then simplify as usual. Surds: simplify each root until both
share the same surd, which then cancels like a common factor. The last
question rationalises (√m + a) : (√m − a) into the form n : 1, the
illustrative challenge in RATIO_DESIGN.

All arithmetic is exact. Set A is authored; other seeds generate
fresh values.
"""

from fractions import Fraction as F
from math import isqrt
from random import Random
import hashlib
import json

from . import ladder_kit
from . import ratio_plan
from .ratio_questions import working, question
from .ratio_proportion import show
from .ratio_algebraic import lowest, colon, coprime


# ---- Settings (editable) ---------------------------------------------

FIRST_STAGE = ratio_plan.stage_number(ratio_plan.EXACT[0])
LARGEST_PART = 2000

MANTISSAS = tuple(F(m) for m in (
    "1.2", "1.5", "2", "2.5", "3", "4", "4.5", "5", "6", "7.5", "8", "9"))
SURDS = (2, 3, 5, 6, 7, 10, 11)
SUPERSCRIPT = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def unit_cases():
    """(m, a) with m − a² dividing both m + a² and 2a; m squarefree."""
    cases = []
    for gap in (1, 2):
        for a in range(1, 7):
            m = a * a + gap
            if split_root(m)[0] == 1:
                cases.append((m, a))
    return tuple(cases)


# ---- Exact text ------------------------------------------------------

def standard(mantissa, exponent):
    return "%s × 10%s" % (show(mantissa), str(exponent).translate(SUPERSCRIPT))


def power(exponent):
    return "10" + str(exponent).translate(SUPERSCRIPT)


def split_root(number):
    """√number = k√rest with rest squarefree."""
    k = isqrt(number)
    while k > 1:
        if number % (k * k) == 0:
            return k, number // (k * k)
        k -= 1
    return 1, number


def surd(coefficient, number):
    root = "√%d" % number
    return root if coefficient == 1 else "%d%s" % (coefficient, root)


def need(condition):
    if not condition:
        raise ValueError("Variant rejected")


# ---- Question families ----------------------------------------------

def standard_ratio(code, first, second):
    """Match the powers of ten, divide them out, then simplify."""
    (m1, e1), (m2, e2) = first, second
    low = min(e1, e2)
    a = m1 * 10 ** (e1 - low)
    b = m2 * 10 ** (e2 - low)
    answer = lowest(a, b)
    need(max(answer) <= LARGEST_PART and answer[0] != answer[1])

    return question(
        code,
        "Write (%s) : (%s) in its simplest form." % (standard(m1, e1),
                                                    standard(m2, e2)),
        colon(answer),
        {"task": "standard", "parts": [[str(m1), e1], [str(m2), e2]]},
        working(
            "Write both parts as multiples of %s: (%s × %s) : (%s × %s)."
            % (power(low), show(a), power(low), show(b), power(low)),
            "Divide both parts by %s: %s : %s." % (power(low), show(a),
                                                   show(b)),
            "Simplify: %s." % colon(answer),
        ),
    )


def surd_ratio(code, first, second):
    """c√N parts that simplify to the same surd, which then cancels."""
    (c1, n1), (c2, n2) = first, second
    k1, r1 = split_root(n1)
    k2, r2 = split_root(n2)
    need(r1 == r2 and r1 > 1)
    a, b = c1 * k1, c2 * k2
    answer = lowest(a, b)
    need(answer[0] != answer[1])

    steps = []
    if (k1, k2) != (1, 1):
        steps.append("%s = %s and %s = %s." % (
            surd(c1, n1), surd(a, r1), surd(c2, n2), surd(b, r1)))
    steps.append("√%d is a common factor: %s : %s = %d : %d." % (
        r1, surd(a, r1), surd(b, r1), a, b))
    steps.append("Simplify: %s." % colon(answer))

    return question(
        code,
        "Write %s : %s in its simplest form." % (surd(c1, n1), surd(c2, n2)),
        colon(answer),
        {"task": "surd", "parts": [[c1, n1], [c2, n2]]},
        working(*steps),
    )


def unit_form(code, m, a):
    """(√m + a) : (√m − a) = n : 1 with n = (√m + a)² ÷ (m − a²)."""
    gap = m - a * a
    p, q = F(m + a * a, gap), F(2 * a, gap)
    need(gap > 0 and p.denominator == 1 and q.denominator == 1)
    p, q = int(p), int(q)
    root = "√%d" % m
    n = "%d + %s" % (p, surd(q, m))

    return question(
        code,
        "Write (%s + %d) : (%s − %d) in the form n : 1, giving n exactly."
        % (root, a, root, a),
        "(%s) : 1" % n,
        {"task": "unit_form", "m": m, "a": a, "p": p, "q": q},
        working(
            "n = (%s + %d) ÷ (%s − %d)." % (root, a, root, a),
            "Multiply top and bottom by (%s + %d): the bottom becomes "
            "%d − %d = %d." % (root, a, m, a * a, gap),
            "(%s + %d)² = %d + %s." % (root, a, m + a * a,
                                       surd(2 * a, m)),
            "n = %s, so the ratio is (%s) : 1." % (n, n),
        ),
    )


# ---- Teaching stages -------------------------------------------------

def standard_forms(rng):
    """Positive powers of ten, then negative powers."""
    if rng is None:
        cases = [((F(6), 5), (F(4), 3)), ((F(3), 4), (F("4.5"), 5)),
                 ((F(2), -3), (F(5), -4)), ((F("1.2"), -2), (F(8), -4))]
    else:
        cases = []
        for negative in (False, False, True, True):
            e1 = -rng.randint(2, 7) if negative else rng.randint(2, 8)
            e2 = e1 + rng.choice((-3, -2, -1, 1, 2, 3))
            need(e2 < 0 if negative else e2 > 0)
            cases.append(((rng.choice(MANTISSAS), e1),
                          (rng.choice(MANTISSAS), e2)))

    codes = ("exact.standard_form", "exact.standard_form",
             "exact.standard_negative", "exact.standard_negative")
    return [standard_ratio(code, *case) for code, case in zip(codes, cases)]


def surd_ratios(rng):
    """A shared surd, two that need simplifying, then the n : 1 challenge."""
    if rng is None:
        common = ((6, 5), (4, 5))
        simple = ((1, 50), (1, 8))
        scaled = ((3, 8), (1, 18))
        unit = (5, 2)
    else:
        base = rng.choice(SURDS)
        a, b = rng.sample(range(2, 13), 2)
        common = ((a, base), (b, base))

        base = rng.choice(SURDS[:4])
        a, b = coprime(rng, 1, 7)
        simple = ((1, a * a * base), (1, b * b * base))

        base = rng.choice(SURDS[:4])
        a, b = coprime(rng, 1, 5)
        scaled = ((rng.randint(2, 4), a * a * base), (1, b * b * base))
        unit = rng.choice(unit_cases())

    return [
        surd_ratio("exact.surd_common", *common),
        surd_ratio("exact.surd_simplify", *simple),
        surd_ratio("exact.surd_simplify", *scaled),
        unit_form("exact.surd_unit_form", *unit),
    ]


# ---- Public teaching stages -----------------------------------------

BUILDERS = (
    standard_forms,
    surd_ratios,
)


signature = ladder_kit.signature


def sections(seed):
    yield from ladder_kit.vary(
        "ratio.exact", BUILDERS, ratio_plan.STAGES, seed,
        ratio_plan.expected_form, first_stage=FIRST_STAGE, attempts=200)