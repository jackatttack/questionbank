"""Higher algebra for Expanding brackets v2.

Role: generate · Part of: questionbank/expanding · Pure

Nested distribution, multivariable products, quadratic-linear
products, triple brackets and strategic expansion.
"""

from random import Random

from . import expanding_model as m
from . import expanding_plan as plan
from .expanding_questions import (
    item, words, maths, signature, product_text,
)


C = m.constant
X = m.x
L = m.linear


def Y(n=1):
    return m.term(n, y=1)


def quadratic(a, b, c):
    return [
        t for t in (X(a, 2), X(b), C(c))
        if m.coefficient(t)
    ]


def multiplication_steps(record):
    steps = []

    for i, first in enumerate(record["left"]):
        for j, second in enumerate(record["right"]):
            steps.append(maths(
                product_text(first, second)
                + " = "
                + m.written([record["cells"][i][j]])
            ))

    return steps


# ---- Nested distribution --------------------------------------------


def nested(k, a, b, c, d):
    inner = L(c, d)

    first = m.product([C(b)], inner)
    collected = m.combine([
        [X(a)],
        first["result"],
    ])

    final = m.product([C(k)], collected["result"])

    middle = (
        m.written([X(a)])
        + (" + " if b > 0 else " - ")
        + m.multiplier(C(abs(b)))
        + m.factor(inner)
    )

    source = m.multiplier(C(k)) + "(" + middle + ")"

    record = {
        "task": "nested",
        "parameters": [k, a, b, c, d],
        "inner": first,
        "collected": collected,
        "outer": final,
        "result": final["result"],
    }

    steps = [
        words("Work from the innermost bracket outwards."),
        maths(
            m.multiplier(C(b)) + m.factor(inner)
            + " = " + first["expanded"]
        ),
        words("Substitute this expansion into the outer bracket."),
        maths(
            m.multiplier(C(k))
            + "(" + collected["uncollected"] + ")"
        ),
        words("Collect the terms inside the remaining bracket."),
        maths(
            m.multiplier(C(k)) + m.factor(collected["result"])
        ),
        words("Multiply both terms by the outside factor."),
        maths(final["expanded"]),
    ]

    return item(
        "collect.nested",
        source,
        final["expanded"],
        record,
        steps,
    )


# ---- Two variables ---------------------------------------------------


def two_variables(a, b, c, d):
    left = [X(a), Y(b)]
    right = [X(c), Y(d)]

    record = m.product(left, right)

    record.update(
        task="two_variables",
        parameters=[a, b, c, d],
    )

    source = m.factor(left) + m.factor(right)

    steps = [
        words(
            "Multiply each term in the first bracket "
            "by both terms in the second."
        ),
    ]

    steps.extend(multiplication_steps(record))

    steps.extend([
        maths(record["uncollected"]),
        words(
            "The two xy terms are like terms. "
            "The squared terms involve different variables "
            "and must remain separate."
        ),
        maths(record["expanded"]),
    ])

    return item(
        "two.two_variables",
        source,
        record["expanded"],
        record,
        steps,
        explanation=m.grid(record, True),
    )


# ---- Quadratic times linear ------------------------------------------


def quadratic_linear(a, b, c, d, e, supported=False):
    left = quadratic(a, b, c)
    right = L(d, e)

    record = m.product(left, right)

    record.update(
        task="quadratic_linear",
        parameters=[a, b, c, d, e],
    )

    source = m.factor(left) + m.factor(right)

    steps = [
        words(
            "Each of the three terms in the quadratic "
            "multiplies both terms in the linear bracket."
        ),
    ]

    if supported:
        steps.extend(multiplication_steps(record))
    else:
        for i, row in enumerate(record["cells"]):
            steps.append(maths(
                m.multiplier(left[i])
                + m.factor(right)
                + " = " + m.written(row)
            ))

    steps.append(maths(record["uncollected"]))

    if a*e + b*d == 0:
        steps.append(words(
            "The two squared terms cancel."
        ))

    if b*e + c*d == 0:
        steps.append(words(
            "The two linear terms cancel."
        ))

    steps.extend([
        words("Collect like powers of x."),
        maths(record["expanded"]),
    ])

    figure = None

    if supported:
        from .expanding_questions import illustration

        figure = illustration(
            m.grid(record),
            role="supporting",
            teaching=True,
        )

    return item(
        "poly.quadratic_linear",
        source,
        record["expanded"],
        record,
        steps,
        figure=figure,
        explanation=m.grid(record, True),
    )


