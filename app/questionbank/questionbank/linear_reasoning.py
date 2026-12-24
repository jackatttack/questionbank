"""Reasoning questions for the Linear equations teaching ladder.

Role: clean · Part of: questionbank/linear · Pure

Incorrect transformations retain both equations for independent checking.
Identity and contradiction questions retain their exact solution sets.
Reverse questions retain the equation after the missing value is restored.
"""

from .linear_model import equation, equivalent
from .linear_questions import (
    problem, display, linear, term, bracket, fraction, working,
)

VERSION = 1


def rendered(record):
    return display(record["left"]) + " = " + display(record["right"])


def reasoning(key, record, prompt, result, explanation, **fields):
    return dict(
        form="algebra.linear_reason." + key,
        version=VERSION,
        expression=rendered(record),
        equation=record,
        prompt=prompt,
        result=result,
        solution=[result, explanation],
        working=working(record),
        **fields
    )


# ---- Misconceptions ---------------------------------------------------


def mistake(key, left, right, wrong_left, wrong_right, explanation):
    original = equation(str(left), str(right))
    proposed = equation(str(wrong_left), str(wrong_right))

    if original["solution"]["kind"] != "unique":
        raise ValueError("A diagnostic equation needs a unique answer")
    if equivalent(original, proposed):
        raise ValueError("The proposed mistake is mathematically valid")

    result = "x = " + original["solution"]["value"]
    return reasoning(
        key,
        original,
        [
            "A student starts with " + rendered(original) + ".",
            rendered(proposed),
            "This is their next line. Explain the mistake and solve the original equation.",
        ],
        result,
        explanation,
        proposed=proposed,
    )


def mistakes(r):
    pick = r.randint
    a = pick(2, 8)
    b = pick(2, 12)
    x = pick(2, 10)
    total = a * x + b

    inverse = mistake(
        "inverse_error",
        linear(a, b), total,
        term(a), total + b,
        "Subtract %d from both sides. The correct next line is %s = %d."
        % (b, display(term(a)), total - b),
    )

    a, c = sorted(r.sample(range(2, 9), 2))
    b = pick(2, 10)
    x = pick(2, 9)
    total = (c - a) * x + b

    balance = mistake(
        "balance_error",
        linear(c, b), linear(a, total),
        linear(c - a, b), linear(a, total),
        "The student subtracted %s from the left only. "
        "Subtract it from both sides to obtain %s = %d."
        % (display(term(a)), display(linear(c - a, b)), total),
    )

    a = pick(2, 7)
    b = pick(2, 9)
    x = pick(2, 9)
    total = a * (x - b)

    distribution = mistake(
        "bracket_error",
        bracket(a, 1, -b), total,
        linear(a, -b), total,
        "Both terms inside the bracket must be multiplied by %d. "
        "The correct expansion is %s."
        % (a, display(linear(a, -a * b))),
    )

    denominator = pick(2, 7)
    b = pick(2, 9)
    c = pick(2, 8)
    total = pick(c + 2, c + 10)
    numerator = linear(1, b)

    clearing = mistake(
        "fraction_error",
        fraction(numerator, denominator) + " + %d" % c,
        total,
        numerator + " + %d" % c,
        denominator * total,
        "Multiply every term by %d, including the %d outside the fraction. "
        "That term becomes %d."
        % (denominator, c, denominator * c),
    )

    return [inverse, balance, distribution, clearing]


# ---- Solution sets ----------------------------------------------------


def comparison(r):
    a = r.randint(2, 7)
    b = r.randint(2, 9)
    x = r.randint(2, 10)
    scale = r.randint(2, 5)
    change = r.choice([0, 1, -1])

    first = equation(linear(a, b), str(a * x + b))
    second = equation(
        linear(scale * a, scale * b),
        str(scale * (a * x + b) + change),
    )
    same = equivalent(first, second)

    if same:
        explanation = (
            "Yes. Multiplying both sides of the first equation by %d "
            "produces the second. Both have the same solution." % scale
        )
    else:
        explanation = (
            "No. The left side was multiplied by %d, but the right side "
            "should then be %d. The second equation gives x = %s."
            % (scale, scale * (a * x + b), second["solution"]["value"])
        )

    return reasoning(
        "equivalent",
        first,
        [
            "Consider the equation " + rendered(first) + ".",
            rendered(second),
            "Does this equation have exactly the same solution? Justify your answer.",
        ],
        "x = " + first["solution"]["value"],
        explanation,
        comparison=second,
        same_solution=same,
    )


