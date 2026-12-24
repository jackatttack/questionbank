"""Fractions Q133-156: independent Foundation consolidation.

Role: clean · Part of: questionbank/fractions · Pure

Reuses existing arithmetic and quantity builders. Contextual questions
retain the distinction between the original whole and a changing whole.
"""

from fractions import Fraction
from random import Random

from . import fraction_plan
from . import fraction_equivalence as equivalence
from . import fraction_additive as additive
from . import fraction_multiplication as multiplication
from . import fraction_division as division
from . import fraction_quantities as quantities
from . import fraction_expressions as expressions
from .fraction_model import representation, reduced, value
from .fraction_arithmetic import part, mixed, written
from .fraction_questions import question, working, illustration


N = expressions.number
O = expressions.operation


def calculation(code, tree, instruction="Calculate and simplify."):
    answer = expressions.evaluate(tree)
    source = expressions.display(tree)
    steps = expressions.transformations(tree)

    item = question(
        code,
        instruction + " " + source,
        str(answer),
        {
            "task": "expression",
            "tree": tree,
            "value": reduced(answer),
        },
        working(*steps),
    )
    item["prompt"] = [instruction, source]
    item["expression"] = source
    item["calculator"] = "non_calculator"
    return item


def remainder(first, second, context):
    a = value(first)
    b = value(second)
    answer = 1 - a - b

    if not 0 < answer < 1:
        raise ValueError("Shares must leave a positive remainder")

    first_text = written(first)
    second_text = written(second)

    if context == "garden":
        prompt = (
            "%s of a garden is lawn and %s is patio. "
            "The rest is used for flowers. "
            "What fraction is used for flowers?"
            % (first_text, second_text)
        )
    else:
        prompt = (
            "A school spends %s of its budget on equipment and "
            "%s of the original budget on books. "
            "What fraction of the budget remains?"
            % (first_text, second_text)
        )

    return question(
        "sub.remainder",
        prompt,
        str(answer),
        {
            "task": "two_shares",
            "first": first,
            "second": second,
            "value": reduced(answer),
        },
        working(
            "Both fractions refer to the original whole.",
            "%s + %s = %s" % (a, b, a + b),
            "1 - %s = %s" % (a + b, answer),
        ),
    )


def successive(first, second, context, total=None):
    a = value(first)
    b = value(second)

    after_first = 1 - a
    second_share = after_first * b
    remaining = after_first - second_share

    if not (0 < a < 1 and 0 < b < 1):
        raise ValueError("Successive shares must be proper fractions")

    first_text = written(first)
    second_text = written(second)

    if context == "money":
        prompt = (
            "A student spends %s of her money, then %s of what "
            "remains. What fraction of her original money is left?"
            % (first_text, second_text)
        )
        answer = remaining
        result = str(answer)

    elif context == "journey":
        prompt = (
            "A cyclist completes %s of a journey before lunch and "
            "%s of the remaining distance after lunch. "
            "What fraction of the original journey is completed "
            "after lunch?"
            % (first_text, second_text)
        )
        answer = second_share
        result = str(answer)

    elif context == "water":
        prompt = (
            "A container holds %d litres of water. "
            "%s of the water is used in the morning. "
            "%s of the remainder is used in the afternoon. "
            "How many litres are left?"
            % (total, first_text, second_text)
        )
        answer = total * remaining
        result = "%s litres" % answer

    elif context == "reading":
        prompt = (
            "A pupil reads %s of a book on Monday and %s of "
            "the remaining pages on Tuesday. "
            "What fraction of the whole book has been read?"
            % (first_text, second_text)
        )
        answer = 1 - remaining
        result = str(answer)

    else:
        raise ValueError("Unknown successive context")

    lines = [
        "After the first change:",
        "1 - %s = %s" % (a, after_first),
        "The second fraction is taken from this remainder.",
        "%s × %s = %s" % (after_first, b, second_share),
    ]

    if context in ("money", "water"):
        lines.append(
            "%s - %s = %s" % (after_first, second_share, remaining)
        )

    if context == "water":
        lines.append("%d × %s = %s" % (total, remaining, answer))

    if context == "reading":
        lines.append("%s + %s = %s" % (a, second_share, answer))

    lines.append(result)

    return question(
        "amount.successive",
        prompt,
        result,
        {
            "task": "successive",
            "context": context,
            "first": first,
            "second": second,
            "total": total,
            "after_first": reduced(after_first),
            "second_share": reduced(second_share),
            "remaining": reduced(remaining),
            "value": reduced(answer),
        },
        working(*lines),
        figure=illustration(
            {
                "shape": "successive_bars",
                "first": first,
                "second": second,
                "total": total,
            },
            role="supporting",
            teaching=context == "money",
        ),
    )


