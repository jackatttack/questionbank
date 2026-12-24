"""Connected applications and enrichment for Factorising v2.

Role: generate · Part of: questionbank/algebra · Pure
"""

from random import Random
from math import gcd, isqrt

from .expansion import linear, polynomial
from .factorisation import question


def item(key, expression, prompt, result, steps, model):
    return question(
        "factor_connected",
        key,
        expression,
        result,
        prompt=prompt,
        teaching_steps=steps,
        factor_model=model,
    )


def root_parts(n):
    k = 1
    d = n

    for factor in range(2, isqrt(n) + 1):
        while d % (factor * factor) == 0:
            d //= factor * factor
            k *= factor

    return k, d


def application(seed):
    r = Random(seed + 720041)

    if seed == 0:
        multiple = 1
        p, q = 5, 2
        a, b, c = 3, 4, 2
        u, v = 3, 1
    else:
        multiple = r.randint(2, 9)
        p, q = r.sample(range(2, 13), 2)

        while (p, q) == (5, 2):
            p, q = r.sample(range(2, 13), 2)

        a = r.randint(2, 9)
        b = r.randint(2, 10)
        c = r.randint(2, 8)

        if (a, b, c) == (3, 4, 2):
            b += 1

        v = r.randint(1, 6)
        u = v + r.randint(1, 7)

        if (u, v) == (3, 1):
            u += 1

    prefix = "" if multiple == 1 else str(multiple)
    coefficient = prefix + "a + b"

    formula = "y = " + prefix + "ax + bx"

    first = item(
        "subject",
        formula,
        [
            "Make x the subject.",
            formula,
            "State when your rearrangement is valid.",
        ],
        "x = y/(" + coefficient + ")",
        [
            ["math", "y = x(" + coefficient + ")"],
            ["math", "x = y/(" + coefficient + ")"],
            ["math", coefficient + " != 0"],
        ],
        {"multiple": multiple},
    )

    numerator = polynomial(1, 0, -p * p)
    denominator = polynomial(1, p + q, p * q)

    fraction = "(%s)/(%s)" % (numerator, denominator)

    second = item(
        "fraction",
        fraction,
        [
            "Simplify fully.",
            fraction,
            "State all excluded values of x.",
        ],
        "(x - %d)/(x + %d)" % (p, q),
        [
            ["math", "x != -%d, x != -%d" % (p, q)],
            ["fraction", [
                "(x - %d)(x + %d)" % (p, p),
                "(x + %d)(x + %d)" % (p, q),
            ]],
            ["text", "Cancel the common factor."],
            ["math", "(x - %d)/(x + %d)" % (p, q)],
        ],
        {"p": p, "q": q},
    )

    original = "y = (%s)/(x - %d)" % (linear(a, b), c)
    numerator = linear(c, b).replace("x", "y")

    third = item(
        "rational_subject",
        original,
        [
            "Make x the subject.",
            original,
            "State the restrictions on x and y.",
        ],
        "x = (%s)/(y - %d)" % (numerator, a),
        [
            ["math", "y(x - %d) = %s" % (c, linear(a, b))],
            ["math", "xy - %dx = %s" % (a, numerator)],
            ["math", "x(y - %d) = %s" % (a, numerator)],
            ["math", "x = (%s)/(y - %d)" % (numerator, a)],
            ["math", "x != %d, y != %d" % (c, a)],
        ],
        {"a": a, "b": b, "c": c},
    )

    source = "(x + %d)² - (x - %d)²" % (u, v)
    slope = 2 * (u + v)
    constant = u * u - v * v
    factor = gcd(slope, constant)

    result = "%d(%s)" % (
        factor,
        linear(slope // factor, constant // factor),
    )

    fourth = item(
        "two_methods",
        source,
        [
            "Write this expression in fully factorised form.",
            source,
            "Show two different methods.",
        ],
        result,
        [
            ["text", "Method 1. Expand both squares."],
            ["math", "%s - (%s)" % (
                polynomial(1, 2 * u, u * u),
                polynomial(1, -2 * v, v * v),
            )],
            ["math", linear(slope, constant)],
            ["math", result],
            ["text", "Method 2. Use a difference of squares."],
            ["math", "((x + %d) - (x - %d))" % (u, v)],
            ["text", "Multiply this difference by the sum."],
            ["math", "%d(%s)" % (u + v, linear(2, u - v))],
            ["math", result],
        ],
        {"u": u, "v": v},
    )

    return [first, second, third, fourth]


def challenge(seed):
    r = Random(seed + 830057)

    if seed == 0:
        scale, base = 3, 3
        gap = 1
        target = 45
        shift, n = -4, 20
    else:
        scale = r.randint(2, 7)
        base = r.randint(2, 6)

        if (scale, base) == (3, 3):
            scale = 4

        gap = r.choice((2, 3, 4, 5, 6, 7, 8))
        target = r.choice((
            15, 21, 27, 33, 35, 39, 51, 55,
            63, 75, 81, 85, 91, 99, 105, 117,
        ))
        shift = r.choice((-1, 1)) * r.randint(2, 7)
        n = r.choice((
            8, 12, 18, 20, 24, 27, 28, 32, 40, 45, 48,
        ))

        if (shift, n) == (-4, 20):
            shift = -5

    fourth = "%dx⁴ - %d" % (scale, scale * base ** 4)

    final = "%d(x - %d)(x + %d)(x² + %d)" % (
        scale, base, base, base * base,
    )

    first = item(
        "successive",
        fourth,
        [
            "Factorise fully.",
            fourth,
            "Show each stage of your working.",
        ],
        final,
        [
            ["math", "%d(x⁴ - %d)" % (scale, base ** 4)],
            ["math", "%d(x² - %d)(x² + %d)" % (
                scale, base ** 2, base ** 2,
            )],
            ["math", final],
        ],
        {"scale": scale, "base": base},
    )

    if gap == 1:
        statement = (
            "Prove that the difference between the squares "
            "of any two consecutive odd integers is a "
            "multiple of 8."
        )
    else:
        statement = (
            "Two odd integers differ by %d. Prove that "
            "the difference between their squares is "
            "a multiple of 8." % (2 * gap)
        )

    proof = [
        ["text", "Let the smaller odd integer be 2n + 1."],
        ["math", "(2n + %d)² - (2n + 1)²" % (2 * gap + 1)],
        ["math", "%d(4n + %d)" % (
            2 * gap, 2 * gap + 2,
        )],
    ]

    if gap % 2:
        proof.append([
            "math",
            "%d(n + %d)" % (8 * gap, (gap + 1) // 2),
        ])
    else:
        proof.append([
            "math",
            "%d(2n + %d)" % (4 * gap, gap + 1),
        ])

    proof.append([
        "text",
        "The bracket is an integer and the outside factor "
        "is divisible by 8. This proves the result.",
    ])

    second = item(
        "odd_proof",
        statement,
        [statement],
        "A multiple of 8",
        proof,
        {"gap": gap},
    )

    factors = [
        [d, target // d]
        for d in range(1, isqrt(target) + 1)
        if target % d == 0 and d < target // d
    ]

    pairs = [
        [(left + right) // 2, (right - left) // 2]
        for left, right in factors
    ]

    equation = "x² - y² = %d" % target
    pair_text = ", ".join(
        "(%d, %d)" % tuple(pair) for pair in pairs
    )

    proof = [
        ["math", "(x - y)(x + y) = %d" % target],
        ["text", "Both factors are positive and odd."],
        ["text", "The smaller factor is x minus y."],
    ]

    for (left, right), (x, y) in zip(factors, pairs):
        proof.append([
            "math",
            "(%d, %d) -> (x, y) = (%d, %d)"
            % (left, right, x, y),
        ])

    proof.append([
        "text",
        "These are all positive factor pairs with unequal "
        "factors. Equal factors would give y equal to zero.",
    ])

    third = item(
        "integer_pairs",
        equation,
        [
            "Find all positive integer pairs (x, y) satisfying",
            equation,
            "Explain why there are no other solutions.",
        ],
        pair_text,
        proof,
        {"target": target, "pairs": pairs},
    )

    k, d = root_parts(n)
    centre = linear(1, shift)
    root = (str(k) if k != 1 else "") + "sqrt(%d)" % d

    expression = polynomial(
        1, 2 * shift, shift * shift - n
    )

    answer = "(%s - %s)(%s + %s)" % (
        centre, root, centre, root,
    )

    last = item(
        "surd",
        expression,
        [
            "By completing the square, factorise into "
            "two linear factors over the real numbers.",
            expression,
            "Give any surds in their simplest form.",
        ],
        answer,
        [
            ["math", "(%s)² - %d" % (centre, n)],
            ["math", "sqrt(%d) = %s" % (n, root)],
            ["math", "(%s)² - (%s)²" % (centre, root)],
            ["text", "Use the difference of two squares."],
            ["math", answer],
        ],
        {"shift": shift, "n": n, "k": k, "d": d},
    )

    return [first, second, third, last]


def sections(seed):
    yield "Higher · Using factorisation", application(seed)
    yield "Grade 9 challenge", challenge(seed)


def extend(bank):
    from .catalogue import HIGHER, REASONING, CONNECTED

    skill = bank.skill(
        "algebra.factor_connected",
        "Use factorisation in connected mathematics",
        "Algebra",
        "Factorising",
        (
            "algebra.factor_common",
            "algebra.difference_squares",
        ),
    )

    rows = (
        ("subject", "Isolate a repeated subject",
         ("A4", "A5"), (5, 7), 3, "algebra.subject"),
        ("fraction", "Factorise and simplify with exclusions",
         "A4", (6, 8), 3, "algebra.algebraic_fraction"),
        ("rational_subject", "Rearrange a rational formula",
         ("A4", "A5"), (6, 8), 4, "algebra.subject_repeated"),
        ("two_methods", "Compare two factorisation methods",
         ("A4", "A6"), (6, 8), 4, "algebra.expand_double"),
        ("successive", "Factorise through successive identities",
         "A4", (7, 9), 4, "algebra.difference_squares"),
        ("odd_proof", "Prove divisibility using factorisation",
         ("A4", "A6"), (7, 9), 4, "algebra.proof"),
        ("integer_pairs", "Find integer solutions using factor pairs",
         ("A4", "A6"), (8, 9), 5, "number.factors"),
        ("surd", "Expose irrational factors by completing the square",
         "A4", (8, 9), 5, "number.surds"),
    )

    for key, title, spec, grade, marks, requires in rows:
        bank.form(
            skill, key, title, spec, grade, marks,
            tier=HIGHER,
            requires=requires,
            ao=CONNECTED if key in (
                "subject", "fraction", "rational_subject",
                "integer_pairs", "surd",
            ) else REASONING,
            model="expression",
        )

    return bank