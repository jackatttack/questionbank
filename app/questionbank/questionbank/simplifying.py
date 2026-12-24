"""Simplifying expressions v1: collecting like terms and simple products.

Role: generate · Part of: questionbank/simplifying · Pure

Built on expanding_model, the exact monomial engine Expanding uses, so
like terms are decided by letters and powers exactly as there. Each
stage builder takes rng (None gives the authored Set A) and returns
four questions in the Expanding question shape: expression or prompt,
result, a private simplify_model and maths/words teaching steps.

Neighbouring questions make one point: x + x beside x × x, 3x + 2x
beside 3x × 2x, 2x - 5x beside 2x × (-5x).
"""

from fractions import Fraction as F
from functools import reduce
from random import Random
import hashlib
import json

from . import expanding_model as m
from . import ladder_kit
from . import simplifying_plan as plan
from .expanding_questions import maths, words, illustration


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION


# ---- Settings (editable) ---------------------------------------------

LETTERS = "xyabkn"
SUPERSCRIPT = {2: "²", 3: "³", 4: "⁴"}
FRACTIONS = (2, 3, 4, 5, 6, 8)


# ---- Terms and text ---------------------------------------------------

def t(coefficient, letters="", power=1):
    """t(3, "x") is 3x; t(2, "ab") is 2ab; t(4, "x", 2) is 4x²."""
    powers = {}
    for letter in letters:
        powers[letter] = powers.get(letter, 0) + power
    return m.term(coefficient, **powers)


def C(value):
    return m.constant(value)


def text(terms):
    return m.written(terms)


def single(term):
    return m.written([term])


def bracketed(term):
    value = single(term)
    return "(%s)" % value if m.coefficient(term) < 0 else value


def number(value):
    value = F(value)
    return "(%s)" % value if value < 0 else str(value)


def need(condition):
    if not condition:
        raise ValueError("Variant rejected")


def divide(top, bottom):
    coefficient = m.coefficient(top) / m.coefficient(bottom)
    need(coefficient.denominator == 1)
    powers = {}
    for name in LETTERS:
        power = top["powers"].get(name, 0) - bottom["powers"].get(name, 0)
        need(power >= 0)
        if power:
            powers[name] = power
    return m.term(coefficient, **powers)


def item(code, source, answer, model, steps, prompt=None, figure=None,
         domain=None, solution=None):
    q = {
        "form": plan.form_id(code),
        "version": VERSION,
        "expression": source,
        "result": answer,
        "simplify_model": dict(model, source=source, answer=answer),
        "teaching_steps": steps,
    }
    if prompt is not None:
        q["prompt"] = list(prompt)
    if figure is not None:
        q["figure"] = figure
    if domain is not None:
        q["domain"] = domain
    if solution is not None:
        q["solution"] = list(solution)
    return q


# ---- Question families ------------------------------------------------

COLLECT_NOTE = "Collect like terms: the same letters with the same powers."


def collect(code, terms, source=None, note=COLLECT_NOTE):
    source = source or text(terms)
    result = m.collect(terms)
    need(result)
    answer = text(result)
    need(answer != source)
    grouped = text(sorted(
        terms, key=lambda u: (m.degree(u), m.identity(u)), reverse=True))
    steps = [words(note)]
    if grouped not in (source, answer):
        steps.append(maths(grouped))
    steps.append(maths(answer))
    return item(code, source, answer, {"task": "collect"}, steps)


def reordered(code, parts, note):
    """Like terms written in different orders: [(1, "ab"), (3, "ba")]."""
    chunks = []
    for c, letters in parts:
        body = ("" if abs(c) == 1 else str(abs(c))) + letters
        if not chunks:
            chunks.append(("-" if c < 0 else "") + body)
        else:
            chunks.append((" - " if c < 0 else " + ") + body)
    terms = [t(c, letters) for c, letters in parts]
    return collect(code, terms, source="".join(chunks), note=note)


