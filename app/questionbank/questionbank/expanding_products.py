"""Double brackets, special products and algebraic areas.

Role: generate · Part of: questionbank/expanding · Pure
"""

from random import Random

from . import expanding_model as m
from . import expanding_plan as plan
from . import expanding_collect as collecting

from .expanding_questions import (
    item, maths, words, illustration, signature,
    distribute, product_text,
)


C = m.constant
X = m.x
L = m.linear


# ---- Double brackets -------------------------------------------------


def double(key, a, b, c, d, grid=False):
    left = L(a, b)
    right = L(c, d)

    record = m.product(left, right)
    record.update(
        task="double",
        coefficients=[a, b, c, d],
    )

    source = m.factor(left) + m.factor(right)
    answer = record["expanded"]

    display = (
        m.factor(left) + "²"
        if left == right else source
    )

    steps = []

    if left == right:
        steps.extend([
            words("Squaring a bracket means multiplying it by itself."),
            maths(display + " = " + source),
        ])

    if grid:
        steps.append(words(
            "Multiply each row heading by each column heading."
        ))
    else:
        steps.append(words(
            "Multiply each term in the first bracket "
            "by both terms in the second bracket."
        ))

    for i, first in enumerate(left):
        for j, second in enumerate(right):
            result = record["cells"][i][j]
            steps.append(maths(
                product_text(first, second)
                + " = " + m.written([result])
            ))

    steps.append(maths(record["uncollected"]))

    cross_a = a*d
    cross_b = b*c

    if cross_a + cross_b == 0:
        steps.append(words(
            "The two cross products are equal and opposite. "
            "The middle term cancels."
        ))
    elif left == right:
        steps.append(words(
            "The two cross products are equal. "
            "Include both when collecting the middle term."
        ))
    else:
        steps.append(words(
            "Collect the two terms containing x."
        ))

    steps.append(maths(answer))

    prompt = None
    figure = None
    explanation = None

    if grid:
        record["task"] = "grid"

        prompt = [
            "Complete the multiplication grid.",
            "Write the expanded expression in its simplest form.",
        ]

        figure = illustration(m.grid(record), "essential")
        explanation = m.grid(record, True)

    elif key in (
        "square", "difference",
        "one_coefficient", "two_coefficients",
    ):
        explanation = m.grid(record, True)

    return item(
        "two." + key,
        source, answer, record, steps,
        display=display,
        prompt=prompt,
        figure=figure,
        explanation=explanation,
    )


# ---- Misconception ---------------------------------------------------


def square_error(a, b):
    q = double("square_error", a, -b, a, -b)

    record = q["expansion_model"]
    record["task"] = "square_error"

    wrong = m.written([
        X(a*a, 2), C(b*b),
    ])

    record["incorrect"] = wrong

    correct_at_one = (a-b)**2
    wrong_at_one = a*a + b*b

    record["counterexample"] = {
        "x": 1,
        "correct": correct_at_one,
        "incorrect": wrong_at_one,
    }

    q["prompt"] = [
        "A student claims this is true for every value of x.",
        q["display"] + " = " + wrong,
        "Find a counterexample. Then explain which terms "
        "the student has missed.",
    ]

    cross = m.written([X(-a*b)])

    q["teaching_steps"] = [
        words("Test the claim using x = 1."),
        maths("(%d - %d)² = %d" % (
            a, b, correct_at_one
        )),
        maths("%d + %d = %d" % (
            a*a, b*b, wrong_at_one
        )),
        words("The two values disagree, so the claim is false."),
        maths(q["display"] + " = " + q["expression"]),
        maths(record["uncollected"]),
        words(
            "The student missed two cross products, "
            "each equal to %s." % cross
        ),
        maths(q["result"]),
    ]

    q["solution"] = [
        q["result"],
        "At x = 1 the sides give %d and %d. "
        "Both cross products are missing."
        % (correct_at_one, wrong_at_one),
    ]

    q["explanation_figure"] = m.grid(record, True)

    return q


# ---- Geometry --------------------------------------------------------


