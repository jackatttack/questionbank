"""Fractions Q13-28: equivalence, simplification and reasoning.

Role: clean · Part of: questionbank/fractions · Pure

Scale factors vary deliberately within each stage. Equivalent
fractions retain their original written representations.
"""

from fractions import Fraction
from math import gcd
from random import Random

from . import fraction_plan
from .fraction_model import representation, reduced
from .fraction_questions import (
    question, notation, working, partition, illustration,
)


# ---- Reusable numerical choices --------------------------------------

PROPER = tuple(
    (a, b)
    for b in range(2, 11)
    for a in range(1, b)
    if gcd(a, b) == 1
)

IMPROPER = tuple(
    (a, b)
    for b in range(2, 10)
    for a in range(b + 1, 3 * b)
    if gcd(a, b) == 1
)


def scaled(pair, scale):
    a, b = pair
    return a * scale, b * scale


def prime_factors(number):
    if type(number) is not int or number < 2:
        raise ValueError("Expected an integer of at least two")

    factors = []
    divisor = 2

    while divisor * divisor <= number:
        while number % divisor == 0:
            factors.append(divisor)
            number //= divisor
        divisor += 1

    if number > 1:
        factors.append(number)

    return factors


def product_text(factors):
    return " × ".join(str(n) for n in factors) or "1"


# ---- Visual equivalence ----------------------------------------------

def visual_match(pair, scale, order):
    a, b = pair
    target = a * scale
    parts = b * scale

    candidates = [target - 1, target, target + 1]
    choices = [candidates[index] for index in order]
    correct = choices.index(target)
    letter = "ABC"[correct]

    drawing = {
        "shape": "match",
        "source": partition("circle", b, range(a)),
        "options": [
            partition("bar", parts, range(count))
            for count in choices
        ],
    }

    return question(
        "equiv.visual",
        "Which bar represents the same fraction as the shaded circle? "
        "Write both fractions.",
        "%s. %s = %s" % (
            letter, notation(a, b), notation(target, parts)
        ),
        {
            "task": "visual_equivalence",
            "correct_index": correct,
            "original": representation(a, b),
            "equivalent": representation(target, parts),
        },
        working(
            "The circle represents " + notation(a, b) + ".",
            "Multiply both numerator and denominator by %d." % scale,
            "%s = %s" % (notation(a, b), notation(target, parts)),
            "The matching bar is " + letter + ".",
        ),
        figure=illustration(drawing),
    )


# ---- Missing values --------------------------------------------------

def missing(pair, source_scale, target_scale, field, support=False):
    if field not in ("numerator", "denominator"):
        raise ValueError("Unknown missing fraction component")

    if source_scale == target_scale:
        raise ValueError("An equivalence question must change scale")

    a, b = pair
    left = scaled(pair, source_scale)
    right = scaled(pair, target_scale)

    if field == "numerator":
        target = "□/%d" % right[1]
        answer = right[0]
    else:
        target = "%d/□" % right[0]
        answer = right[1]

    expression = notation(*left) + " = " + target

    if target_scale % source_scale == 0:
        operation = "Multiply"
        factor = target_scale // source_scale
        symbol = "×"
    elif source_scale % target_scale == 0:
        operation = "Divide"
        factor = source_scale // target_scale
        symbol = "÷"
    else:
        raise ValueError("Use the chain generator for two-step scaling")

    known_index = 1 if field == "numerator" else 0
    unknown_index = 1 - known_index

    steps = working(
        "%d %s %d = %d" % (
            left[known_index], symbol, factor, right[known_index]
        ),
        "%s both parts of the fraction by %d." % (operation, factor),
        "%d %s %d = %d" % (
            left[unknown_index], symbol, factor, answer
        ),
        notation(*left) + " = " + notation(*right),
    )

    figure = None

    if field == "numerator" and max(left[1], right[1]) <= 30:
        figure = illustration(
            {
                "shape": "equivalent_bars",
                "source": partition("bar", left[1], range(left[0])),
                "target": partition("bar", right[1]),
            },
            role="supporting",
            teaching=support,
        )

    return question(
        "equiv." + field,
        "Find the missing number. " + expression,
        str(answer),
        {
            "task": "missing_equivalent",
            "field": field,
            "left": representation(*left),
            "right": representation(*right),
            "base": representation(a, b),
        },
        steps,
        figure=figure,
    )


