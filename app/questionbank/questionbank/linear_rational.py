"""Exact rational equations reducible to linear equations.

Role: clean · Part of: questionbank/linear · Pure

Each side is a quotient of two linear expressions plus a constant.
The original denominators determine the domain before simplification.
"""

from fractions import Fraction

from .linear_model import Linear, reduce_expression, equation
from .linear_questions import display, working


VERSION = 1


def side(numerator, denominator=1, outside=0):
    """Preserve the authored quotient and any outside constant."""
    return {
        "numerator": str(numerator),
        "denominator": str(denominator),
        "outside": str(outside),
    }


def parts(record):
    numerator = reduce_expression(record["numerator"])
    denominator = reduce_expression(record["denominator"])
    outside = reduce_expression(record["outside"])

    if outside.coefficient:
        raise ValueError("An outside term must be constant")
    if not denominator.coefficient and not denominator.constant:
        raise ValueError("Identically zero denominator")

    return numerator, denominator, outside


def exclusions(record):
    _, denominator, _ = parts(record)
    if denominator.coefficient:
        return {
            -denominator.constant / denominator.coefficient
        }
    return set()


def evaluate(record, value):
    numerator, denominator, outside = parts(record)
    divisor = denominator.at(value)
    if not divisor:
        raise ValueError("Expression undefined at this value")
    return numerator.at(value) / divisor + outside.constant


def polynomial_product(first, second):
    """Return quadratic, linear and constant coefficients."""
    return (
        first.coefficient * second.coefficient,
        first.coefficient * second.constant
        + first.constant * second.coefficient,
        first.constant * second.constant,
    )


def linear_text(coefficient, constant):
    if not coefficient:
        return str(constant)

    if coefficient == 1:
        result = "x"
    elif coefficient == -1:
        result = "-x"
    else:
        result = str(coefficient) + "*x"

    if constant:
        result += (
            " + " if constant > 0 else " - "
        ) + str(abs(constant))
    return result


def grouped(source):
    source = str(source)
    if " + " in source or " - " in source:
        return "(" + source + ")"
    return source


def visible(record):
    numerator = display(record["numerator"])
    denominator = display(record["denominator"])
    outside = Fraction(record["outside"])

    if denominator == "1":
        result = numerator
    else:
        result = grouped(numerator) + "/" + grouped(denominator)

    if outside:
        result += (
            " + " if outside > 0 else " - "
        ) + str(abs(outside))
    return result


def product_text(first, second):
    if first == "1":
        return second
    if second == "1":
        return first
    if not reduce_expression(second).coefficient:
        first, second = second, first
    return grouped(first) + "*" + grouped(second)


def solve(left, right):
    """Clear denominators exactly and check every candidate in the original."""
    numerator_a, denominator_a, outside_a = parts(left)
    numerator_b, denominator_b, outside_b = parts(right)

    forbidden = exclusions(left) | exclusions(right)

    adjusted_a = numerator_a + outside_a * denominator_a
    adjusted_b = numerator_b + outside_b * denominator_b

    first = polynomial_product(adjusted_a, denominator_b)
    second = polynomial_product(adjusted_b, denominator_a)

    if first[0] != second[0]:
        raise ValueError("Clearing denominators produces a quadratic")

    reduced = equation(
        linear_text(first[1], first[2]),
        linear_text(second[1], second[2]),
    )

    candidate = reduced["solution"]
    rejected = None

    if candidate["kind"] == "unique":
        value = Fraction(candidate["value"])
        if value in forbidden:
            rejected = str(value)
            solution = {"kind": "none", "value": None}
        else:
            if evaluate(left, value) != evaluate(right, value):
                raise ValueError("Candidate fails original equation")
            solution = dict(candidate)
    elif candidate["kind"] == "all" and forbidden:
        solution = {"kind": "all_except", "value": None}
    else:
        solution = dict(candidate)

    return {
        "left": left,
        "right": right,
        "excluded": [str(v) for v in sorted(forbidden)],
        "cleared": reduced,
        "cancelled_quadratic": str(first[0]),
        "candidate": dict(candidate),
        "rejected": rejected,
        "solution": solution,
    }


