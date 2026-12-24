"""Exact quadratic mathematics shared by the Quadratics family.

Role: model · Part of: questionbank/quadratics · Pure

A bracket ax + b is the pair (a, b). Two brackets are the tuple
(a, b, c, d) used by quadratic_search. Solutions are Fractions, listed
without repeats in the order of the brackets that give them. Rules
y = ax² + bx + c are the tuple (a, b, c).
"""

from decimal import Decimal, ROUND_HALF_UP, localcontext
from fractions import Fraction
from math import gcd, isqrt

from .expansion import linear


def root(a, b):
    """The value of x that makes ax + b equal zero."""
    if not a:
        raise ValueError("A bracket needs an x term")
    return Fraction(-b, a)


def roots(product):
    a, b, c, d = product
    found = [root(a, b)]
    if root(c, d) not in found:
        found.append(root(c, d))
    return found


def exact(value):
    """A whole number or a reduced fraction, e.g. -5/2."""
    value = Fraction(value)
    if value.denominator == 1:
        return str(value.numerator)
    return "%d/%d" % (value.numerator, value.denominator)


def solution_text(values):
    return " or ".join("x = " + exact(v) for v in values)


def zero_equations(product):
    """The two linear equations behind a product equal to zero."""
    a, b, c, d = product
    return ["%s = 0" % linear(a, b), "%s = 0" % linear(c, d)]


# ---- Rules y = ax² + bx + c, as the tuple (a, b, c) --------------------

def output(rule, x):
    """Exact output. Decimal inputs such as -0.5 stay exact."""
    a, b, c = rule
    x = Fraction(x)
    return (a * x + b) * x + c


def from_roots(a, p, q):
    """y = a(x - p)(x - q), expanded."""
    return a, -a * (p + q), a * p * q


def from_turn(a, h, k):
    """The rule with turning point (h, k), expanded."""
    return a, -2 * a * h, a * h * h + k


def turning_point(rule):
    a, b, _ = rule
    h = Fraction(-b, 2 * a)
    return h, output(rule, h)


def crossings(rule, level=0):
    """Real inputs giving this output, as decimals, smaller first."""
    a, b, c = rule
    square = b * b - 4 * a * (c - level)
    if square < 0:
        return []
    middle, reach = -b / (2 * a), square ** 0.5 / abs(2 * a)
    return [middle] if not square else [middle - reach, middle + reach]


def plain(value):
    """A whole number or a decimal, for tables, coordinates and figures."""
    value = Fraction(value)
    return value.numerator if value.denominator == 1 else float(value)


# ---- The quadratic formula ---------------------------------------------
# Printed notation: sqrt(...) is a root over everything in its brackets,
# (...)/(...) is one fraction, and ÷ marks a line typed on a calculator.

FORMULA = "x = (-b ± sqrt(b² - 4ac))/(2a)"


def discriminant(rule):
    a, b, c = rule
    return b * b - 4 * a * c


def substituted(rule):
    """The formula with every value in brackets, not worked out."""
    a, b, c = rule
    return "x = (-(%d) ± sqrt((%d)² - 4(%d)(%d)))/(2(%d))" % (b, b, a, c, a)


def entry(rule, sign, cautious=False):
    """One calculator line. cautious puts every value in brackets."""
    a, b, c = rule

    def put(n):
        return "(%d)" % n if cautious or n < 0 else str(n)

    first = "-(%d)" % b if cautious else str(-b)
    return "(%s %s sqrt(%s² - 4×%s×%s)) ÷ (2×%s)" % (
        first, sign, put(b), put(a), put(c), put(a))


def surd(n):
    """(k, m) with sqrt(n) = k sqrt(m) and m as small as possible."""
    k = max(k for k in range(1, isqrt(n) + 1) if n % (k * k) == 0)
    return k, n // (k * k)


def surd_text(n):
    k, m = surd(n)
    if m == 1:
        return str(k)
    return ("" if k == 1 else str(k)) + "sqrt(%d)" % m