def chain(pair, scales):
    a, b = pair
    values = [scaled(pair, scale) for scale in scales]

    expression = "%s = □/%d = %d/□ = □/%d" % (
        notation(*values[0]),
        values[1][1],
        values[2][0],
        values[3][1],
    )

    answers = [values[1][0], values[2][1], values[3][0]]
    completed = " = ".join(notation(*item) for item in values)

    return question(
        "equiv.several",
        "Complete the chain of equivalent fractions. " + expression,
        ", ".join(str(n) for n in answers),
        {
            "task": "equivalence_chain",
            "base": representation(a, b),
            "fractions": [representation(*item) for item in values],
            "missing": answers,
        },
        working(
            "First simplify %s to %s."
            % (notation(*values[0]), notation(a, b)),
            "Use this simplest fraction to complete each missing value.",
            completed,
        ),
    )


def explain_equivalence(pair, first, second):
    a, b = pair
    left = scaled(pair, first)
    right = scaled(pair, second)

    return question(
        "equiv.explain",
        "Explain why %s and %s are equivalent."
        % (notation(*left), notation(*right)),
        "Both simplify to " + notation(a, b) + ".",
        {
            "task": "explain_equivalence",
            "left": representation(*left),
            "right": representation(*right),
            "base": representation(a, b),
        },
        working(
            "Divide both parts of %s by %d."
            % (notation(*left), first),
            "Divide both parts of %s by %d."
            % (notation(*right), second),
            "%s = %s = %s"
            % (notation(*left), notation(a, b), notation(*right)),
        ),
    )


# ---- Simplification --------------------------------------------------

def simplify(pair, factor, family):
    if gcd(*pair) != 1:
        raise ValueError("Expected a reduced starting fraction")

    if factor < 2:
        raise ValueError("Expected a genuine common factor")

    a, b = scaled(pair, factor)
    result = notation(*pair)

    prompt = "Simplify %s fully." % notation(a, b)
    model = {
        "task": "simplify",
        "original": representation(a, b),
        "common_factor": factor,
        "value": representation(*pair),
    }

    if family == "prime":
        top = prime_factors(a)
        bottom = prime_factors(b)
        common = prime_factors(factor)

        prompt = (
            "Use prime factorisation to simplify %s fully."
            % notation(a, b)
        )
        model["top_factors"] = top
        model["bottom_factors"] = bottom
        model["common_factors"] = common
        steps = working(
            "%d = %s" % (a, product_text(top)),
            "%d = %s" % (b, product_text(bottom)),
            "The common prime factors give %s = %d."
            % (product_text(common), factor),
            "%d ÷ %d = %d" % (a, factor, pair[0]),
            "%d ÷ %d = %d" % (b, factor, pair[1]),
            result,
        )
    else:
        steps = working(
            "The highest common factor of %d and %d is %d."
            % (a, b, factor),
            "%d ÷ %d = %d" % (a, factor, pair[0]),
            "%d ÷ %d = %d" % (b, factor, pair[1]),
            result,
        )

    return question(
        "simplify." + family,
        prompt,
        result,
        model,
        steps,
    )


def cancellation_error(a, digit, b):
    numerator = 10 * a + digit
    denominator = 10 * digit + b
    original = Fraction(numerator, denominator)
    claimed = Fraction(a, b)
    correct = original == claimed

    prompt = (
        "A student crosses out the digit %d in %s and gets %s. "
        "Is the answer correct? Is the method valid? Explain."
        % (
            digit,
            notation(numerator, denominator),
            notation(a, b),
        )
    )

    common = gcd(numerator, denominator)
    result = (
        "Correct answer, invalid method."
        if correct else
        "Incorrect answer and invalid method."
    )

    return question(
        "simplify.error",
        prompt,
        result + " The fraction is " + str(original) + ".",
        {
            "task": "digit_cancellation",
            "original": representation(numerator, denominator),
            "claim": representation(a, b),
            "removed_digit": digit,
            "answer_correct": correct,
            "method_valid": False,
            "value": reduced(original),
        },
        working(
            "The highest common factor is %d." % common,
            "%s = %s" % (notation(numerator, denominator), original),
            "The student's numerical answer is correct."
            if correct else "The student's numerical answer is incorrect.",
            "Cancellation requires a common factor of the entire "
            "numerator and denominator.",
            "Crossing out matching digits is not a valid rule.",
            "For example, 12/24 is 1/2, whereas crossing out "
            "the twos gives 1/4.",
        ),
    )