def question(key, left, right, expected=None, diagnostic=False):
    record = solve(left, right)
    solution = record["solution"]
    candidate = record["candidate"]

    if expected is not None:
        if (
            solution["kind"] != "unique"
            or Fraction(solution["value"]) != Fraction(expected)
        ):
            raise ValueError("Unexpected answer: %r" % record)

    expression = visible(left) + " = " + visible(right)
    forbidden = ", ".join(record["excluded"])

    if solution["kind"] == "unique":
        result = "x = " + solution["value"]
    elif solution["kind"] == "none":
        result = "No solution"
    else:
        raise ValueError("Unsupported generated solution family")

    steps = []
    adjusted_right = right["numerator"]
    outside = Fraction(left["outside"])

    if outside:
        if right["denominator"] != "1" or Fraction(right["outside"]):
            raise ValueError("Expected a constant right side")
        adjusted_right = str(Fraction(adjusted_right) - outside)
        steps.append({
            "action": "Undo the outside operation.",
            "display": visible(
                side(left["numerator"], left["denominator"])
            ) + " = " + adjusted_right,
        })

    cleared_left = product_text(
        left["numerator"], right["denominator"]
    )
    cleared_right = product_text(
        adjusted_right, left["denominator"]
    )
    cleared_display = display(cleared_left) + " = " + display(cleared_right)

    steps.append({
        "action": "Multiply both sides by the denominators.",
        "display": cleared_display,
    })

    teaching_equation = equation(cleared_left, cleared_right)

    if teaching_equation["solution"] != candidate:
        raise ValueError("Teaching route is inconsistent")

    steps.extend(working(teaching_equation))

    item = {
        "form": "algebra.linear_rational." + key,
        "version": VERSION,
        "expression": expression,
        "rational_equation": record,
        "working": steps,
        "result": result,
        "restriction": forbidden,
    }

    if diagnostic:
        rejected = record["rejected"]
        if rejected is None:
            raise ValueError("Diagnostic needs an excluded candidate")

        item["prompt"] = [
            "A student solves this equation.",
            expression,
            "They obtain x = %s. Explain why this answer is invalid "
            "and state the correct solution set." % rejected,
        ]
        item["answer_kind"] = "text"
        item["solution"] = [
            "No solution",
            "Clearing the denominator gives x = %s. "
            "This makes the original denominator zero, so the "
            "fraction is undefined. There is no valid solution."
            % rejected,
        ]

    return item


def sections(random):
    """Two deliberate progressions through algebraic denominators."""
    a = random.randint(3, 9)
    b = random.randint(3, 8)
    c = random.randint(2, 6)
    d = random.randint(2, 8)

    total = a * b
    shift = random.randint(2, b + 3)
    root = random.randint(2, 8)
    denominator = linear_text(c, d)
    target = random.randint(2, 7)

    rows = [
        question(
            "reciprocal",
            side(total, "x"),
            side(a),
            b,
        ),
        question(
            "shift",
            side(total, linear_text(1, shift)),
            side(a),
            b - shift,
        ),
        question(
            "coefficient",
            side(target * (c * root + d), denominator),
            side(target),
            root,
        ),
    ]

    multiplier = random.randint(2, 5)
    coefficient = multiplier + random.randint(1, 3)
    shift = random.randint(2, 8)
    root = random.randint(1, 8)
    constant = (
        multiplier * (root + shift) - coefficient * root
    )

    if constant == 0:
        root += 1
        constant = (
            multiplier * (root + shift) - coefficient * root
        )

    rows.append(question(
        "numerator",
        side(
            linear_text(coefficient, constant),
            linear_text(1, shift),
        ),
        side(multiplier),
        root,
    ))

    yield "Higher · Unknowns in denominators", rows

    a = random.randint(2, 5)
    b = a + 1
    gap = random.randint(2, 5)
    shift = random.randint(1, 8)

    first = question(
        "numeric_fraction",
        side(
            linear_text(1, shift),
            linear_text(1, shift + gap),
        ),
        side(a, b),
        a * gap - shift,
    )

    a = random.randint(2, 6)
    b = a + random.randint(1, 4)
    scale = random.randint(2, 5)
    root = random.randint(1, a * scale - 1)

    second = question(
        "two_denominators",
        side(a, linear_text(1, a * scale - root)),
        side(b, linear_text(1, b * scale - root)),
        root,
    )

    shift = random.randint(2, 6)
    constant = random.randint(1, 9)
    outside = random.randint(1, 8)
    multiplier = random.randint(3, 6)
    root = Fraction(
        multiplier * shift + constant,
        multiplier - 2,
    )

    third = question(
        "outside",
        side(
            linear_text(2, constant),
            linear_text(1, -shift),
            outside,
        ),
        side(multiplier + outside),
        root,
    )

    coefficient = random.randint(2, 7)
    shift = random.choice((-1, 1)) * random.randint(2, 9)

    fourth = question(
        "excluded_error",
        side(
            linear_text(coefficient, coefficient * shift),
            linear_text(1, shift),
        ),
        side(coefficient + random.randint(1, 4)),
        diagnostic=True,
    )

    yield "Higher · Clear, solve and check", [
        first, second, third, fourth
    ]