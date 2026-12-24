"""Ratio stages 67-74: Algebraic ratio (Higher).

Role: clean · Part of: questionbank/ratio · Pure

x : y = 3 : 4, x/y = 3/4, x = 3k and y = 4k, and 4x = 3y say the same
thing. Every question here moves between those forms: substitute
x = 3k and y = 4k to build new ratios and evaluate fractions,
cross-multiply to solve and to recover a hidden ratio, factorise for
nonlinear relationships, then list every case and prove results.

The teacher marks equality of fractions as the key Grade 8 idea
(RATIO_DESIGN), so it opens the block. Set A is authored; other seeds
generate fresh exact values.
"""

from fractions import Fraction as F
from functools import reduce
from math import gcd, isqrt
from random import Random
import hashlib
import json

from . import ladder_kit
from . import ratio_plan
from .ratio_questions import working, question
from .ratio_proportion import show


# ---- Settings (editable) ---------------------------------------------

FIRST_STAGE = ratio_plan.stage_number(ratio_plan.ALGEBRAIC[0])
LARGEST_PART = 12

# (top, bottom) homogeneous quadratics; terms are (coefficient, x power, y power).
QUADRATICS = (
    ([(1, 2, 0), (1, 0, 2)], [(1, 1, 1)]),
    ([(1, 2, 0), (-1, 0, 2)], [(1, 2, 0), (1, 0, 2)]),
    ([(1, 2, 0), (1, 1, 1)], [(1, 0, 2)]),
    ([(2, 2, 0), (1, 0, 2)], [(1, 1, 1)]),
)

QUADRATIC_PROOFS = (
    ([(1, 2, 0), (1, 0, 2)], [(1, 1, 1)]),
    ([(1, 2, 0), (1, 1, 1)], [(1, 0, 2)]),
    ([(2, 2, 0), (1, 0, 2)], [(1, 1, 1)]),
    ([(1, 2, 0), (1, 0, 2)], [(2, 1, 1)]),
)


# ---- Exact text ------------------------------------------------------

POWERS_X = ("", "x", "x²", "x³")
POWERS_Y = ("", "y", "y²", "y³")


def frac(value):
    value = F(value)
    sign = "−" if value < 0 else ""
    value = abs(value)
    if value.denominator == 1:
        return sign + str(value.numerator)
    return "%s%d/%d" % (sign, value.numerator, value.denominator)


def colon(parts):
    return " : ".join(str(p) for p in parts)