# ---- Authored teaching stages ----------------------------------------

def reference():
    return [
        [
            visual_match((3, 4), 2, (1, 0, 2)),
            missing((3, 4), 1, 2, "numerator", True),
            missing((3, 4), 1, 5, "numerator"),
            missing((3, 4), 1, 7, "denominator"),
        ],
        [
            missing((2, 3), 6, 1, "numerator"),
            missing((3, 5), 5, 1, "denominator"),
            chain((2, 3), (2, 3, 7, 10)),
            explain_equivalence((3, 4), 6, 9),
        ],
        [
            simplify((3, 4), 2, "basic"),
            simplify((3, 5), 6, "basic"),
            simplify((3, 4), 14, "large"),
            simplify((3, 2), 12, "improper"),
        ],
        [
            simplify((3, 5), 42, "large"),
            simplify((7, 3), 36, "improper"),
            simplify((5, 7), 72, "prime"),
            cancellation_error(1, 6, 4),
        ],
    ]


def generated(rng):
    small = [
        pair for pair in PROPER
        if pair[1] <= 7
    ]
    visual = [
        pair for pair in small
        if pair[1] <= 5
    ]

    shared = rng.choice(visual)
    scales = rng.sample(range(2, 9), 3)
    scales.sort()

    first = [
        visual_match(
            rng.choice(visual),
            rng.choice((2, 3)),
            rng.sample(range(3), 3),
        ),
        missing(shared, 1, scales[0], "numerator", True),
        missing(shared, 1, scales[1], "numerator"),
        missing(shared, 1, scales[2], "denominator"),
    ]

    reverse_a, reverse_b = rng.sample(small, 2)
    base = rng.choice(small)
    first_scale, second_scale = rng.choice((
        (2, 3), (3, 4), (3, 5), (4, 5),
    ))

    second = [
        missing(reverse_a, rng.randint(2, 6), 1, "numerator"),
        missing(reverse_b, rng.randint(2, 8), 1, "denominator"),
        chain(base, (
            first_scale, second_scale,
            rng.randint(6, 8), rng.randint(9, 12),
        )),
        explain_equivalence(
            rng.choice(small),
            *rng.choice(((4, 6), (6, 9), (5, 8), (6, 10))),
        ),
    ]

    simple_a, simple_b = rng.sample(small, 2)
    third = [
        simplify(simple_a, rng.randint(2, 4), "basic"),
        simplify(simple_b, rng.randint(5, 9), "basic"),
        simplify(rng.choice(small), rng.randint(10, 18), "large"),
        simplify(rng.choice(IMPROPER), rng.randint(5, 12), "improper"),
    ]

    coincidences = (
        (1, 6, 4), (1, 9, 5), (2, 6, 5), (4, 9, 8),
    )

    if rng.random() < 0.35:
        error = rng.choice(coincidences)
    else:
        for _ in range(100):
            a, digit, b = rng.sample(range(1, 10), 3)
            top = 10 * a + digit
            bottom = 10 * digit + b

            if (
                top < bottom
                and gcd(top, bottom) > 1
                and Fraction(top, bottom) != Fraction(a, b)
            ):
                error = (a, digit, b)
                break
        else:
            error = (1, 2, 4)

    fourth = [
        simplify(rng.choice(small), rng.randint(20, 45), "large"),
        simplify(rng.choice(IMPROPER), rng.randint(18, 36), "improper"),
        simplify(
            rng.choice(small),
            rng.choice((24, 30, 36, 48, 60, 72, 84)),
            "prime",
        ),
        cancellation_error(*error),
    ]

    return [first, second, third, fourth]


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
            rng = Random("fractions.equivalence.%d.%d" % (seed, attempt))
            groups = generated(rng)
            visible = signatures(groups)
            if len(set(visible)) == 16 and reserved.isdisjoint(visible):
                break
        else:
            raise ValueError("Could not assemble fresh equivalence stages")

    for offset, rows in enumerate(groups):
        stage = offset + 4
        title = fraction_plan.STAGES[stage - 1][0]

        for position, item in enumerate(rows, 1):
            expected = fraction_plan.expected_form(stage, position)
            if item["form"] != expected:
                raise ValueError("Unexpected form in " + title)

        yield title, rows