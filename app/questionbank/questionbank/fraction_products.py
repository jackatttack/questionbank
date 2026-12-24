"""Exact multiplication and division of rational quantities.

Role: clean · Part of: questionbank/fractions · Pure

The model retains the original operation, reciprocal transformation,
uncancelled product, diagonal common factors and simplified answer.

Multiplication and division share the product calculation while
preserving their distinct mathematical starting points.
"""

from fractions import Fraction
from math import gcd

from .fraction_model import representation, reduced, value
from .fraction_arithmetic import written, expression


# ---- Exact operations -------------------------------------------------

def reciprocal(record):
    number = value(record)

    if not number:
        raise ZeroDivisionError("Zero has no reciprocal")

    return reduced(Fraction(number.denominator, number.numerator))


def cancellation(left, right):
    """Cancel across the multiplication sign using exact factors."""
    a = left["numerator"]
    b = left["denominator"]
    c = right["numerator"]
    d = right["denominator"]

    first = gcd(abs(a), d)
    second = gcd(abs(c), b)

    return {
        "left_top_right_bottom": first,
        "right_top_left_bottom": second,
        "left": representation(a // first, b // second),
        "right": representation(c // second, d // first),
    }


def product(left, right, operation="×"):
    if operation not in ("×", "÷"):
        raise ValueError("Expected multiplication or division")

    left = representation(left["numerator"], left["denominator"])
    right = representation(right["numerator"], right["denominator"])

    multiplier = reciprocal(right) if operation == "÷" else dict(right)
    cancelled = cancellation(left, multiplier)

    direct = representation(
        left["numerator"] * multiplier["numerator"],
        left["denominator"] * multiplier["denominator"],
    )

    after = representation(
        cancelled["left"]["numerator"]
        * cancelled["right"]["numerator"],
        cancelled["left"]["denominator"]
        * cancelled["right"]["denominator"],
    )

    if value(direct) != value(after):
        raise ArithmeticError("Cancellation altered the product")

    return {
        "task": "product",
        "operation": operation,
        "left": left,
        "right": right,
        "multiplier": multiplier,
        "cancellation": cancelled,
        "direct_product": direct,
        "cancelled_product": after,
        "value": reduced(value(after)),
    }


def cancellation_count(model):
    record = model["cancellation"]
    return sum(
        record[key] > 1
        for key in (
            "left_top_right_bottom",
            "right_top_left_bottom",
        )
    )


# ---- Teaching transformations -----------------------------------------

def calculation_steps(model, mixed_input=False, mixed_answer=False,
                      show_both=False):
    left = model["left"]
    right = model["right"]
    multiplier = model["multiplier"]
    operation = model["operation"]

    original = expression([left, right], [operation], mixed_input)
    improper = expression([left, right], [operation])

    steps = []

    if original != improper:
        steps.append("Convert the mixed numbers to improper fractions.")
        steps.append(improper)

    if operation == "÷":
        steps.append("Multiply by the reciprocal of the divisor.")
        steps.append(expression([left, multiplier], ["×"]))

    cancelled = model["cancellation"]
    first = cancelled["left_top_right_bottom"]
    second = cancelled["right_top_left_bottom"]

    if first > 1:
        steps.append(
            "Divide %d and %d by their common factor %d."
            % (left["numerator"], multiplier["denominator"], first)
        )

    if second > 1:
        steps.append(
            "Divide %d and %d by their common factor %d."
            % (multiplier["numerator"], left["denominator"], second)
        )

    if first > 1 or second > 1:
        steps.append(
            expression([cancelled["left"], cancelled["right"]], ["×"])
        )

    a = cancelled["left"]["numerator"]
    b = cancelled["left"]["denominator"]
    c = cancelled["right"]["numerator"]
    d = cancelled["right"]["denominator"]

    def signed(number):
        return "(%d)" % number if number < 0 else str(number)

    raw = written(model["cancelled_product"])
    final = written(model["value"])

    steps.append(
        "(%s × %s)/(%d × %d) = %s"
        % (signed(a), signed(c), b, d, raw)
    )

    if raw != final:
        steps.append("%s = %s" % (raw, final))

    if show_both and (first > 1 or second > 1):
        direct = written(model["direct_product"])
        steps.append("Alternatively, multiply first and simplify afterwards.")
        steps.append(
            expression([left, multiplier], ["×"]) + " = " + direct
        )
        if direct != final:
            divisor = gcd(
                abs(model["direct_product"]["numerator"]),
                model["direct_product"]["denominator"],
            )
            steps.append(
                "Divide numerator and denominator by %d." % divisor
            )
            steps.append("%s = %s" % (direct, final))

    if mixed_answer:
        mixed = written(model["value"], True)
        if mixed != final:
            steps.append("%s = %s" % (final, mixed))

    return steps