"""Fractions Stage 43: exact calculations with decimals.

Role: clean · Part of: questionbank/fractions · Pure

The opening pair keeps the mixed number and decimal digit fixed.
Only recurrence changes. The remaining questions introduce a
two-digit cycle and a delayed recurring decimal in a quotient.

Decimal parentheses are internal notation. Presentation should
use conventional recurring dots above the relevant digits.
"""

from fractions import Fraction
from random import Random

from . import connections, decimal_model, fraction_plan
from .fraction_questions import question, notation, working
from .fraction_model import reduced


STAGE = 43

INSTRUCTION = (
    "Without using a calculator, work out the following. "
    "Give your answer as a fraction in its simplest form."
)


def mixed_text(whole, numerator, denominator):
    return "%d %s" % (whole, notation(numerator, denominator))


def mixed_value(parts):
    whole, numerator, denominator = parts
    return Fraction(whole) + Fraction(numerator, denominator)


def decimal_steps(record):
    """Show conversion, including cancellation of recurring digits."""
    data = decimal_model.conversion(record)
    written = decimal_model.notation(record)

    if data["method"] == "place_value":
        raw = notation(data["numerator"], data["denominator"])
        return [
            "%s = %s = %s" % (written, raw, data["result"])
            if raw != data["result"] else "%s = %s" % (written, raw)
        ]

    low = data["lower_multiplier"]
    high = data["upper_multiplier"]
    difference = data["difference"]
    multiplier = data["difference_multiplier"]
    prefix = record["prefix"]
    cycle = record["recurring"]
    integer = record["whole"] * low + int(prefix or "0")

    return [
        "Let x = " + written,
        "%dx = %d.(%s)" % (
            high, integer * 10 ** len(cycle) + int(cycle), cycle
        ),
        "%s = %d.(%s)" % (
            "x" if low == 1 else "%dx" % low,
            integer,
            cycle,
        ),
        "Subtract to eliminate the recurring digits.",
        "%dx = %d" % (multiplier, difference),
        "x = " + data["result"],
    ]


def build_item(code, expression, answer, model, steps,
               decimal_level=None, capabilities=()):
    item = question(
        code,
        INSTRUCTION + "\n" + expression,
        str(answer),
        model,
        working(*steps),
    )

    item["prompt"] = [INSTRUCTION, expression]
    item["expression"] = expression
    item["calculator"] = "non_calculator"
    item["requested"] = "simplified_fraction"
    item["fraction_model"]["value"] = reduced(answer)

    if decimal_level is not None:
        item["demand"] = connections.demand(
            "fractions.recurring",
            levels={
                "fractions": 3,
                "decimals": decimal_level,
            },
            capabilities=capabilities,
            intention=(
                "Use exact rational representations to calculate "
                "with a recurring decimal."
            ),
            reasoning="deduction",
            requested="simplified_fraction",
            strategies=("exact_conversion", "fraction_arithmetic"),
        )

    return item


def division(parts, digit, recurring):
    number = mixed_value(parts)
    mixed = mixed_text(*parts)

    if recurring:
        record = decimal_model.decimal(0, "", str(digit))
    else:
        record = decimal_model.decimal(0, str(digit))

    divisor = decimal_model.value(record)
    answer = number / divisor
    expression = mixed + " ÷ " + decimal_model.notation(record)

    steps = [mixed + " = " + str(number)]
    steps.extend(decimal_steps(record))
    steps.extend([
        "Divide by multiplying by the reciprocal.",
        "%s × %s" % (number, 1 / divisor),
        str(answer),
    ])

    return build_item(
        "recurring.arithmetic" if recurring else "div.mixed",
        expression,
        answer,
        {
            "task": "decimal_division",
            "mixed": list(parts),
            "decimal": record,
        },
        steps,
        decimal_level=1 if recurring else None,
        capabilities=(
            "mixed_to_improper",
            "recurring_to_fraction",
            "divide_fractions",
        ),
    )


