"""Fractions Q29-48: mixed numbers, magnitude and comparison.

Role: clean · Part of: questionbank/fractions · Pure

All comparisons and number-line positions use exact rational values.
Open questions retain a sample solution and explicit acceptance rules.
The mathematical model is independent of diagram dimensions.
"""

from fractions import Fraction
from math import gcd
from random import Random

from . import fraction_plan
from .fraction_model import representation, reduced
from .fraction_questions import (
    question, notation, working, illustration,
)


# ---- Exact relationships ---------------------------------------------

def common_denominator(pairs):
    result = 1
    for _, denominator in pairs:
        result = result * denominator // gcd(result, denominator)
    return result


def fraction_list(pairs):
    return ", ".join(notation(*pair) for pair in pairs)


def equivalent_list(pairs, denominator):
    return [
        (a * (denominator // b), denominator)
        for a, b in pairs
    ]


def mixed_text(whole, numerator, denominator):
    return "%d %s" % (whole, notation(numerator, denominator))


def mixed_parts(numerator, denominator):
    whole, remaining = divmod(numerator, denominator)
    if whole < 1 or remaining == 0:
        raise ValueError("Expected a non-integral improper fraction")
    return whole, remaining, denominator


def number_line(low, high, subdivisions, markers=()):
    if type(low) is not int or type(high) is not int or low >= high:
        raise ValueError("Expected increasing whole-number boundaries")

    if type(subdivisions) is not int or subdivisions < 1:
        raise ValueError("Expected positive subdivisions")

    visible = []

    for label, number in markers:
        number = Fraction(number)
        if not low <= number <= high:
            raise ValueError("Number-line marker outside its range")
        if (number * subdivisions).denominator != 1:
            raise ValueError("Marker does not lie on a tick")
        visible.append({
            "label": str(label),
            "position": reduced(number),
        })

    return {
        "shape": "number_line",
        "minimum": low,
        "maximum": high,
        "subdivisions": subdivisions,
        "markers": visible,
    }


# ---- Stage 8: mixed numbers ------------------------------------------

def mixed_visual(whole, numerator, denominator):
    total = whole * denominator + numerator

    drawing = {
        "shape": "multiple_bars",
        "parts_per_whole": denominator,
        "shaded_counts": [denominator] * whole + [numerator],
    }

    return question(
        "mixed.visual",
        "Write the shaded quantity as a mixed number "
        "and as an improper fraction.",
        "%s = %s" % (
            mixed_text(whole, numerator, denominator),
            notation(total, denominator),
        ),
        {
            "task": "mixed_visual",
            "whole": whole,
            "remainder": numerator,
            "denominator": denominator,
            "improper": representation(total, denominator),
        },
        working(
            "There are %d complete wholes." % whole,
            "Each whole contains %d equal parts." % denominator,
            "%d × %d + %d = %d" % (
                whole, denominator, numerator, total
            ),
            mixed_text(whole, numerator, denominator)
            + " = " + notation(total, denominator),
        ),
        figure=illustration(drawing),
    )


def to_improper(whole, numerator, denominator, support=False):
    total = whole * denominator + numerator
    mixed = mixed_text(whole, numerator, denominator)

    figure = None
    if whole <= 5:
        figure = illustration(
            {
                "shape": "multiple_bars",
                "parts_per_whole": denominator,
                "shaded_counts": [denominator] * whole + [numerator],
            },
            role="supporting",
            teaching=support,
        )

    return question(
        "mixed.to_improper",
        "Write %s as an improper fraction." % mixed,
        notation(total, denominator),
        {
            "task": "to_improper",
            "whole": whole,
            "remainder": numerator,
            "denominator": denominator,
            "improper": representation(total, denominator),
        },
        working(
            "%d × %d = %d" % (whole, denominator, whole * denominator),
            "%d + %d = %d" % (whole * denominator, numerator, total),
            mixed + " = " + notation(total, denominator),
        ),
        figure=figure,
    )


def to_mixed(numerator, denominator):
    whole, remainder, denominator = mixed_parts(numerator, denominator)
    answer = mixed_text(whole, remainder, denominator)

    return question(
        "mixed.to_mixed",
        "Write %s as a mixed number." % notation(numerator, denominator),
        answer,
        {
            "task": "to_mixed",
            "whole": whole,
            "remainder": remainder,
            "denominator": denominator,
            "improper": representation(numerator, denominator),
        },
        working(
            "%d ÷ %d = %d remainder %d"
            % (numerator, denominator, whole, remainder),
            "The remainder gives the numerator of the fractional part.",
            answer,
        ),
    )


# ---- Stage 9: number lines -------------------------------------------

def place_on_line(numerator, denominator, high):
    target = Fraction(numerator, denominator)
    drawing = number_line(0, high, denominator)
    answer = number_line(
        0, high, denominator,
        [("A", target)],
    )

    return question(
        "meaning.line",
        "Mark %s on the number line and label it A."
        % notation(numerator, denominator),
        "A at " + notation(numerator, denominator),
        {
            "task": "place_on_line",
            "position": representation(numerator, denominator),
            "tick": numerator,
        },
        working(
            "Each interval represents " + notation(1, denominator) + ".",
            "Count %d intervals from zero." % numerator,
            "Mark A at " + notation(numerator, denominator) + ".",
        ),
        figure=illustration(drawing),
        explanation_figure=answer,
    )


def read_mixed_line(whole, numerator, denominator):
    improper = whole * denominator + numerator
    number = Fraction(improper, denominator)

    drawing = number_line(
        whole - 1, whole + 1, denominator,
        [("P", number)],
    )

    return question(
        "mixed.visual",
        "Write the value of P as a mixed number.",
        mixed_text(whole, numerator, denominator),
        {
            "task": "read_mixed_line",
            "whole": whole,
            "remainder": numerator,
            "denominator": denominator,
            "improper": representation(improper, denominator),
        },
        working(
            "There are %d equal intervals in each whole." % denominator,
            "P is %d intervals beyond %d." % (numerator, whole),
            mixed_text(whole, numerator, denominator),
        ),
        figure=illustration(drawing),
    )


# ---- Stages 10-11: comparing quantities ------------------------------

def order(code, pairs, support=False):
    values = [Fraction(a, b) for a, b in pairs]

    if len(set(values)) != len(values):
        raise ValueError("Ordering question contains equal values")

    ordered = sorted(pairs, key=lambda pair: Fraction(*pair))
    answer = " < ".join(notation(*pair) for pair in ordered)
    denominator = common_denominator(pairs)
    equivalent = equivalent_list(pairs, denominator)

    if code == "same_denominator":
        reason = (
            "The denominators are equal. Compare the numerators."
        )
        lines = [reason, answer]

    elif code == "same_numerator":
        reason = (
            "The positive numerators are equal. A larger denominator "
            "means smaller pieces."
        )
        lines = [reason, answer]

    else:
        lines = [
            "Use %d as a common denominator." % denominator,
            fraction_list(equivalent),
        ]
        if code == "negative":
            lines.append(
                "Among negative numbers, the value further left is smaller."
            )
        lines.append(answer)

    figure = None
    explanation = None

    if code == "negative" and denominator <= 12:
        low = min(a // b for a, b in pairs)
        high = max(-(-a // b) for a, b in pairs)

        figure = illustration(
            number_line(low, high, denominator),
            role="supporting",
            teaching=support,
        )

        explanation = number_line(
            low, high, denominator,
            [(notation(a, b), Fraction(a, b)) for a, b in pairs],
        )

    return question(
        "compare." + code,
        "Put these fractions in order, starting with the smallest. "
        + fraction_list(pairs),
        answer,
        {
            "task": "order",
            "given": [representation(*pair) for pair in pairs],
            "ordered": [representation(*pair) for pair in ordered],
            "common_denominator": denominator,
        },
        working(*lines),
        figure=figure,
        explanation_figure=explanation,
    )


def common(pairs):
    denominator = common_denominator(pairs)
    equivalent = equivalent_list(pairs, denominator)

    lines = [
        "The lowest common denominator is %d." % denominator
    ]

    for pair, target in zip(pairs, equivalent):
        factor = denominator // pair[1]
        if factor != 1:
            lines.append(
                "Multiply both parts of %s by %d to get %s."
                % (notation(*pair), factor, notation(*target))
            )

    lines.append(fraction_list(equivalent))

    return question(
        "equiv.common",
        "Write these fractions with their lowest common denominator. "
        + fraction_list(pairs),
        fraction_list(equivalent),
        {
            "task": "common_denominator",
            "given": [representation(*pair) for pair in pairs],
            "equivalent": [representation(*pair) for pair in equivalent],
            "common_denominator": denominator,
        },
        working(*lines),
    )


# ---- Stage 12: density of rational numbers ---------------------------

def between(left, right, count=1, support=False):
    lower = Fraction(*left)
    upper = Fraction(*right)

    if lower >= upper:
        raise ValueError("The lower endpoint must be smaller")
    if type(count) is not int or count < 1:
        raise ValueError("Expected at least one requested fraction")

    initial = common_denominator((left, right))
    denominator = initial

    while (upper - lower) * denominator < count + 1:
        denominator += initial

    first = int(lower * denominator)
    last = int(upper * denominator)

    candidates = [
        Fraction(first + index, denominator)
        for index in range(1, count + 1)
    ]

    if count == 1:
        quantity = "a fraction"
    else:
        quantity = "%d different fractions" % count

    prompt = "Find %s strictly between %s and %s." % (
        quantity, notation(*left), notation(*right)
    )

    result = ", ".join(str(number) for number in candidates)
    lines = []

    if left[1] != right[1]:
        lines.append(
            "With denominator %d the endpoints are %s and %s."
            % (
                initial,
                notation(int(lower * initial), initial),
                notation(int(upper * initial), initial),
            )
        )

    if denominator != initial:
        lines.append(
            "There are too few whole numerator values between these. "
            "Subdivide the parts again."
        )

    lines.extend([
        "Use denominator %d." % denominator,
        "%s < %s < %s" % (
            notation(first, denominator),
            " < ".join(
                notation(first + index, denominator)
                for index in range(1, count + 1)
            ),
            notation(last, denominator),
        ),
        "One possible answer is " + result + ".",
        "Other correct fractions are accepted.",
    ])

    figure = None

    if (
        left[1] == right[1]
        and left[1] <= 12
        and lower >= 0
        and upper <= 1
    ):
        figure = illustration(
            number_line(
                0, 1, left[1],
                [("A", lower), ("B", upper)],
            ),
            role="supporting",
            teaching=support,
        )

    return question(
        "compare.between",
        prompt,
        "For example, " + result,
        {
            "task": "between",
            "lower": representation(*left),
            "upper": representation(*right),
            "count": count,
            "examples": [reduced(number) for number in candidates],
            "acceptance": "distinct_strictly_between",
        },
        working(*lines),
        figure=figure,
    )


def accepts_between(model, answers):
    """Accept any distinct exact rational values inside the open interval."""
    if model["task"] != "between":
        raise ValueError("Expected a fraction-between model")

    if len(answers) != model["count"]:
        return False

    if any(type(answer) not in (int, Fraction) for answer in answers):
        return False

    lower = model["lower"]
    upper = model["upper"]

    a = Fraction(lower["numerator"], lower["denominator"])
    b = Fraction(upper["numerator"], upper["denominator"])

    values = [Fraction(answer) for answer in answers]
    return len(set(values)) == len(values) and all(
        a < value < b for value in values
    )


# ---- Authored Set A --------------------------------------------------

def reference():
    return [
        [
            mixed_visual(1, 3, 4),
            to_improper(2, 3, 4, True),
            to_mixed(17, 5),
            to_improper(7, 5, 8),
        ],
        [
            place_on_line(3, 5, 1),
            place_on_line(7, 4, 2),
            read_mixed_line(2, 2, 3),
            order("negative", [(1, 2), (-3, 4), (-1, 4)], True),
        ],
        [
            order("same_denominator", [(5, 8), (7, 8), (3, 8)]),
            order("same_numerator", [(3, 8), (3, 5), (3, 10)]),
            order("same_numerator", [(7, 8), (7, 5), (7, 10)]),
            order("different", [(2, 3), (3, 4), (5, 8)]),
        ],
        [
            common([(2, 3), (5, 6)]),
            common([(3, 4), (5, 6), (7, 9)]),
            order("different", [(5, 6), (7, 9), (3, 4), (4, 5)]),
            order("negative", [(-2, 3), (1, 4), (-5, 6), (1, 2)]),
        ],
        [
            between((2, 7), (6, 7), support=True),
            between((3, 7), (4, 7)),
            order("different", [(3, 7), (2, 5), (5, 12)]),
            between((2, 5), (3, 7), count=3),
        ],
    ]


# ---- Seeded equivalents ----------------------------------------------

def mixed_choice(rng, low, high, maximum=9):
    denominator = rng.randint(3, maximum)
    numerator = rng.choice([
        n for n in range(1, denominator)
        if gcd(n, denominator) == 1
    ])
    return rng.randint(low, high), numerator, denominator


def shuffled(rng, pairs):
    result = list(pairs)
    rng.shuffle(result)
    ordered = sorted(result, key=lambda pair: Fraction(*pair))
    if result == ordered:
        result[0], result[1] = result[1], result[0]
    return result


def varied_pairs(rng, denominators, count):
    selected = rng.sample(denominators, count)
    pairs = []

    for denominator in selected:
        numerator = rng.choice([
            n for n in range(1, denominator)
            if gcd(n, denominator) == 1
        ])
        pairs.append((numerator, denominator))

    return shuffled(rng, pairs)


def generated(rng):
    whole_a, a, b = mixed_choice(rng, 1, 2, 6)
    whole_b, c, d = mixed_choice(rng, 2, 5, 7)
    whole_c, e, f = mixed_choice(rng, 2, 7)
    whole_d, g, h = mixed_choice(rng, 6, 12, 12)

    stage8 = [
        mixed_visual(whole_a, a, b),
        to_improper(whole_b, c, d, True),
        to_mixed(whole_c * f + e, f),
        to_improper(whole_d, g, h),
    ]

    _, n1, d1 = mixed_choice(rng, 1, 1, 8)
    _, n2, d2 = mixed_choice(rng, 1, 1, 7)
    marker = mixed_choice(rng, 2, 4, 7)

    denominator = rng.choice((4, 6, 8, 10))
    negatives = rng.sample(range(1, denominator), 2)
    positive = rng.randint(1, denominator - 1)

    stage9 = [
        place_on_line(n1, d1, 1),
        place_on_line(d2 + n2, d2, 2),
        read_mixed_line(*marker),
        order(
            "negative",
            shuffled(rng, [
                (-negatives[0], denominator),
                (-negatives[1], denominator),
                (positive, denominator),
            ]),
            True,
        ),
    ]

    common_d = rng.randint(5, 12)
    numerators = rng.sample(range(1, common_d), 3)
    first = rng.randint(2, 5)
    shared = sorted(rng.sample(range(first + 1, 14), 3))
    second = rng.randint(shared[0] + 1, shared[-1] - 1)

    stage10 = [
        order(
            "same_denominator",
            shuffled(rng, [(n, common_d) for n in numerators]),
        ),
        order(
            "same_numerator",
            shuffled(rng, [(first, d) for d in shared]),
        ),
        order(
            "same_numerator",
            shuffled(rng, [(second, d) for d in shared]),
        ),
        order("different", varied_pairs(rng, [3, 4, 5, 6, 8], 3)),
    ]

    base = rng.randint(3, 7)
    multiple = base * rng.choice((2, 3))
    first_pair = varied_pairs(rng, [base, multiple], 2)

    denominator_pool = rng.choice((
        [3, 4, 6, 12],
        [2, 3, 4, 6],
        [3, 6, 9, 18],
        [2, 4, 5, 10],
    ))

    negative_pairs = varied_pairs(rng, [2, 3, 4, 6], 4)
    signed = [
        (-n if i < 2 else n, d)
        for i, (n, d) in enumerate(negative_pairs)
    ]

    stage11 = [
        common(first_pair),
        common(varied_pairs(rng, denominator_pool, 3)),
        order("different", varied_pairs(rng, [3, 4, 5, 6, 8, 9], 4)),
        order("negative", shuffled(rng, signed)),
    ]

    denominator = rng.randint(5, 12)
    lower = rng.randint(1, denominator - 3)
    upper = rng.randint(lower + 2, denominator - 1)
    adjacent = rng.randint(1, denominator - 2)

    close_pool = [
        ((a, b), (c, d))
        for b in range(3, 11)
        for d in range(3, 11)
        for a in range(1, b)
        for c in range(1, d)
        if b * c - a * d == 1
        and b * d <= 60
    ]

    left, right = rng.choice(close_pool)

    stage12 = [
        between((lower, denominator), (upper, denominator), support=True),
        between((adjacent, denominator), (adjacent + 1, denominator)),
        order("different", varied_pairs(rng, [4, 5, 6, 7, 8, 9], 3)),
        between(left, right, count=3),
    ]

    return [stage8, stage9, stage10, stage11, stage12]


def signatures(groups):
    return [
        (tuple(item["prompt"]), str(item.get("figure")))
        for rows in groups
        for item in rows
    ]


def sections(seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")

    if seed == 0:
        groups = reference()
    else:
        reserved = set(signatures(reference()))

        for attempt in range(200):
            rng = Random("fractions.magnitude.%d.%d" % (seed, attempt))
            groups = generated(rng)
            visible = signatures(groups)

            if len(set(visible)) == 20 and reserved.isdisjoint(visible):
                break
        else:
            raise ValueError("Could not assemble fresh magnitude stages")

    for offset, rows in enumerate(groups):
        stage = offset + 8
        title = fraction_plan.STAGES[stage - 1][0]

        for position, item in enumerate(rows, 1):
            expected = fraction_plan.expected_form(stage, position)
            if item["form"] != expected:
                raise ValueError("Unexpected form in " + title)

        yield title, rows