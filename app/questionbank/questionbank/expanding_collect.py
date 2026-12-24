"""Expansion, collection and mathematical modelling.

Role: generate · Part of: questionbank/expanding · Pure
"""

from random import Random

from . import expanding_model as m
from . import expanding_plan as plan
from .expanding_questions import (
    item, maths, words, illustration, signature, diagnose,
)


C = m.constant
X = m.x
L = m.linear


def group(k, a, b, variable=False):
    outside = X(k) if variable else C(k)
    return outside, L(a, b)


def joined(groups):
    chunks = []

    for outside, inside in groups:
        negative = m.coefficient(outside) < 0
        absolute = m.negate(outside) if negative else outside

        if len(inside) == 1:
            body = m.written([m.multiply(absolute, inside[0])])
        else:
            body = m.multiplier(absolute) + m.factor(inside)

        if chunks:
            chunks.append(" - " if negative else " + ")
        elif negative:
            chunks.append("-")

        chunks.append(body)

    return "".join(chunks)


def collect(key, groups):
    records = [
        m.product([outside], inside)
        for outside, inside in groups
    ]

    combined = m.combine([
        record["products"] for record in records
    ])

    source = joined(groups)
    answer = combined["expanded"]

    combined.update(
        task="collect",
        groups=records,
    )

    steps = []

    if key == "subtract_bracket":
        steps.append(words(
            "Subtract every term in the second bracket. "
            "This reverses both signs."
        ))
    elif key == "quadratic":
        steps.append(words(
            "Expand each bracket. Keep squared terms "
            "separate from linear terms."
        ))
    else:
        steps.append(words(
            "Expand each bracket before collecting like terms."
        ))

    steps.append(maths(combined["uncollected"]))

    if key == "cancel_variable":
        steps.append(words(
            "The variable terms are equal and opposite. "
            "They add to zero."
        ))
    else:
        steps.append(words(
            "Combine terms with matching variables and powers."
        ))

    steps.append(maths(answer))

    return item(
        "collect." + key,
        source, answer, combined, steps,
    )


def missing(k, a, b, inside=False):
    record = m.product([C(k)], L(a, -b))
    expanded = record["expanded"]
    source = str(k) + m.factor(L(a, -b))

    if inside:
        code = "one.missing_inside"
        equation = "%d(ax - b) ≡ %s" % (k, expanded)
        result = "a = %d, b = %d" % (a, b)

        prompt = [
            "Find the positive integers a and b.",
            equation,
            "Check your values by expanding.",
        ]

        steps = [
            words("Compare the coefficients of x."),
            maths("%da = %d" % (k, k*a)),
            maths("a = %d" % a),
            words("Compare the constant terms, including their signs."),
            maths("-%db = -%d" % (k, k*b)),
            maths("b = %d" % b),
            maths(source + " = " + expanded),
        ]

        task = "missing_inside"

    else:
        code = "one.missing_multiplier"
        equation = "k%s ≡ %s" % (
            m.factor(L(a, -b)), expanded
        )
        result = "k = %d" % k

        prompt = [
            "Find the value of k.",
            equation,
            "Check your value against both terms.",
        ]

        steps = [
            words("Compare the coefficients of x."),
            maths("%dk = %d" % (a, a*k)),
            maths("k = %d" % k),
            words("Check the constant term."),
            maths("%d × (-%d) = -%d" % (k, b, k*b)),
        ]

        task = "missing_multiplier"

    record.update(
        task=task,
        k=k, a=a, b=b,
        equation=equation,
    )

    return item(
        code, source, result, record, steps,
        prompt=prompt,
    )


