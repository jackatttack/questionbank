"""Algebraic fractions v1 (Higher): simplifying, then the four operations.

Role: generate · Part of: questionbank/algebraic_fractions · Pure

Each block opens with the same steps on ordinary fractions (teacher,
17 Dec): 15/35 and (3 × 8)/(3 × 8 + 3 × 2) before 3x/(3x + 6), and
2/3 + 1/4 before 3/(x + 1) + 2/(x + 4).

Every expression is built from exact integer polynomials: a question's
top and bottom are products of linear factors, so an answer is found by
cancelling factors (Rational below), never by floating arithmetic.
Each stage builder takes rng (None gives the authored Set A) and returns
four questions. tests/smoke_algebraic_fractions.py re-checks every
displayed question and answer with SymPy, so prompt and answer must agree.

Notation is the plain text the Substitution paper prints: 3x, x², and
bracketed fractions such as (x² + 5x + 6)/(x + 2). Powers stay at ⁴ or
below, because the paper's converter stops there.
"""

from fractions import Fraction as F
from math import gcd, isqrt, lcm

from . import algebraic_fractions_plan as plan
from . import ladder_kit
from .expanding_questions import maths, words


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION


# ---- Settings (editable) ---------------------------------------------

ROOTS = tuple(r for r in range(-7, 8) if r)        # r in the factor x + r
NAMES = ("Sam", "Alex", "Bea", "Kai", "Priya", "Ali")


# ---- Small helpers ------------------------------------------------------

X = (1, 0)                                         # the factor x
POWERS = {2: "²", 3: "³", 4: "⁴"}


def need(condition):
    if not condition:
        raise ValueError("Variant rejected")


def teaching(*lines):
    """Alternate words and maths: an instruction, then the line it gives."""
    return [words(line) if index % 2 == 0 else maths(line)
            for index, line in enumerate(lines)]


def and_list(parts):
    parts = list(parts)
    if len(parts) == 1:
        return parts[0]
    return ", ".join(parts[:-1]) + " and " + parts[-1]


def coprime(rng, low, high):
    """Two different whole numbers p < q with no common factor."""
    pairs = [(p, q) for p in range(low, high + 1)
             for q in range(p + 1, high + 1) if gcd(p, q) == 1]
    return rng.choice(pairs)


def proper(rng, denominator):
    """A proper fraction already in its simplest form."""
    return F(rng.choice([n for n in range(1, denominator)
                         if gcd(n, denominator) == 1]), denominator)


def lin(r, a=1):
    """The factor ax + r, as coefficients (a, r)."""
    return (a, r)


# ---- Integer polynomials (coefficients, highest power first) -----------

def trim(p):
    p = list(p)
    while len(p) > 1 and p[0] == 0:
        p.pop(0)
    return tuple(p)


def times(*polys):
    result = (1,)
    for p in polys:
        out = [0] * (len(result) + len(p) - 1)
        for i, a in enumerate(result):
            for j, b in enumerate(p):
                out[i + j] += a * b
        result = tuple(out)
    return trim(result)


def plus(p, q, sign=1):
    size = max(len(p), len(q))
    p = (0,) * (size - len(p)) + tuple(p)
    q = (0,) * (size - len(q)) + tuple(q)
    return trim(a + sign * b for a, b in zip(p, q))


