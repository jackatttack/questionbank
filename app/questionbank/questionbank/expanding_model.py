"""Exact polynomial arithmetic for teaching expansion.

Role: clean · Part of: questionbank/expanding · Pure

A monomial retains its rational coefficient and variable powers.
Products remain available before collection.
All public records survive JSON serialisation.
"""

from fractions import Fraction
from functools import lru_cache


VARIABLES = "xyabkn"
SUPERSCRIPT = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def exact(number):
    if type(number) is int:
        return Fraction(number)

    if isinstance(number, Fraction):
        return number

    raise TypeError("Expected an integer or an exact fraction")


def term(coefficient, **powers):
    coefficient = exact(coefficient)

    if any(name not in VARIABLES or len(name) != 1 for name in powers):
        raise ValueError("Unsupported polynomial variable")

    if any(
        type(power) is not int or power < 0
        for power in powers.values()
    ):
        raise ValueError("Expected non-negative integer powers")

    return {
        "numerator": coefficient.numerator,
        "denominator": coefficient.denominator,
        "powers": {
            name: powers[name]
            for name in VARIABLES
            if powers.get(name, 0)
        },
    }


@lru_cache(maxsize=4096)
def fraction(numerator, denominator):
    return Fraction(numerator, denominator)


def coefficient(t):
    return fraction(t["numerator"], t["denominator"])


def identity(t):
    return tuple(t["powers"].get(name, 0) for name in VARIABLES)


def degree(t):
    return sum(t["powers"].values())


def constant(n):
    return term(n)


def x(n=1, power=1):
    return term(n, x=power)


def linear(a, b):
    return [t for t in (x(a), constant(b)) if coefficient(t)]


def multiply(left, right):
    powers = {
        name: left["powers"].get(name, 0)
        + right["powers"].get(name, 0)
        for name in VARIABLES
    }

    return term(
        coefficient(left)*coefficient(right),
        **powers
    )


def negate(t):
    return term(-coefficient(t), **t["powers"])


def collect(terms):
    buckets = {}

    for t in terms:
        key = identity(t)
        buckets[key] = buckets.get(key, Fraction(0)) + coefficient(t)

    ordered = sorted(
        buckets,
        key=lambda key: (sum(key), key),
        reverse=True,
    )

    return [
        term(
            buckets[key],
            **dict(zip(VARIABLES, key))
        )
        for key in ordered
        if buckets[key]
    ]


@lru_cache(maxsize=4096)
def letters_of(powers):
    result = ""

    for name, power in zip(VARIABLES, powers):
        if power:
            result += name
            if power != 1:
                result += str(power).translate(SUPERSCRIPT)

    return result


def letters(t):
    return letters_of(identity(t))


def unsigned(t):
    number = abs(coefficient(t))
    variables = letters(t)

    if number == 1 and variables:
        return variables

    return str(number) + variables


def written(terms):
    parts = []

    for t in terms:
        c = coefficient(t)
        if not c:
            continue

        if not parts:
            prefix = "-" if c < 0 else ""
        else:
            prefix = " - " if c < 0 else " + "

        parts.append(prefix + unsigned(t))

    return "".join(parts) or "0"


def factor(terms):
    return "(" + written(terms) + ")"


def multiplier(t):
    if not t["powers"]:
        c = coefficient(t)

        if c == -1:
            return "-"

        if c == 1:
            return ""

    return written([t])


def evaluate(terms, values):
    total = Fraction(0)

    for t in terms:
        number = coefficient(t)
        for name, power in t["powers"].items():
            number *= exact(values[name]) ** power
        total += number

    return total


def product(left, right):
    left = list(left)
    right = list(right)

    if not left or not right:
        raise ValueError("A product needs two non-empty factors")

    cells = [
        [multiply(a, b) for b in right]
        for a in left
    ]

    products = [
        t for row in cells for t in row
    ]

    result = collect(products)

    return {
        "left": left,
        "right": right,
        "cells": cells,
        "products": products,
        "result": result,
        "uncollected": written(products),
        "expanded": written(result),
    }


def successive(factors):
    factors = [list(group) for group in factors]

    if len(factors) < 2:
        raise ValueError("Expected at least two factors")

    current = factors[0]
    stages = []

    for group in factors[1:]:
        stage = product(current, group)
        stages.append(stage)
        current = stage["result"]

    return {
        "factors": factors,
        "stages": stages,
        "result": current,
        "expanded": written(current),
    }


def combine(groups):
    products = []
    for group in groups:
        products.extend(group)

    result = collect(products)

    return {
        "products": products,
        "result": result,
        "uncollected": written(products),
        "expanded": written(result),
    }


def grid(record, completed=False):
    """Separate visible headings from private cell calculations."""
    drawing = {
        "shape": "multiplication_grid",
        "rows": [written([t]) for t in record["left"]],
        "columns": [written([t]) for t in record["right"]],
    }

    if completed:
        drawing["cells"] = [
            [written([t]) for t in row]
            for row in record["cells"]
        ]

    return drawing


def area_partition(record, completed=False):
    if len(record["left"]) != 1:
        raise ValueError("Expected one rectangle height")

    if any(
        coefficient(t) <= 0
        for t in record["left"] + record["right"]
    ):
        raise ValueError("Area partitions require positive terms")

    drawing = {
        "shape": "area_partition",
        "height": written(record["left"]),
        "widths": [written([t]) for t in record["right"]],
    }

    if completed:
        drawing["areas"] = [
            written([t]) for t in record["products"]
        ]

    return drawing