def product(code, factors, note=(
        "Multiply the numbers, then the letters. "
        "Powers of the same letter add.")):
    source = " × ".join(
        [single(factors[0])] + [bracketed(f) for f in factors[1:]])
    result = reduce(m.multiply, factors)
    answer = single(result)
    steps = [words(note)]
    if any(abs(m.coefficient(f)) != 1 for f in factors):
        numbers = " × ".join(
            [str(m.coefficient(factors[0]))]
            + [number(m.coefficient(f)) for f in factors[1:]])
        steps.append(maths("%s = %s" % (numbers, m.coefficient(result))))
    steps.append(maths(answer))
    return item(code, source, answer, {"task": "product"}, steps)


def quotient(code, result, divisor):
    top = m.multiply(result, divisor)
    source = "%s ÷ %s" % (single(top), bracketed(divisor))
    answer = single(divide(top, divisor))
    steps = [
        words("Divide the numbers, then cancel letters. "
              "Powers of the same letter subtract."),
        maths("%s ÷ %s = %s" % (m.coefficient(top),
                                number(m.coefficient(divisor)),
                                m.coefficient(result))),
        maths(answer),
    ]
    return item(code, source, answer, {"task": "product"}, steps)


def power(code, base, n):
    source = "(%s)%s" % (single(base), SUPERSCRIPT[n])
    answer = single(reduce(m.multiply, [base] * n))
    steps = [
        words("Raise every factor inside the bracket to the power %d." % n),
        maths(" × ".join(["(%s)" % single(base)] * n)),
        maths(answer),
    ]
    return item(code, source, answer, {"task": "product"}, steps)


def combined_divide(code, first, second, divisor):
    top = m.multiply(first, second)
    answer = single(divide(top, divisor))
    source = "%s × %s ÷ %s" % (single(first), bracketed(second),
                                bracketed(divisor))
    steps = [
        words("Work from left to right: multiply, then divide."),
        maths("%s × %s = %s" % (single(first), bracketed(second),
                                single(top))),
        maths("%s ÷ %s = %s" % (single(top), bracketed(divisor), answer)),
    ]
    return item(code, source, answer, {"task": "product"}, steps)


def combined_power(code, base, n, other):
    raised = reduce(m.multiply, [base] * n)
    answer = single(m.multiply(raised, other))
    source = "(%s)%s × %s" % (single(base), SUPERSCRIPT[n], bracketed(other))
    steps = [
        words("Powers first, then multiply."),
        maths("(%s)%s = %s" % (single(base), SUPERSCRIPT[n], single(raised))),
        maths("%s × %s = %s" % (single(raised), bracketed(other), answer)),
    ]
    return item(code, source, answer, {"task": "product"}, steps)


def contrast(code, left, right):
    """3x × 2x beside 3x + 2x: multiplying changes the power, adding not."""
    need(len(m.collect([left, right])) == 1)
    times = "%s × %s" % (single(left), bracketed(right))
    plus = text([left, right])
    product_answer = single(m.multiply(left, right))
    sum_answer = text(m.collect([left, right]))
    steps = [
        words("Multiplying: multiply the numbers and add the powers."),
        maths("%s = %s" % (times, product_answer)),
        words("Adding: collect like terms. The power stays the same."),
        maths("%s = %s" % (plus, sum_answer)),
    ]
    return item(
        code, times, product_answer,
        {"task": "contrast",
         "pairs": [[times, product_answer], [plus, sum_answer]]},
        steps,
        prompt=["Simplify each expression.", times, plus],
        solution=[product_answer, "and %s = %s" % (plus, sum_answer)],
    )


def error(code, terms, wrong, reason):
    source = text(terms)
    need(len(m.collect(terms)) == len(terms))
    return item(
        code, source, source, {"task": "error", "wrong": wrong},
        [words(reason), maths(source)],
        prompt=["A student writes", "%s = %s" % (source, wrong),
                "Explain the mistake."],
        solution=[source, reason],
    )


def missing(code, before, hidden, after=(), subtract=False):
    need(m.coefficient(hidden) > 0)
    left = text(before) + (" - ?" if subtract else " + ?")
    if after:
        rest = text(after)
        left += " - " + rest[1:] if rest.startswith("-") else " + " + rest
    signed = m.negate(hidden) if subtract else hidden
    total = m.collect(list(before) + [signed] + list(after))
    need(total)
    right = text(total)
    answer = single(hidden)
    steps = [
        words("Match like terms on both sides of the equals sign."),
        maths("%s = %s" % (left.replace("?", answer), right)),
        maths(answer),
    ]
    return item(code, left, answer,
                {"task": "missing", "left": left, "right": right}, steps,
                prompt=["Find the missing term.", "%s = %s" % (left, right)])


