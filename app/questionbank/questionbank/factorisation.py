"""Exact integer factorisations and their associated teaching questions.

Role: clean · Part of: questionbank/algebra · Pure

Expressions are expanded givens. Results are complete factorisations.
Prompts and solutions describe tasks that need more than an expression.
"""

from .expansion import terms, linear, polynomial

VERSION = 1


def question(family, key, expression, result, **fields):
    return dict(
        form="algebra." + family + "." + key,
        version=VERSION,
        expression=expression,
        result=result,
        **fields
    )


def common(key, scale, outside, inside):
    """Multiply a monomial by a primitive sum of terms."""
    powers = {"": "", "x": "x", "xx": "x²", "xxx": "x³",
              "xxxx": "x⁴", "y": "y", "yy": "y²",
              "xy": "xy", "xxy": "x²y", "xyy": "xy²",
              "xxxy": "x³y", "xxyy": "x²y²"}

    def letters(raw):
        return powers["".join(sorted(raw))]

    expanded = terms([
        (scale * coefficient, letters(outside + variable))
        for coefficient, variable in inside
    ])
    inner = terms([
        (coefficient, letters(variable))
        for coefficient, variable in inside
    ])
    factor = terms([(scale, letters(outside))])
    result = factor + "(" + inner + ")"
    item = question("factor_common", key, expanded, result)
    if key == "negative":
        item.update(
            prompt=[
                "Factorise this expression.",
                expanded,
                "Take out the factor %s." % factor,
            ],
            solution=[
                result,
                "Divide every term by %s. Check both signs." % factor,
            ],
        )
    return item


def quadratic(key, a, b, c, d, scale=1, two_variables=False):
    """Build scale times (ax + b)(cx + d), optionally homogenised."""
    family = "factor_monic" if a == c == 1 else "factor_non_monic"
    letter = "y" if two_variables else ""
    middle = "xy" if two_variables else "x"
    last = "y²" if two_variables else ""

    left = "(" + terms([(a, "x"), (b, letter)]) + ")"
    right = "(" + terms([(c, "x"), (d, letter)]) + ")"
    product = left + ("²" if left == right else right)
    if scale != 1:
        product = str(scale) + product
    coefficients = [
        (scale * a * c, "x²"),
        (scale * (a * d + b * c), middle),
        (scale * b * d, last),
    ]
    if key == "reordered":
        coefficients = [coefficients[2], coefficients[1], coefficients[0]]
    return question(family, key, terms(coefficients), product)


def monic(key, first, second):
    return quadratic(key, 1, first, 1, second)


def difference(key, a, b, scale=1, variables=False):
    letter = "y" if variables else ""
    expression = terms([
        (scale * a * a, "x²"),
        (-scale * b * b, "y²" if variables else ""),
    ])
    left = terms([(a, "x"), (-b, letter)])
    right = terms([(a, "x"), (b, letter)])
    prefix = str(scale) if scale != 1 else ""
    return question(
        "difference_squares", key, expression,
        prefix + "(" + left + ")(" + right + ")"
    )


def repeated(a, b):
    """A fourth-power difference splits once more over the integers."""
    expression = terms([(a ** 4, "x⁴"), (-b ** 4, "")])
    positive = terms([(a * a, "x²"), (b * b, "")])
    result = "(%s)(%s)(%s)" % (
        linear(a, -b), linear(a, b), positive
    )
    return question("difference_squares", "repeated", expression, result)


# ---- Reasoning ---------------------------------------------------------


def incomplete(k, b):
    item = common("incomplete", 2 * k, "", [(1, "x"), (b, "")])
    attempt = "%d(%s)" % (k, linear(2, 2 * b))
    item.update(
        prompt=[
            "A student says this is fully factorised.",
            item["expression"] + " = " + attempt,
            "Explain the problem and factorise fully.",
        ],
        solution=[
            item["result"],
            "The equality is correct, but both terms inside the bracket still share a factor of 2.",
        ],
    )
    return item


