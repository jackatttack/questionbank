"""Exact terminating and recurring decimal representations.

Role: clean, contracts · Part of: questionbank/number · Pure

Preserve the written decimal structure, including leading zeros in
both the non-recurring prefix and the recurring block.

Examples:
    decimal(0, "8")        represents 0.8
    decimal(0, "", "6")    represents 0.666...
    decimal(0, "1", "6")   represents 0.1666...
    decimal(0, "", "09")   represents 0.090909...
"""

from fractions import Fraction


def decimal(whole, prefix="", recurring=""):
    """Build a serialisable non-negative decimal representation."""
    if type(whole) is not int or whole < 0:
        raise ValueError("Expected a non-negative integer whole part")

    for field in (prefix, recurring):
        if not isinstance(field, str):
            raise TypeError("Decimal digit groups must be strings")
        if any(character not in "0123456789" for character in field):
            raise ValueError("Decimal groups must contain digits only")

    if not prefix and not recurring:
        raise ValueError("Expected decimal digits")

    return {
        "whole": whole,
        "prefix": prefix,
        "recurring": recurring,
    }


def value(record):
    """Convert the written decimal to an exact rational value."""
    checked = decimal(
        record["whole"],
        record["prefix"],
        record["recurring"],
    )

    whole = checked["whole"]
    prefix = checked["prefix"]
    recurring = checked["recurring"]

    scale = 10 ** len(prefix)
    result = Fraction(whole * scale + int(prefix or "0"), scale)

    if recurring:
        cycle = 10 ** len(recurring) - 1
        result += Fraction(int(recurring), scale * cycle)

    return result


def notation(record):
    """Use parentheses for recurring digits in internal plain text."""
    result = str(record["whole"]) + "." + record["prefix"]

    if record["recurring"]:
        result += "(" + record["recurring"] + ")"

    return result


def conversion(record):
    """Retain the algebraic transformation for a worked solution."""
    number = value(record)
    prefix = record["prefix"]
    recurring = record["recurring"]
    lower = 10 ** len(prefix)

    if not recurring:
        numerator = record["whole"] * lower + int(prefix)
        return {
            "method": "place_value",
            "numerator": numerator,
            "denominator": lower,
            "result": str(number),
        }

    upper = lower * 10 ** len(recurring)
    multiplier = upper - lower
    difference = number * multiplier

    if difference.denominator != 1:
        raise ArithmeticError("Recurring digits did not cancel")

    return {
        "method": "subtract",
        "lower_multiplier": lower,
        "upper_multiplier": upper,
        "difference_multiplier": multiplier,
        "difference": int(difference),
        "result": str(number),
    }