# ---- Three factors ---------------------------------------------------


def triple(key, coefficients, order=(0, 1, 2),
           cube=False, challenge=False):

    if sorted(order) != [0, 1, 2]:
        raise ValueError("Invalid multiplication order")

    original = [L(a, b) for a, b in coefficients]
    factors = [original[i] for i in order]

    record = m.successive(factors)
    first, second = record["stages"]

    source = "".join(m.factor(f) for f in original)
    display = m.factor(original[0]) + "³" if cube else source

    record.update(
        task="triple",
        coefficients=[list(pair) for pair in coefficients],
        order=list(order),
        original=original,
        cube=cube,
        challenge=challenge,
    )

    steps = []

    if cube:
        steps.extend([
            words(
                "A cube means multiplying three identical brackets."
            ),
            maths(display + " = " + source),
        ])

    if tuple(order) != (0, 1, 2):
        steps.extend([
            words(
                "Look for a pair of conjugate brackets. "
                "Multiplication can be reordered."
            ),
            maths("".join(m.factor(f) for f in factors)),
            words(
                "Multiply the conjugate pair first. "
                "Their middle terms cancel."
            ),
        ])
    else:
        steps.append(words(
            "Expand the first two brackets and collect like terms."
        ))

    steps.extend([
        maths(m.factor(factors[0]) + m.factor(factors[1])),
        maths(first["uncollected"]),
        maths(first["expanded"]),
        words("Multiply this result by the remaining bracket."),
        maths(m.factor(first["result"]) + m.factor(factors[2])),
        maths(second["uncollected"]),
    ])

    if second["uncollected"] != record["expanded"]:
        steps.extend([
            words("Collect like powers of x."),
            maths(record["expanded"]),
        ])
    else:
        steps.append(words(
            "Each term has a different power of x, "
            "so there are no like terms left to collect."
        ))

    prompt = None

    if challenge:
        prompt = [
            "Expand and simplify.",
            source,
            "Choose an efficient order of multiplication "
            "and explain your choice.",
        ]

        steps.append(words(
            "Expanding the conjugates first leaves only two "
            "terms to multiply by the final bracket."
        ))

    q = item(
        "poly." + key,
        source,
        record["expanded"],
        record,
        steps,
        display=display,
        prompt=prompt,
        explanation=m.grid(second, True),
    )

    if challenge:
        q["solution"] = [
            record["expanded"],
            "Multiply the first and third brackets first. "
            "Their linear terms cancel.",
        ]

    return q


# ---- Authored progression -------------------------------------------


