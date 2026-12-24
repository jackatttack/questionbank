"""Higher Fractions, exact reasoning and mathematical enrichment.

Role: plan · Part of: questionbank/fractions · Pure
"""

from fractions import Fraction as F
from random import Random
from math import gcd

from . import fraction_plan as plan
from . import fraction_decimals
from . import fraction_consolidation as consolidation
from .fraction_questions import question, working
from .fraction_model import reduced
from .fraction_expressions import number as N, operation as O
from .fraction_expressions import evaluate, display, transformations


def compare(a, b, reverse=False):
    if a == b:
        raise ValueError("Expected distinct fractions")

    x, y = (b, a) if reverse else (a, b)
    left = x.numerator * y.denominator
    right = y.numerator * x.denominator
    sign = "<" if left < right else ">"

    return question(
        "compare.close",
        "Insert < or > and justify your answer without a calculator. "
        "%s □ %s" % (x, y),
        "%s %s %s" % (x, sign, y),
        {
            "task": "close_comparison",
            "left": reduced(x),
            "right": reduced(y),
            "cross_products": [left, right],
            "relation": sign,
        },
        working(
            "Both denominators are positive.",
            "%d × %d = %d" % (
                x.numerator, y.denominator, left
            ),
            "%d × %d = %d" % (
                y.numerator, x.denominator, right
            ),
            "%d %s %d" % (left, sign, right),
            "%s %s %s" % (x, sign, y),
        ),
    )


def between(a, b, count):
    a, b = sorted((a, b))
    if a == b:
        raise ValueError("Expected a non-empty interval")

    denominator = (
        a.denominator * b.denominator
        // gcd(a.denominator, b.denominator)
    )

    lo = int(a * denominator)
    hi = int(b * denominator)
    scale = count // (hi-lo) + 1
    d = denominator * scale

    choices = [
        F(lo*scale+i, d) for i in range(1, count+1)
    ]

    assert all(a < x < b for x in choices)

    answer = ", ".join(map(str, choices))

    return question(
        "compare.between",
        "Find %d different fractions strictly between %s and %s. "
        "Show how you found them." % (count, a, b),
        "For example, " + answer,
        {
            "task": "open_interval",
            "lower": reduced(a),
            "upper": reduced(b),
            "count": count,
            "examples": [reduced(x) for x in choices],
            "denominator": d,
        },
        working(
            "Express both endpoints with denominator %d." % d,
            "%s = %d/%d" % (a, lo*scale, d),
            "%s = %d/%d" % (b, hi*scale, d),
            "Choose distinct numerators strictly between the endpoints.",
            answer,
            "Any other valid set is accepted.",
        ),
    )


def expression(tree, code="ops.complex"):
    result = evaluate(tree)
    steps = transformations(tree)

    item = question(
        code,
        "Calculate exactly. Give your answer in its simplest form.",
        str(result),
        {
            "task": "higher_expression",
            "tree": tree,
            "value": reduced(result),
        },
        working(*steps),
    )

    item["prompt"].append(display(tree))
    item["expression"] = display(tree)
    return item


def reverse_changes(first, second, multiplier, context):
    a, b = first
    c, d = second

    whole = b*d*multiplier
    intermediate = (b-a)*d*multiplier
    remaining = (b-a)*(d-c)*multiplier

    f = F(a, b)
    g = F(c, d)

    if context == "money":
        prompt = (
            "A pupil spends %s of her money and then %s of what "
            "remains. She has £%d left. How much did she have initially?"
            % (f, g, remaining)
        )
        result = "£%d" % whole
    elif context == "water":
        prompt = (
            "A full tank loses %s of its water. Then %s of the "
            "remaining water is used. There are %d litres left. "
            "Find the capacity of the tank."
            % (f, g, remaining)
        )
        result = "%d litres" % whole
    elif context == "book":
        prompt = (
            "A student reads %s of a book, then %s of the remaining "
            "pages. There are %d pages still to read. "
            "How many pages are in the book?"
            % (f, g, remaining)
        )
        result = "%d pages" % whole
    else:
        prompt = (
            "A shop sells %s of its stock on Monday and %s of the "
            "remainder on Tuesday. It has %d items left. "
            "How many items did it start with?"
            % (f, g, remaining)
        )
        result = "%d items" % whole

    return question(
        "amount.reverse_successive",
        prompt,
        result,
        {
            "task": "reverse_changes",
            "first": reduced(f),
            "second": reduced(g),
            "whole": whole,
            "intermediate": intermediate,
            "remaining": remaining,
            "context": context,
        },
        working(
            "Work backwards through the second change.",
            "The fraction retained at this step is %s." % (1-g),
            "%d ÷ %s = %d" % (remaining, 1-g, intermediate),
            "Now undo the first change.",
            "The fraction retained initially was %s." % (1-f),
            "%d ÷ %s = %d" % (intermediate, 1-f, whole),
            "Check by applying both changes.",
            "%d × %s × %s = %d" % (
                whole, 1-f, 1-g, remaining
            ),
            result,
        ),
    )


