"""Exact expansion tasks. Products and working survive JSON export.

Role: generate · Part of: questionbank/algebra · Pure
"""

VERSION = 1


def terms(items):
    result = ""
    for n, letter in items:
        if n:
            sign = (" - " if n < 0 else " + ") if result else ("-" if n < 0 else "")
            result += sign + ("" if letter and abs(n) == 1 else str(abs(n))) + letter
    return result or "0"


def linear(a, b):
    return terms([(a, "x"), (b, "")])


def polynomial(a, b, d):
    return terms([(a, "x²"), (b, "x"), (d, "")])


def problem(form, source, answer, **fields):
    return dict(
        form="algebra." + form,
        version=VERSION,
        expression=source,
        result=answer,
        **fields
    )


def single(key, k, a, b, variable=False, reverse=False):
    inner = [(a, "x"), (b, "")]
    if reverse:
        inner.reverse()
    prefix = terms([(k, "x")]) if variable else ("-" if k == -1 else str(k))
    source = prefix + "(" + terms(inner) + ")"
    return problem(
        "expand." + key,
        source,
        polynomial(k * a, k * b, 0) if variable else linear(k * a, k * b),
        multiplier=[k, int(variable)],
        inside=[a, b],
        reverse=reverse,
    )


def letters(k, a, b):
    return problem(
        "expand.two_variables",
        "%d(%da - %db)" % (k, a, b),
        terms([(k * a, "a"), (-k * b, "b")]),
        multiplier=k,
        inside=[a, -b],
    )


def combine(key, k, a, b, m, d, e):
    def part(scale, slope, intercept):
        if not intercept:
            return str(scale * slope) + "x"
        return ("" if scale == 1 else str(scale)) + "(" + linear(slope, intercept) + ")"

    source = part(k, a, b) + (" + " if m > 0 else " - ") + part(abs(m), d, e)
    return problem(
        "expand_collect." + key,
        source,
        linear(k * a + m * d, k * b + m * e),
        groups=[[k, a, b], [m, d, e]],
    )


def double(key, a, b, d, e):
    left, right = "(" + linear(a, b) + ")", "(" + linear(d, e) + ")"
    source = left + right
    result = polynomial(a * d, a * e + b * d, b * e)
    return problem(
        "expand_double." + key,
        source,
        result,
        display=left + "²" if left == right else source,
        factors=[[a, b], [d, e]],
    )


def reasoning(k, a, b, m, d, e, u, v, w):
    first = single("missing_multiplier", k, a, -b)
    first.update(
        prompt=[
            "Find the value of k that makes this true for every value of x.",
            "k(%s) = %s" % (linear(a, -b), first["result"]),
            "Check your value against both terms on the right.",
        ],
        solution=[
            "k = %d" % k,
            "Compare the x terms. %dk = %d. Check the constant too. %d × (−%d) = −%d."
            % (a, k * a, k, b, k * b),
        ],
    )
    second = single("sign_error", -m, d, -e)
    second.update(
        prompt=[
            "A student has written",
            second["expression"] + " = " + linear(-m * d, -m * e),
            "Explain the sign error and write the correct expansion.",
        ],
        solution=[
            second["expression"] + " = " + second["result"],
            "Multiply both terms by −%d. The product of −%d and −%d is positive."
            % (m, m, e),
        ],
    )
    third = double("missing_coefficient", 1, u, 1, v)
    third.update(
        prompt=[
            "Find the values of a and b that make this identity true.",
            "(x + %d)(x + a) ≡ x² + %dx + b" % (u, u + v),
            "Show how the coefficient of x helps you.",
        ],
        solution=[
            "a = %d,    b = %d" % (v, u * v),
            "The coefficient of x gives a + %d = %d. The constant is %d × %d = %d."
            % (u, u + v, u, v, u * v),
        ],
    )
    last = double("square_error", 1, -w, 1, -w)
    last.update(
        prompt=[
            "A student says this is true for every value of x.",
            last["display"] + " = x² + %d" % (w * w),
            "Find a value of x for which it fails. Then explain what is missing from the expansion.",
        ],
        solution=[
            last["display"] + " = " + last["expression"] + " = " + last["result"],
            "At x = 1 the sides give %d and %d. The two missing cross products are each −%dx."
            % ((1 - w) ** 2, 1 + w * w, w),
        ],
    )
    return [first, second, third, last]


def applications(a, b, d, s):
    sides = [linear(a, b), linear(1, -d)]
    p = combine("perimeter", 2, a, b, 2, 1, -d)
    area = double("rectangle", a, b, 1, -d)
    for item, name, unit in ((p, "perimeter", "cm"), (area, "area", "cm²")):
        item.update(
            figure=dict(kind="rectangle", sides=sides, unit="cm"),
            prompt=[
                "Find the %s of the rectangle." % name,
                "Give your answer in its simplest form.",
            ],
            solution=[
                item["expression"] + " = " + item["result"],
                "The %s is (%s) %s." % (name, item["result"], unit),
            ],
        )
    cut = problem(
        "expand_double.cutout",
        "(x + %d)(x + %d) - %d" % (s, s, s * s),
        polynomial(1, 2 * s, 0),
        figure=dict(kind="cutout", outer=linear(1, s), inner=s, unit="cm"),
    )
    cut.update(
        prompt=[
            "A square of side %d cm is cut from one corner" % s,
            "of a square of side (x + %d) cm." % s,
            "Find the shaded area in its simplest form.",
        ],
        solution=[
            "(x + %d)² - %d² = %s - %d" % (s, s, polynomial(1, 2 * s, s * s), s * s),
            "The shaded area is (%s) cm². Subtract the small square only once."
            % cut["result"],
        ],
    )
    diff = problem(
        "expand_double.compare_areas",
        "x² - (x + %d)(x - %d)" % (s, s),
        str(s * s),
        shapes=[["x", "x"], [linear(1, s), linear(1, -s)]],
    )
    diff.update(
        prompt=[
            "A rectangle has sides (x + %d) cm and (x - %d) cm. A square has side x cm."
            % (s, s),
            "The shapes have the same perimeter. Which has the greater area, and by how much?",
            "Explain why the difference stays the same as x changes.",
        ],
        solution=[
            diff["expression"] + " = x² - (x² - %d) = %d" % (s * s, s * s),
            "The square is always %d cm² larger. The terms involving x cancel in the difference."
            % (s * s),
        ],
    )
    for q in (p, area, cut, diff):
        q["domain"] = dict(variable="x", greater_than=s)
    return [p, area, cut, diff]