def build(r):
    if r is None:
        nested_a = (3, 2, 4, 1, 5)
        nested_b = (-2, 3, -2, 2, -5)

        variables_a = (1, 2, 1, 3)
        variables_b = (2, -3, 3, 4)

        quadratics = [
            (1, 3, 2, 1, 4),
            (1, 3, 2, 1, -4),
            (2, -3, 5, 3, -2),
            (1, -3, 9, 1, 3),
        ]

        ordinary = [(1, 2), (1, 3), (1, 4)]
        strategic = [(1, 3), (1, -5), (1, -3)]
        signed = [(2, 1), (3, -2), (2, -3)]

        cube = (1, -2)

        challenge = [(3, 4), (2, -5), (3, -4)]

    else:
        pick = r.randint

        nested_a = (
            pick(2, 6), pick(2, 7), pick(2, 5),
            1, pick(2, 9),
        )

        k = pick(2, 5)
        c = pick(2, 5)
        b = pick(2, 5)
        a = r.choice([
            n for n in range(2, 10)
            if n != b*c
        ])

        nested_b = (
            -k, a, -b, c, -pick(2, 9),
        )

        u, v = r.sample(range(2, 10), 2)
        variables_a = (1, u, 1, v)

        for _ in range(100):
            a, b, c, d = (
                pick(2, 6), pick(2, 7),
                pick(2, 6), pick(2, 7),
            )

            if a*d != b*c:
                variables_b = (a, -b, c, d)
                break
        else:
            raise ValueError("No suitable two-variable product")

        b, c, e = r.sample(range(2, 10), 3)

        while b*e == c:
            c += 1

        a2 = pick(2, 5)
        b2 = pick(2, 8)
        c2 = pick(2, 9)
        d2 = pick(2, 5)
        e2 = pick(2, 8)

        h = pick(2, 10)

        quadratics = [
            (1, b, c, 1, e),
            (1, b, c, 1, -e),
            (a2, -b2, c2, d2, -e2),
            (1, -h, h*h, 1, h),
        ]

        ordinary = [
            (1, n) for n in sorted(r.sample(range(1, 10), 3))
        ]

        u, v = r.sample(range(2, 11), 2)

        strategic = [
            (1, u), (1, -v), (1, -u),
        ]

        signed = [
            (pick(2, 5), pick(1, 6)),
            (pick(2, 5), -pick(1, 6)),
            (pick(2, 5), -pick(1, 6)),
        ]

        cube = (
            pick(1, 3),
            r.choice((-1, 1))*pick(2, 7),
        )

        a, b = pick(2, 6), pick(2, 8)
        c, d = pick(2, 6), pick(2, 8)

        challenge = [
            (a, b), (c, -d), (a, -b),
        ]

    first = [
        nested(*nested_a),
        nested(*nested_b),
        two_variables(*variables_a),
        two_variables(*variables_b),
    ]

    second = [
        quadratic_linear(*values, supported=(i == 0))
        for i, values in enumerate(quadratics)
    ]

    third = [
        triple("three_monic", ordinary),
        triple("three_monic", strategic, order=(0, 2, 1)),
        triple("three_signed", signed),
        triple("cube", [cube, cube, cube], cube=True),
    ]

    last = triple(
        "three_signed",
        challenge,
        order=(0, 2, 1),
        challenge=True,
    )

    return [first, second, third], last


def flatten(data):
    groups, challenge = data
    return [q for rows in groups for q in rows] + [challenge]


def valid(data):
    groups, challenge = data
    rows = flatten(data)

    if len({signature(q) for q in rows}) != 13:
        return False

    for stage in groups:
        if len({q["result"] for q in stage}) != 4:
            return False

    signed = groups[2][2]["expansion_model"]

    if len(signed["result"]) != 4:
        return False

    if len({tuple(pair) for pair in signed["coefficients"]}) != 3:
        return False

    last = challenge["expansion_model"]["coefficients"]

    if last[0][0]*last[1][1] == last[2][1]*last[1][0]:
        return False

    return True


def generated(seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")

    reference = build(None)

    if not valid(reference):
        raise ValueError("Invalid authored polynomial block")

    if seed == 0:
        return reference

    reserved = {signature(q) for q in flatten(reference)}

    for attempt in range(500):
        rng = Random(
            "expanding.polynomials.%d.%d" % (seed, attempt)
        )

        data = build(rng)

        if not valid(data):
            continue

        if reserved.isdisjoint(signature(q) for q in flatten(data)):
            return data

    raise ValueError("Unable to construct fresh polynomial tasks")


def sections(seed):
    groups, _ = generated(seed)

    for stage, rows in enumerate(groups, 19):
        title = plan.STAGES[stage-1][0]

        for position, q in enumerate(rows, 1):
            if q["form"] != plan.expected_form(stage, position):
                raise ValueError("Unexpected form in " + title)

        yield title, rows


def challenge(seed):
    q = generated(seed)[1]

    if q["form"] != plan.expected_form(25, 1):
        raise ValueError("Incorrect polynomial challenge placement")

    return q