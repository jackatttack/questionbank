"""Fractions Q101-112: multiplication and cancellation.

Role: clean · Part of: questionbank/fractions · Pure

The three stages move from interpreting multiplication to efficient
cancellation, geometry, mixed numbers and controlled sign changes.
"""

from fractions import Fraction
from random import Random
from math import gcd

from . import fraction_plan
from . import fraction_products as products
from .fraction_arithmetic import part, mixed, written, expression
from .fraction_model import value
from .fraction_questions import question, working, illustration


# ---- Reusable product questions --------------------------------------

def multiply(family, left, right, mixed_numbers=False, both=False):
    model = products.product(left, right)
    model["mixed_input"] = mixed_numbers
    model["mixed_answer"] = mixed_numbers

    calculation = expression([left, right], ["×"], mixed_numbers)
    answer = written(model["value"], mixed_numbers)
    steps = products.calculation_steps(
        model,
        mixed_input=mixed_numbers,
        mixed_answer=mixed_numbers,
        show_both=both,
    )

    figure = None
    explanation = None
    prompt = "Calculate and simplify."

    if mixed_numbers:
        prompt = "Calculate. Give a mixed number where appropriate."

    if family == "cancel":
        if not products.cancellation_count(model):
            raise ValueError("Cancellation question needs a common factor")
        prompt = "Simplify before multiplying."

        if both:
            prompt = (
                "Calculate using two methods. "
                "Explain which method is more efficient."
            )
            steps.append(
                "Cancelling first keeps the numbers smaller and "
                "reduces the arithmetic required."
            )

    if family == "fraction_of_fraction":
        calculation = written(left) + " of " + written(right)
        prompt = "Find the following fraction of a fraction."

        figure = illustration(
            {
                "shape": "fraction_area",
                "horizontal": right,
                "vertical": left,
            },
            role="supporting",
            teaching=True,
        )

        explanation = {
            "shape": "completed_fraction_area",
            "horizontal": right,
            "vertical": left,
            "selected_cells": model["direct_product"]["numerator"],
            "total_cells": model["direct_product"]["denominator"],
        }

        raw = model["direct_product"]

        steps = [
            "The whole is divided into %d equal cells."
            % raw["denominator"],
            "Select %d of the %d columns."
            % (right["numerator"], right["denominator"]),
            "Take %d of the %d rows within those columns."
            % (left["numerator"], left["denominator"]),
            "%d of the %d cells lie in the overlap."
            % (raw["numerator"], raw["denominator"]),
            written(raw) + " = " + answer
            if written(raw) != answer else answer,
        ]

    if family == "area":
        calculation = (
            "A rectangle has length %s cm and width %s cm."
            % (written(left), written(right))
        )
        prompt = "Find its area in square centimetres."

        figure = illustration(
            {
                "shape": "fraction_rectangle",
                "length": left,
                "width": right,
                "unit": "cm",
            },
            role="supporting",
            teaching=True,
        )

        steps = [
            "Area = length × width.",
            expression([left, right], ["×"]),
        ] + steps
        answer += " cm²"
        steps.append(answer)
        model["unit"] = "cm²"

    if family == "signed":
        negatives = sum(
            item["numerator"] < 0 for item in (left, right)
        )
        steps.insert(
            0,
            "Two negative factors give a positive product."
            if negatives == 2 else
            "One negative factor gives a negative product.",
        )

    item = question(
        "mul." + family,
        prompt + " " + calculation,
        answer,
        model,
        working(*steps),
        figure=figure,
        explanation_figure=explanation,
    )

    if family == "area":
        item["prompt"] = [calculation, prompt]
    else:
        item["prompt"] = [prompt, calculation]

    item["expression"] = calculation
    item["calculator"] = "non_calculator"
    return item


# ---- Reference material ----------------------------------------------

def reference():
    return [
        [
            multiply("integer", part(6), part(3, 4)),
            multiply("proper", part(2, 3), part(4, 5)),
            multiply("fraction_of_fraction", part(2, 3), part(3, 4)),
            multiply("proper", part(5, 7), part(3, 8)),
        ],
        [
            multiply("cancel", part(3, 4), part(8, 9)),
            multiply("cancel", part(14, 15), part(5, 21)),
            multiply("cancel", part(39, 56), part(42, 65), both=True),
            multiply("area", part(5, 6), part(3, 4)),
        ],
        [
            multiply(
                "mixed", mixed(1, 1, 2), mixed(2, 1, 3),
                mixed_numbers=True,
            ),
            multiply(
                "mixed", mixed(2, 2, 5), mixed(1, 7, 8),
                mixed_numbers=True,
            ),
            multiply("signed", part(-3, 5), part(10, 9)),
            multiply("signed", part(-3, 5), part(-10, 9)),
        ],
    ]


