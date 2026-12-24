"""Factorising from common factors to Higher parameter problems.

Role: clean · Part of: questionbank/ladders · Pure

The first seven stages use cross-tier forms. The final four are Higher.
Each seed selects related examples using a private random stream.
"""

from math import gcd
from random import Random
from .factorisation import (
    common, monic, quadratic, difference, repeated,
    incomplete, error, missing, reverse, parameter,
    rectangle, dimensions, mental,
)

TOPIC = "Factorising"
VERSION = 1


def make(r):
    pick = r.randint
    k, m, n = r.sample(range(2, 10), 3)
    a, b = sorted(r.sample(range(2, 13), 2))
    letter_coefficient = r.choice([
        coefficient for coefficient in range(1, 6)
        if gcd(coefficient, a) == 1
    ])

    yield "Common factors", [
        common("numeric", k, "", [(1, "x"), (a, "")]),
        common("numeric", k, "", [(1, "x"), (-a, "")]),
        common("letter", 1, "x", [(letter_coefficient, "x"), (-a, "")]),
        common("combined", k, "x", [(letter_coefficient, "x"), (-a, "")]),
    ]

    odd = r.choice([3, 5, 7, 9, 11])
    yield "Highest common factors", [
        common("combined", m, "x", [(2, "x"), (odd, "")]),
        common("powers", m, "xx", [(2, "x"), (odd, "")]),
        common("variables", m, "x", [(2, "x"), (odd, "y")]),
        common("variables", m, "xy", [(2, "x"), (odd, "y")]),
    ]

    d = pick(2, 8)
    yield "Three terms and negative factors", [
        common("three_terms", n, "", [(1, "x"), (d, "y"), (b, "")]),
        common("three_terms", n, "x", [(1, "x"), (-d, "y"), (b, "")]),
        common("three_terms", n, "xy", [(1, "x"), (-d, "y"), (b, "")]),
        common("negative", -n, "x", [(1, "x"), (-d, "")]),
    ]

    u, v, w = sorted(r.sample(range(1, 11), 3))
    yield "Quadratics with a positive constant", [
        monic("positive", u, v),
        monic("positive", u, w),
        monic("negative_middle", -u, -w),
        monic("negative_middle", -v, -w),
    ]

    root = r.choice([-1, 1]) * pick(2, 13)
    yield "Mixed signs and perfect squares", [
        monic("negative_constant", u, -w),
        monic("negative_constant", -u, w),
        monic("square", root, root),
        monic("reordered", -u, -v),
    ]

    square = pick(2, 20)
    yield "Difference of squares and checking work", [
        difference("monic", 1, square),
        difference("monic", 1, square + pick(1, 5)),
        incomplete(k, b),
        error(a, b),
    ]

    yield "Missing terms, lengths and mental maths", [
        missing(a, b),
        rectangle(m, d),
        dimensions(v, w),
        mental(r.choice([50, 100, 150, 200, 500]), pick(1, 9)),
    ]

    p = r.choice([1, 3, 5, 7, 9])
    q = r.choice([1, 2, 4, 5, 7, 8])
    t = pick(2, 8)
    yield "Higher · Non-monic quadratics", [
        quadratic("positive", 2, p, 1, t),
        quadratic("positive", 3, q, 1, t),
        quadratic("signed", 3, -q, 1, t),
        quadratic("signed", 2, p, 3, -q),
    ]

    lead, constant = r.choice([
        (lead, constant)
        for lead in range(2, 7)
        for constant in range(1, 12)
        if gcd(lead, constant) == 1
    ])
    signed = r.choice([-constant, constant])
    yield "Higher · Special products", [
        quadratic("perfect_square", lead, signed, lead, signed),
        difference("coefficient", lead, constant),
        difference("variables", lead, constant, variables=True),
        quadratic("two_variables", 2, p, 3, -q, two_variables=True),
    ]

    yield "Higher · Factorise fully", [
        quadratic("common_first", 2, p, 1, t, scale=k),
        quadratic("common_first", 2, -p, 1, t, scale=m),
        difference("common", 1, b, scale=n),
        difference("common", 3, q, scale=m, variables=True),
    ]

    first, second = r.choice([
        (first, second)
        for first in range(2, 7)
        for second in range(1, 10)
        if gcd(first, second) == 1
    ])
    yield "Higher · Challenge and parameters", [
        reverse(k, b),
        repeated(1, pick(2, 10)),
        repeated(first, second),
        parameter(r.choice([
            3, 4, 5, 6, 7, 8, 9, 10, 11, 12,
            13, 14, 15, 16, 17, 18, 19, 20, 21, 22,
            23, 24, 25, 26, 27, 28, 30,
        ])),
    ]


def signature(item):
    return str((item.get("prompt", item["expression"]), item.get("figure")))


def sections(seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("Choose a non-negative integer seed")
    reference = list(make(Random(0)))
    if seed == 0:
        yield from reference
        return
    reserved = {signature(q) for _, rows in reference for q in rows}
    random = Random(seed)
    for attempt in range(10000):
        groups = list(make(random))
        visible = [signature(q) for _, rows in groups for q in rows]
        if len(set(visible)) == len(visible) and reserved.isdisjoint(visible):
            yield from groups
            return
    raise ValueError("Could not construct a fresh Factorising set")