def addition(block, numerator):
    record = decimal_model.decimal(0, "", "%02d" % block)
    number = decimal_model.value(record)
    fraction = Fraction(numerator, 11)
    answer = number + fraction
    expression = decimal_model.notation(record) + " + " + str(fraction)

    steps = decimal_steps(record)
    steps.extend([
        "%s + %s" % (number, fraction),
        "%d/11" % (block // 9 + numerator),
    ])

    if steps[-1] != str(answer):
        steps.append(str(answer))

    return build_item(
        "recurring.arithmetic",
        expression,
        answer,
        {
            "task": "recurring_addition",
            "decimal": record,
            "fraction": reduced(fraction),
        },
        steps,
        decimal_level=2,
        capabilities=(
            "two_digit_recurring",
            "simplify_fraction",
            "add_fractions",
        ),
    )


def complex_division(prefix, recurring, other, parts):
    first = decimal_model.decimal(0, str(prefix), str(recurring))
    second = decimal_model.decimal(0, "", str(other))

    left = decimal_model.value(first)
    right = decimal_model.value(second)
    divisor = mixed_value(parts)
    total = left + right
    answer = total / divisor

    top = decimal_model.notation(first) + " + " + decimal_model.notation(second)
    bottom = mixed_text(*parts)
    expression = "(%s) ÷ (%s)" % (top, bottom)

    steps = decimal_steps(first)
    steps.append(
        "%s = %s/%d = %s"
        % (decimal_model.notation(second), other, 9, right)
    )
    steps.extend([
        "%s + %s = %s" % (left, right, total),
        "%s = %s" % (bottom, divisor),
        "%s ÷ %s = %s × %s" % (total, divisor, total, 1 / divisor),
        str(answer),
    ])

    return build_item(
        "recurring.arithmetic",
        expression,
        answer,
        {
            "task": "complex_decimal_division",
            "first": first,
            "second": second,
            "mixed": list(parts),
            "structure": "stacked_fraction",
        },
        steps,
        decimal_level=3,
        capabilities=(
            "delayed_recurring",
            "recurring_to_fraction",
            "add_fractions",
            "mixed_to_improper",
            "divide_fractions",
        ),
    )


def parameters(seed):
    if seed == 0:
        return (2, 3, 5), 6, 27, 5, (1, 6, 3, (1, 1, 4))

    rng = Random("fractions.decimals.%d" % seed)

    mixed_pool = [
        (whole, n, d)
        for whole in range(1, 5)
        for n, d in (
            (1, 2), (1, 3), (2, 3), (1, 4),
            (3, 4), (1, 5), (2, 5), (3, 5), (4, 5),
        )
    ]

    pair_pool = [
        (parts, digit)
        for parts in mixed_pool
        for digit in (2, 3, 4, 5, 6, 7, 8)
        if (parts, digit) != ((2, 3, 5), 6)
        and (mixed_value(parts) / Fraction(digit, 10)).denominator > 1
        and (mixed_value(parts) / Fraction(digit, 9)).denominator > 1
    ]

    parts, digit = rng.choice(pair_pool)

    addition_pool = [
        (9 * multiple, numerator)
        for multiple in range(1, 11)
        for numerator in range(1, 11)
        if multiple + numerator != 11
        and (9 * multiple, numerator) != (27, 5)
    ]
    block, numerator = rng.choice(addition_pool)

    for _ in range(100):
        prefix, repeat = rng.choice((
            (1, 6), (8, 3), (4, 6), (5, 3),
            (3, 6), (2, 3), (0, 6), (0, 3),
        ))
        other = rng.choice((3, 6))
        divisor = rng.choice(mixed_pool)
        final = (prefix, repeat, other, divisor)

        total = Fraction(9 * prefix + repeat, 90) + Fraction(other, 9)
        result = total / mixed_value(divisor)

        if (
            final != (1, 6, 3, (1, 1, 4))
            and result.denominator > 1
            and result.denominator <= 120
        ):
            return parts, digit, block, numerator, final

    raise ValueError("Could not construct a suitable decimal extension")


def stage(seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")

    parts, digit, block, numerator, final = parameters(seed)

    rows = [
        division(parts, digit, False),
        division(parts, digit, True),
        addition(block, numerator),
        complex_division(*final),
    ]

    for position, item in enumerate(rows, 1):
        expected = fraction_plan.expected_form(STAGE, position)
        if item["form"] != expected:
            raise ValueError("Incorrect decimal teaching placement")

    return fraction_plan.STAGES[STAGE - 1][0], rows