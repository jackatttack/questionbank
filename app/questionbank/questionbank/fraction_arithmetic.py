"""Exact addition and subtraction of fractions.

Role: clean · Part of: questionbank/fractions · Pure

Retain authored partitions, intermediate numerators and unreduced
answers alongside exact rational results. Alternative exchange steps
are available when subtracting positive mixed quantities.
"""

from fractions import Fraction
from math import gcd

from .fraction_model import representation, reduced, value


# ---- Exact representation --------------------------------------------

def part(numerator, denominator=1):
    return representation(numerator, denominator)


def mixed(whole, numerator, denominator):
    if type(whole) is not int or whole < 0:
        raise ValueError("Expected a non-negative whole part")
    if not 0 < numerator < denominator:
        raise ValueError("Expected a proper fractional part")

    return part(whole * denominator + numerator, denominator)


def written(record, as_mixed=False):
    a = record["numerator"]
    b = record["denominator"]

    if b == 1:
        return str(a)

    if as_mixed and abs(a) >= b:
        whole, remaining = divmod(abs(a), b)
        sign = "-" if a < 0 else ""

        if remaining == 0:
            return sign + str(whole)

        return "%s%d %d/%d" % (sign, whole, remaining, b)

    return "%d/%d" % (a, b)


def expression(terms, operations, as_mixed=False):
    pieces = [written(terms[0], as_mixed)]

    for operation, term in zip(operations, terms[1:]):
        text = written(term, as_mixed)
        if term["numerator"] < 0:
            text = "(" + text + ")"
        pieces.append(operation)
        pieces.append(text)

    return " ".join(pieces)


# ---- Shared partitions -----------------------------------------------

def common_denominator(terms):
    denominator = 1

    for term in terms:
        current = term["denominator"]
        denominator = denominator * current // gcd(denominator, current)

    return denominator


def rescale(term, denominator):
    original = term["denominator"]

    if denominator <= 0 or denominator % original:
        raise ValueError("Target must be a positive denominator multiple")

    return part(
        term["numerator"] * (denominator // original),
        denominator,
    )


# ---- Alternative mixed-number strategy -------------------------------

def exchange_record(left, right):
    if value(left) <= value(right) or value(right) < 0:
        return None

    denominator = common_denominator((left, right))
    a = rescale(left, denominator)["numerator"]
    b = rescale(right, denominator)["numerator"]

    whole_a, remainder_a = divmod(a, denominator)
    whole_b, remainder_b = divmod(b, denominator)

    if whole_a == 0 or remainder_a >= remainder_b:
        return None

    return {
        "denominator": denominator,
        "left_whole": whole_a,
        "left_units": remainder_a,
        "right_whole": whole_b,
        "right_units": remainder_b,
        "exchanged_whole": whole_a - 1,
        "exchanged_units": remainder_a + denominator,
        "answer_whole": whole_a - 1 - whole_b,
        "answer_units": remainder_a + denominator - remainder_b,
    }


def exchange_working(record):
    d = record["denominator"]

    def quantity(whole, units):
        if not units:
            return str(whole)
        if not whole:
            return "%d/%d" % (units, d)
        return "%d %d/%d" % (whole, units, d)

    left = quantity(record["left_whole"], record["left_units"])
    right = quantity(record["right_whole"], record["right_units"])
    exchanged = quantity(
        record["exchanged_whole"], record["exchanged_units"]
    )
    answer = quantity(record["answer_whole"], record["answer_units"])

    return [
        "Alternative method: exchange one whole.",
        "%s = %s" % (left, exchanged),
        "%s - %s = %s" % (exchanged, right, answer),
    ]


# ---- Additive arithmetic ---------------------------------------------

def additive(terms, operations):
    terms = [
        part(term["numerator"], term["denominator"])
        for term in terms
    ]
    operations = list(operations)

    if len(terms) < 2 or len(operations) != len(terms) - 1:
        raise ValueError("Supply an operation between every pair of terms")

    if any(operation not in ("+", "-") for operation in operations):
        raise ValueError("Expected addition or subtraction")

    denominator = common_denominator(terms)
    converted = [rescale(term, denominator) for term in terms]

    numerator = converted[0]["numerator"]
    running = [numerator]

    for operation, term in zip(operations, converted[1:]):
        amount = term["numerator"]
        numerator += amount if operation == "+" else -amount
        running.append(numerator)

    raw = part(numerator, denominator)
    answer = reduced(value(raw))

    result = {
        "task": "additive",
        "terms": terms,
        "operations": operations,
        "denominator": denominator,
        "converted": converted,
        "running_numerators": running,
        "unreduced": raw,
        "value": answer,
    }

    if operations == ["-"]:
        exchange = exchange_record(*terms)
        if exchange is not None:
            result["exchange"] = exchange

    return result


def additive_working(model, mixed_input=False, mixed_answer=False):
    terms = model["terms"]
    converted = model["converted"]
    operations = model["operations"]
    denominator = model["denominator"]
    lines = []

    original = expression(terms, operations, mixed_input)
    improper = expression(terms, operations)
    shared = expression(converted, operations)

    if original != improper:
        lines.append("Convert mixed numbers to improper fractions.")
        lines.append(improper)

    if improper != shared:
        lines.append("Use %d as a common denominator." % denominator)
        lines.append(shared)

    signed = [str(converted[0]["numerator"])]

    for operation, term in zip(operations, converted[1:]):
        number = term["numerator"]
        signed.append(operation)
        signed.append("(%d)" % number if number < 0 else str(number))

    raw = written(model["unreduced"])
    lines.append("(%s)/%d = %s" % (
        " ".join(signed), denominator, raw
    ))

    simple = written(model["value"])
    if simple != raw:
        lines.append("Simplify: %s = %s" % (raw, simple))

    if mixed_answer:
        final = written(model["value"], True)
        if final != simple:
            lines.append("%s = %s" % (simple, final))

    if "exchange" in model and mixed_input:
        lines.extend(exchange_working(model["exchange"]))
        final = written(model["value"], mixed_answer)
        lines.append("The simplified answer is " + final + ".")

    return lines