def over(numerator, bottom):
    return numerator if bottom == 1 else "(%s)/%d" % (numerator, bottom)


def formula_lines(rule):
    """Exact working after substitution, ending in simplest form.

    Needs a positive leading coefficient and two irrational solutions.
    """
    a, b, _ = rule
    square = discriminant(rule)
    k, m = surd(square)
    if a < 1 or m == 1 or not b:
        raise ValueError("Expected two irrational solutions")
    share = gcd(gcd(b, k), 2 * a)
    lines = ["%d ± sqrt(%d)" % (-b, square)]
    bottoms = [2 * a]
    if k > 1:
        lines.append("%d ± %s" % (-b, surd_text(square)))
        bottoms.append(2 * a)
    if share > 1:
        front = "" if k == share else str(k // share)
        lines.append("%d ± %ssqrt(%d)" % (-b // share, front, m))
        bottoms.append(2 * a // share)
    return ["x = " + over(top, bottom) for top, bottom in zip(lines, bottoms)]


def decimals(rule):
    """Both solutions to high precision, the + version first."""
    a, b, _ = rule
    with localcontext() as context:
        context.prec = 40
        reach = Decimal(discriminant(rule)).sqrt()
        return [(-b + sign * reach) / (2 * a) for sign in (1, -1)]


def rounded(value, places=2):
    return str(value.quantize(Decimal(1).scaleb(-places), ROUND_HALF_UP))


def clear_rounding(rule):
    """Two solutions that differ, and neither sits near a rounding boundary."""
    found = decimals(rule)
    texts = [rounded(v) for v in found]
    return (texts[0] != texts[1]
            and all(abs(v) > Decimal("0.05") for v in found)
            and all(abs(abs(v) * 100 % 1 - Decimal("0.5")) > Decimal("0.03")
                    for v in found))


def decimal_text(rule):
    return " or ".join("x ≈ " + rounded(v) for v in decimals(rule))


# ---- Completed squares a(x + p)² + q, as the tuple (a, p, q) ------------

def from_square(square):
    """The expanded rule. Whole coefficients come back as integers."""
    a, p, q = square
    rule = a, 2 * a * Fraction(p), a * Fraction(p) ** 2 + q
    return tuple(int(n) if Fraction(n).denominator == 1 else n for n in rule)


def complete(rule):
    """(a, p, q) with a(x + p)² + q equal to the rule."""
    a, b, c = rule
    p = Fraction(b, 2 * a)
    return a, p, c - a * p * p


def signed(value):
    """' + 5/2' or ' - 4', and nothing for zero."""
    if not value:
        return ""
    return (" - " if value < 0 else " + ") + exact(abs(Fraction(value)))


def bracket(p):
    """x + 5/2 or x - 4, without its brackets."""
    return "x" + signed(p)


def multiplier(a):
    return {1: "", -1: "-"}.get(a, str(a))


def square_text(square):
    """2(x + 3)² - 11. A zero p is written x², not (x)²."""
    a, p, q = square
    inside = "(%s)²" % bracket(p) if p else "x²"
    return multiplier(a) + inside + signed(q)


def surd_roots(square):
    """x = -3 ± sqrt(11/2), or one or two exact values, or None."""
    a, p, q = square
    size = Fraction(-q, a)
    if size < 0:
        return None
    top, bottom = isqrt(size.numerator), isqrt(size.denominator)
    if top * top == size.numerator and bottom * bottom == size.denominator:
        reach = Fraction(top, bottom)
        return solution_text([-p + reach, -p - reach] if reach else [-p])
    if Fraction(p).denominator == 1 and size.denominator == 1:
        return "x = %s ± %s" % (exact(-p), surd_text(size.numerator))
    if Fraction(p).denominator == 1:
        return "x = %s ± sqrt(%s)" % (exact(-p), exact(size))
    rule = from_square(square)
    return formula_lines(rule if a > 0 else tuple(-n for n in rule))[-1]