def classify(key, left, right):
    record = equation(left, right)
    kind = record["solution"]["kind"]
    lhs = record["reduced_left"]
    rhs = record["reduced_right"]

    if kind == "all":
        result = "All real numbers"
        side = display(linear(int(lhs["coefficient"]), int(lhs["constant"])))
        explanation = (
            "Both sides simplify to %s. As lines, y = %s and y = %s are the "
            "same line, so every value of x works." % (side, side, side)
        )
    elif kind == "none":
        result = "No solution"
        explanation = (
            "The x terms cancel, leaving %s = %s. This is impossible. As lines, "
            "y = %s and y = %s have the same gradient but different intercepts: "
            "they are parallel and never meet."
            % (lhs["constant"], rhs["constant"],
               display(linear(int(lhs["coefficient"]), int(lhs["constant"]))),
               display(linear(int(rhs["coefficient"]), int(rhs["constant"]))))
        )
    else:
        result = "x = " + record["solution"]["value"]
        explanation = (
            "The coefficients of x are different, so exactly one value satisfies "
            "the equation. As lines, y = %s and y = %s have different gradients, "
            "so they cross at exactly one point."
            % (display(linear(int(lhs["coefficient"]), int(lhs["constant"]))),
               display(linear(int(rhs["coefficient"]), int(rhs["constant"]))))
        )

    return reasoning(
        key,
        record,
        [
            "Consider this equation.",
            rendered(record),
            "Decide whether it has one solution, no solutions or infinitely many. Explain why.",
        ],
        result,
        explanation,
        answer_kind="text" if kind != "unique" else "maths",
    )


def solution_sets(r):
    a = r.randint(2, 8)
    b = r.randint(2, 9)
    change = r.randint(1, 5)
    left = bracket(a, 1, b)
    constant = a * b

    return [
        comparison(r),
        classify("identity", left, linear(a, constant)),
        classify("contradiction", left, linear(a, constant + change)),
        classify("classification", left, linear(a + 1, constant + change)),
    ]


# ---- Reverse reasoning ------------------------------------------------


def missing_constant(r):
    a = r.randint(2, 8)
    b = r.randint(2, 15)
    x = r.randint(2, 10)
    total = a * x + b
    record = equation(linear(a, b), str(total))

    return reasoning(
        "missing_constant",
        record,
        [
            "The solution of this equation is x = %d." % x,
            "%dx + k = %d" % (a, total),
            "Find the value of k.",
        ],
        "k = %d" % b,
        "Substitute x = %d. This gives %d + k = %d."
        % (x, a * x, total),
        given_solution=x,
        missing=b,
    )


def missing_coefficient(r):
    a = r.randint(2, 9)
    b = r.randint(2, 13)
    x = r.choice([-1, 1]) * r.randint(2, 9)
    total = a * x - b
    record = equation(linear(a, -b), str(total))

    return reasoning(
        "missing_coefficient",
        record,
        [
            "The solution of this equation is x = %d." % x,
            "kx - %d = %d" % (b, total),
            "Find the coefficient k.",
        ],
        "k = %d" % a,
        "Substitute x = %d. Add %d to both sides, then divide by %d."
        % (x, b, x),
        given_solution=x,
        missing=a,
    )


def construct(r):
    x = r.choice([-1, 1]) * r.randint(2, 10)
    difference = r.randint(2, 7)
    smaller = r.randint(2, 6)
    larger = smaller + difference
    constant = r.randint(2, 12)
    other = constant + difference * x

    first = linear(larger, constant)
    second = linear(smaller, other)
    record = equation(first, second)

    return reasoning(
        "construct",
        record,
        [
            "Construct a linear equation with this solution.",
            "x = %d" % x,
            "Use a positive coefficient of x on each side. "
            "The coefficients must differ by %d. Show that your equation works."
            % difference,
        ],
        rendered(record),
        "One possible equation. Substituting x = %d gives %d on each side. "
        "Other equations satisfying both conditions are valid."
        % (x, larger * x + constant),
        given_solution=x,
        required_difference=difference,
    )


def parameter(r):
    a = r.randint(2, 9)
    b = r.randint(2, 10)
    identity = r.choice([True, False])
    change = 0 if identity else r.randint(1, 7)

    constant = a * b + change
    left = bracket(a, 1, b)
    right = linear(a, constant)
    record = equation(left, right)

    requirement = (
        "infinitely many solutions" if identity else "no solutions"
    )

    explanation = (
        "Expanding gives %s on the left. "
        "The coefficients of x must match. "
        % display(linear(a, a * b))
    )
    if identity:
        explanation += "The constants already match, giving an identity."
    else:
        explanation += "The constants differ, giving a contradiction."

    return reasoning(
        "parameter",
        record,
        [
            "Consider this equation, where k is a constant.",
            "%s = kx + %d" % (display(left), constant),
            "Find k so that the equation has %s. Explain why."
            % requirement,
        ],
        "k = %d" % a,
        explanation,
        parameter=a,
        required_kind="all" if identity else "none",
    )


def reverse(r):
    return [
        missing_constant(r),
        missing_coefficient(r),
        construct(r),
        parameter(r),
    ]


def sections(random):
    yield "Find the mistake", mistakes(random)
    yield "How many solutions?", solution_sets(random)
    yield "Work backwards and choose a parameter", reverse(random)