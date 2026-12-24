"""Fractions Q69-100: addition and subtraction.

Role: clean · Part of: questionbank/fractions · Pure

Stage builders preserve the mathematical relationships of Set A
while allowing independently seeded numerical variations.
"""

from fractions import Fraction
from math import gcd
from random import Random

from . import fraction_arithmetic as arithmetic
from . import fraction_plan
from .fraction_model import value, reduced
from .fraction_questions import question, working, illustration


part = arithmetic.part
mixed = arithmetic.mixed


# ---- Reusable question builders --------------------------------------

def calculate(code, terms, operations, mixed_input=False,
              mixed_answer=False, visual=False):
    model = arithmetic.additive(terms, operations)
    expression = arithmetic.expression(terms, operations, mixed_input)
    answer = arithmetic.written(model["value"], mixed_answer)

    instruction = "Calculate and simplify. "
    if mixed_answer:
        instruction = (
            "Calculate. Give a mixed number where appropriate. "
        )

    model["mixed_input"] = mixed_input
    model["mixed_answer"] = mixed_answer

    figure = None
    explanation = None

    if visual:
        figure = illustration(
            {
                "shape": "additive_bars",
                "terms": terms,
                "operation": operations[0],
            },
            role="supporting",
            teaching=True,
        )
        explanation = {
            "shape": "completed_additive_bars",
            "terms": terms,
            "converted": model["converted"],
            "operation": operations[0],
            "unreduced": model["unreduced"],
        }

    item = question(
        code,
        instruction + expression,
        answer,
        model,
        working(*arithmetic.additive_working(
            model, mixed_input, mixed_answer
        )),
        figure=figure,
        explanation_figure=explanation,
    )

    item["prompt"] = [instruction.strip(), expression]
    item["expression"] = expression
    item["calculator"] = "non_calculator"
    return item


def add(family, left, right, **options):
    return calculate(
        "add." + family, [left, right], ["+"], **options
    )


def subtract(family, left, right, **options):
    return calculate(
        "sub." + family, [left, right], ["-"], **options
    )


def missing(left, unknown, operation, mixed_input=False):
    if operation not in ("+", "-"):
        raise ValueError("Unknown missing-term operation")

    source = arithmetic.additive([left, unknown], [operation])
    right = source["value"]
    answer = reduced(value(unknown))

    expression = "%s %s □ = %s" % (
        arithmetic.written(left, mixed_input),
        operation,
        arithmetic.written(right, mixed_input),
    )

    if operation == "+":
        inverse = arithmetic.additive([right, left], ["-"])
        code = "add.missing"
        reason = "Subtract the known addend from the total."
    else:
        inverse = arithmetic.additive([left, right], ["-"])
        code = "sub.missing"
        reason = "Subtract the result from the starting amount."

    steps = [
        reason,
        arithmetic.expression(
            inverse["terms"], inverse["operations"], mixed_input
        ),
    ]
    steps.extend(arithmetic.additive_working(
        inverse, mixed_input, mixed_input
    ))

    final = arithmetic.written(answer, mixed_input)
    steps.append("The missing number is " + final + ".")

    model = {
        "task": "missing_additive",
        "left": left,
        "right": right,
        "operation": operation,
        "value": answer,
        "inverse": inverse,
        "mixed_input": mixed_input,
    }

    item = question(
        code,
        "Find the missing number. " + expression,
        final,
        model,
        working(*steps),
    )
    item["prompt"] = ["Find the missing number.", expression]
    item["expression"] = expression
    item["calculator"] = "non_calculator"
    return item


# ---- Set A -----------------------------------------------------------

