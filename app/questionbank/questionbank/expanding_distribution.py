"""Understanding distribution, stages 1-7 of Expanding v2.

Role: generate · Part of: questionbank/expanding · Pure
"""

from fractions import Fraction as F
from random import Random

from . import expanding_plan as plan
from .expanding_model import term, constant as C, x as X, linear
from .expanding_questions import distribute, diagnose, signature


def build(r):
    reference = r is None

    if reference:
        a, b, c, k, d = 2, 3, 7, 5, 2
    else:
        a, k = r.sample(range(2, 10), 2)
        b, c = sorted(r.sample(range(2, 13), 2))
        d = r.randint(2, 7)

    first = [
        distribute("one.positive", C(a), linear(1, b)),
        distribute("one.positive", C(a), linear(1, c)),
        distribute("one.positive", C(k), linear(1, c)),
        distribute("one.coefficient", C(k), linear(d, c)),
    ]

    if reference:
        a, b, c, d = 3, 4, 2, 5
    else:
        a = r.randint(2, 9)
        b = r.randint(2, 12)
        c = r.randint(2, 6)
        d = r.randint(2, 10)

    area = [
        distribute(
            "one.area_partition", C(a), linear(1, b), area=True
        ),
        distribute(
            "one.area_partition", C(a), linear(c, b), area=True
        ),
        distribute(
            "one.coefficient", C(a), linear(c, d)
        ),
        diagnose(
            "one.error", C(a+1), linear(c, d), "incomplete"
        ),
    ]

    if reference:
        a, b, c, k, d = 4, 3, 2, 7, 3
    else:
        a, k = r.sample(range(2, 10), 2)
        b = r.randint(2, 12)
        c, d = r.sample(range(2, 8), 2)

    subtraction = [
        distribute("one.subtract", C(a), linear(1, -b)),
        distribute("one.coefficient", C(a), linear(c, -b)),
        distribute("one.reversed", C(a), [C(b), X(-c)]),
        distribute(
            "one.two_variables",
            C(k),
            [term(d, a=1), term(-c, b=1)],
        ),
    ]

    if reference:
        a, b, c = 3, 4, 2
    else:
        a = r.randint(2, 9)
        b = r.randint(2, 14)
        c = r.randint(2, 8)

    signs = [
        distribute("one.negative_one", C(-1), linear(1, b)),
        distribute("one.negative", C(-a), linear(1, b)),
        distribute("one.double_negative", C(-a), linear(1, -b)),
        diagnose(
            "one.sign_error", C(-a), linear(c, -b), "sign"
        ),
    ]

    if reference:
        a, b, c = 2, 5, 3
    else:
        a = r.randint(2, 8)
        b = r.randint(2, 16)
        c = r.randint(2, 7)

    variable = [
        distribute("one.variable", X(), linear(1, b)),
        distribute("one.monomial", X(a), linear(1, b)),
        distribute("one.monomial", X(a), linear(c, -b)),
        distribute("one.monomial", X(-a), linear(c, -b)),
    ]

    if reference:
        a, b, c, d = 3, 2, 5, 4
    else:
        a = r.randint(2, 8)
        b, c, d = r.sample(range(2, 11), 3)

    several = [
        distribute(
            "one.two_variables", C(a),
            [X(b), term(c, y=1)],
        ),
        distribute(
            "one.three_terms", C(a),
            [X(b), term(c, y=1), C(-d)],
        ),
        distribute(
            "one.three_terms", C(-a),
            [X(b, 2), X(-c), C(d)],
        ),
        distribute(
            "one.monomial", X(a),
            [X(b, 2), X(-c), C(d)],
        ),
    ]

    if reference:
        a, b, c, d = 2, 3, 4, 5
    else:
        a, b = r.choice(((2, 3), (3, 4), (3, 5), (4, 5), (5, 6)))
        c, d = r.sample(range(2, 10), 2)

    fractions = [
        distribute(
            "one.fraction", C(F(1, a)), linear(a*c, a*d)
        ),
        distribute(
            "one.fraction", C(F(a, b)), linear(b*c, b*d)
        ),
        distribute(
            "one.fraction", C(F(a, b)), linear(b*c, -(b*d+1))
        ),
        distribute(
            "one.fraction", C(F(-a, b)),
            linear(b*c+1, -(b*d+1)),
        ),
    ]

    return [
        first, area, subtraction, signs,
        variable, several, fractions,
    ]


def visible(groups):
    return [signature(q) for rows in groups for q in rows]


def sections(seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")

    reference = build(None)
    reserved = set(visible(reference))

    if seed == 0:
        groups = reference
    else:
        for attempt in range(500):
            r = Random(
                "expanding.distribution.%d.%d" % (seed, attempt)
            )
            groups = build(r)
            current = visible(groups)

            if (
                len(set(current)) == 28
                and reserved.isdisjoint(current)
            ):
                break
        else:
            raise ValueError("Could not construct fresh distribution")

    if len(set(visible(groups))) != 28:
        raise ValueError("Repeated distribution prompt")

    for stage, rows in enumerate(groups, 1):
        for position, q in enumerate(rows, 1):
            if q["form"] != plan.expected_form(stage, position):
                raise ValueError("Incorrect distribution placement")

        yield plan.STAGES[stage-1][0], rows