def mistake(kind, left, right):
    a = value(left)
    b = value(right)

    if kind == "add":
        symbol = "+"
        wrong = Fraction(
            left["numerator"] + right["numerator"],
            left["denominator"] + right["denominator"],
        )
        answer = a + b
        reason = (
            "Adding numerators and denominators independently "
            "does not preserve the sizes of the parts."
        )
        model = additive.arithmetic.additive([left, right], ["+"])
        lines = additive.arithmetic.additive_working(model)

    elif kind == "multiply":
        symbol = "×"
        wrong = Fraction(
            left["numerator"] * right["numerator"],
            left["denominator"],
        )
        answer = a * b
        reason = (
            "The denominators must also be multiplied. "
            "Keeping a common denominator is an addition rule."
        )
        lines = [
            "%s × %s = %s" % (a, b, answer)
        ]

    elif kind == "divide":
        symbol = "÷"
        wrong = b / a
        answer = a / b
        reason = (
            "The student inverted the first fraction. "
            "Keep the first fraction and invert the divisor."
        )
        lines = [
            "%s × %s = %s" % (a, 1 / b, answer)
        ]
    else:
        raise ValueError("Unknown misconception")

    if wrong == answer:
        raise ValueError("The intended misconception produced a true result")

    claim = "%s %s %s = %s" % (
        written(left), symbol, written(right), wrong
    )

    item = question(
        "ops.mistake",
        "A student writes " + claim + ". Find and correct the mistake.",
        str(answer),
        {
            "task": "mistake",
            "kind": kind,
            "left": left,
            "right": right,
            "claim": reduced(wrong),
            "value": reduced(answer),
        },
        working(reason, *lines),
    )
    item["prompt"] = [
        "A student writes", claim,
        "Find and correct the mistake.",
    ]
    item["expression"] = claim
    return item


def proof(a, b):
    first = Fraction(a, b)
    complement = 1 - first
    result = first * complement + first * first

    source = "%s × %s + %s × %s" % (
        first, complement, first, first
    )

    item = question(
        "ops.proof",
        "Show that %s = %s. Explain why this happens."
        % (source, first),
        str(result),
        {
            "task": "distributive_proof",
            "first": reduced(first),
            "complement": reduced(complement),
            "value": reduced(result),
        },
        working(
            "Both products contain the factor %s." % first,
            "%s × (%s + %s)" % (first, complement, first),
            "%s × 1 = %s" % (first, result),
            "The two fractions inside the brackets sum to one.",
        ),
    )
    return item


# ---- Authored stages -------------------------------------------------