def reference():
    return [
        [
            add("same", part(2, 7), part(3, 7)),
            subtract("same", part(6, 7), part(2, 7)),
            add("same", part(5, 8), part(7, 8)),
            subtract("same", part(11, 8), part(3, 8)),
        ],
        [
            add("visual", part(1, 2), part(1, 4), visual=True),
            add("related", part(3, 4), part(5, 8)),
            subtract("visual", part(5, 6), part(1, 3), visual=True),
            subtract("related", part(7, 10), part(2, 5)),
        ],
        [
            add("different", part(1, 2), part(1, 3)),
            subtract("different", part(3, 4), part(1, 3)),
            add("different", part(2, 5), part(3, 7)),
            subtract("different", part(5, 6), part(2, 7)),
        ],
        [
            add("different", part(3, 4), part(5, 6)),
            add("different", part(5, 8), part(7, 12)),
            subtract("different", part(7, 12), part(5, 18)),
            subtract("different", part(17, 24), part(5, 36)),
        ],
        [
            calculate(
                "add.three", [part(1, 2), part(1, 3), part(1, 4)],
                ["+", "+"],
            ),
            calculate(
                "sub.three", [part(5, 6), part(1, 4), part(1, 3)],
                ["-", "-"],
            ),
            missing(part(2, 5), part(7, 20), "+"),
            missing(part(7, 8), part(13, 24), "-"),
        ],
        [
            add(
                "mixed", mixed(2, 1, 5), mixed(3, 2, 5),
                mixed_input=True, mixed_answer=True,
            ),
            add(
                "mixed", mixed(2, 4, 5), mixed(3, 2, 5),
                mixed_input=True, mixed_answer=True,
            ),
            add(
                "mixed", mixed(3, 5, 6), mixed(2, 3, 4),
                mixed_input=True, mixed_answer=True,
            ),
            missing(mixed(1, 3, 4), mixed(2, 2, 3), "+", True),
        ],
        [
            subtract(
                "mixed", mixed(5, 3, 4), mixed(2, 1, 4),
                mixed_input=True, mixed_answer=True,
            ),
            subtract(
                "mixed", mixed(6, 5, 6), mixed(2, 1, 2),
                mixed_input=True, mixed_answer=True,
            ),
            subtract(
                "exchange", mixed(5, 1, 4), mixed(2, 3, 4),
                mixed_input=True, mixed_answer=True,
            ),
            subtract(
                "exchange", mixed(6, 1, 4), mixed(2, 5, 6),
                mixed_input=True, mixed_answer=True,
            ),
        ],
        [
            subtract(
                "exchange", part(5), mixed(2, 3, 4),
                mixed_input=True, mixed_answer=True,
            ),
            subtract("signed", part(7, 4), part(11, 4)),
            add("signed", part(-7, 3), part(5, 4)),
            subtract("signed", part(-7, 3), part(-5, 4)),
        ],
    ]


# ---- Seeded arithmetic ------------------------------------------------

def proper(rng, denominator):
    choices = [
        n for n in range(1, denominator)
        if gcd(n, denominator) == 1
    ]
    return part(rng.choice(choices), denominator)


def pair(rng, denominators, positive_difference=False,
         below_one=False, above_one=False):
    for _ in range(200):
        a, b = rng.choice(denominators)
        left = proper(rng, a)
        right = proper(rng, b)
        x, y = value(left), value(right)

        if x == y:
            continue
        if positive_difference and x <= y:
            continue
        if below_one and x + y >= 1:
            continue
        if above_one and x + y <= 1:
            continue
        return left, right

    raise ValueError("No suitable pair for the requested relationship")


def same_stage(rng):
    d = rng.randint(5, 12)
    e = rng.randint(5, 12)

    a = rng.randint(1, d - 2)
    b = rng.randint(1, d - a - 1)

    c, f = sorted(rng.sample(range(1, d), 2))
    g = rng.randint(2, e - 1)
    h = rng.randint(e - g + 1, e - 1)
    k = rng.randint(1, e - 1)

    # Sometimes produce a whole number. Otherwise vary which
    # side of one the positive answer lies on.
    if rng.randrange(5) == 0:
        removed = k
    else:
        removed = rng.choice([
            amount for amount in range(1, e)
            if amount != k
        ])

    return [
        add("same", part(a, d), part(b, d)),
        subtract("same", part(f, d), part(c, d)),
        add("same", part(g, e), part(h, e)),
        subtract("same", part(e + k, e), part(removed, e)),
    ]


