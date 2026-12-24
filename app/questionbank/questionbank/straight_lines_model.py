"""Exact mathematical model for straight lines in the coordinate plane.

Role: model · Part of: questionbank/straight_lines · Pure

All gradients, intercepts, coordinates and intersections use exact
fractions.Fraction arithmetic. Formatting produces clean classroom
notation (hidden 1/-1 coefficients, clean fractions, no + -).
"""

from fractions import Fraction as F


def fmt_num(value):
    """Format an exact integer or Fraction cleanly."""
    v = F(value)
    if v.denominator == 1:
        return str(v.numerator)
    if v.numerator < 0:
        return "-%d/%d" % (-v.numerator, v.denominator)
    return "%d/%d" % (v.numerator, v.denominator)


def fmt_point(x, y):
    return "(%s, %s)" % (fmt_num(x), fmt_num(y))


def fmt_term_x(m, leading=True):
    """Format m*x with hidden 1/-1 and clean signs."""
    m = F(m)
    if m == 0:
        return ""
    neg = m < 0
    a = abs(m)
    if a == 1:
        coeff = ""
    elif a.denominator == 1:
        coeff = str(a.numerator)
    else:
        coeff = "(%d/%d)" % (a.numerator, a.denominator)
    if leading:
        return ("-" if neg else "") + coeff + "x"
    return (" - " if neg else " + ") + coeff + "x"


def fmt_const(c, leading=False):
    c = F(c)
    if c == 0:
        return "0" if leading else ""
    neg = c < 0
    text = fmt_num(abs(c))
    if leading:
        return ("-" if neg else "") + text
    return (" - " if neg else " + ") + text


def fmt_equation(m, c, reversed_order=False):
    """Format y = mx + c (or y = c + mx when reversed_order is True)."""
    m = F(m)
    c = F(c)
    if m == 0:
        return "y = " + fmt_num(c)
    if c == 0:
        return "y = " + fmt_term_x(m, leading=True)
    if reversed_order:
        return "y = %s%s" % (fmt_const(c, leading=True), fmt_term_x(m, leading=False))
    return "y = %s%s" % (fmt_term_x(m, leading=True), fmt_const(c, leading=False))


def fmt_implicit(a, b, d):
    """Format ax + by = d with integer coefficients."""
    a, b, d = int(a), int(b), int(d)
    parts = []
    if a != 0:
        parts.append(fmt_term_x(a, leading=True))
    if b != 0:
        neg = b < 0
        ab = abs(b)
        y_term = ("" if ab == 1 else str(ab)) + "y"
        if not parts:
            parts.append(("-" if neg else "") + y_term)
        else:
            parts.append((" - " if neg else " + ") + y_term)
    return "%s = %d" % ("".join(parts), d)


def eval_line(m, c, x):
    return F(m) * F(x) + F(c)


def on_line(m, c, x, y):
    return eval_line(m, c, x) == F(y)


def gradient_between(p1, p2):
    x1, y1 = F(p1[0]), F(p1[1])
    x2, y2 = F(p2[0]), F(p2[1])
    if x1 == x2:
        raise ValueError("Vertical line has undefined gradient")
    return (y2 - y1) / (x2 - x1)


def intercept_from_point(m, point):
    x, y = F(point[0]), F(point[1])
    return y - F(m) * x


def perp_gradient(m):
    m = F(m)
    if m == 0:
        raise ValueError("Horizontal line perpendicular is vertical")
    return F(-1) / m


def midpoint(p1, p2):
    return ((F(p1[0]) + F(p2[0])) / 2, (F(p1[1]) + F(p2[1])) / 2)


def intersect(m1, c1, m2, c2):
    m1, c1, m2, c2 = F(m1), F(c1), F(m2), F(c2)
    if m1 == m2:
        raise ValueError("Parallel lines do not intersect uniquely")
    x = (c2 - c1) / (m1 - m2)
    y = m1 * x + c1
    return (x, y)