# ---- Controlled variation --------------------------------------------

def proper(rng, maximum=10):
    denominator = rng.randint(2, maximum)
    choices = [
        n for n in range(1, denominator)
        if gcd(n, denominator) == 1
    ]
    return part(rng.choice(choices), denominator)


def mixed_choice(rng):
    fraction = proper(rng, 8)
    whole = rng.randint(1, 4)
    return mixed(
        whole, fraction["numerator"], fraction["denominator"]
    )


def choose_product(rng, minimum=0, maximum=10,
                   mixed_numbers=False, simple=False):
    for _ in range(1000):
        if mixed_numbers:
            left = mixed_choice(rng)
            right = mixed_choice(rng)
        else:
            left = proper(rng, maximum)
            right = proper(rng, maximum)

        if value(left) == value(right):
            continue

        model = products.product(left, right)
        count = products.cancellation_count(model)

        if count < minimum:
            continue

        if simple and count:
            continue

        if mixed_numbers and model["value"]["denominator"] == 1:
            continue

        return left, right

    raise ValueError("Could not construct suitable product")


def efficient_pair(rng):
    """Build difficult-looking products with two useful cancellations."""
    for _ in range(2000):
        a, b, c, d = (
            rng.randint(2, 9) for _ in range(4)
        )
        first, second = rng.sample((3, 5, 7, 11, 13), 2)

        left = part(a * first, b * second)
        right = part(c * second, d * first)

        if value(left) >= 1 or value(right) >= 1:
            continue

        if gcd(left["numerator"], left["denominator"]) != 1:
            continue
        if gcd(right["numerator"], right["denominator"]) != 1:
            continue

        model = products.product(left, right)

        if products.cancellation_count(model) != 2:
            continue

        if model["direct_product"]["denominator"] < 500:
            continue

        if model["value"]["denominator"] > 80:
            continue

        return left, right

    return rng.choice((
        (part(39, 56), part(42, 65)),
        (part(15, 28), part(21, 25)),
        (part(35, 48), part(36, 55)),
    ))


def generated(rng):
    integer = rng.randint(3, 16)
    left, right = choose_product(rng, maximum=7, simple=True)

    visual_left = proper(rng, 5)
    visual_right = proper(rng, 6)

    first = [
        multiply("integer", part(integer), proper(rng, 8)),
        multiply("proper", left, right),
        multiply("fraction_of_fraction", visual_left, visual_right),
        multiply(
            "proper",
            *choose_product(rng, maximum=11, simple=True),
        ),
    ]

    second = [
        multiply("cancel", *choose_product(rng, minimum=1)),
        multiply("cancel", *choose_product(rng, minimum=2, maximum=15)),
        multiply("cancel", *efficient_pair(rng), both=True),
        multiply("area", *choose_product(rng, minimum=1, maximum=9)),
    ]

    negative_left, positive_right = choose_product(
        rng, minimum=1, maximum=12
    )

    negative_left = part(
        -negative_left["numerator"], negative_left["denominator"]
    )
    negative_right = part(
        -positive_right["numerator"], positive_right["denominator"]
    )

    third = [
        multiply(
            "mixed",
            *choose_product(rng, mixed_numbers=True),
            mixed_numbers=True,
        ),
        multiply(
            "mixed",
            *choose_product(rng, minimum=1, mixed_numbers=True),
            mixed_numbers=True,
        ),
        multiply("signed", negative_left, positive_right),
        multiply("signed", negative_left, negative_right),
    ]

    return [first, second, third]


def sections(seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")

    original = reference()
    reserved = {
        row["expression"]
        for group in original
        for row in group
    }

    if seed == 0:
        groups = original
    else:
        for attempt in range(300):
            rng = Random("fractions.multiply.%d.%d" % (seed, attempt))
            groups = generated(rng)
            visible = {
                row["expression"]
                for group in groups
                for row in group
            }

            if len(visible) == 12 and visible.isdisjoint(reserved):
                break
        else:
            raise ValueError("Could not assemble multiplication stages")

    for offset, rows in enumerate(groups):
        stage = offset + 26
        title = fraction_plan.STAGES[stage - 1][0]

        for position, item in enumerate(rows, 1):
            if item["form"] != fraction_plan.expected_form(stage, position):
                raise ValueError("Incorrect placement in " + title)

        yield title, rows