def compare_changes(k):
    original = 150*k
    a = F(2, 3) * F(3, 4) * original
    b = F(3, 5) * F(4, 5) * original
    diff = a-b

    if any(x.denominator != 1 for x in (a, b, diff)):
        raise ValueError("Stock quantities must be whole numbers")

    return question(
        "amount.compare",
        "Two shops each start with %d items. "
        "Shop A sells 1/3 of its stock and then 1/4 of the remainder. "
        "Shop B sells 2/5 of its stock and then 1/5 of the remainder. "
        "Which shop has more items left, and by how many?"
        % original,
        "Shop A has %d more items." % diff,
        {
            "task": "compare_changes",
            "original": original,
            "left": int(a),
            "right": int(b),
            "difference": int(diff),
        },
        working(
            "Compare the fractions retained.",
            "Shop A retains 2/3 × 3/4 = 1/2.",
            "Shop B retains 3/5 × 4/5 = 12/25.",
            "%d × 1/2 = %d" % (original, a),
            "%d × 12/25 = %d" % (original, b),
            "%d - %d = %d" % (a, b, diff),
            "Shop A has %d more items." % diff,
        ),
    )


def reciprocal_proof(n):
    x = F(n, n+1)
    y = F(n+1, n)
    difference = x+y-2

    return question(
        "ops.proof",
        "Show that %s + %s is greater than 2. "
        "Find the exact difference." % (x, y),
        "Greater by %s." % difference,
        {
            "task": "reciprocal_sum",
            "n": n,
            "difference": reduced(difference),
        },
        working(
            "Subtract 2 from the sum.",
            "Use the common denominator %d." % (n*(n+1)),
            "The numerator is %d + %d - %d." % (
                n*n, (n+1)**2, 2*n*(n+1)
            ),
            "This simplifies to 1.",
            "The difference is %s, which is positive." % difference,
        ),
    )


def equivalent_proof(n):
    x = F(n, n+1)
    p = n*(n+2)
    q = (n+1)*(n+2)

    return question(
        "equiv.explain",
        "A pupil claims that %d/%d = %d/%d. "
        "Explain why this is true without using decimals."
        % (n, n+1, p, q),
        "Both equal %s." % x,
        {
            "task": "factor_equivalence",
            "n": n,
            "scale": n+2,
            "value": reduced(x),
        },
        working(
            "%d = %d × %d" % (p, n, n+2),
            "%d = %d × %d" % (q, n+1, n+2),
            "Divide both numerator and denominator by %d." % (n+2),
            "%d/%d = %s" % (p, q, x),
        ),
    )


def telescoping(n):
    total = sum(
        (F(1, k*(k+1)) for k in range(1, n+1)),
        F(0),
    )
    terms = " + ".join(
        "1/%d" % (k*(k+1)) for k in range(1, n+1)
    )

    return question(
        "ops.proof",
        "Show that the following sum equals %s. "
        "Find a method that avoids a large common denominator. %s"
        % (total, terms),
        "%s. Consecutive terms cancel." % total,
        {
            "task": "telescoping",
            "n": n,
            "value": reduced(total),
        },
        working(
            "Write each term as a difference of unit fractions.",
            *[
                "1/%d = 1/%d - 1/%d" % (k*(k+1), k, k+1)
                for k in range(1, n+1)
            ],
            "All the intermediate fractions cancel.",
            "1 - 1/%d = %s" % (n+1, total),
        ),
    )