def related_stage(rng):
    visual_add = [(2, 4), (2, 6), (3, 6), (3, 9), (4, 8), (5, 10)]
    visual_sub = [(4, 2), (6, 2), (6, 3), (9, 3), (8, 4), (10, 5)]

    return [
        add(
            "visual",
            *pair(rng, visual_add, below_one=True),
            visual=True,
        ),
        add(
            "related",
            *pair(rng, [(4, 8), (3, 12), (5, 10), (4, 12)], above_one=True),
        ),
        subtract(
            "visual",
            *pair(rng, visual_sub, positive_difference=True),
            visual=True,
        ),
        subtract(
            "related",
            *pair(
                rng, [(10, 5), (12, 4), (15, 5), (12, 6)],
                positive_difference=True,
            ),
        ),
    ]


def different_stage(rng):
    simple = [
        (2, 3), (3, 2), (3, 4), (4, 3),
        (2, 5), (5, 2), (3, 5), (5, 3),
        (4, 5), (5, 4), (2, 7), (7, 2),
        (3, 7), (7, 3),
    ]
    larger = [(5, 7), (4, 7), (5, 8), (6, 7), (7, 9)]

    return [
        add("different", *pair(rng, simple)),
        subtract("different", *pair(rng, simple, positive_difference=True)),
        add("different", *pair(rng, larger)),
        subtract("different", *pair(rng, larger, positive_difference=True)),
    ]


def efficient_stage(rng):
    first = [(4, 6), (6, 8), (6, 9), (6, 10)]
    second = [(8, 12), (9, 12), (10, 15), (12, 16)]
    third = [(12, 18), (15, 20), (14, 21), (16, 24)]
    fourth = [(18, 24), (20, 30), (24, 36), (24, 30)]

    return [
        add("different", *pair(rng, first)),
        add("different", *pair(rng, second)),
        subtract("different", *pair(rng, third, positive_difference=True)),
        subtract("different", *pair(rng, fourth, positive_difference=True)),
    ]


def three_stage(rng):
    denominators = rng.choice((
        (2, 3, 4), (3, 4, 6), (2, 5, 10),
        (3, 5, 6), (4, 6, 8),
    ))

    addition = [proper(rng, d) for d in denominators]

    for _ in range(200):
        subtraction = [
            proper(rng, d)
            for d in rng.sample((3, 4, 5, 6, 8), 3)
        ]
        if value(subtraction[0]) > sum(value(q) for q in subtraction[1:]):
            break
    else:
        raise ValueError("Could not construct positive three-term subtraction")

    left, unknown = pair(
        rng, [(3, 4), (4, 5), (5, 6), (4, 7)], below_one=True
    )

    start, end = pair(
        rng, [(5, 3), (7, 4), (8, 3), (6, 5)],
        positive_difference=True,
    )

    return [
        calculate("add.three", addition, ["+", "+"]),
        calculate("sub.three", subtraction, ["-", "-"]),
        missing(left, unknown, "+"),
        missing(start, reduced(value(start) - value(end)), "-"),
    ]