def lower_bound(sides):
    """Smallest whole bound making every side x-length positive."""
    lower = 0
    for side in sides:
        a = sum((m.coefficient(u) for u in side if u["powers"]), F(0))
        b = sum((m.coefficient(u) for u in side if not u["powers"]), F(0))
        if a > 0:
            lower = max(lower, int(-(b // a)))
        else:
            need(b > 0)
    return lower


def perimeter(code, width, height):
    sides = [text(width), text(height)]
    answer = text(m.collect(list(width) * 2 + list(height) * 2))

    def wrap(value):
        return "(%s)" % value if " " in value else value

    added = " + ".join([wrap(sides[0]), wrap(sides[0]),
                        wrap(sides[1]), wrap(sides[1])])
    letters = {name for u in list(width) + list(height)
               for name in u["powers"]}
    domain = None
    if letters == {"x"}:
        domain = {"variable": "x",
                  "greater_than": lower_bound([width, height])}

    drawing = {"shape": "rectangle", "sides": sides, "unit": "cm"}
    return item(
        code, added, answer, {"task": "perimeter", "sides": sides},
        [words("Add all four sides: two widths and two heights."),
         maths(added), maths(answer)],
        prompt=["Write an expression for the perimeter of the rectangle.",
                "Simplify your answer."],
        figure=illustration(drawing, "essential"),
        domain=domain,
        solution=[answer, "Perimeter in centimetres."],
    )


def area(code, width, height):
    answer = single(m.multiply(width, height))
    sides = [single(width), single(height)]
    letters = set(width["powers"]) | set(height["powers"])
    domain = ({"variable": "x", "greater_than": 0}
              if letters == {"x"} else None)
    drawing = {"shape": "rectangle", "sides": sides, "unit": "cm"}
    return item(
        code, "%s × %s" % tuple(sides), answer,
        {"task": "area", "sides": sides},
        [words("Area of a rectangle = width × height."),
         maths("%s × %s = %s" % (sides[0], sides[1], answer))],
        prompt=["Write an expression for the area of the rectangle.",
                "Simplify your answer."],
        figure=illustration(drawing, "essential"),
        domain=domain,
        solution=[answer, "Area in square centimetres."],
    )


# ---- Teaching stages ----------------------------------------------------

def ordered(letters):
    return "".join(sorted(letters, key=LETTERS.index))


def collecting_one(rng):
    if rng is None:
        sets = [("x", (3, 4)), ("a", (5, 2, 3)), ("k", (12, 8, 5)),
                ("y", (9, -4))]
    else:
        r = rng.randint
        l = rng.sample(LETTERS, 4)
        sets = [(l[0], (r(2, 9), r(2, 9))),
                (l[1], (r(2, 7), r(2, 7), r(2, 7))),
                (l[2], (r(5, 15), r(2, 9), r(2, 9))),
                (l[3], (r(6, 15), -r(2, 5)))]
    codes = ("collect.positive",) * 3 + ("collect.subtract",)
    return [collect(code, [t(c, name) for c in coefs])
            for code, (name, coefs) in zip(codes, sets)]


def hidden_one(rng):
    if rng is None:
        sets = [("y", (8, -3, -2)), ("a", (10, -6, 3)), ("x", (1, 1, 1)),
                ("n", (5, -1))]
    else:
        r = rng.randint
        l = rng.sample(LETTERS, 4)
        a, b = r(9, 15), r(2, 4)
        p = r(7, 12)
        sets = [(l[0], (a, -b, -r(2, a - b - 1))),
                (l[1], (p, -r(2, p - 1), r(2, 6))),
                (l[2], (1,) * r(3, 5)),
                (l[3], (r(3, 9), -1))]
    rows = []
    for index, (name, coefs) in enumerate(sets):
        if index < 2:
            rows.append(collect("collect.subtract",
                                [t(c, name) for c in coefs],
                                note="Collect like terms. Keep each sign "
                                     "with the term that follows it."))
        else:
            rows.append(collect("collect.implicit_one",
                                [t(c, name) for c in coefs],
                                note="A letter on its own means 1 of it: "
                                     "%s = 1%s." % (name, name)))
    return rows


def letters_numbers(rng):
    if rng is None:
        first = [t(3, "x"), C(5), t(2, "x"), C(1)]
        second = [t(4, "x"), C(7), t(-1, "x"), C(-2)]
        third = [t(2, "a"), t(3, "b"), t(4, "a"), t(1, "b")]
        fourth = [t(5, "x"), t(2, "y"), t(-3, "x"), t(4, "y")]
    else:
        r = rng.randint
        u, v = rng.sample(LETTERS, 2)
        first = [t(r(2, 7), u), C(r(2, 9)), t(r(2, 7), u), C(r(1, 9))]
        a = r(4, 9)
        second = [t(a, v), C(r(5, 12)), t(-r(1, a - 1), v), C(-r(1, 4))]
        p, q = rng.sample(LETTERS, 2)
        third = [t(r(2, 6), p), t(r(2, 6), q), t(r(2, 6), p), t(r(1, 5), q)]
        p, q = rng.sample(LETTERS, 2)
        b = r(5, 9)
        fourth = [t(b, p), t(r(2, 6), q), t(-r(1, b - 1), p), t(r(2, 6), q)]
    note = "Collect the letter terms and the number terms separately."
    return [collect("collect.constants", first, note=note),
            collect("collect.constants", second, note=note),
            collect("collect.two_variables", third),
            collect("collect.two_variables", fourth)]


def negatives(rng):
    if rng is None:
        first = [t(-3, "x"), t(5, "x")]
        second = [t(-2, "a"), t(-4, "a"), t(1, "b")]
        third = [t(3, "x"), t(-5, "y"), t(-7, "x"), t(2, "y")]
        fourth = [t(4, "x"), C(3), t(-4, "x"), C(2)]
    else:
        r = rng.randint
        u, v, w = rng.sample(LETTERS, 3)
        p = r(2, 8)
        first = [t(-p, u),
                 t(rng.choice([q for q in range(2, 10) if q != p]), u)]
        second = [t(-r(2, 6), v), t(-r(2, 6), v), t(r(1, 7), w)]
        p, q = rng.sample(LETTERS, 2)
        a, b = r(2, 6), r(4, 9)
        third = [t(a, p), t(-b, q), t(-r(a + 1, a + 6), p),
                 t(r(1, b - 1), q)]
        k = r(2, 9)
        fourth = [t(k, w), C(r(2, 9)), t(-k, w), C(r(1, 9))]
    note = "Keep each sign with its term, then collect like terms."
    return [collect("collect.negative", first, note=note),
            collect("collect.negative", second, note=note),
            collect("collect.negative", third, note=note),
            collect("collect.cancel", fourth,
                    note="Equal and opposite terms cancel: they add to "
                         "zero.")]


def powers_products(rng):
    if rng is None:
        first = [t(1, "x", 2), t(3, "x"), t(2, "x", 2)]
        second = [t(4, "x", 2), t(-1, "x"), t(1, "x", 2), t(-5, "x")]
        third = [(1, "ab"), (3, "ba")]
        fourth = [(2, "xy"), (5, "x"), (-1, "yx")]
    else:
        r = rng.randint
        u = rng.choice(LETTERS)
        first = [t(r(1, 5), u, 2), t(r(2, 7), u), t(r(2, 5), u, 2)]
        a = r(3, 7)
        second = [t(a, u, 2), t(-r(1, 4), u), t(r(1, 5), u, 2),
                  t(-r(2, 6), u)]
        p, q = ordered(rng.sample(LETTERS, 2))
        third = [(r(1, 4), p + q), (r(2, 6), q + p)]
        p, q = ordered(rng.sample(LETTERS, 2))
        c = r(3, 7)
        fourth = [(c, p + q), (r(2, 6), p), (-r(1, c - 1), q + p)]
    power_note = ("Terms with different powers are not like terms. "
                  "Collect each power separately.")
    product_note = ("The order of letters in a product does not matter: "
                    "ab and ba are like terms.")
    return [collect("collect.powers", first, note=power_note),
            collect("collect.powers", second, note=power_note),
            reordered("collect.products", third, product_note),
            reordered("collect.products", fourth, product_note)]


def fractions(rng):
    if rng is None:
        cases = [("x", F(1, 2), F(1, 2)), ("x", F(1, 2), F(1, 4)),
                 ("a", F(3, 4), F(-1, 2)), ("x", F(2, 3), F(-1, 6))]
    else:
        cases = []
        for subtract in (False, False, True, True):
            d1, d2 = rng.choice(FRACTIONS), rng.choice(FRACTIONS)
            first = F(rng.randint(1, d1 - 1), d1)
            second = F(rng.randint(1, d2 - 1), d2)
            if subtract:
                need(first > second)
                second = -second
            cases.append((rng.choice(LETTERS), first, second))
    note = ("Add or subtract the fractions in front of the letter, "
            "using a common denominator.")
    return [collect("collect.fractions", [t(a, name), t(b, name)], note=note)
            for name, a, b in cases]


def mistakes(rng):
    if rng is None:
        pair, coefs = ("x", "y"), (3, 2)
        letter, power_coefs = "x", (2, 3)
        first = ([t(4, "x")], t(5, "x"), (), False)
        second = ([t(7, "a")], t(4, "a"), (C(2),), True)
    else:
        r = rng.randint
        pair = tuple(ordered(rng.sample(LETTERS, 2)))
        coefs = (r(2, 8), r(2, 8))
        letter, power_coefs = rng.choice(LETTERS), (r(2, 8), r(2, 8))
        u, v = rng.sample(LETTERS, 2)
        first = ([t(r(2, 9), u)], t(r(2, 9), u), (), False)
        a = r(6, 12)
        second = ([t(a, v)], t(r(1, a - 1), v), (C(r(1, 9)),), True)

    p, q = pair
    a, b = coefs
    terms = [t(a, p), t(b, q)]
    c, d = power_coefs
    u = letter
    return [
        error("collect.error", terms, single(t(a + b, p + q)),
              "%s and %s are different letters, so they are not like "
              "terms. %s cannot be simplified." % (p, q, text(terms))),
        error("collect.error", [t(c, u), t(d, u, 2)], single(t(c + d, u, 3)),
              "%s and %s² are different powers of %s, so they are not like "
              "terms. Adding never changes a power." % (u, u, u)),
        missing("collect.missing", first[0], first[1], first[2],
                subtract=first[3]),
        missing("collect.missing", second[0], second[1], second[2],
                subtract=second[3]),
    ]


def perimeters(rng):
    if rng is None:
        sides = [([t(1, "x")], [C(5)]),
                 ([t(3, "x")], [t(2, "y")]),
                 ([t(2, "x"), C(1)], [t(1, "x"), C(4)]),
                 ([t(3, "x"), C(-1)], [t(1, "x"), C(2)])]
    else:
        r = rng.randint
        sides = [([t(r(1, 4), "x")], [C(r(3, 12))]),
                 ([t(r(2, 6), "x")], [t(r(2, 6), "y")]),
                 ([t(r(2, 5), "x"), C(r(1, 9))],
                  [t(r(1, 4), "x"), C(r(1, 9))]),
                 ([t(r(2, 6), "x"), C(-r(1, 5))],
                  [t(r(1, 4), "x"), C(r(2, 9))])]
    return [perimeter("collect.perimeter", w, h) for w, h in sides]


def multiplying(rng):
    if rng is None:
        first = [C(3), t(4, "x")]
        second = [t(2, "a"), t(5, "b")]
        third = [t(1, "x"), t(1, "x")]
        fourth = (t(3, "x"), t(2, "x"))
    else:
        r = rng.randint
        u, w, z = (rng.choice(LETTERS) for _ in range(3))
        p, q = ordered(rng.sample(LETTERS, 2))
        first = [C(r(2, 9)), t(r(2, 9), u)]
        second = [t(r(2, 6), p), t(r(2, 6), q)]
        third = [t(1, w), t(r(1, 5), w)]
        fourth = (t(r(2, 6), z), t(r(2, 6), z))
    return [product("products.coefficient", first),
            product("products.coefficient", second),
            product("products.squared", third),
            contrast("products.squared", *fourth)]


def letters_signs(rng):
    if rng is None:
        first = [t(2, "a"), t(3, "b"), t(1, "k")]
        second = [m.term(4, x=1, y=1), t(2, "x")]
        third = [t(-3, "x"), t(4, "y")]
        fourth = [t(-2, "a"), t(-5, "a")]
    else:
        r = rng.randint
        p, q, s = rng.sample(LETTERS, 3)
        first = [t(r(2, 5), p), t(r(2, 5), q), t(r(1, 4), s)]
        p, q = rng.sample(LETTERS, 2)
        second = [m.term(r(2, 6), **{p: 1, q: 1}), t(r(2, 5), p)]
        u, v = rng.sample(LETTERS, 2)
        third = [t(-r(2, 7), u), t(r(2, 7), v)]
        w = rng.choice(LETTERS)
        fourth = [t(-r(2, 6), w), t(-r(2, 6), w)]
    sign_note = ("Work out the sign first: different signs give a negative, "
                 "the same signs give a positive.")
    return [product("products.multiple", first),
            product("products.multiple", second),
            product("products.signed", third, note=sign_note),
            product("products.signed", fourth, note=sign_note)]


def dividing_powers(rng):
    if rng is None:
        first = (t(4, "x"), C(3))
        second = (m.term(5, x=1, y=1), t(2, "x"))
        third = (t(3, "x"), 2)
        fourth = (t(2, "ab"), 3)
    else:
        r = rng.randint
        first = (t(r(2, 9), rng.choice(LETTERS)), C(r(2, 6)))
        p, q = rng.sample(LETTERS, 2)
        second = (m.term(r(2, 7), **{p: 1, q: 1}), t(r(2, 5), p))
        third = (t(r(2, 5), rng.choice(LETTERS)), 2)
        p, q = ordered(rng.sample(LETTERS, 2))
        fourth = (t(r(2, 3), p + q), rng.choice((2, 3)))
    return [quotient("products.quotient", *first),
            quotient("products.quotient", *second),
            power("products.powers", *third),
            power("products.powers", *fourth)]


def combined_area(rng):
    if rng is None:
        first = (m.term(6, x=2), t(2, "x"), t(4, "x"))
        second = (t(2, "x"), 2, t(3, "x"))
        third = (t(3, "x"), t(4, "y"))
        fourth = (t(5, "x"), t(2, "x"))
    else:
        r = rng.randint
        u = rng.choice(LETTERS)
        a, b = r(2, 6), r(2, 5)
        d = rng.choice([d for d in range(2, 7) if (a * b) % d == 0])
        first = (m.term(a, **{u: 2}), t(b, u), t(d, u))
        v = rng.choice(LETTERS)
        second = (t(r(2, 4), v), rng.choice((2, 3)), t(r(2, 5), v))
        third = (t(r(2, 6), "x"), t(r(2, 6), "y"))
        fourth = (t(r(2, 7), "x"), t(r(2, 7), "x"))
    return [combined_divide("products.combined", *first),
            combined_power("products.combined", *second),
            area("products.area", *third),
            area("products.area", *fourth)]


def mixed(rng):
    if rng is None:
        a, b, u = 2, 5, "x"
        squares = (1, 1, 1)
        divided = (m.term(4, x=2), t(2, "x"))
    else:
        r = rng.randint
        u = rng.choice(LETTERS)
        a, b = rng.sample(range(2, 9), 2)
        squares = (r(1, 4), r(1, 4), r(2, 6))
        divided = (m.term(r(2, 6), **{u: 2}), t(r(2, 4), u))
    return [
        collect("collect.negative", [t(a, u), t(-b, u)]),
        product("products.signed", [t(a, u), t(-b, u)]),
        collect("collect.powers", [t(squares[0], u, 2), t(squares[1], u, 2),
                                   t(squares[2], u)]),
        quotient("products.quotient", *divided),
    ]


# ---- Public teaching stages ---------------------------------------------

BUILDERS = (
    collecting_one,
    hidden_one,
    letters_numbers,
    negatives,
    powers_products,
    fractions,
    mistakes,
    perimeters,
    multiplying,
    letters_signs,
    dividing_powers,
    combined_area,
    mixed,
)


signature = ladder_kit.signature


def sections(seed):
    if len(BUILDERS) != len(plan.STAGES):
        raise ValueError("Simplifying builders and plan disagree")
    yield from ladder_kit.vary(
        "simplifying", BUILDERS, plan.STAGES, seed, plan.expected_form)