def perimeter(a, b, c, d):
    sides = [m.written(L(a, b)), m.written(L(c, d))]

    q = collect("perimeter", [
        group(2, a, b),
        group(2, c, d),
    ])

    drawing = {
        "shape": "rectangle",
        "sides": sides,
        "unit": "cm",
    }

    q["figure"] = illustration(drawing, role="essential")
    # Choose an integer lower bound guaranteeing positive
    # lengths for every real x strictly above the bound.
    lower = max(0, -(b // a), -(d // c))

    q["domain"] = {
        "variable": "x",
        "greater_than": lower,
    }

    q["prompt"] = [
        "Write an expression in terms of x for the perimeter of the rectangle.",
        "Expand and simplify your answer.",
    ]

    record = q["expansion_model"]
    record.update(
        task="perimeter",
        dimensions=[[a, b], [c, d]],
        unit="cm",
    )

    q["teaching_steps"] = [
        words("There are two pairs of equal sides."),
        maths(q["expression"]),
    ] + q["teaching_steps"] + [
        words("The perimeter is (%s) cm." % q["result"]),
    ]

    q["solution"] = [
        q["result"],
        "Perimeter in centimetres.",
    ]

    return q


def cost(k, a, b, n, c, d, context):
    q = collect("cost", [
        group(k, a, b),
        group(n, c, d),
    ])

    if context == "stationery":
        prompt = [
            "A pen costs x pence.",
            "%d packs each contain %d pens and a ruler costing %dp."
            % (k, a, b),
            "%d more packs each contain %d pens and an eraser costing %dp."
            % (n, c, d),
            "Find the total cost in pence as a simplified expression.",
        ]
    else:
        prompt = [
            "A ticket costs x pounds.",
            "%d groups each buy %d tickets and pay a £%d booking fee."
            % (k, a, b),
            "%d other groups each buy %d tickets and pay a £%d booking fee."
            % (n, c, d),
            "Write a simplified expression for the total cost in pounds.",
        ]

    unit = "pence" if context == "stationery" else "pounds"

    q["prompt"] = prompt

    q["expansion_model"].update(
        task="cost",
        context=context,
        purchases=[[k, a, b], [n, c, d]],
        unit=unit,
    )

    q["teaching_steps"] = [
        words("Write the cost of one group of each type."),
        maths(m.written(L(a, b))),
        maths(m.written(L(c, d))),
        words("Multiply each cost by the number of groups."),
        maths(q["expression"]),
    ] + q["teaching_steps"] + [
        words("The total is (%s) %s." % (q["result"], unit)),
    ]

    q["solution"] = [
        q["result"],
        "Total cost in " + unit + ".",
    ]

    return q


def build(r):
    if r is None:
        k, b, n = 3, 2, 4
        p, a, d, v, e = 2, 3, 4, 5, 2
        h, j, t = 5, 3, 4
        u, w, z = 2, 3, 5

        missing_a = (6, 3, 4)
        missing_b = (4, 3, 7)
        errors = (5, 3, 2, 4, 2, 5)

        dims_a = (2, 3, 1, 4)
        dims_b = (3, 5, 2, -3)
        shop = (3, 2, 30, 4, 3, 20)
        tickets = (4, 3, 2, 2, 5, 3)

    else:
        pick = r.randint
        k, n = r.sample(range(2, 9), 2)
        b = pick(2, 10)

        p, a, d = pick(2, 6), pick(2, 6), pick(2, 9)
        v, e = pick(2, 8), pick(2, 8)

        h, j, t = pick(3, 10), pick(2, 10), pick(2, 7)
        u, w, z = r.sample(range(2, 10), 3)

        missing_a = (pick(2, 9), pick(2, 8), pick(2, 10))
        missing_b = (pick(2, 9), pick(2, 8), pick(2, 10))
        errors = tuple(pick(2, 9) for _ in range(6))

        dims_a = (pick(2, 6), pick(2, 9), 1, pick(2, 9))
        dims_b = (
            pick(3, 7), pick(3, 10),
            pick(1, 3), -pick(2, 8),
        )

        shop = (
            pick(2, 6), pick(2, 5), 5*pick(4, 12),
            pick(2, 6), pick(2, 5), 5*pick(2, 8),
        )

        tickets = (
            pick(2, 6), pick(2, 6), pick(2, 5),
            pick(2, 6), pick(2, 6), pick(2, 5),
        )

    first = [
        collect("outside_term", [
            group(k, 1, b), group(n, 1, 0),
        ]),
        collect("two_positive", [
            group(k, 1, b), group(n, 1, 1),
        ]),
        collect("two_positive", [
            group(p, a, -d), group(v, 1, e),
        ]),
        collect("two_signed", [
            group(p, a, -d), group(-v, 1, e),
        ]),
    ]

    second = [
        collect("subtract_bracket", [
            group(h, 1, 0), group(-1, 1, j),
        ]),
        collect("subtract_bracket", [
            group(h, 1, 0), group(-1, 1, -j),
        ]),
        collect("two_signed", [
            group(t, 2, 1), group(-j, 1, -u),
        ]),
        collect("cancel_variable", [
            group(t, 2, 1), group(-2, t, -w),
        ]),
    ]

    third = [
        collect("quadratic", [
            group(1, 1, z, True),
            group(u, 1, 0, True),
        ]),
        collect("quadratic", [
            group(u, 1, z, True),
            group(1, w, -u, True),
        ]),
        collect("quadratic", [
            group(u, 1, z, True),
            group(-1, w, -u, True),
        ]),
        collect("quadratic", [
            group(u, w, -z, True),
            group(-w, u, z, True),
        ]),
    ]

    f, g, h1, f2, g2, h2 = errors

    fourth = [
        missing(*missing_a),
        missing(*missing_b, inside=True),
        diagnose("one.error", C(f), L(g, -h1), "incomplete"),
        diagnose("one.sign_error", C(-f2), L(g2, -h2), "sign"),
    ]

    fifth = [
        perimeter(*dims_a),
        cost(*shop, context="stationery"),
        perimeter(*dims_b),
        cost(*tickets, context="tickets"),
    ]

    return [first, second, third, fourth, fifth]


def visible(groups):
    return [
        signature(q)
        for rows in groups
        for q in rows
    ]


def sections(seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")

    reference = build(None)

    if seed == 0:
        groups = reference
    else:
        reserved = set(visible(reference))

        for attempt in range(500):
            rng = Random(
                "expanding.collect.%d.%d" % (seed, attempt)
            )

            groups = build(rng)
            prompts = visible(groups)

            if len(set(prompts)) != 20:
                continue

            if not reserved.isdisjoint(prompts):
                continue

            if any(
                len({q["result"] for q in rows}) != 4
                for rows in groups
            ):
                continue

            if groups[0][3]["result"].lstrip("-").isdigit():
                continue

            if groups[1][2]["result"].lstrip("-").isdigit():
                continue

            break
        else:
            raise ValueError("Unable to construct fresh collection tasks")

    for stage, rows in enumerate(groups, 8):
        title = plan.STAGES[stage-1][0]

        if len(rows) != 4:
            raise ValueError("Expected four questions in " + title)

        for position, q in enumerate(rows, 1):
            if q["form"] != plan.expected_form(stage, position):
                raise ValueError("Unexpected form in " + title)

        yield title, rows