def mixed_addition_stage(rng):
    a = rng.randint(1, 5)
    b = rng.randint(1, 5)
    d = rng.randint(4, 9)
    n = rng.randint(1, d - 2)
    m = rng.randint(1, d - n - 1)
    carry = rng.randint(d - m + 1, d - 1) if m > 1 else d - 1

    if carry + m <= d:
        m = 2
        n = 1
        carry = d - 1

    left, right = pair(
        rng, [(3, 4), (4, 5), (6, 8), (5, 6)], above_one=True
    )

    options = {"mixed_input": True, "mixed_answer": True}

    return [
        add("mixed", mixed(a, n, d), mixed(b, m, d), **options),
        add("mixed", mixed(a, carry, d), mixed(b, m, d), **options),
        add(
            "mixed",
            mixed(a + 1, left["numerator"], left["denominator"]),
            mixed(b, right["numerator"], right["denominator"]),
            **options
        ),
        missing(
            mixed(a, 1, rng.choice((3, 4, 5))),
            mixed(b, 2, rng.choice((3, 5, 7))),
            "+", True,
        ),
    ]


def mixed_subtraction_stage(rng):
    a = rng.randint(4, 10)
    b = rng.randint(1, a - 2)
    d = rng.randint(4, 10)
    n, m = sorted(rng.sample(range(1, d), 2))

    larger, smaller = pair(
        rng, [(3, 4), (4, 5), (5, 6), (6, 8), (5, 8)],
        positive_difference=True,
    )

    def combine(whole, fraction):
        return mixed(
            whole, fraction["numerator"], fraction["denominator"]
        )

    options = {"mixed_input": True, "mixed_answer": True}

    return [
        subtract("mixed", mixed(a, m, d), mixed(b, n, d), **options),
        subtract(
            "mixed", combine(a, larger), combine(b, smaller), **options
        ),
        subtract("exchange", mixed(a, n, d), mixed(b, m, d), **options),
        subtract(
            "exchange", combine(a + 1, smaller), combine(b, larger), **options
        ),
    ]


def signed_stage(rng):
    a = rng.randint(4, 10)
    b = rng.randint(1, a - 2)
    d = rng.randint(3, 9)
    numerator = rng.randint(1, d - 1)

    x = rng.randint(d + 1, 2 * d - 1)
    y = rng.randint(2 * d + 1, 3 * d - 1)

    first, second = rng.choice((
        (3, 4), (4, 5), (5, 6), (3, 7), (5, 8),
    ))
    left = rng.randint(2 * first + 1, 3 * first - 1)
    right = rng.randint(second + 1, 2 * second - 1)

    return [
        subtract(
            "exchange", part(a), mixed(b, numerator, d),
            mixed_input=True, mixed_answer=True,
        ),
        subtract("signed", part(x, d), part(y, d)),
        add("signed", part(-left, first), part(right, second)),
        subtract("signed", part(-left, first), part(-right, second)),
    ]


BUILDERS = (
    same_stage,
    related_stage,
    different_stage,
    efficient_stage,
    three_stage,
    mixed_addition_stage,
    mixed_subtraction_stage,
    signed_stage,
)


def signature(item):
    return item["expression"]


def sections(seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")

    original = reference()
    reserved = {
        signature(item)
        for rows in original
        for item in rows
    }

    seen = set()

    for offset, builder in enumerate(BUILDERS):
        stage = offset + 18
        title = fraction_plan.STAGES[stage - 1][0]

        if seed == 0:
            rows = original[offset]
        else:
            for attempt in range(300):
                rng = Random(
                    "fractions.additive.%d.%d.%d"
                    % (stage, seed, attempt)
                )
                rows = builder(rng)
                visible = {signature(item) for item in rows}

                if stage == 24 and len({
                    value(item["fraction_model"]["value"])
                    for item in rows
                }) != 4:
                    continue

                if (
                    len(visible) == 4
                    and visible.isdisjoint(reserved)
                    and visible.isdisjoint(seen)
                ):
                    break
            else:
                raise ValueError("Could not generate " + title)

        for position, item in enumerate(rows, 1):
            expected = fraction_plan.expected_form(stage, position)
            if item["form"] != expected:
                raise ValueError("Incorrect placement in " + title)

            identity = signature(item)
            if identity in seen:
                raise ValueError("Repeated expression " + identity)
            seen.add(identity)

        yield title, rows