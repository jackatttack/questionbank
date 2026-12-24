"""Exact surd products and conjugate reasoning.

Role: generate · Part of: questionbank/expanding · Pure

A term [a, d] represents a times the square root of d.
Radicand one represents an ordinary integer.
Authored inputs retain their original square factors.
"""

from random import Random
from math import isqrt
from copy import deepcopy

from . import connections
from . import expanding_plan as plan
from .expanding_questions import item, maths, words, signature


# ---- Exact arithmetic ------------------------------------------------


def term(a, d=1):
    if type(a) is not int or type(d) is not int or d < 1:
        raise ValueError("Expected an integer and positive radicand")

    return [a, d]


def simplify(t):
    a, d = t

    if not a:
        return [0, 1]

    for factor in range(isqrt(d), 1, -1):
        square = factor*factor

        if d % square == 0:
            return [a*factor, d//square]

    return [a, d]


def multiply(left, right):
    a, d = left
    b, e = right
    return simplify(term(a*b, d*e))


def collect(terms):
    buckets = {}

    for t in terms:
        a, d = simplify(t)
        buckets[d] = buckets.get(d, 0) + a

    return [
        term(buckets[d], d)
        for d in sorted(buckets)
        if buckets[d]
    ]


def written(terms):
    parts = []

    for a, d in terms:
        if not a:
            continue

        if parts:
            sign = " - " if a < 0 else " + "
        else:
            sign = "-" if a < 0 else ""

        if d == 1:
            body = str(abs(a))
        else:
            body = (
                (str(abs(a)) if abs(a) != 1 else "")
                + "sqrt(%d)" % d
            )

        parts.append(sign + body)

    return "".join(parts) or "0"


def bracket(terms):
    return "(" + written(terms) + ")"


def factor(t):
    value = written([t])
    return "(" + value + ")" if t[0] < 0 else value


def product(left, right):
    cells = []
    raw = []
    products = []

    for first in left:
        row = []

        for second in right:
            a, d = first
            b, e = second

            original = term(a*b, d*e)
            result = simplify(original)

            raw.append(original)
            products.append(result)
            row.append(result)

        cells.append(row)

    result = collect(products)

    return {
        "left": deepcopy(left),
        "right": deepcopy(right),
        "cells": cells,
        "raw": raw,
        "products": products,
        "result": result,
        "expanded": written(result),
    }


def grid(record):
    return {
        "shape": "multiplication_grid",
        "rows": [
            written([t]) for t in record["left"]
        ],
        "columns": [
            written([t]) for t in record["right"]
        ],
        "cells": [
            [written([t]) for t in row]
            for row in record["cells"]
        ],
    }


# ---- Worked products -------------------------------------------------


def product_steps(record):
    steps = []

    for i, first in enumerate(record["left"]):
        for j, second in enumerate(record["right"]):
            final = record["cells"][i][j]

            raw = term(
                first[0]*second[0],
                first[1]*second[1],
            )

            line = (
                factor(first)
                + " × "
                + factor(second)
                + " = "
            )

            if raw != final:
                line += written([raw]) + " = "

            line += written([final])

            steps.append(maths(line))

    return steps


def connect(q, expanding, surds, intention,
            capabilities, proof=False):

    q["demand"] = connections.demand(
        "expanding.surds",
        {
            "expanding": expanding,
            "surds": surds,
        },
        capabilities,
        intention,
        reasoning="justification" if proof else "direct",
        requested="integer proof" if proof else "exact expression",
        strategies=(
            "distribution",
            "simplify square factors",
            "collect like surds",
        ),
    )

    return q


def expansion(key, left, right, hidden=False):
    original_left = deepcopy(left)
    original_right = deepcopy(right)

    source = (
        written(left) if len(left) == 1 else bracket(left)
    ) + bracket(right)

    steps = []

    if hidden:
        steps.append(words(
            "Simplify the individual surds before expanding."
        ))

        for t in left + right:
            clean = simplify(t)

            if clean != t:
                steps.append(maths(
                    written([t]) + " = " + written([clean])
                ))

        left = [simplify(t) for t in left]
        right = [simplify(t) for t in right]

        steps.append(maths(bracket(left) + bracket(right)))

    record = product(left, right)

    record.update(
        task="surd_" + key,
        original_left=original_left,
        original_right=original_right,
        hidden=hidden,
    )

    if key == "conjugate":
        steps.append(words(
            "The brackets contain the same two terms "
            "with opposite signs between them."
        ))
    elif key == "single":
        steps.append(words(
            "Multiply both terms inside the bracket by the surd."
        ))
    else:
        steps.append(words(
            "Multiply every term in the first bracket "
            "by every term in the second."
        ))

    steps.extend(product_steps(record))

    expanded = written(record["products"])
    answer = record["expanded"]

    if expanded != answer:
        steps.append(maths(expanded))

        if key == "conjugate":
            steps.append(words(
                "The surd cross products cancel. "
                "Only the difference of the squares remains."
            ))
        else:
            steps.append(words(
                "Collect the integer terms and the like surds."
            ))

    steps.append(maths(answer))

    prompt = [
        "Expand and simplify fully.",
        source,
        "Give an exact answer without using a calculator.",
    ]

    if key == "conjugate":
        prompt[-1] = (
            "Explain why the answer is an integer."
        )

    q = item(
        "surd." + key,
        source, answer, record, steps,
        prompt=prompt,
        explanation=grid(record) if len(left) == 2 else None,
    )

    if key == "conjugate":
        q["solution"] = [
            answer,
            "The two surd cross products cancel.",
        ]

    levels = {
        "single": (1, 2),
        "double": (2, 2),
        "collect": (2, 4 if hidden else 3),
        "conjugate": (3, 3),
    }

    a, b = levels[key]

    intentions = {
        "single": "Apply distribution to an irrational multiplier.",
        "double": "Recognise ordinary expansion inside exact arithmetic.",
        "collect": "Simplify products before collecting like surds.",
        "conjugate": "Explain the cancellation of irrational terms.",
    }

    return connect(
        q, a, b, intentions[key],
        ["expand brackets", "multiply surds", "simplify surds"],
    )


# ---- Conjugate cubes -------------------------------------------------


def cube_record(a, d, sign):
    base = [term(a), term(sign, d)]

    square = product(base, base)
    cube = product(square["result"], base)

    return {
        "base": base,
        "square": square,
        "cube": cube,
    }


def cube_proof(a, d):
    positive = cube_record(a, d, 1)
    negative = cube_record(a, d, -1)

    plus = bracket(positive["base"])
    minus = bracket(negative["base"])

    source = plus + "³ + " + minus + "³"

    combined = collect(
        positive["cube"]["result"]
        + negative["cube"]["result"]
    )

    if len(combined) != 1 or combined[0][1] != 1:
        raise ValueError("Expected an integer sum")

    answer = written(combined)

    steps = [
        words("First square the positive bracket."),
        maths(plus + "² = " + positive["square"]["expanded"]),
        words("Multiply by the original bracket once more."),
        maths(
            bracket(positive["square"]["result"]) + plus
        ),
        maths(written(positive["cube"]["products"])),
        maths(plus + "³ = " + positive["cube"]["expanded"]),
        words("Repeat with the negative bracket."),
        maths(minus + "² = " + negative["square"]["expanded"]),
        maths(
            bracket(negative["square"]["result"]) + minus
        ),
        maths(written(negative["cube"]["products"])),
        maths(minus + "³ = " + negative["cube"]["expanded"]),
        words("Add the two exact expansions."),
        maths(
            bracket(positive["cube"]["result"])
            + " + "
            + bracket(negative["cube"]["result"])
        ),
        words(
            "The irrational terms are equal and opposite. "
            "Their sum is zero, leaving an integer."
        ),
        maths(answer),
    ]

    record = {
        "task": "surd_cube_proof",
        "a": a,
        "d": d,
        "positive": positive,
        "negative": negative,
        "result": combined,
    }

    q = item(
        "surd.proof",
        source, answer, record, steps,
        prompt=[
            "Prove that the following expression is an integer.",
            source,
            "Find its exact value without using a calculator.",
        ],
    )

    q["solution"] = [
        answer,
        "The irrational terms in the two cubes cancel.",
    ]

    return connect(
        q, 4, 5,
        "Use symmetry to justify an exact integer result.",
        [
            "expand a cube",
            "multiply surds",
            "collect like terms",
            "prove cancellation",
        ],
        proof=True,
    )


# ---- Authored and parallel sets --------------------------------------


ROOTS = (2, 3, 5, 6, 7, 10, 11, 13)


def build(r):
    if r is None:
        single = (3, 2, 4)
        double = (3, 2, 5)
        mixed = (2, 3, 2, 2)
        conjugate = (3, 5, 2, 3)
        hidden = (2, 3, 2, 2)
        proof = (2, 3)
    else:
        pick = r.randint

        single = (
            pick(2, 7), r.choice(ROOTS), pick(2, 9),
        )

        a, b = r.sample(range(2, 10), 2)
        double = (a, b, r.choice(ROOTS))

        p, q = r.sample((2, 3, 5, 7, 11), 2)

        mixed = (
            pick(2, 5), p, q, pick(2, 5),
        )

        p, q = r.sample((2, 3, 5, 7, 11), 2)

        a, b = pick(2, 6), pick(2, 6)

        if a*a*p < b*b*q:
            a, b, p, q = b, a, q, p

        conjugate = (a, p, b, q)

        p, q = r.sample((2, 3, 5, 7), 2)
        hidden = (p, q, pick(2, 4), pick(2, 4))

        proof = (pick(2, 7), r.choice(ROOTS))

    k, d, n = single

    first = expansion(
        "single",
        [term(k, d)],
        [term(n), term(1, d)],
    )

    a, b, d = double

    second = expansion(
        "double",
        [term(a), term(1, d)],
        [term(b), term(1, d)],
    )

    a, p, q, b = mixed

    third = expansion(
        "collect",
        [term(a, p), term(1, q)],
        [term(1, p), term(-b, q)],
    )

    a, p, b, q = conjugate

    fourth = expansion(
        "conjugate",
        [term(a, p), term(b, q)],
        [term(a, p), term(-b, q)],
    )

    p, q, u, v = hidden

    fifth = expansion(
        "collect",
        [term(1, p*u*u), term(1, q)],
        [term(1, p), term(1, q*v*v)],
        hidden=True,
    )

    sixth = cube_proof(*proof)

    return [first, second, third, fourth, fifth, sixth]


def questions(seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")

    reference = build(None)

    if seed == 0:
        return reference

    reserved = {signature(q) for q in reference}

    for attempt in range(500):
        r = Random(
            "expanding.surds.%d.%d" % (seed, attempt)
        )

        rows = build(r)

        visible = {signature(q) for q in rows}

        if len(visible) != 6:
            continue

        if not reserved.isdisjoint(visible):
            continue

        if len({q["result"] for q in rows[:4]}) != 4:
            continue

        if len(rows[2]["expansion_model"]["result"]) != 2:
            continue

        return rows

    raise ValueError("Unable to construct fresh surd practice")


def stage(seed):
    rows = questions(seed)[:4]

    for position, q in enumerate(rows, 1):
        if q["form"] != plan.expected_form(22, position):
            raise ValueError("Incorrect surd placement")

    return plan.STAGES[21][0], rows


def challenges(seed):
    rows = questions(seed)[4:]

    for position, q in enumerate(rows, 2):
        if q["form"] != plan.expected_form(25, position):
            raise ValueError("Incorrect surd challenge placement")

    return rows