def integer_pairs(n):
    pairs = [
        (n+d, n+n*n//d)
        for d in range(1, n+1)
        if n*n % d == 0
    ]

    answer = ", ".join(
        "(%d, %d)" % pair for pair in pairs
    )

    return question(
        "ops.proof",
        "Find all pairs of positive integers a and b, with a ≤ b, "
        "such that 1/a + 1/b = 1/%d. "
        "Prove that you have found every possible pair." % n,
        answer,
        {
            "task": "unit_fraction_pairs",
            "n": n,
            "pairs": [list(pair) for pair in pairs],
        },
        working(
            "Each fraction is less than 1/%d, so a and b exceed %d."
            % (n, n),
            "Multiply throughout by %dab." % n,
            "%da + %db = ab" % (n, n),
            "Rearrange and complete the product.",
            "ab - %da - %db + %d = %d" % (n, n, n*n, n*n),
            "(a - %d)(b - %d) = %d" % (n, n, n*n),
            "Both factors are positive integers.",
            "The first factor cannot exceed %d because a ≤ b." % n,
            "List all positive factor pairs of %d." % (n*n),
            *[
                "%d × %d gives (%d, %d)." % (a-n, b-n, a, b)
                for a, b in pairs
            ],
            "Every possible factor pair has been considered.",
            answer,
        ),
    )


def sections(seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")

    rng = Random("fractions.higher.%d" % seed)
    reference = seed == 0

    a = 7 if reference else rng.randint(8, 24)
    b = 11 if reference else rng.randint(12, 33)
    c = 5 if reference else rng.randint(6, 14)

    close = [
        compare(F(a, a+1), F(a+1, a+2)),
        compare(F(b, 2*b+1), F(b+1, 2*b+3), True),
        between(F(c, 2*c+1), F(c+1, 2*c+3), 2),
        compare(
            F(2*a+1, 3*a+2),
            F(2*a+3, 3*a+5),
            bool(seed % 2),
        ),
    ]

    x = 3 if reference else rng.randint(4, 9)
    y = 5 if reference else rng.randint(6, 12)
    z = 4 if reference else rng.randint(5, 10)

    complex_rows = [
        expression(
            O("÷", O("+", N(1, 2), N(1, x)), N(1, z))
        ),
        expression(
            O("÷",
              O("-", N(x-1, x), N(1, y)),
              O("+", N(1, x), N(1, y)))
        ),
        expression(
            O("-",
              N(2*x+1, x, True),
              O("÷", N(y+1, y, True), N(z-1, z))),
            "ops.mixed",
        ),
        expression(
            O("÷",
              O("+", N(1), O("÷", N(1), N(1, x))),
              O("-", N(y), N(1, z)))
        ),
    ]

    k = 4 if reference else rng.randint(5, 16)

    changes = [
        reverse_changes((1, 3), (1, 4), k, "money"),
        reverse_changes((2, 5), (3, 7), k+1, "water"),
        compare_changes(2 if reference else rng.randint(3, 19)),
        reverse_changes((3, 8), (2, 5), k+3, "book"),
    ]

    decimals = fraction_decimals.stage(seed)

    n = 5 if reference else rng.randint(6, 18)
    proof = [
        reciprocal_proof(n),
        equivalent_proof(n+2),
        expression(
            O("÷",
              O("-", N(3*x+1, x, True), N(1, y)),
              O("+", N(1, z), N(1, x))),
            "ops.mixed",
        ),
        telescoping(5 if reference else rng.randint(3, 8)),
    ]

    target = 6 if reference else rng.choice(
        (4, 5, 7, 8, 9, 10, 11, 12, 14, 15, 16, 18)
    )

    challenge = [
        between(F(a, a+1), F(a+1, a+2), 4),
        reverse_changes((3, 7), (5, 9), k+4, "stock"),
        expression(
            O("÷",
              O("-", N(1), O("÷", N(1, x), N(y-1, y))),
              O("+", N(1, z), O("×", N(1, x), N(1, y))))
        ),
        integer_pairs(target),
    ]

    groups = [
        close, complex_rows, changes,
        decimals[1], proof, challenge,
    ]

    for stage, rows in enumerate(groups, 40):
        for position, item in enumerate(rows, 1):
            assert item["form"] == plan.expected_form(stage, position)
        yield plan.STAGES[stage-1][0], rows