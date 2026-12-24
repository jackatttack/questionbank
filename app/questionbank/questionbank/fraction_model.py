"""Exact fraction representations and measurement division.

Role: clean, contracts · Part of: questionbank/fractions · Pure

Preserve the authored numerator and denominator independently of
the reduced rational value. Diagram models contain mathematical
relationships without screen coordinates, colours or typography.
"""

from fractions import Fraction
from math import gcd


def representation(numerator, denominator):
    """Retain the partition chosen by the teacher."""
    if type(numerator) is not int or type(denominator) is not int:
        raise TypeError("Fraction components must be integers")
    if denominator <= 0:
        raise ValueError("A fraction needs a positive denominator")

    return {
        "numerator": numerator,
        "denominator": denominator,
    }


def value(part):
    """Return the exact rational value of a representation."""
    return Fraction(part["numerator"], part["denominator"])


def reduced(number):
    """Return a serialisable representation in lowest terms."""
    number = Fraction(number)
    return representation(number.numerator, number.denominator)


def common_partition(left, right):
    """Express both quantities using their smallest shared partition."""
    a = left["denominator"]
    b = right["denominator"]
    denominator = a * b // gcd(a, b)

    return {
        "denominator": denominator,
        "left_units": left["numerator"] * (denominator // a),
        "right_units": right["numerator"] * (denominator // b),
    }


def measurement_division(amount, portion):
    """Count complete and partial portions within a quantity.

    A remainder is measured in two ways. It is a fraction of the
    original whole and also a fraction of the requested portion.
    Keeping both meanings is important for teaching division.
    """
    if value(amount) < 0:
        raise ValueError("A drawn quantity cannot be negative")
    if value(portion) <= 0:
        raise ValueError("A portion must be positive")

    partition = common_partition(amount, portion)
    available = partition["left_units"]
    group_size = partition["right_units"]
    whole = partition["denominator"]

    complete, remaining = divmod(available, group_size)

    return {
        "amount": dict(amount),
        "portion": dict(portion),
        "units_per_whole": whole,
        "available_units": available,
        "units_per_portion": group_size,
        "complete_portions": complete,
        "remaining_units": remaining,
        "remaining_amount": reduced(Fraction(remaining, whole)),
        "fraction_of_portion": reduced(Fraction(remaining, group_size)),
        "quotient": reduced(Fraction(available, group_size)),
    }