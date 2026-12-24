"""Modelling, identities and proof for Expanding brackets v2.

Role: generate · Part of: questionbank/expanding · Pure
"""

from random import Random

from . import expanding_model as m
from . import expanding_plan as plan

from .expanding_questions import (
    item, words, maths, illustration, signature,
)


L = m.linear
X = m.x
C = m.constant


# ---- Volumes ---------------------------------------------------------


def volume(dimensions):
    factors = [L(a, b) for a, b in dimensions]
    record = m.successive(factors)

    first, second = record["stages"]

    source = "".join(m.factor(f) for f in factors)
    answer = record["expanded"]

    record.update(
        task="volume",
        dimensions=[list(pair) for pair in dimensions],
        unit="cm³",
    )

    lower = max(
        [0] + [-(b//a) for a, b in dimensions]
    )

    drawing = {
        "shape": "cuboid",
        "sides": [m.written(f) for f in factors],
        "unit": "cm",
    }

    steps = [
        words("Multiply the length, width and height."),
        maths(source),
        words("First find the area of the base."),
        maths(m.factor(factors[0]) + m.factor(factors[1])),
        maths(first["uncollected"]),
        maths(first["expanded"]),
        words("Multiply the base area by the height."),
        maths(m.factor(first["result"]) + m.factor(factors[2])),
        maths(second["uncollected"]),
    ]

    if second["uncollected"] != answer:
        steps.extend([
            words("Collect like powers of x."),
            maths(answer),
        ])

    steps.append(words(
        "The volume is measured in cubic centimetres."
    ))

    q = item(
        "poly.volume",
        source, answer, record, steps,
        prompt=[
            "Write an expression in terms of x for the volume of the cuboid.",
            "Expand and simplify your answer.",
        ],
        figure=illustration(drawing, "essential"),
        explanation=m.grid(second, True),
        domain={"variable": "x", "greater_than": lower},
    )

    q["solution"] = [
        answer, "Volume in cubic centimetres."
    ]

    return q


# ---- Quadratic identities -------------------------------------------


def missing(p, u, v):
    left = L(p, u)
    right = L(1, v)

    record = m.product(left, right)

    middle = p*v+u
    constant = u*v

    leading = m.written([X(p, 2)])

    equation = (
        m.factor(left)
        + "(x + a) ≡ "
        + leading
        + " + %dx + b" % middle
    )

    source = m.factor(left) + m.factor(right)
    result = "a = %d, b = %d" % (v, constant)

    coeff = "" if p == 1 else str(p)

    steps = [
        words("Expand the left side, keeping a as a variable."),
        maths(
            leading + " + " + coeff + "ax"
            + " + %dx + %da" % (u, u)
        ),
        words("Compare the coefficients of x."),
        maths(coeff + "a + %d = %d" % (u, middle)),
        maths("a = %d" % v),
        words("Now compare the constant terms."),
        maths("b = %d × %d = %d" % (u, v, constant)),
        words("Check by expanding the completed brackets."),
        maths(source + " = " + record["expanded"]),
    ]

    record.update(
        task="missing_coefficient",
        p=p, u=u, v=v,
        middle=middle,
        constant=constant,
        equation=equation,
    )

    return item(
        "two.missing_coefficient",
        source, result, record, steps,
        prompt=[
            "Find the values of a and b.",
            equation,
            "Show how the coefficient of x determines a.",
        ],
    )


# ---- Cubic identities ------------------------------------------------


def cubic_parameter(u, v, k, eliminate=False):
    first = m.product(L(1, u), L(1, v))
    final = m.product(first["result"], L(1, k))

    total = u+v+k

    prefix = (
        m.factor(L(1, u))
        + m.factor(L(1, v))
    )

    source = prefix + m.factor(L(1, k))
    expression = prefix + "(x + k)"

    record = {
        "task": "cubic_parameter",
        "u": u,
        "v": v,
        "k": k,
        "target": total,
        "eliminate": eliminate,
        "first": first,
        "final": final,
    }

    if eliminate:
        prompt = [
            "The expansion of the following expression "
            "contains no squared term.",
            expression,
            "Find k and write the complete expansion.",
        ]

        result = "k = %d, " % k + final["expanded"]

    else:
        prompt = [
            "The coefficient of x squared in this expansion is %d."
            % total,
            expression,
            "Find the value of k.",
        ]

        result = "k = %d" % k

    steps = [
        words("Expand the first two brackets."),
        maths(prefix + " = " + first["expanded"]),
        maths(m.factor(first["result"]) + "(x + k)"),
        words(
            "Only two products contribute to the squared term."
        ),
        maths("x² × k = kx²"),
        maths("%dx × x = %dx²" % (u+v, u+v)),
        words("Compare the coefficient with the required value."),
        maths("k + %d = %d" % (u+v, total)),
        maths("k = %d" % k),
        words("Substitute this value and expand to check."),
        maths(source),
        maths(final["uncollected"]),
        maths(final["expanded"]),
    ]

    if eliminate:
        steps.append(words(
            "The squared terms cancel, as required."
        ))

    return item(
        "poly.cubic_identity",
        source, result, record, steps,
        prompt=prompt,
        explanation=m.grid(final, True),
    )


# ---- Equivalence -----------------------------------------------------


def equivalence(a, b, c):
    # a(x+b) + c(x-b) = (a+c)x + (a-c)b
    # Author a second bracketed form with the same expansion.
    slope = a+c
    constant = (a-c)*b

    left = (
        str(a) + m.factor(L(1, b))
        + " + " + str(c) + m.factor(L(1, -b))
    )

    right = (
        str(slope) + m.factor(L(1, b))
        + " - %d" % (2*c*b)
    )

    result = m.written(L(slope, constant))

    first_raw = m.written([
        X(a), C(a*b), X(c), C(-c*b),
    ])

    second_raw = m.written([
        X(slope), C(slope*b), C(-2*c*b),
    ])

    record = {
        "task": "equivalence",
        "a": a, "b": b, "c": c,
        "left": left, "right": right,
        "common": result,
    }

    steps = [
        words("Expand the left-hand side."),
        maths(left),
        maths(first_raw),
        maths(result),
        words("Expand the right-hand side independently."),
        maths(right),
        maths(second_raw),
        maths(result),
        words(
            "Both sides simplify to the same expression. "
            "The identity is true for every value of x."
        ),
    ]

    q = item(
        "collect.equivalence",
        left, result, record, steps,
        prompt=[
            "Prove the following identity.",
            left + " ≡ " + right,
            "Explain why checking one value of x is insufficient.",
        ],
    )

    q["teaching_steps"].append(words(
        "Two different expressions can agree at one value "
        "without agreeing for every value."
    ))

    q["solution"] = [
        result,
        "Both sides simplify to this expression for every x.",
    ]

    return q


# ---- Equal perimeters ------------------------------------------------


def compare_areas(a, d):
    side = m.written([X(a)])
    long_side = m.written(L(a, d))
    short_side = m.written(L(a, -d))

    rectangle = m.product(L(a, d), L(a, -d))

    square = m.written([X(a*a, 2)])
    difference = d*d

    source = (
        square + " - "
        + m.factor(L(a, d))
        + m.factor(L(a, -d))
    )

    record = {
        "task": "compare_areas",
        "a": a, "d": d,
        "rectangle": rectangle,
        "difference": difference,
    }

    drawing = {
        "shape": "compare_rectangles",
        "left": [side, side],
        "right": [long_side, short_side],
        "unit": "cm",
    }

    steps = [
        words("First compare the perimeters."),
        maths("4(" + side + ") = %dx" % (4*a)),
        maths(
            "2(" + long_side + ") + 2("
            + short_side + ") = %dx" % (4*a)
        ),
        words("The perimeters are equal."),
        words("Find the area of the square."),
        maths("(" + side + ")² = " + square),
        words("Find the area of the rectangle."),
        maths(m.factor(L(a, d)) + m.factor(L(a, -d))),
        maths(rectangle["uncollected"]),
        maths(rectangle["expanded"]),
        words("Subtract the rectangle area from the square area."),
        maths(
            square + " - (" + rectangle["expanded"]
            + ") = %d" % difference
        ),
        words(
            "The square is always %d cm² larger. "
            "The terms involving x cancel, so the difference "
            "does not depend on x." % difference
        ),
    ]

    result = "Square by %d cm²" % difference

    q = item(
        "two.compare_areas",
        source, result, record, steps,
        prompt=[
            "Show that the two shapes have equal perimeters.",
            "Which has the greater area, and by how much?",
            "Explain why the difference stays the same as x changes.",
        ],
        figure=illustration(drawing, "essential"),
        domain={
            "variable": "x",
            "greater_than": -((-d)//a),
        },
    )

    q["solution"] = [
        str(difference),
        "The square is always %d cm² larger." % difference,
    ]

    return q


# ---- Final challenge -------------------------------------------------


def triples(product):
    answer = []

    for a in range(1, product+1):
        if a**3 > product:
            break

        if product % a:
            continue

        rest = product//a

        for b in range(a, rest+1):
            if b*b > rest:
                break

            if rest % b == 0:
                answer.append([a, b, rest//b])

    return answer


def reconstruct(a, b, c):
    total = a+b+c
    pairs = a*b+a*c+b*c
    product = a*b*c

    rhs = m.written([
        X(1, 3), X(total, 2), X(pairs), C(product),
    ])

    equation = "(x + a)(x + b)(x + c) ≡ " + rhs

    candidates = triples(product)

    valid = [
        row for row in candidates
        if sum(row) == total
        and (
            row[0]*row[1]
            + row[0]*row[2]
            + row[1]*row[2]
        ) == pairs
    ]

    if valid != [[a, b, c]]:
        raise ValueError("Expected a unique ordered triple")

    steps = [
        words(
            "Compare the coefficients after expanding the "
            "three brackets."
        ),
        maths("a + b + c = %d" % total),
        maths("ab + ac + bc = %d" % pairs),
        maths("abc = %d" % product),
        words(
            "The constant term gives a finite list of positive "
            "factor triples in increasing order, allowing equality."
        ),
        words(
            "The smallest factor cannot exceed the cube root "
            "of the product. For each possible smallest factor, "
            "list the remaining factor pairs."
        ),
    ]

    for triple in candidates:
        u, v, w = triple

        steps.append(maths(
            "(%d, %d, %d)" % (u, v, w)
        ))

        if sum(triple) != total:
            steps.append(words(
                "Reject this triple. Its sum is %d."
                % sum(triple)
            ))
        elif u*v+u*w+v*w != pairs:
            steps.append(words(
                "Reject this triple. The sum of pairwise "
                "products is %d." % (u*v+u*w+v*w)
            ))
        else:
            steps.extend([
                words("This triple has the required sum."),
                maths(
                    "%d + %d + %d = %d"
                    % (u*v, u*w, v*w, pairs)
                ),
                words("The coefficient of x also agrees."),
            ])

    result = "a = %d, b = %d, c = %d" % (a, b, c)

    steps.extend([
        maths(result),
        words(
            "Every possible ordered factor triple has been "
            "considered, so there are no other solutions."
        ),
    ])

    record = {
        "task": "reconstruct",
        "values": [a, b, c],
        "total": total,
        "pairs": pairs,
        "product": product,
        "candidates": candidates,
        "valid": valid,
        "rhs": rhs,
    }

    q = item(
        "poly.cubic_identity",
        equation, result, record, steps,
        prompt=[
            "Find all positive integers a, b and c, "
            "where a ≤ b ≤ c, satisfying",
            equation,
            "Prove that you have found every possible solution.",
        ],
    )

    q["solution"] = [
        result,
        "Compare coefficients and exhaust the ordered "
        "positive factor triples of %d." % product,
    ]

    return q


# ---- Variation -------------------------------------------------------


CHALLENGES = tuple(
    (a, b, c)
    for a in range(1, 5)
    for b in range(a, 8)
    for c in range(b, 11)
    if 6 <= a*b*c <= 60
    and 2 <= len(triples(a*b*c)) <= 7
    and len({a, b, c}) >= 2
)


def build(r):
    if r is None:
        dims_a = [(1, 2), (1, 3), (1, 5)]
        dims_b = [(2, 3), (1, -2), (1, 4)]

        first_missing = (1, 3, 8)
        first_cubic = (2, 5, 4)

        equivalent = (5, 3, 2)
        comparison = (1, 3)
        second_missing = (2, 3, 5)
        eliminated = (2, 3)
        final = (1, 2, 3)

    else:
        pick = r.randint

        dims_a = [
            (1, n) for n in sorted(r.sample(range(1, 11), 3))
        ]

        dims_b = [
            (pick(2, 5), pick(2, 8)),
            (1, -pick(2, 7)),
            (1, pick(2, 9)),
        ]

        first_missing = (1, pick(2, 10), pick(2, 12))
        first_cubic = tuple(r.sample(range(2, 10), 3))

        c = pick(2, 6)
        equivalent = (c+pick(1, 6), pick(2, 9), c)

        comparison = (pick(1, 5), pick(2, 12))
        second_missing = (
            pick(2, 6), pick(2, 9), pick(2, 10)
        )

        eliminated = tuple(sorted(r.sample(range(1, 10), 2)))
        final = r.choice(CHALLENGES)

    u, v = eliminated

    return [
        [
            volume(dims_a),
            volume(dims_b),
            missing(*first_missing),
            cubic_parameter(*first_cubic),
        ],
        [
            equivalence(*equivalent),
            compare_areas(*comparison),
            missing(*second_missing),
            cubic_parameter(u, v, -(u+v), eliminate=True),
        ],
        [
            reconstruct(*final),
        ],
    ]


def flatten(groups):
    return [q for rows in groups for q in rows]


def generated(seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")

    reference = build(None)

    if seed == 0:
        groups = reference
    else:
        reserved = {signature(q) for q in flatten(reference)}

        for attempt in range(500):
            rng = Random(
                "expanding.reasoning.%d.%d" % (seed, attempt)
            )

            groups = build(rng)

            visible = {signature(q) for q in flatten(groups)}

            if len(visible) != 9:
                continue

            if not reserved.isdisjoint(visible):
                continue

            if any(
                len({q["result"] for q in rows}) != len(rows)
                for rows in groups
            ):
                continue

            break
        else:
            raise ValueError("Unable to construct reasoning tasks")

    for offset, rows in enumerate(groups):
        stage = 23+offset

        for i, q in enumerate(rows):
            position = 4 if stage == 25 else i+1

            if q["form"] != plan.expected_form(stage, position):
                raise ValueError("Reasoning placement mismatch")

    return groups