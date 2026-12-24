"""Linear equation questions with exact answers and reusable working.

Role: clean · Part of: questionbank/linear · Pure

Authored expressions use explicit multiplication. Display strings retain
brackets and operation order. The equation record preserves exact truth.
Working is stored separately and never enters the student projection.
"""

from fractions import Fraction
from math import gcd
import re

from .linear_model import equation, reduce_expression

VERSION = 1


def display(source):
    """Remove multiplication stars where conventional notation is clear."""
    source = str(source)
    source = re.sub(r"(?<=[0-9)])\*(?=[x(])", "", source)
    return source


def term(coefficient):
    if coefficient == 1:
        return "x"
    if coefficient == -1:
        return "-x"
    return str(coefficient) + "*x"


def linear(coefficient, constant=0):
    if not coefficient:
        return str(constant)
    result = term(coefficient)
    if constant:
        result += (" + " if constant > 0 else " - ") + str(abs(constant))
    return result


def bracket(scale, coefficient, constant):
    prefix = "" if scale == 1 else "-" if scale == -1 else str(scale) + "*"
    return prefix + "(" + linear(coefficient, constant) + ")"


def fraction(numerator, denominator):
    if denominator <= 0:
        raise ValueError("Use a positive denominator")
    numerator = str(numerator)
    if " " in numerator:
        numerator = "(" + numerator + ")"
    return numerator + "/" + str(denominator)


def common_denominator(values):
    result = 1
    for value in values:
        denominator = value.denominator
        result = result * denominator // gcd(result, denominator)
    return result


def working(record):
    """Give an exact route through collecting, balancing and dividing."""
    left = reduce_expression(record["left"])
    right = reduce_expression(record["right"])
    a, b = left.coefficient, left.constant
    c, d = right.coefficient, right.constant
    multiplier = common_denominator((a, b, c, d))
    steps = []
    previous = display(record["left"]) + " = " + display(record["right"])

    def add(action, lhs, rhs):
        nonlocal previous
        rendered = display(lhs) + " = " + display(rhs)
        if rendered != previous:
            steps.append({
                "action": action,
                "left": str(lhs),
                "right": str(rhs),
                "display": rendered,
            })
            previous = rendered

    if multiplier != 1:
        a, b, c, d = [
            int(value * multiplier) for value in (a, b, c, d)
        ]
        add(
            "Simplify both sides and clear denominators by multiplying by %d."
            % multiplier,
            linear(a, b),
            linear(c, d),
        )
    else:
        a, b, c, d = map(int, (a, b, c, d))
        add("Expand and collect where needed.", linear(a, b), linear(c, d))

    if not a and c:
        a, b, c, d = c, d, a, b
        add(
            "Write the unknown on the left.",
            linear(a, b),
            linear(c, d),
        )

    if c:
        add(
            "Subtract %s from both sides." % display(term(c))
            if c > 0 else
            "Add %s to both sides." % display(term(-c)),
            linear(a - c, b),
            str(d),
        )

    coefficient = a - c
    constant = d - b
    if b:
        add(
            "Subtract %d from both sides." % b
            if b > 0 else
            "Add %d to both sides." % (-b),
            linear(coefficient),
            str(constant),
        )

    if coefficient:
        answer = Fraction(constant, coefficient)
        if coefficient != 1:
            add(
                "Divide both sides by %d." % coefficient,
                "x",
                str(answer),
            )

    return steps


def problem(family, key, left, right, expected=None, **fields):
    """Create one equation item, checking the intended answer when supplied."""
    left, right = str(left), str(right)
    record = equation(left, right)
    solution = record["solution"]
    if solution["kind"] != "unique":
        raise ValueError("An ordinary equation needs one solution: %r" % record)

    answer = solution["value"]
    if expected is not None and Fraction(answer) != Fraction(expected):
        raise ValueError(
            "Expected %s but found %s for %s = %s"
            % (expected, answer, left, right)
        )

    expression = display(left) + " = " + display(right)
    return dict(
        form="algebra.linear_" + family + "." + key,
        version=VERSION,
        expression=expression,
        result="x = " + answer,
        equation=record,
        working=working(record),
        **fields
    )


def check_candidate(coefficient, answer, candidate):
    item = problem(
        "one_step", "check",
        term(coefficient), coefficient * answer, answer,
    )
    actual = coefficient * candidate
    target = coefficient * answer
    correct = actual == target
    item.update(
        candidate=candidate,
        prompt=[
            "A student suggests that x = %d." % candidate,
            item["expression"],
            "Use substitution to decide whether the student is correct.",
        ],
        solution=[
            "x = %d" % answer,
            "%s Substitution gives %d on the left and %d on the right."
            % ("Correct." if correct else "Incorrect.", actual, target),
        ],
    )
    return item