def error(a, b):
    item = monic("error", a, -b)
    attempt = "(%s)(%s)" % (linear(1, -a), linear(1, b))
    item.update(
        prompt=[
            "Check this proposed factorisation.",
            item["expression"] + " = " + attempt,
            "Explain the error and correct it.",
        ],
        solution=[
            item["result"],
            "The proposed factors give %s as the middle term instead of %s."
            % (terms([(b - a, "x")]), terms([(a - b, "x")])),
        ],
    )
    return item


def missing(a, b):
    item = monic("missing", a, b)
    item.update(
        prompt=[
            "The expression has a factor of (%s)." % linear(1, a),
            polynomial(1, a + b, 0) + " + k",
            "Find k and give the complete factorisation.",
        ],
        solution=[
            "k = %d" % (a * b),
            "The other constant is %d. The full factorisation is %s."
            % (b, item["result"]),
        ],
    )
    return item


def reverse(k, b):
    """Exactly one multiple of k lies strictly between the two bounds."""
    item = common("reverse", k, "x", [(1, "x"), (b, "")])
    coefficient = k * b
    lower = coefficient - k + 1
    upper = coefficient + max(1, k // 2)
    item.update(
        prompt=[
            "The highest common factor of the two terms is %dx." % k,
            "%dx² + ax" % k,
            "The integer a is greater than %d and less than %d. "
            "Find a and factorise fully." % (lower, upper),
        ],
        solution=[
            "a = %d" % coefficient,
            "The coefficient a must be a multiple of %d. "
            "Only %d lies strictly between %d and %d. "
            "The complete factorisation is %s."
            % (k, coefficient, lower, upper, item["result"]),
        ],
    )
    item["version"] = 2
    return item


def parameter(p):
    """Find all positive middle coefficients using ordered factor pairs."""
    pairs = [(a, p // a) for a in range(1, p + 1) if p % a == 0]
    values = sorted({a + 2 * b for a, b in pairs})
    result = "k = " + ", ".join(map(str, values))
    item = question(
        "factor_non_monic", "parameter",
        "2x² + kx + %d" % p,
        result,
        values=values,
    )
    item.update(
        prompt=[
            "This expression factorises into two linear brackets with integer coefficients.",
            item["expression"],
            "Find every possible positive integer k. Explain why there are no others.",
        ],
        solution=[
            result,
            "Write (2x + a)(x + b). Then ab = %d and k = a + 2b. "
            "Both constants must be positive. Test every positive divisor a of %d, "
            "with b = %d divided by a. Count repeated values only once."
            % (p, p, p),
        ],
    )
    return item


# ---- Applications -----------------------------------------------------


def rectangle(k, b):
    item = common("rectangle", k, "x", [(1, "x"), (b, "")])
    item.update(
        figure=dict(kind="rectangle", sides=["a", "%dx" % k], unit="cm"),
        domain=dict(variable="x", greater_than=0),
        prompt=[
            "The area of this rectangle is (%s) cm²." % item["expression"],
            "Find the missing length a in terms of x.",
        ],
        solution=[
            "a = " + linear(1, b),
            "Factorise the area as %s and divide by the known width. The length is in cm."
            % item["result"],
        ],
    )
    return item


def dimensions(a, b):
    item = monic("dimensions", a, b)
    item.update(
        figure=dict(kind="rectangle", sides=["a", "b"], unit="cm"),
        domain=dict(variable="x", greater_than=0),
        prompt=[
            "A rectangle has area (%s) cm²." % item["expression"],
            "Both sides have the form x plus a positive integer. Find the two side lengths.",
        ],
        solution=[
            "a = %s, b = %s" % (linear(1, a), linear(1, b)),
            "Either order is valid. The constants multiply to %d and add to %d. Lengths are in cm."
            % (a * b, a + b),
        ],
    )
    return item


def mental(centre, offset):
    high = centre + offset
    low = centre - offset
    expression = "%d² - %d²" % (high, low)
    result = str(high * high - low * low)
    return question(
        "difference_squares", "mental", expression, result,
        prompt=[
            "Without a calculator, evaluate",
            expression,
            "Use a difference of squares and show your method.",
        ],
        solution=[
            "(%d - %d)(%d + %d) = %s" % (high, low, high, low, result),
            "Multiply the difference by the sum instead of squaring both numbers.",
        ],
    )