def lowest(*values):
    values = [F(v) for v in values]
    scale = reduce(lambda a, b: a * b // gcd(a, b),
                   (v.denominator for v in values), 1)
    whole = [int(v * scale) for v in values]
    common = reduce(gcd, whole)
    return tuple(w // common for w in whole)


def poly(terms):
    """Write terms such as [(2, 1, 0), (-1, 0, 1)] as '2x − y'."""
    text = ""
    for coefficient, px, py in terms:
        coefficient = F(coefficient)
        if coefficient == 0:
            continue
        name = POWERS_X[px] + POWERS_Y[py]
        size = abs(coefficient)
        body = name if size == 1 and name else frac(size) + name
        if not text:
            text = ("−" if coefficient < 0 else "") + body
        else:
            text += (" − " if coefficient < 0 else " + ") + body
    return text or "0"


def linear(c, d):
    return [(c, 1, 0), (d, 0, 1)]


def shift(a, b):
    return [(a, 1, 0), (b, 0, 0)]


def value(terms, x, y):
    return sum(F(c) * F(x) ** px * F(y) ** py for c, px, py in terms)


def degree(terms):
    return max(px + py for c, px, py in terms if c)


def wrap(text):
    return "(%s)" % text if " " in text else text


def times(n, text):
    return text if n == 1 else "%d(%s)" % (n, text)


def line(var, slope, intercept):
    slope, intercept = F(slope), F(intercept)
    if slope.denominator == 1:
        text = var if slope == 1 else "%d%s" % (slope.numerator, var)
    else:
        top = "" if slope.numerator == 1 else str(slope.numerator)
        text = "%s%s/%d" % (top, var, slope.denominator)
    if intercept:
        text += (" + " if intercept > 0 else " − ") + frac(abs(intercept))
    return text


def need(condition):
    if not condition:
        raise ValueError("Variant rejected")


def coprime(rng, low=1, high=9):
    while True:
        a, b = rng.randint(low, high), rng.randint(low, high)
        if a != b and gcd(a, b) == 1:
            return a, b


def terms_model(terms):
    return [list(term) for term in terms]


# ---- Question families ----------------------------------------------

def fraction_form(code, prompt, pair, ask):
    """Move between x : y, x/y and an equation with no fractions."""
    a, b = pair
    if ask == "from_equation":
        ratio = lowest(b, a)
        steps = [
            "%s = %s, so x/y = %d/%d." % (poly([(a, 1, 0)]),
                                         poly([(b, 0, 1)]), b, a),
            "x : y = %s." % colon(ratio),
        ]
        result = "x : y = %s" % colon(ratio)
    else:
        ratio = lowest(a, b)
        p, q = ratio
        equation = "%s = %s" % (poly([(q, 1, 0)]), poly([(p, 0, 1)]))
        steps = [
            "x = %dk and y = %dk." % (a, b),
            "x/y = %dk/%dk = %s." % (a, b, frac(F(a, b))),
            "Cross-multiply x/y = %d/%d: %s." % (p, q, equation),
        ]
        result = {
            "fraction": "x/y = " + frac(F(a, b)),
            "equation": equation,
            "both": "x : y = %s; %s" % (colon(ratio), equation),
        }[ask]

    return question(code, prompt, result,
                    {"task": "fraction_form", "ask": ask, "pair": [a, b]},
                    working(*steps))


def in_terms_of(code, shape, ratio, c=0):
    """Rearrange a ratio statement to make one variable the subject."""
    p, q = ratio
    c = F(c)
    if shape == "plain_x":
        var, other, slope, intercept = "x", "y", F(p, q), F(0)
        prompt = "x : y = %s. Write x in terms of y." % colon(ratio)
        steps = ["x/y = %d/%d." % (p, q),
                 "Multiply both sides by y."]
    elif shape == "plain_y":
        var, other, slope, intercept = "y", "x", F(q, p), F(0)
        prompt = "x : y = %s. Write y in terms of x." % colon(ratio)
        steps = ["y/x = %d/%d." % (q, p),
                 "Multiply both sides by x."]
    elif shape == "shifted_x":
        part = poly(shift(1, c))
        var, other, slope, intercept = "y", "x", F(q, p), q * c / p
        prompt = "%s : y = %s. Write y in terms of x." % (wrap(part),
                                                          colon(ratio))
        steps = ["%s/y = %d/%d." % (wrap(part), p, q),
                 "Cross-multiply: %s = %s." % (times(q, part),
                                               poly([(p, 0, 1)]))]
    else:
        part = poly([(1, 0, 1), (c, 0, 0)])
        var, other, slope, intercept = "y", "x", F(q, p), -c
        prompt = "x : %s = %s. Write y in terms of x." % (wrap(part),
                                                          colon(ratio))
        steps = ["x/%s = %d/%d." % (wrap(part), p, q),
                 "Cross-multiply: %s = %s." % (poly([(q, 1, 0)]),
                                               times(p, part))]

    result = "%s = %s" % (var, line(other, slope, intercept))
    steps.append(result + ".")
    return question(code, prompt, result,
                    {"task": "in_terms_of", "shape": shape,
                     "ratio": [p, q], "c": str(c), "slope": str(slope),
                     "intercept": str(intercept)},
                    working(*steps))


def linear_parts(code, first, second, x, style="plain"):
    """(a1x + b1) : (a2x + b2) = p : q; cross-multiply and solve."""
    a1, b1 = first
    a2, b2 = second
    x = F(x)
    u, v = a1 * x + b1, a2 * x + b2
    need(u > 0 and v > 0 and tuple(first) != tuple(second))
    p, q = lowest(u, v)
    need(max(p, q) <= LARGEST_PART and p != q and q * a1 != p * a2)

    left, right = poly(shift(a1, b1)), poly(shift(a2, b2))
    if style == "words":
        prompt = "The ratio %s : %s simplifies to %s. Find x." % (
            wrap(left), wrap(right), colon((p, q)))
    else:
        prompt = "%s : %s = %s. Find x." % (wrap(left), wrap(right),
                                            colon((p, q)))

    return question(
        code, prompt, "x = " + show(x),
        {"task": "linear_parts", "first": [a1, b1], "second": [a2, b2],
         "ratio": [p, q]},
        working(
            "Write as fractions: %s/%s = %d/%d." % (wrap(left), wrap(right),
                                                    p, q),
            "Cross-multiply: %s = %s." % (times(q, left), times(p, right)),
            "Expand: %s = %s." % (poly(shift(q * a1, q * b1)),
                                  poly(shift(p * a2, p * b2))),
            "Collect: %s = %s, so x = %s." % (
                poly([(q * a1 - p * a2, 1, 0)]), frac(p * b2 - q * b1),
                show(x)),
        ),
    )


def construct(code, ratio, top, bottom):
    """x = pk and y = qk turn any expressions into a new ratio."""
    p, q = ratio
    u, v = value(top, p, q), value(bottom, p, q)
    need(u > 0 and v > 0)
    answer = lowest(u, v)
    return question(
        code,
        "x : y = %s. Find %s : %s in its simplest form." % (
            colon(ratio), wrap(poly(top)), wrap(poly(bottom))),
        colon(answer),
        {"task": "construct", "ratio": [p, q], "top": terms_model(top),
         "bottom": terms_model(bottom)},
        working(
            "Let x = %dk and y = %dk." % (p, q),
            "%s = %sk and %s = %sk." % (poly(top), frac(u), poly(bottom),
                                        frac(v)),
            "%sk : %sk = %s." % (frac(u), frac(v), colon(answer)),
        ),
    )


def chain(code, multiple, ratio):
    """a = mb and b : c = r : s, so a : c = mr : s."""
    r, s = ratio
    answer = lowest(multiple * r, s)
    return question(
        code,
        "a = %db and b : c = %s. Find a : c." % (multiple, colon(ratio)),
        colon(answer),
        {"task": "chain", "multiple": multiple, "ratio": [r, s]},
        working(
            "Let b = %dk and c = %dk." % (r, s),
            "a = %db = %dk." % (multiple, multiple * r),
            "a : c = %dk : %dk = %s." % (multiple * r, s, colon(answer)),
        ),
    )


def evaluate(code, ratio, top, bottom, given="ratio"):
    """Substitute x = pk and y = qk; the k cancels."""
    p, q = ratio
    u, v = value(top, p, q), value(bottom, p, q)
    need(u != 0 and v != 0)
    mark = "k²" if degree(top) == 2 else "k"
    stem = ("x : y = %s" % colon(ratio) if given == "ratio"
            else "x/y = %s" % frac(F(p, q)))
    return question(
        code,
        "%s. Find the value of %s/%s." % (stem, wrap(poly(top)),
                                          wrap(poly(bottom))),
        frac(u / v),
        {"task": "evaluate", "ratio": [p, q], "top": terms_model(top),
         "bottom": terms_model(bottom)},
        working(
            "Let x = %dk and y = %dk." % (p, q),
            "%s = %s%s and %s = %s%s." % (poly(top), frac(u), mark,
                                          poly(bottom), frac(v), mark),
            "%s%s ÷ %s%s = %s." % (frac(u), mark, frac(v), mark,
                                   frac(u / v)),
        ),
    )


def hidden(code, left, right, t=1, kind="equation"):
    """c1x + d1y = t(c2x + d2y) hides a ratio x : y."""
    c1, d1 = left
    c2, d2 = right
    t = F(t)
    top, bottom = t.numerator, t.denominator
    a = bottom * c1 - top * c2
    b = top * d2 - bottom * d1
    need(a != 0 and b != 0 and (a > 0) == (b > 0))
    answer = lowest(abs(b), abs(a))
    need(max(answer) <= LARGEST_PART)
    if kind == "fraction":
        need(c2 * answer[0] + d2 * answer[1] != 0)

    L, R = poly(linear(c1, d1)), poly(linear(c2, d2))
    if kind == "equation":
        prompt = "%s = %s. Find the ratio x : y." % (L, R)
        steps = []
    else:
        prompt = "%s/%s = %s. Find the ratio x : y." % (wrap(L), wrap(R),
                                                        frac(t))
        steps = [
            "Cross-multiply: %s = %s." % (times(bottom, L), times(top, R)),
            "Expand: %s = %s." % (poly(linear(bottom * c1, bottom * d1)),
                                  poly(linear(top * c2, top * d2))),
        ]
    steps += [
        "Collect terms: %s = %s." % (poly([(a, 1, 0)]), poly([(b, 0, 1)])),
        "x/y = %s, so x : y = %s." % (frac(F(b, a)), colon(answer)),
    ]
    return question(
        code, prompt, "x : y = " + colon(answer),
        {"task": "hidden", "left": [c1, d1], "right": [c2, d2],
         "t": str(t), "kind": kind},
        working(*steps),
    )


def power_ratio(code, n, ratio):
    r, s = ratio
    mark = {2: "²", 3: "³"}[n]
    word = {2: "square", 3: "cube"}[n]
    return question(
        code,
        "x%s : y%s = %s, where x and y are positive. Find x : y." % (
            mark, mark, colon((r ** n, s ** n))),
        "x : y = " + colon(ratio),
        {"task": "power", "n": n, "given": [r ** n, s ** n]},
        working(
            "Take the %s root of each part." % word,
            "x : y = %s." % colon(ratio),
        ),
    )


def coefficient_ratio(code, a, b):
    """ax² = by², so x² : y² = b : a."""
    squares = lowest(b, a)
    r, s = isqrt(squares[0]), isqrt(squares[1])
    need(r * r == squares[0] and s * s == squares[1])
    return question(
        code,
        "%s = %s, where x and y are positive. Find x : y." % (
            poly([(a, 2, 0)]), poly([(b, 0, 2)])),
        "x : y = " + colon((r, s)),
        {"task": "coefficients", "pair": [a, b]},
        working(
            "x²/y² = %d/%d = %s." % (b, a, frac(F(b, a))),
            "Square root: x/y = %s." % frac(F(r, s)),
            "x : y = %s." % colon((r, s)),
        ),
    )


def factorised(code, excluded, kept):
    """(ax − by)(cx − dy) = 0 with ax ≠ by leaves cx = dy."""
    a, b = excluded
    c, d = kept
    need(a * d != b * c)
    expanded = [(a * c, 2, 0), (-(a * d + b * c), 1, 1), (b * d, 0, 2)]
    answer = lowest(d, c)
    first = poly([(a, 1, 0), (-b, 0, 1)])
    second = poly([(c, 1, 0), (-d, 0, 1)])
    return question(
        code,
        "%s = 0 and %s ≠ %s. Find x : y." % (
            poly(expanded), poly([(a, 1, 0)]), poly([(b, 0, 1)])),
        "x : y = " + colon(answer),
        {"task": "factorised", "excluded": [a, b], "kept": [c, d]},
        working(
            "Factorise: (%s)(%s) = 0." % (first, second),
            "%s ≠ %s, so %s = 0." % (poly([(a, 1, 0)]), poly([(b, 0, 1)]),
                                     second),
            "%s = %s, so x : y = %s." % (poly([(c, 1, 0)]),
                                         poly([(d, 0, 1)]), colon(answer)),
        ),
    )


def every(code, ratio, offset, bound, both):
    """(x + offset) : y = p : q in positive whole numbers under a bound."""
    p, q = ratio
    pairs = []
    k = 1
    while q * k < bound:
        x = p * k - offset
        if x >= 1 and (not both or x < bound):
            pairs.append((x, q * k))
        k += 1
    need(2 <= len(pairs) <= 6)

    if offset:
        left = poly(shift(1, offset))
        prompt = ("%s : y = %s. x and y are positive whole numbers and y "
                  "is less than %d. Find every possible pair (x, y)."
                  % (wrap(left), colon(ratio), bound))
        first = "%s = %dk and y = %dk." % (left, p, q)
    else:
        prompt = ("x : y = %s. x and y are positive whole numbers, both "
                  "less than %d. Find every possible pair (x, y)."
                  % (colon(ratio), bound))
        first = "x = %dk and y = %dk." % (p, q)

    listed = ", ".join("(%d, %d)" % pair for pair in pairs)
    return question(
        code, prompt, listed,
        {"task": "every", "ratio": [p, q], "offset": offset,
         "bound": bound, "both": both},
        working(
            first + " %s and %s have no common factor, so k is a whole "
            "number." % (p, q),
            "Try k = 1, 2, 3, ... while every condition holds.",
            listed + ".",
        ),
    )


def prove(code, ratio, top, bottom):
    """Show a stated ratio by substituting x = pk and y = qk."""
    p, q = ratio
    u, v = value(top, p, q), value(bottom, p, q)
    need(u > 0 and v > 0)
    claim = lowest(u, v)
    mark = "k²" if degree(top) == 2 else "k"
    shown = "%s : %s" % (wrap(poly(top)), wrap(poly(bottom)))
    proof = "x = %dk and y = %dk, so %s = %s%s : %s%s = %s." % (
        p, q, shown, frac(u), mark, frac(v), mark, colon(claim))
    return question(
        code,
        "x : y = %s. Show that %s = %s." % (colon(ratio), shown,
                                            colon(claim)),
        proof,
        {"task": "proof", "ratio": [p, q], "top": terms_model(top),
         "bottom": terms_model(bottom), "claim": list(claim)},
        working(
            "Let x = %dk and y = %dk." % (p, q),
            "%s = %s%s and %s = %s%s." % (poly(top), frac(u), mark,
                                          poly(bottom), frac(v), mark),
            "The %s cancels, leaving %s." % (mark, colon(claim)),
        ),
    )


# ---- Teaching stages -------------------------------------------------

def fraction_forms(rng):
    """6 : 8 to x/y, the same ratio as an equation, then back again."""
    if rng is None:
        shown, scale, equation, given = (3, 4), 2, (5, 2), (5, 6)
    else:
        shown, scale = coprime(rng), rng.choice((1, 2, 3, 4))
        equation, given = coprime(rng), coprime(rng)

    p, q = shown
    a, b = equation
    code = "algebraic.fraction_form"
    return [
        fraction_form(code,
                      "x : y = %s. Write x/y as a fraction in its simplest "
                      "form." % colon((p * scale, q * scale)),
                      (p * scale, q * scale), "fraction"),
        fraction_form(code,
                      "x : y = %s. Write an equation linking x and y with "
                      "no fractions." % colon(shown), shown, "equation"),
        fraction_form(code,
                      "%s = %s, where x and y are positive. Find x : y." % (
                          poly([(a, 1, 0)]), poly([(b, 0, 1)])),
                      equation, "from_equation"),
        fraction_form(code,
                      "x/y = %s. Write x : y, then an equation linking x "
                      "and y with no fractions." % frac(F(*given)),
                      given, "both"),
    ]


def terms_of(rng):
    """x in terms of y, y in terms of x, then shifted parts."""
    if rng is None:
        first, second, third = (3, 4), (1, 3), (2, 5)
        c2, c3 = 2, -1
    else:
        first, second, third = coprime(rng), coprime(rng), coprime(rng)
        c2 = rng.choice((-3, -2, -1, 1, 2, 3, 4, 5))
        c3 = rng.choice((-3, -2, -1, 1, 2, 3, 4, 5))

    code = "algebraic.in_terms_of"
    return [
        in_terms_of(code, "plain_x", first),
        in_terms_of(code, "plain_y", first),
        in_terms_of(code, "shifted_x", second, c2),
        in_terms_of(code, "shifted_y", third, c3),
    ]


def expressions(rng):
    """Cross-multiply ratios of linear expressions."""
    if rng is None:
        cases = [((1, 3), (2, 0), 9, "plain"),
                 ((2, -1), (1, 4), F(16, 5), "plain"),
                 ((1, 0), (1, 6), 4, "plain"),
                 ((1, 1), (3, -2), 4, "words")]
    else:
        cases = []
        for index in range(4):
            first, second, x = linear_case(rng, half=index == 1)
            cases.append((first, second, x,
                          "words" if index == 3 else "plain"))

    code = "algebraic.linear_parts"
    return [linear_parts(code, first, second, x, style)
            for first, second, x, style in cases]


def linear_case(rng, half=False):
    """Choose p : q, k and x first; the constants follow exactly."""
    for _ in range(400):
        p, q = coprime(rng, 1, 9)
        k = rng.randint(1, 4)
        if half:
            x = F(rng.randrange(5, 31, 2), 2)
            a1, a2 = rng.choice((2, 4)), rng.choice((2, 4))
        else:
            x = F(rng.randint(2, 12))
            a1, a2 = rng.randint(1, 3), rng.randint(1, 4)
        b1, b2 = p * k - a1 * x, q * k - a2 * x
        if (abs(b1) <= 9 and abs(b2) <= 9 and q * a1 != p * a2
                and (a1, b1) != (a2, b2)):
            return (a1, int(b1)), (a2, int(b2)), x
    raise ValueError("No linear-parts case")


def constructing(rng):
    """Build new ratios from x = pk and y = qk; then a chain."""
    if rng is None:
        shared, third, multiple, chained = (3, 4), (5, 2), 3, (2, 5)
        first = (linear(1, 1), linear(0, 1))
        second = (linear(2, 1), linear(0, 3))
        last = (linear(1, -1), linear(1, 1))
    else:
        shared = coprime(rng)
        first = rng.choice(((linear(1, 1), linear(0, 1)),
                            (linear(1, 1), linear(1, 0)),
                            (linear(1, 0), linear(1, 1))))
        bottom = (rng.randint(0, 3), rng.randint(0, 3))
        need(bottom != (0, 0))
        second = (linear(rng.randint(1, 3), rng.randint(1, 3)),
                  linear(*bottom))
        third = tuple(sorted(coprime(rng), reverse=True))
        last = (linear(rng.randint(1, 2), -rng.randint(1, 2)),
                linear(1, rng.randint(1, 2)))
        multiple, chained = rng.randint(2, 5), coprime(rng)

    code = "algebraic.construct"
    return [
        construct(code, shared, *first),
        construct(code, shared, *second),
        construct(code, third, *last),
        chain(code, multiple, chained),
    ]


def evaluating(rng):
    """Linear fractions first, then a quadratic one."""
    if rng is None:
        cases = [((3, 4), linear(2, 1), linear(1, 3), "ratio"),
                 ((2, 5), linear(3, 1), linear(1, 1), "fraction"),
                 ((4, 1), linear(1, -1), linear(1, 2), "ratio"),
                 ((2, 5),) + QUADRATICS[0] + ("ratio",)]
    else:
        def random_linear():
            return linear(rng.randint(1, 4), rng.randint(1, 4))
        cases = [
            (coprime(rng), random_linear(), random_linear(), "ratio"),
            (coprime(rng), random_linear(), random_linear(), "fraction"),
            (tuple(sorted(coprime(rng), reverse=True)),
             linear(rng.randint(1, 3), -1), random_linear(), "ratio"),
            (coprime(rng),) + rng.choice(QUADRATICS) + ("ratio",),
        ]

    code = "algebraic.evaluate_fraction"
    return [evaluate(code, ratio, top, bottom, given)
            for ratio, top, bottom, given in cases]


def hiding(rng):
    """Collect terms in an equation, then cross-multiply a fraction."""
    if rng is None:
        cases = [((3, -2), (1, 1), 1, "equation"),
                 ((5, 1), (2, 7), 1, "equation"),
                 ((1, 1), (1, -1), 4, "fraction"),
                 ((2, 1), (1, 2), F(4, 5), "fraction")]
    else:
        cases = []
        for _ in range(2):
            c1, d1 = rng.randint(2, 7), rng.randint(-4, 4)
            c2, d2 = rng.randint(1, c1 - 1), d1 + rng.randint(1, 6)
            cases.append(((c1, d1), (c2, d2), 1, "equation"))
        cases.append((rng.choice(((1, 1), (2, 1), (1, 2), (3, 1))),
                      (1, -1), rng.randint(2, 7), "fraction"))
        cases.append(((rng.randint(1, 3), rng.randint(1, 3)),
                      (rng.randint(1, 3), rng.randint(1, 3)),
                      F(*coprime(rng, 1, 6)), "fraction"))

    code = "algebraic.hidden_ratio"
    return [hidden(code, left, right, t, kind)
            for left, right, t, kind in cases]


def nonlinear(rng):
    """Squares, cubes, coefficients, then a quadratic to factorise."""
    if rng is None:
        squares, cubes = (3, 4), (2, 5)
        coefficients = (4, 9)
        excluded, kept = (1, 2), (1, 3)
    else:
        squares, cubes = coprime(rng), coprime(rng, 1, 5)
        r, s = coprime(rng, 1, 7)
        multiple = rng.randint(1, 3)
        coefficients = (multiple * s * s, multiple * r * r)
        excluded, kept = coprime(rng, 1, 3), coprime(rng, 1, 3)

    code = "algebraic.nonlinear"
    return [
        power_ratio(code, 2, squares),
        power_ratio(code, 3, cubes),
        coefficient_ratio(code, *coefficients),
        factorised(code, excluded, kept),
    ]


def solutions_proofs(rng):
    """List every whole-number pair, then prove two ratio results."""
    if rng is None:
        listing = ((3, 5), 0, 20, True)
        shifted = ((2, 3), 1, 15, False)
        linear_proof = ((3, 4), linear(2, 1), linear(1, 2))
        square_proof = ((2, 5),) + QUADRATIC_PROOFS[0]
    else:
        ratio = coprime(rng, 1, 7)
        count, largest = rng.randint(2, 5), max(ratio)
        listing = (ratio, 0, largest * count + rng.randint(1, largest), True)
        ratio = coprime(rng, 1, 6)
        shifted = (ratio, rng.randint(1, 4),
                   ratio[1] * rng.randint(3, 6) + rng.randint(1, ratio[1]),
                   False)
        linear_proof = (coprime(rng),
                        linear(rng.randint(1, 3), rng.randint(1, 3)),
                        linear(rng.randint(1, 3), rng.randint(1, 3)))
        square_proof = (coprime(rng),) + rng.choice(QUADRATIC_PROOFS)

    return [
        every("algebraic.all_solutions", *listing),
        every("algebraic.all_solutions", *shifted),
        prove("algebraic.proof", *linear_proof),
        prove("algebraic.proof", *square_proof),
    ]


# ---- Public teaching stages -----------------------------------------

BUILDERS = (
    fraction_forms,
    terms_of,
    expressions,
    constructing,
    evaluating,
    hiding,
    nonlinear,
    solutions_proofs,
)


signature = ladder_kit.signature


def sections(seed):
    yield from ladder_kit.vary(
        "ratio.algebraic", BUILDERS, ratio_plan.STAGES, seed,
        ratio_plan.expected_form, first_stage=FIRST_STAGE, attempts=80)