def build(rng=None):
    reference = rng is None

    def choose(fixed, options):
        return fixed if reference else rng.choice(options)

    a, b, c = choose(
        (2, 3, 4),
        ((2, 3, 5), (3, 4, 5), (2, 5, 6), (3, 5, 7),
         (2, 3, 7), (4, 5, 6), (3, 4, 7)),
    )

    if not reference:
        a, b, c = sorted(rng.sample(range(2, 10), 3))

    first = N(1, a)
    second = N(1, b)
    third = N(1, c)

    x = 3 if reference else rng.randint(2, 7)
    y = 2 if reference else rng.randint(1, 5)

    order = [
        calculation(
            "ops.brackets",
            O("×", O("+", first, second), third),
        ),
        calculation(
            "ops.brackets",
            O("+", first, O("×", second, third)),
        ),
        calculation(
            "ops.mixed",
            O("-", N(2 * x + 1, 2, True),
              O("×", N(2, 3), N(3 * y + 1, 3, True))),
        ),
        calculation(
            "ops.mixed",
            O("÷",
              O("+", N(3 * x + 1, 3, True), N(1, 2)),
              N(2 * y + 1, 2, True)),
        ),
    ]

    if reference:
        area_pair = (part(7, 8), part(4, 5))
        ribbon = mixed(4, 2, 3)
        length = part(3, 4)
        amounts = ((3, 5, 70), (5, 8, 64))
    else:
        area_pair = multiplication.choose_product(
            rng, minimum=1, maximum=12
        )
        for _ in range(200):
            ribbon = multiplication.mixed_choice(rng)
            length = rng.choice(division.proper_pairs(6))
            ratio = value(ribbon) / value(length)
            if 2 < ratio < 14 and ratio.denominator > 1:
                break
        else:
            raise ValueError("No suitable ribbon example")

        left_a, left_b = rng.choice(quantities.PAIRS)
        right_a, right_b = rng.choice(quantities.PAIRS)
        amounts = (
            (left_a, left_b, left_b * rng.randint(6, 16)),
            (right_a, right_b, right_b * rng.randint(6, 16)),
        )

    contexts = [
        remainder(part(1, a), part(1, b), "garden"),
        multiplication.multiply("area", *area_pair),
        division.measurement(ribbon, length, "complete"),
        quantities.comparison(*amounts),
    ]

    if reference:
        pairs = [
            (part(2, 3), part(3, 5)),
            (part(1, 3), part(1, 4)),
            (part(2, 5), part(1, 3)),
            (part(3, 8), part(2, 5)),
            (part(2, 7), part(3, 5)),
        ]
        total = 160
    else:
        pool = division.proper_pairs(8)
        pairs = [tuple(rng.sample(pool, 2)) for _ in range(5)]
        total = (
            pairs[3][0]["denominator"]
            * pairs[3][1]["denominator"]
            * rng.randint(2, 8)
        )

    changing = [
        multiplication.multiply("fraction_of_fraction", *pairs[0]),
        successive(*pairs[1], "money"),
        successive(*pairs[2], "journey"),
        successive(*pairs[3], "water", total),
    ]

    factor = 18 if reference else rng.randint(7, 30)
    improper = (7, 4) if reference else rng.choice(equivalence.IMPROPER)

    if reference:
        add_pair = (mixed(2, 3, 8), mixed(1, 5, 6))
        divide_pair = (mixed(3, 1, 3), mixed(1, 2, 5))
    else:
        add_pair = (
            multiplication.mixed_choice(rng),
            multiplication.mixed_choice(rng),
        )
        divide_pair = division.mixed_divisors(rng)

    practice = [
        equivalence.simplify(improper, factor, "improper"),
        additive.add(
            "mixed", *add_pair,
            mixed_input=True, mixed_answer=True,
        ),
        division.divide("mixed", *divide_pair, mixed_numbers=True),
        calculation(
            "ops.brackets",
            O("÷", O("-", N(a - 1, a), N(1, c)), N(1, b)),
        ),
    ]

    error = (2, 6, 5) if reference else rng.choice((
        (1, 6, 4), (1, 9, 5), (2, 6, 5), (4, 9, 8),
        (1, 2, 4), (2, 4, 8), (3, 6, 9), (2, 5, 6),
    ))

    common = 5 if reference else rng.randint(4, 12)
    n = 2 if reference else rng.randint(1, common - 2)
    m = 3 if reference else rng.randint(1, common - 1)

    errors = [
        equivalence.cancellation_error(*error),
        mistake("add", part(1, a), part(1, b)),
        mistake("multiply", part(n, common), part(m, common)),
        mistake("divide", part(1, b), part(1, c)),
    ]

    if reference:
        known = 36
        p, q = 2, 5
        proof_pair = (3, 7)
    else:
        p, q = rng.choice(quantities.PAIRS)
        known = (q - p) * rng.randint(5, 24)
        proof_pair = rng.choice(quantities.PAIRS)

    problems = [
        quantities.reverse(
            p, q, known,
            "A shop sells %s of its stock. There are %d items left. "
            "How many items were there originally?"
            % (written(part(p, q)), known),
            "items", known="remaining",
        ),
        remainder(part(1, b), part(1, c), "budget"),
        successive(*pairs[4], "reading"),
        proof(*proof_pair),
    ]

    return [order, contexts, changing, practice, errors, problems]


def sections(seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")

    groups = build(
        None if seed == 0 else Random("fractions.consolidation.%d" % seed)
    )

    for offset, rows in enumerate(groups):
        stage = offset + 34
        title = fraction_plan.STAGES[stage - 1][0]

        for position, item in enumerate(rows, 1):
            expected = fraction_plan.expected_form(stage, position)
            if item["form"] != expected:
                raise ValueError(
                    "Incorrect placement in %s: %s"
                    % (title, item["form"])
                )

        yield title, rows