def rectangle(a, b, c, d):
    q = double("rectangle", a, b, c, d)
    record = q["expansion_model"]

    record.update(
        task="rectangle",
        dimensions=[[a, b], [c, d]],
        unit="cm²",
    )

    sides = [
        m.written(L(a, b)),
        m.written(L(c, d)),
    ]

    q["figure"] = illustration({
        "shape": "rectangle",
        "sides": sides,
        "unit": "cm",
    }, "essential")

    q["domain"] = {
        "variable": "x",
        "greater_than": max(0, -(b//a), -(d//c)),
    }

    q["prompt"] = [
        "Write an expression in terms of x for the area of the rectangle.",
        "Expand and simplify your answer.",
    ]

    q["teaching_steps"] = [
        words("Multiply the length by the width."),
        maths(q["expression"]),
    ] + q["teaching_steps"] + [
        words("The area is (%s) cm²." % q["result"]),
    ]

    q["solution"] = [
        q["result"],
        "Area in square centimetres.",
    ]

    q["explanation_figure"] = m.grid(record, True)

    return q


def cutout(a, b, removed):
    outer = L(a, b)
    square = m.product(outer, outer)

    combined = m.combine([
        square["result"],
        [C(-removed*removed)],
    ])

    source = (
        m.factor(outer) + "² - %d²" % removed
    )

    combined.update(
        task="cutout",
        outer=[a, b],
        removed=removed,
        square=square,
        unit="cm²",
    )

    drawing = {
        "shape": "cutout",
        "outer": m.written(outer),
        "inner": str(removed),
        "unit": "cm",
    }

    prompt = [
        "A square is removed from one corner of a larger square.",
        "Write an expression in terms of x for the shaded area.",
        "Expand and simplify your answer.",
    ]

    steps = [
        words("Find the area of the larger square."),
        maths(m.factor(outer) + "² = " + square["expanded"]),
        words("Subtract the area of the smaller square."),
        maths("%d² = %d" % (removed, removed*removed)),
        maths(combined["uncollected"]),
        maths(combined["expanded"]),
        words("The remaining area is measured in square centimetres."),
    ]

    q = item(
        "two.cutout",
        source, combined["expanded"],
        combined, steps,
        prompt=prompt,
        figure=illustration(drawing, "essential"),
        domain={
            "variable": "x",
            "greater_than": max(0, -((b-removed)//a)),
        },
    )

    q["solution"] = [
        q["result"],
        "Remaining area in square centimetres.",
    ]

    return q


def conjugate_area(a, b):
    q = double("difference", a, b, a, -b)
    record = q["expansion_model"]

    record.update(
        task="conjugate_area",
        dimensions=[[a, b], [a, -b]],
        unit="cm²",
    )

    q["figure"] = illustration({
        "shape": "rectangle",
        "sides": [
            m.written(L(a, b)),
            m.written(L(a, -b)),
        ],
        "unit": "cm",
    }, "essential")

    q["domain"] = {
        "variable": "x",
        "greater_than": -((-b)//a),
    }

    q["prompt"] = [
        "Write an expression in terms of x for the area of the rectangle.",
        "Expand and simplify your answer.",
        "Explain why the terms in x cancel.",
    ]

    q["teaching_steps"] = [
        words("Multiply the two side lengths."),
        maths(q["expression"]),
    ] + q["teaching_steps"] + [
        words(
            "Increasing one side and decreasing the other "
            "by the same amount produces opposite cross products."
        ),
    ]

    q["solution"] = [
        q["result"],
        "Area in cm². The two linear terms cancel.",
    ]

    return q


# ---- Authored progression -------------------------------------------


def parameters(r):
    if r is None:
        return {
            "intro": (2, 3, 4, 7),
            "signs": (2, 5),
            "coeff": (2, 3, 3, 4),
            "special": (2, 3),
            "error": (1, 5),
            "area": (3, 4, 2, 3),
            "cut": (1, 4, 4),
            "conjugate": (1, 6),
            "mixed": (3, 2, 5, 7, 4, 6),
        }

    pick = r.randint

    intro = sorted(r.sample(range(1, 13), 4))
    signs = sorted(r.sample(range(2, 14), 2))

    for _ in range(100):
        a, c = r.sample(range(2, 8), 2)
        b, d = r.sample(range(2, 12), 2)

        if a*d != b*c and a*d != b:
            coeff = (a, b, c, d)
            break
    else:
        raise ValueError("Could not select double brackets")

    special = (pick(2, 8), pick(2, 12))
    error = (pick(1, 5), pick(2, 12))

    area = (
        pick(2, 6), pick(2, 10),
        pick(1, 4), pick(2, 9),
    )

    cut_side = pick(2, 12)

    return {
        "intro": tuple(intro),
        "signs": tuple(signs),
        "coeff": coeff,
        "special": special,
        "error": error,
        "area": area,
        "cut": (pick(1, 4), cut_side, cut_side),
        "conjugate": (pick(1, 5), pick(2, 14)),
        "mixed": tuple(r.sample(range(2, 13), 6)),
    }


def build(r):
    p = parameters(r)

    a, b, c, d = p["intro"]

    introduction = [
        double("grid", 1, a, 1, b, True),
        double("grid", 1, a, 1, c, True),
        double("positive", 1, b, 1, c),
        double("positive", 1, b, 1, d),
    ]

    u, v = p["signs"]

    signs = [
        double("positive", 1, u, 1, v),
        double("mixed_sign", 1, u, 1, -v),
        double("mixed_sign", 1, -u, 1, v),
        double("negative", 1, -u, 1, -v),
    ]

    a, b, c, d = p["coeff"]

    coefficients = [
        double("one_coefficient", a, b, 1, d),
        double("one_coefficient", a, b, 1, -d),
        double("two_coefficients", a, b, c, -d),
        double("two_coefficients", a, -b, c, -d),
    ]

    a, b = p["special"]

    special = [
        double("square", a, b, a, b),
        double("square", a, -b, a, -b),
        double("difference", a, b, a, -b),
        square_error(*p["error"]),
    ]

    a, b, c, d = p["area"]

    # The introductory rectangle must have two distinct
    # side expressions. Keep its longer side horizontal.
    width_offset = max(b, d)
    height_offset = min(b, d)

    if width_offset == height_offset:
        height_offset = max(1, width_offset - 3)

    assert width_offset > height_offset > 0

    # Preserve the intended signed product while ensuring
    # the horizontal side is longer throughout the domain.
    horizontal = max(a, c)
    vertical = min(a, c)

    areas = [
        rectangle(1, width_offset, 1, height_offset),
        rectangle(horizontal, b, vertical, -d),
        cutout(*p["cut"]),
        conjugate_area(*p["conjugate"]),
    ]

    k, a, b, c, d, e = p["mixed"]

    mixed = [
        distribute(
            "one.monomial", X(-k),
            [X(a, 2), X(-b), C(c)],
        ),
        collecting.collect("two_signed", [
            collecting.group(k, a, -b),
            collecting.group(-d, 1, -e),
        ]),
        double("mixed_sign", 1, c, 1, -a),
        double("square", d, -e, d, -e),
    ]

    return [
        introduction,
        signs,
        coefficients,
        special,
        areas,
        mixed,
    ]


def visible(groups):
    return [
        signature(q)
        for rows in groups
        for q in rows
    ]


def valid(groups):
    if len(set(visible(groups))) != 24:
        return False

    for rows in groups:
        if len({q["result"] for q in rows}) != 4:
            return False

    # Avoid accidental cancellation in the coefficient stage.
    for q in groups[2]:
        if len(q["expansion_model"]["result"]) != 3:
            return False

    # The second rectangle should require genuine collection.
    if len(groups[4][1]["expansion_model"]["result"]) != 3:
        return False

    # Keep the mixed linear task genuinely linear.
    if "x" not in groups[5][1]["result"]:
        return False

    return True


def sections(seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")

    reference = build(None)

    if not valid(reference):
        raise ValueError("Invalid authored products reference")

    if seed == 0:
        groups = reference
    else:
        reserved = set(visible(reference))

        for attempt in range(500):
            rng = Random(
                "expanding.products.%d.%d" % (seed, attempt)
            )

            groups = build(rng)

            if valid(groups) and reserved.isdisjoint(visible(groups)):
                break
        else:
            raise ValueError("Unable to generate products practice")

    for stage, rows in enumerate(groups, 13):
        title = plan.STAGES[stage-1][0]

        if len(rows) != 4:
            raise ValueError("Expected four questions in " + title)

        for position, q in enumerate(rows, 1):
            if q["form"] != plan.expected_form(stage, position):
                raise ValueError(
                    "Incorrect placement in %s: %s"
                    % (title, q["form"])
                )

        yield title, rows