def primitive(f):
    """(content, f / content) with coprime coefficients, leading one positive."""
    content = 0
    for c in f:
        content = gcd(content, c)
    if f[0] < 0:
        content = -content
    return content, tuple(c // content for c in f)


def normalised(constant, factors):
    """Pull every factor's content and sign into the constant."""
    constant = F(constant)
    out = []
    for f in factors:
        c, g = primitive(trim(f))
        constant *= c
        if len(g) > 1:
            out.append(g)
    return constant, out


def factorise(p):
    """(constant, factors) for an integer polynomial of degree 2 or less.

    A quadratic with rational roots splits into two linear factors; one
    without stays whole.
    """
    c, q = primitive(trim(p))
    if len(q) == 1:
        return F(c), []
    if len(q) == 3:
        a, b, k = q
        disc = b * b - 4 * a * k
        root = isqrt(disc) if disc >= 0 else -1
        if root >= 0 and root * root == disc:
            _, first = primitive((2 * a, b - root))
            _, second = primitive((2 * a, b + root))
            if times(first, second) != q:
                raise ArithmeticError("Factorisation failed for %r" % (q,))
            return F(c), [first, second]
    return F(c), [q]


# ---- Text ---------------------------------------------------------------

def poly(p, rising=False):
    """(1, 5, 6) is x² + 5x + 6; rising=True writes (-1, 3) as 3 - x."""
    p = trim(p)
    degree = len(p) - 1
    terms = []
    for index, c in enumerate(p):
        power = degree - index
        if c == 0:
            continue
        if power == 0:
            body = str(abs(c))
        else:
            body = ("" if abs(c) == 1 else str(abs(c))) + "x" + POWERS.get(power, "")
        terms.append((c < 0, body))
    if not terms:
        return "0"
    if rising:
        terms.reverse()
    negative, body = terms[0]
    out = ("-" if negative else "") + body
    for negative, body in terms[1:]:
        out += (" - " if negative else " + ") + body
    return out


def factor_text(f):
    if f == X:
        return "x"
    return "(" + poly(f, rising=f[0] < 0) + ")"


def product_text(constant, factors):
    """3(x + 1), x(x - 2), (x + 1)², -(x + 3); a lone bracket loses its brackets."""
    constant = int(constant)
    counts = {}
    for f in factors:
        counts[f] = counts.get(f, 0) + 1
    ordered = sorted(counts, key=lambda f: f != X)
    if not ordered:
        return str(constant)
    only = ordered[0]
    if (len(ordered) == 1 and counts[only] == 1 and only != X
            and abs(constant) == 1):
        inner = poly(only, rising=only[0] < 0)
        return inner if constant == 1 else "-(" + inner + ")"
    body = "".join(factor_text(f) + POWERS.get(counts[f], "") for f in ordered)
    prefix = "" if constant == 1 else "-" if constant == -1 else str(constant)
    return prefix + body


def wrap(text):
    """Bracket anything bigger than one number or one letter."""
    if text.isdigit() or (len(text) == 1 and text.isalpha()):
        return text
    return "(" + text + ")"


def over(top, bottom):
    if bottom == "1":
        return top
    return wrap(top) + "/" + wrap(bottom)


def shown(constant, factors, expand=True, rising=False):
    """constant × factors, multiplied out (expand) or factorised."""
    if expand:
        return poly(times((constant,), *factors), rising)
    return product_text(constant, factors)


def mono(coefficient, x=0, y=0):
    """mono(10, 2, 1) is 10x²y."""
    letters = (("x" + POWERS.get(x, "")) if x else "") + (("y" + POWERS.get(y, "")) if y else "")
    if not letters:
        return str(coefficient)
    return ("" if coefficient == 1 else str(coefficient)) + letters


# ---- Exact algebraic fractions -----------------------------------------

class Rational:
    """constant × (top factors) / (bottom factors), factors primitive."""

    def __init__(self, constant, top=(), bottom=()):
        constant, self.top = normalised(constant, top)
        under, self.bottom = normalised(1, bottom)
        need(under != 0)
        self.constant = constant / under

    def cancelled(self):
        top, bottom = list(self.top), []
        for f in self.bottom:
            if f in top:
                top.remove(f)
            else:
                bottom.append(f)
        return Rational(self.constant, top, bottom)

    def text(self, expand_top=False):
        n, d = self.constant.numerator, self.constant.denominator
        if d == 1 and not self.bottom:
            if expand_top:
                return poly(times((n,), *self.top))
            return product_text(n, self.top)
        if expand_top:
            top = poly(times((abs(n),), *self.top))
        else:
            top = product_text(abs(n), self.top)
        return ("-" if n < 0 else "") + over(top, product_text(d, self.bottom))


# ---- Question shape -------------------------------------------------------

def item(code, prompt, answer, model, steps, solution=None):
    q = {
        "form": plan.form_id(code),
        "version": VERSION,
        "expression": model["given"],
        "prompt": list(prompt),
        "result": answer,
        "rational_model": dict(model, answer=answer),
        "teaching_steps": steps,
    }
    if solution is not None:
        q["solution"] = [answer, solution]
    return q


# ---- Simplifying ------------------------------------------------------------

def common_number(code, k, p, q, ask):
    """(k p)/(k q) with p, q coprime: the common factor is exactly k."""
    given = "%d/%d" % (k * p, k * q)
    answer = str(F(p, q))
    steps = teaching("Write the top and the bottom with the common factor %d." % k,
                     "(%d × %d)/(%d × %d)" % (k, p, k, q),
                     "Cancel the common factor %d." % k, answer)
    return item(code, [ask, given], answer, {"task": "simplify", "given": given},
                steps)


def number_bottom(code, k, a, b):
    """(k × a)/(k × a + k × b): the numerical twin of 3x/(3x + 6)."""
    given = "(%d × %d)/(%d × %d + %d × %d)" % (k, a, k, a, k, b)
    answer = str(F(a, a + b))
    steps = teaching("Take the common factor %d out of the bottom." % k,
                     "(%d × %d)/(%d(%d + %d))" % (k, a, k, a, b),
                     "Cancel the common factor %d." % k,
                     "%d/(%d + %d)" % (a, a, b),
                     "Work out the bottom and simplify.", answer)
    return item(code, ["Simplify fully. Take the common factor out of the "
                       "bottom first.", given],
                answer, {"task": "simplify", "given": given}, steps)


def number_error(code, name, c, a, b):
    """(c + a)/(c + b) is not a/b: the added c is not a factor."""
    given = "(%d + %d)/(%d + %d)" % (c, a, c, b)
    claim = str(F(a, b))
    answer = str(F(c + a, c + b))
    need(F(c + a, c + b) != F(a, b))
    reason = ("%d is added, not multiplied, so it is not a factor of the top "
              "or the bottom. Only common factors cancel." % c)
    return item(code, ["%s crosses out the %ds and writes" % (name, c),
                       "%s = %s" % (given, claim),
                       "Work out the true value of the fraction. Explain "
                       "%s's mistake." % name],
                answer, {"task": "number_error", "given": given, "claim": claim},
                [words(reason)], solution=reason)


def monomial(code, top, bottom):
    """top, bottom: (coefficient, power of x, power of y)."""
    given = over(mono(*top), mono(*bottom))
    k = F(top[0], bottom[0])
    dx, dy = top[1] - bottom[1], top[2] - bottom[2]
    answer = over(mono(k.numerator, max(dx, 0), max(dy, 0)),
                  mono(k.denominator, max(-dx, 0), max(-dy, 0)))
    need(answer != given)
    steps = teaching("Divide the numbers by %d and cancel the common letters."
                     % gcd(top[0], bottom[0]), answer)
    return item(code, [given], answer, {"task": "simplify", "given": given}, steps)


def simplify(code, top, bottom, expand=(True, True), rising=(False, False)):
    """top, bottom: (constant, factors). expand multiplies that part out."""
    given = over(shown(top[0], top[1], expand[0], rising[0]),
                 shown(bottom[0], bottom[1], expand[1], rising[1]))
    answer = Rational(F(top[0], bottom[0]), top[1], bottom[1]).cancelled().text()
    need(answer != given)
    steps = teaching("Factorise the top and the bottom.",
                     over(product_text(top[0], top[1]),
                          product_text(bottom[0], bottom[1])),
                     "Cancel the common factors.", answer)
    return item(code, [given], answer, {"task": "simplify", "given": given}, steps)


def excluded(code, top, bottom, ask):
    """Values making the original bottom zero, then the simplified fraction."""
    given = over(shown(*top), shown(*bottom))
    values = []
    for f in bottom[1]:
        value = F(-f[1], f[0])
        if value not in values:
            values.append(value)
    answer = Rational(F(top[0], bottom[0]), top[1], bottom[1]).cancelled().text()
    said = and_list("x = %s" % v for v in values)
    one = len(values) == 1
    reason = "%s %s the bottom zero, so %s cannot be used." % (
        said, "makes" if one else "make", "it" if one else "they")
    steps = [words(reason)] + teaching(
        "Factorise, then cancel the common factor.", answer)
    return item(code, [given, ask], answer,
                {"task": "excluded", "given": given,
                 "excluded": [str(v) for v in values]},
                steps, solution=reason)


def sum_cancel(code, name, a, b):
    """(x + a)/(x + b) = a/b, crossing out the x: wrong."""
    given = "(x + %d)/(x + %d)" % (a, b)
    claim = str(F(a, b))
    check = F(1 + a, 1 + b)
    need(check != F(a, b))
    reason = ("x is added, not multiplied, so it is not a common factor of the "
              "top and the bottom. When x = 1 the fraction is %s, not %s."
              % (check, claim))
    return item(code, ["%s writes" % name, "%s = %s" % (given, claim),
                       "Explain %s's mistake. Check by putting x = 1 into both "
                       "sides." % name],
                "The fraction does not simplify.",
                {"task": "error", "given": given, "claim": claim,
                 "check": str(check)},
                [words(reason)], solution=reason)


def wrong_factor(code, name, n):
    """(x² - n²)/(x - n) = x - n, treating x² - n² as (x - n)²: wrong."""
    top, bottom = poly((1, 0, -n * n)), poly((1, -n))
    given = over(top, bottom)
    claim, answer = poly((1, -n)), poly((1, n))
    reason = ("%s = (x - %d)(x + %d), not (x - %d)². Cancelling (x - %d) "
              "leaves %s." % (top, n, n, n, n, answer))
    return item(code, ["%s writes" % name, "%s = %s" % (given, claim),
                       "Explain %s's mistake. Then write the correct answer."
                       % name],
                answer, {"task": "error", "given": given, "claim": claim,
                         "correct": True},
                [words(reason)], solution=reason)


# ---- The four operations ------------------------------------------------------

def number_operation(code, first, symbol, second):
    given = "%s %s %s" % (first, symbol, second)
    if symbol in "+-":
        under = lcm(first.denominator, second.denominator)
        value = first + second if symbol == "+" else first - second
        scaled = "%d/%d %s %d/%d" % (
            first.numerator * under // first.denominator, under, symbol,
            second.numerator * under // second.denominator, under)
        steps = teaching("Use the common denominator %d." % under, scaled,
                         "Combine the tops, then simplify.", str(value))
    elif symbol == "×":
        value = first * second
        steps = teaching("Multiply the tops and multiply the bottoms.",
                         "%d/%d" % (first.numerator * second.numerator,
                                    first.denominator * second.denominator),
                         "Simplify.", str(value))
    else:
        value = first / second
        steps = teaching("Flip the second fraction and multiply.",
                         "%s × %d/%d" % (first, second.denominator,
                                         second.numerator),
                         "Simplify.", str(value))
    return item(code, [given], str(value), {"task": "simplify", "given": given},
                steps)


def over_linear(m, r):
    """m/(x + r) as a piece: (top polynomial, (constant, factors))."""
    return ((m,), (1, [lin(r)]))


def piece_text(piece, expand=False):
    top, (constant, factors) = piece
    return over(poly(top), shown(constant, factors, expand))


def combine(code, first, second, sign, expand=(False, False)):
    """first ± second over the simplest common denominator, simplified."""
    given = "%s %s %s" % (piece_text(first, expand[0]),
                          "+" if sign > 0 else "-",
                          piece_text(second, expand[1]))
    (c1, b1), (c2, b2) = normalised(*first[1]), normalised(*second[1])
    need(c1 > 0 and c2 > 0)
    under = lcm(int(c1), int(c2))
    common = list(b1)
    for f in b2:
        if common.count(f) < b2.count(f):
            common.append(f)

    def lifted(top, constant, bottom):
        missing = list(common)
        for f in bottom:
            missing.remove(f)
        return times(top, (under // int(constant),), *missing)

    top = plus(lifted(first[0], c1, b1), lifted(second[0], c2, b2), sign)
    need(top != (0,))
    k, factors = factorise(top)
    answer = Rational(k / under, factors, common).cancelled().text(expand_top=True)
    denominator = product_text(under, common)
    steps = teaching("Write both fractions over the common denominator %s."
                     % denominator,
                     over(poly(top), denominator),
                     "Simplify fully.", answer)
    return item(code, [given], answer, {"task": "simplify", "given": given}, steps)


def fraction_text(fraction):
    (tc, tf), (bc, bf) = fraction
    return over(shown(tc, tf), shown(bc, bf))


def product(code, first, second, divide=False):
    """Multiply (or divide by) a fraction; each is (top, bottom) parts."""
    given = "%s %s %s" % (fraction_text(first), "÷" if divide else "×",
                          fraction_text(second))
    other = (second[1], second[0]) if divide else second
    (t1, b1), (t2, b2) = first, other
    whole = Rational(F(t1[0] * t2[0], b1[0] * b2[0]),
                     list(t1[1]) + list(t2[1]), list(b1[1]) + list(b2[1]))
    answer = whole.cancelled().text()
    steps = []
    if divide:
        steps += teaching("Flip the second fraction and multiply.",
                          "%s × %s" % (fraction_text(first), fraction_text(other)))
    steps += teaching("Factorise, then cancel common factors.", answer)
    return item(code, [given], answer, {"task": "simplify", "given": given}, steps)


def sum_then_divide(code, k, m):
    """(1/x + 1/k) ÷ (x + k)/(mx) = m/k."""
    inner = "(x + %d)/(%dx)" % (k, k)
    given = "(1/x + 1/%d) ÷ (x + %d)/(%dx)" % (k, k, m)
    answer = str(F(m, k))
    steps = teaching("Add the fractions in the bracket.", inner,
                     "Flip the second fraction and multiply.",
                     "%s × (%dx)/(x + %d)" % (inner, m, k),
                     "Cancel the common factors.", answer)
    return item(code, ["Simplify fully.", given], answer,
                {"task": "simplify", "given": given}, steps)


def difference_then_multiply(code, a, b, p):
    """(a/(x - p) - b/(x + p)) × (x² - p²)/((a - b)x + (a + b)p) = 1."""
    top = poly((a - b, (a + b) * p))
    given = "(%d/(x - %d) - %d/(x + %d)) × (x² - %d)/(%s)" % (
        a, p, b, p, p * p, top)
    steps = teaching("Write the bracket as one fraction.",
                     "(%s)/((x - %d)(x + %d))" % (top, p, p),
                     "Multiply. Every factor cancels.", "1")
    return item(code, ["Simplify fully.", given], "1",
                {"task": "simplify", "given": given}, steps)


def show_difference(code, p, a=1):
    """a/(x - p) - a/(x + p) = 2ap/(x² - p²)."""
    statement = "%d/(x - %d) - %d/(x + %d) = %s" % (
        a, p, a, p, over(str(2 * a * p), poly((1, 0, -p * p))))
    reason = ("Over the common denominator (x - %d)(x + %d), the top is "
              "%s - %s = %d." % (
                  p, p, "(x + %d)" % p if a == 1 else "%d(x + %d)" % (a, p),
                  "(x - %d)" % p if a == 1 else "%d(x - %d)" % (a, p),
                  2 * a * p))
    return item(code, ["Show that", statement], statement,
                {"task": "show", "given": statement},
                [words(reason)], solution=reason)


def show_quotient(code, n, k):
    """(x² - n²)/(x² + nx) ÷ (x - n)/(kx) = k."""
    statement = "%s ÷ %s = %d" % (
        over(poly((1, 0, -n * n)), poly((1, n, 0))),
        over(poly((1, -n)), "%dx" % k), k)
    reason = ("Factorise: the first fraction is (x - %d)(x + %d)/(x(x + %d)) = "
              "(x - %d)/x. Flip the second and multiply: the (x - %d) and the "
              "x cancel, leaving %d." % (n, n, n, n, n, k))
    return item(code, ["Show that", statement], statement,
                {"task": "show", "given": statement},
                [words(reason)], solution=reason)


# ---- Public teaching stages ---------------------------------------------------

def numbers_first(rng):
    code = "simplify.number_first"
    if rng is None:
        first, second, third, fourth = (5, 3, 7), (14, 3, 4), (3, 8, 2), ("Sam", 6, 3, 5)
    else:
        first = (rng.randint(2, 9),) + coprime(rng, 2, 9)
        second = (rng.choice((6, 8, 9, 12, 14, 15)),) + coprime(rng, 2, 7)
        a, b = rng.sample(range(1, 10), 2)
        third = (rng.randint(2, 6), a, b)
        a, b = rng.sample(range(1, 10), 2)
        fourth = (rng.choice(NAMES), rng.randint(2, 9), a, b)
    return [
        common_number(code, *first, ask="Write this fraction in its simplest form."),
        common_number(code, *second, ask="Simplify fully. Use the highest common "
                                         "factor of the top and the bottom."),
        number_bottom(code, *third),
        number_error(code, *fourth),
    ]


def monomials(rng):
    code = "simplify.monomial"
    if rng is None:
        cases = [((6, 1, 0), (9, 0, 0)), ((10, 2, 0), (4, 1, 0)),
                 ((10, 2, 1), (15, 1, 2)), ((12, 2, 0), (8, 4, 0))]
    else:
        def coefficients():
            p, q = coprime(rng, 1, 7)
            if rng.random() < 0.5:
                p, q = q, p
            g = rng.randint(2, 5)
            return g * p, g * q

        a, b = coefficients()
        need(b // gcd(a, b) > 1)
        first = ((a, 1, 0), (b, 0, 0))
        a, b = coefficients()
        second = ((a, 2, 0), (b, 1, 0))
        a, b = coefficients()
        third = ((a, 2, 1), (b, 1, 2))
        s = rng.randint(1, 2)
        t = rng.randint(s + 1, 4)
        a, b = coefficients()
        fourth = ((a, s, 0), (b, t, 0))
        cases = [first, second, third, fourth]
    return [monomial(code, *case) for case in cases]


def linear_factor(rng):
    code = "simplify.linear"
    if rng is None:
        k1, r1, k2, r2, p, q, r3, k4, r4 = 3, 2, 4, 2, 5, 2, -2, 2, 3
    else:
        k1, k2, k4 = rng.randint(2, 7), rng.randint(2, 7), rng.randint(2, 6)
        r1, r2, r3, r4 = rng.sample(ROOTS, 4)
        p, q = coprime(rng, 2, 7)
        if rng.random() < 0.5:
            p, q = q, p
    return [simplify(code, (k1, [lin(r1)]), (k1, [])),
            simplify(code, (k2, [lin(r2)]), (1, [lin(r2)])),
            simplify(code, (p, [lin(r3)]), (q, [lin(r3)])),
            simplify(code, (1, [X, lin(r4)]), (k4, [lin(r4)]))]


def quadratics(rng):
    code = "simplify.quadratic"
    if rng is None:
        a1, b1, a2, b2, a3, b3, c3, a4, b4, k4 = 2, 3, 3, 4, 4, -2, 3, 3, -4, 2
    else:
        a1, b1 = rng.sample(ROOTS, 2)
        a2, b2 = rng.sample(ROOTS, 2)
        a3, b3, c3 = rng.sample(ROOTS, 3)
        a4, b4 = rng.sample(ROOTS, 2)
        k4 = rng.randint(2, 5)
        need(a1 + b1 != 0 and a2 + b2 != 0 and a3 + b3 != 0
             and a3 + c3 != 0 and a4 + b4 != 0)
    return [simplify(code, (1, [lin(a1), lin(b1)]), (1, [lin(a1)])),
            simplify(code, (1, [lin(a2)]), (1, [lin(a2), lin(b2)])),
            simplify(code, (1, [lin(a3), lin(b3)]), (1, [lin(a3), lin(c3)])),
            simplify(code, (1, [lin(a4), lin(b4)]), (k4, [lin(a4)]))]


def squares(rng):
    code = "simplify.squares"
    if rng is None:
        n1, n2, n3, m3, k4, n4, m4 = 3, 5, 4, -2, 2, 3, -2
    else:
        n1, n2 = rng.sample(range(2, 10), 2)
        n3 = rng.randint(2, 9)
        m3 = rng.choice([m for m in ROOTS if abs(m) != n3])
        n4 = rng.randint(2, 6)
        m4 = rng.choice([m for m in ROOTS if abs(m) != n4])
        k4 = rng.randint(2, 5)

    def pair(n):
        return [lin(-n), lin(n)]

    return [simplify(code, (1, pair(n1)), (1, [lin(n1)])),
            simplify(code, (1, [lin(-n2)]), (1, pair(n2))),
            simplify(code, (1, pair(n3)), (1, [lin(n3), lin(m3)])),
            simplify(code, (k4, pair(n4)), (1, [lin(n4), lin(m4)]))]


def opposites(rng):
    code = "simplify.opposite"
    if rng is None:
        n1, n2, n3, n4, k4 = 2, 3, 5, 4, 2
    else:
        n1, n2, n3 = rng.sample(range(1, 10), 3)
        n4, k4 = rng.randint(1, 9), rng.randint(2, 5)

    def back(n):
        return (-1, n)                             # n - x

    return [simplify(code, (1, [back(n1)]), (1, [lin(-n1)]), rising=(True, False)),
            simplify(code, (1, [lin(-n2), lin(n2)]), (1, [back(n2)]),
                     rising=(False, True)),
            simplify(code, (1, [back(n3)]), (1, [lin(-n3), lin(n3)]),
                     rising=(True, False)),
            simplify(code, (1, [X, lin(-n4)]), (k4, [back(n4)]),
                     rising=(False, True))]


def leading(rng):
    """A factor ax + b with a > 1 and no common factor."""
    a = rng.randint(2, 3)
    return (a, rng.choice([b for b in ROOTS if gcd(a, b) == 1]))


def non_monic(rng):
    code = "simplify.non_monic"
    if rng is None:
        f1, c1, f2, c2, f3, n3, f4, g4 = (2, 1), 3, (2, -1), 3, (3, 1), 2, (2, -1), (3, 2)
    else:
        f1, c1 = leading(rng), rng.choice(ROOTS)
        f2, c2 = leading(rng), rng.choice(ROOTS)
        f3, n3 = leading(rng), rng.randint(1, 7)
        f4, g4 = leading(rng), leading(rng)
        need(f4 != g4)
    return [simplify(code, (1, [f1, lin(c1)]), (1, [lin(c1)])),
            simplify(code, (1, [f2, lin(c2)]), (1, [f2, (f2[0], -f2[1])])),
            simplify(code, (1, [f3, lin(-n3)]), (1, [lin(-n3), lin(n3)])),
            simplify(code, (1, [f4, g4]), (1, [f4, f4]))]


def checks(rng):
    if rng is None:
        a1, n2, first, a3, b3, second, n4 = 3, 2, "Alex", 6, 2, "Bea", 3
    else:
        a1, n2 = rng.choice(ROOTS), rng.randint(1, 7)
        first, second = rng.sample(NAMES, 2)
        b3 = rng.randint(2, 5)
        a3 = b3 * rng.randint(2, 4)
        n4 = rng.randint(2, 9)
    return [
        excluded("simplify.excluded", (1, [X, lin(a1)]), (1, [lin(a1)]),
                 "Write down the value of x that cannot be used. Then simplify "
                 "the fraction fully."),
        excluded("simplify.excluded", (1, [lin(-n2), lin(n2)]), (1, [X, lin(n2)]),
                 "Write down the two values of x that cannot be used. Then "
                 "simplify the fraction fully."),
        sum_cancel("simplify.error", first, a3, b3),
        wrong_factor("simplify.error", second, n4),
    ]


def numbers_operations(rng):
    code = "ops.number_first"
    if rng is None:
        cases = [(F(2, 3), "+", F(1, 4)), (F(5, 6), "-", F(1, 4)),
                 (F(2, 3), "×", F(9, 10)), (F(4, 9), "÷", F(2, 3))]
    else:
        d1, d2 = coprime(rng, 2, 9)
        first = (proper(rng, d1), "+", proper(rng, d2))
        d1, d2 = rng.choice(((6, 4), (6, 9), (4, 10), (8, 6), (10, 4), (9, 6),
                             (12, 8)))
        a, b = proper(rng, d1), proper(rng, d2)
        need(a > b)
        second = (a, "-", b)
        a, b = proper(rng, rng.randint(3, 10)), proper(rng, rng.randint(3, 10))
        need(gcd(a.numerator, b.denominator) > 1 or gcd(b.numerator, a.denominator) > 1)
        third = (a, "×", b)
        a, b = proper(rng, rng.randint(3, 10)), proper(rng, rng.randint(3, 10))
        need(a != b)
        cases = [first, second, third, (a, "÷", b)]
    return [number_operation(code, *case) for case in cases]


def like_denominators(rng):
    if rng is None:
        a, b, c, k = 4, 2, -1, 5
        p, q, r, s = 2, 1, -2, 3
        u, v = 3, 4
        e, f, g, h = 1, 2, -3, 5
    else:
        a, c = rng.choice(ROOTS), rng.choice(ROOTS)
        b, k = rng.randint(2, 4), rng.randint(2, 9)
        p, s = rng.randint(2, 5), rng.randint(2, 9)
        q, r = rng.sample(ROOTS, 2)
        u, v = rng.sample(range(2, 10), 2)
        e, g = rng.sample(ROOTS, 2)
        f, h = rng.sample(range(2, 8), 2)
    return [combine("ops.same_denominator", ((1, a), (k, [])), ((b, c), (k, [])), +1),
            combine("ops.same_denominator", ((p, q), (s, [])), ((1, r), (s, [])), -1),
            combine("ops.numeric", (X, (u, [])), (X, (v, [])), +1),
            combine("ops.numeric", ((1, e), (f, [])), ((1, g), (h, [])), +1)]


def adding(rng):
    code = "ops.linear"
    if rng is None:
        m1, a1, n1, b1 = 3, 1, 2, 4
        m2, n2, b2 = 1, 2, 3
        m3, a3, n3, b3 = 4, -2, 1, 3
        m4, a4, b4 = 2, 5, 1
    else:
        m1, n1, m2, n2, m3, n3, m4 = (rng.randint(1, 5) for _ in range(7))
        a1, b1 = rng.sample(ROOTS, 2)
        b2 = rng.choice(ROOTS)
        a3, b3 = rng.sample(ROOTS, 2)
        a4, b4 = rng.sample(ROOTS, 2)
    return [combine(code, over_linear(m1, a1), over_linear(n1, b1), +1),
            combine(code, ((m2,), (1, [X])), over_linear(n2, b2), +1),
            combine(code, over_linear(m3, a3), over_linear(n3, b3), +1),
            combine(code, over_linear(m4, a4), (X, (1, [lin(b4)])), +1)]


def subtracting(rng):
    code = "ops.subtract"
    if rng is None:
        m1, a1, n1, b1 = 5, 2, 3, 1
        m2, a2, n2, b2 = 4, -3, 2, 1
        m3, a3, n3, b3 = 3, 4, 2, -1
        a4, n4, b4 = 2, 2, -1
    else:
        m1, n1, m2, n2, m3, n3, n4 = (rng.randint(1, 5) for _ in range(7))
        a1, b1 = rng.sample(ROOTS, 2)
        a2, b2 = rng.sample(ROOTS, 2)
        a3, b3 = rng.sample(ROOTS, 2)
        a4, b4 = rng.sample(ROOTS, 2)
    return [combine(code, over_linear(m1, a1), over_linear(n1, b1), -1),
            combine(code, over_linear(m2, a2), over_linear(n2, b2), -1),
            combine(code, over_linear(m3, a3), over_linear(n3, b3), -1),
            combine(code, (X, (1, [lin(a4)])), over_linear(n4, b4), -1)]


def shared_factors(rng):
    code = "ops.shared_factor"
    if rng is None:
        a1, b1, m1, k2, n2, a3, m3, m4, n4 = 2, 3, 3, 2, 3, 1, 2, 3, 1
    else:
        a1, b1 = rng.sample(ROOTS, 2)
        m1 = rng.randint(1, 6)
        k2, n2 = rng.randint(1, 4), rng.randint(1, 7)
        a3, m3 = rng.choice(ROOTS), rng.randint(1, 9)
        n4, m4 = rng.randint(1, 6), rng.randint(1, 9)
        need(m4 != 2 * n4)
    return [combine(code, over_linear(1, a1), ((m1,), (1, [lin(a1), lin(b1)])), +1,
                    expand=(False, True)),
            combine(code, over_linear(k2, -n2),
                    ((2 * k2 * n2,), (1, [lin(-n2), lin(n2)])), -1,
                    expand=(False, True)),
            combine(code, (X, (1, [lin(a3)])), ((m3,), (1, [X, lin(a3)])), +1,
                    expand=(False, True)),
            combine(code, ((m4,), (1, [lin(-n4), lin(n4)])), over_linear(1, n4), +1,
                    expand=(True, False))]


def multiplying(rng):
    code = "ops.multiply"
    if rng is None:
        a, b, c, d = 3, 4, 8, 9
        r2, p2, q2 = 3, 5, 10
        n3, k3, m3 = 2, 3, 6
        a4, b4 = 3, 2
    else:
        a, b, c, d = (rng.randint(2, 9) for _ in range(4))
        need(gcd(a * c, b * d) > 1)
        r2, p2 = rng.choice(ROOTS), rng.randint(2, 6)
        q2 = p2 * rng.randint(2, 4)
        n3, k3 = rng.randint(1, 6), rng.randint(2, 5)
        m3 = k3 * rng.randint(1, 3)
        a4, b4 = rng.sample(ROOTS, 2)
        need(b4 != -a4)
    return [product(code, ((a, [X]), (b, [])), ((c, []), (d, [X, X]))),
            product(code, ((1, [lin(r2)]), (p2, [])), ((q2, []), (1, [X, lin(r2)]))),
            product(code, ((1, [lin(-n3), lin(n3)]), (k3, [X])),
                    ((m3, []), (1, [lin(n3)]))),
            product(code, ((1, [lin(a4), lin(b4)]), (1, [lin(-a4), lin(a4)])),
                    ((1, [lin(-a4)]), (1, [lin(b4)])))]


def dividing(rng):
    code = "ops.divide"
    if rng is None:
        a, b, c, d = 2, 3, 4, 9
        r2, p2, q2 = 4, 6, 3
        n3, k3, m3 = 1, 2, 4
        a4, b4, n4 = 4, 2, 1
    else:
        a, b, c, d = (rng.randint(2, 9) for _ in range(4))
        need(gcd(a * d, b * c) > 1)
        r2 = rng.choice(ROOTS)
        p2, q2 = rng.randint(2, 8), rng.randint(2, 8)
        n3, k3, m3 = rng.randint(1, 6), rng.randint(2, 4), rng.randint(2, 6)
        n4 = rng.randint(1, 6)
        a4, b4 = rng.sample([r for r in ROOTS if abs(r) != n4], 2)
    return [product(code, ((a, [X]), (b, [])), ((c, [X]), (d, [])), divide=True),
            product(code, ((1, [lin(r2)]), (p2, [])), ((1, [X, lin(r2)]), (q2, [])),
                    divide=True),
            product(code, ((1, [lin(-n3), lin(n3)]), (k3, [X])),
                    ((1, [lin(n3)]), (m3, [X, X])), divide=True),
            product(code, ((1, [lin(a4), lin(b4)]), (1, [lin(-n4)])),
                    ((1, [lin(a4)]), (1, [lin(-n4), lin(n4)])), divide=True)]


def mixed(rng):
    if rng is None:
        k1, m1, a2, b2, p2, p3, a3, n4, k4 = 2, 4, 2, 1, 1, 2, 1, 3, 2
    else:
        k1, m1 = rng.randint(2, 5), rng.randint(2, 8)
        b2 = rng.randint(1, 3)
        a2 = b2 + rng.randint(1, 3)
        p2, p3, a3 = rng.randint(1, 5), rng.randint(1, 6), rng.randint(1, 4)
        n4, k4 = rng.randint(2, 7), rng.randint(2, 5)
    return [sum_then_divide("ops.combined", k1, m1),
            difference_then_multiply("ops.combined", a2, b2, p2),
            show_difference("ops.show", p3, a3),
            show_quotient("ops.show", n4, k4)]


BUILDERS = (
    numbers_first,
    monomials,
    linear_factor,
    quadratics,
    squares,
    opposites,
    non_monic,
    checks,
    numbers_operations,
    like_denominators,
    adding,
    subtracting,
    shared_factors,
    multiplying,
    dividing,
    mixed,
)


signature = ladder_kit.signature


def sections(seed):
    if len(BUILDERS) != len(plan.STAGES):
        raise ValueError("Algebraic fractions builders and plan disagree")
    yield from ladder_kit.vary(
        "algebraic_fractions", BUILDERS, plan.STAGES, seed, plan.expected_form)