"""Exact numbers written in full and in standard form.

Role: clean, contracts · Part of: questionbank/standard_form · Pure

Every value is an exact Fraction. Text uses true minus signs and superscript
digits, which Studio sets as powers.

    full(F(407, 10000))        "0.0407"
    standard(F(407, 10000))    "4.07 × 10⁻²"
    times_ten(F(34), 5)        "34 × 10⁵", whatever the first number is
    to_figures(F(17987547480), 3)   "1.80 × 10¹⁰", keeping the last zero
"""

from fractions import Fraction as F
from functools import lru_cache


SUPERSCRIPT = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


@lru_cache(maxsize=None)
def ten(n):
    """The exact value of 10 to the power n."""
    return F(10) ** n


def signed(n):
    return str(n).replace("-", "−")


def power(n):
    return "10" + str(n).translate(SUPERSCRIPT)


@lru_cache(maxsize=4096)
def full(value):
    """An exact terminating decimal, with every digit written."""
    value = F(value)
    sign, value = ("−", -value) if value < 0 else ("", value)
    places, scaled = 0, value
    while scaled.denominator != 1:
        scaled *= 10
        places += 1
        if places > 60:
            raise ValueError("Not a terminating decimal: %s" % value)
    digits = str(scaled.numerator).rjust(places + 1, "0")
    if places:
        digits = digits[:-places] + "." + digits[-places:]
    return sign + digits


@lru_cache(maxsize=4096)
def split(value):
    """(coefficient, exponent) of a non-zero value, 1 <= |coefficient| < 10."""
    value = F(value)
    if value == 0:
        raise ValueError("Zero has no standard form")
    exponent = 0
    while abs(value) >= 10:
        value /= 10
        exponent += 1
    while abs(value) < 1:
        value *= 10
        exponent -= 1
    return value, exponent


def times_ten(first, exponent):
    """A number times a power of ten, normalised or not."""
    return "%s × %s" % (full(first), power(exponent))


def standard(value):
    return times_ten(*split(value))


def is_standard(first):
    return 1 <= abs(F(first)) < 10


def rounded(value, figures):
    """The nearest value with this many significant figures. Halves go up."""
    if value <= 0:
        raise ValueError("Expected a positive value")
    unit = ten(split(value)[1] - figures + 1)
    return (F(value) / unit + F(1, 2)).__floor__() * unit


def to_figures(value, figures):
    """Rounded standard form that keeps the zeros showing its precision."""
    first, exponent = split(rounded(value, figures))
    text = full(first)
    if figures > 1:
        whole, _, after = text.partition(".")
        text = whole + "." + after.ljust(figures - 1, "0")
    return "%s × %s" % (text, power(exponent))


def commas(number):
    return "{:,}".format(int(number))


def half_unit(value, figures):
    """Half a unit in the last figure kept: the rounding error allowed."""
    return ten(split(value)[1] - figures + 1) / 2
