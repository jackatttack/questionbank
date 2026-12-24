"""Substitution v1: evaluating expressions and formulas.

Role: generate · Part of: questionbank/substitution · Pure

Each question pairs a displayed expression with a rule that computes
its value exactly (Fractions). The smoke test evaluates the displayed
text independently, so display and rule must agree. Values keep the
form they are given in (2.5, 1/2, -3) so the prompt shows exactly what
the student substitutes. Stage builders take rng (None gives Set A).
"""

from fractions import Fraction as F
from random import Random
import hashlib
import json
import re

from . import ladder_kit
from . import substitution_plan as plan
from .expanding_questions import maths, words
from .ratio_simplifying import decimal_text


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION


# ---- Settings (editable) ---------------------------------------------

LETTERS = "xyabnkpt"
PAIRS = (("a", "b"), ("x", "y"), ("p", "q"), ("m", "n"))
DECIMALS = ("0.5", "1.5", "2.5", "3.5", "1.2", "0.4", "4.5")
TOKEN = re.compile(r"\d+(?:\.\d+)?|[a-zA-Z]|√|[²³⁴]|[()+,=×÷/\-]|\s+")


# ---- Exact text ---------------------------------------------------------

def show(value):
    value = F(value)
    sign = "-" if value < 0 else ""
    value = abs(value)
    if value.denominator == 1:
        return sign + str(value.numerator)
    try:
        return sign + decimal_text(value)
    except ValueError:
        return sign + "%d/%d" % (value.numerator, value.denominator)


def raw_text(raw):
    return show(raw) if isinstance(raw, F) else str(raw)


def values_line(values):
    return ", ".join("%s = %s" % (n, raw_text(raw)) for n, raw in values)


def need(condition):
    if not condition:
        raise ValueError("Variant rejected")


def substituted(expression, texts):
    """The expression with each letter replaced by its value."""
    out = []
    previous = None
    for match in TOKEN.finditer(expression):
        token = match.group()
        if token.isspace():
            out.append(" ")
        elif token in texts:
            piece = texts[token]
            if piece.startswith("-") or "/" in piece:
                piece = "(%s)" % piece
            if previous in ("number", "value", "close"):
                out.append(" × ")
            out.append(piece)
            previous = "value"
        elif token[0].isdigit():
            if previous in ("value", "close"):
                out.append(" × ")
            out.append(token)
            previous = "number"
        elif token in ("(", "√"):
            if previous in ("number", "value", "close"):
                out.append(" × ")
            out.append(token)
            previous = "open"
        elif token == ")" or token in "²³⁴":
            out.append(token)
            previous = "close"
        else:
            out.append(token)
            previous = "operator"
    return "".join(out)


def prepare(values):
    given = {n: F(raw) for n, raw in values}
    texts = {n: raw_text(raw) for n, raw in values}
    stored = {n: str(F(raw)) for n, raw in values}
    return given, texts, stored


def item(code, prompt, answer, model, steps, figure=None, solution=None):
    q = {
        "form": plan.form_id(code),
        "version": VERSION,
        "expression": prompt[-1],
        "prompt": list(prompt),
        "result": answer,
        "substitution_model": model,
        "teaching_steps": steps,
    }
    if figure is not None:
        q["figure"] = figure
    if solution is not None:
        q["solution"] = list(solution)
    return q


# ---- Question families ------------------------------------------------

def evaluate(code, expression, values, rule):
    given, texts, stored = prepare(values)
    answer = F(rule(given))
    return item(
        code, [values_line(values), expression], show(answer),
        {"task": "evaluate", "expression": expression, "values": stored,
         "answer": str(answer)},
        [words("Replace each letter with its value, then use the order of "
               "operations."),
         maths("%s = %s" % (substituted(expression, texts), show(answer)))],
    )


def table(code, expression, inputs, rule, variable="x"):
    outputs = [F(rule({variable: F(i)})) for i in inputs]
    answer = ", ".join(show(o) for o in outputs)
    figure = {"kind": "substitution", "role": "essential", "teaching": True,
              "drawing": {"shape": "value_table", "variable": variable,
                          "inputs": [show(i) for i in inputs]}}
    steps = [words("Substitute each value of %s in turn." % variable)]
    for value, output in list(zip(inputs, outputs))[:2]:
        steps.append(maths("%s = %s" % (
            substituted(expression, {variable: show(value)}), show(output))))
    return item(
        code, ["Complete the table of values for", "y = " + expression],
        answer,
        {"task": "table", "expression": expression, "variable": variable,
         "inputs": [str(F(i)) for i in inputs],
         "outputs": [str(o) for o in outputs]},
        steps, figure=figure,
    )


def mistake(code, expression, values, rule, wrong, reason):
    given, texts, stored = prepare(values)
    answer = F(rule(given))
    need(answer != F(wrong))
    return item(
        code,
        [values_line(values), "A student says %s = %s. Explain the mistake."
         % (expression, show(wrong))],
        show(answer),
        {"task": "error", "expression": expression, "values": stored,
         "wrong": str(F(wrong)), "answer": str(answer)},
        [words(reason),
         maths("%s = %s" % (substituted(expression, texts), show(answer)))],
        solution=[show(answer), reason],
    )


def formula(code, written, values, rule):
    target, right = [s.strip() for s in written.split("=", 1)]
    given, texts, stored = prepare(values)
    answer = F(rule(given))
    listed = (", ".join("%s = %s" % (n, texts[n]) for n, _ in values[:-1])
              + " and %s = %s" % (values[-1][0], texts[values[-1][0]]))
    return item(
        code,
        ["Use the formula", written, "Find %s when %s." % (target, listed)],
        show(answer),
        {"task": "formula", "formula": written, "values": stored,
         "answer": str(answer)},
        [words("Substitute every value, then use the order of operations."),
         maths("%s = %s = %s" % (target, substituted(right, texts),
                                 show(answer)))],
    )


def compare(code, expressions, values, rules):
    given, texts, stored = prepare(values)
    results = [F(rule(given)) for rule in rules]
    need(results[0] != results[1])
    larger = 0 if results[0] > results[1] else 1
    note = "%s = %s and %s = %s." % (expressions[0], show(results[0]),
                                     expressions[1], show(results[1]))
    return item(
        code,
        [values_line(values),
         "Which is larger, %s or %s?" % tuple(expressions)],
        expressions[larger],
        {"task": "compare", "expressions": list(expressions),
         "values": stored, "larger": expressions[larger]},
        [words("Work out both values, then compare them.")]
        + [maths("%s = %s" % (substituted(e, texts), show(r)))
           for e, r in zip(expressions, results)],
        solution=[expressions[larger], note],
    )


# ---- Teaching stages ----------------------------------------------------

def one_term(rng):
    if rng is None:
        cases = [("4x", (("x", 3),), lambda v: 4 * v["x"]),
                 ("7n", (("n", 5),), lambda v: 7 * v["n"]),
                 ("2a", (("a", 9),), lambda v: 2 * v["a"]),
                 ("5x + 2", (("x", 0),), lambda v: 5 * v["x"] + 2)]
    else:
        r = rng.randint
        cases = []
        for name in rng.sample(LETTERS, 3):
            c = r(2, 9)
            cases.append(("%d%s" % (c, name), ((name, r(2, 12)),),
                          lambda v, c=c, name=name: c * v[name]))
        c, k, name = r(2, 9), r(1, 9), rng.choice(LETTERS)
        cases.append(("%d%s + %d" % (c, name, k), ((name, 0),),
                      lambda v, c=c, k=k, name=name: c * v[name] + k))
    codes = ("substitute.single",) * 3 + ("substitute.zero",)
    return [evaluate(code, *c) for code, c in zip(codes, cases)]


def linear(rng):
    if rng is None:
        cases = [("2x + 5", (("x", 4),), lambda v: 2 * v["x"] + 5),
                 ("3a - 7", (("a", 5),), lambda v: 3 * v["a"] - 7),
                 ("10 - 2y", (("y", 3),), lambda v: 10 - 2 * v["y"]),
                 ("6 + 4n", (("n", 7),), lambda v: 6 + 4 * v["n"])]
    else:
        r = rng.randint
        p, q, s, u = rng.sample(LETTERS, 4)
        c1, k1 = r(2, 6), r(1, 9)
        c2, v2 = r(2, 6), r(3, 9)
        k2 = r(1, c2 * v2 - 1)
        c3, v3 = r(2, 5), r(1, 4)
        k3 = c3 * v3 + r(1, 9)
        k4, c4 = r(1, 9), r(2, 6)
        cases = [("%d%s + %d" % (c1, p, k1), ((p, r(2, 9)),),
                  lambda v: c1 * v[p] + k1),
                 ("%d%s - %d" % (c2, q, k2), ((q, v2),),
                  lambda v: c2 * v[q] - k2),
                 ("%d - %d%s" % (k3, c3, s), ((s, v3),),
                  lambda v: k3 - c3 * v[s]),
                 ("%d + %d%s" % (k4, c4, u), ((u, r(2, 9)),),
                  lambda v: k4 + c4 * v[u])]
    return [evaluate("substitute.linear", *c) for c in cases]


def two_letters(rng):
    if rng is None:
        cases = [("2a + 3b", (("a", 4), ("b", 5)),
                  lambda v: 2 * v["a"] + 3 * v["b"]),
                 ("ab", (("a", 3), ("b", 7)), lambda v: v["a"] * v["b"]),
                 ("5x - y", (("x", 4), ("y", 6)),
                  lambda v: 5 * v["x"] - v["y"]),
                 ("xy + 3y", (("x", 0), ("y", 5)),
                  lambda v: v["x"] * v["y"] + 3 * v["y"])]
    else:
        r = rng.randint
        (p, q), (s, u), (g, h), (i, j) = (rng.choice(PAIRS)
                                          for _ in range(4))
        c1, c2, c3, c4 = r(2, 6), r(2, 6), r(2, 7), r(2, 7)
        cases = [("%d%s + %d%s" % (c1, p, c2, q),
                  ((p, r(2, 9)), (q, r(2, 9))),
                  lambda v: c1 * v[p] + c2 * v[q]),
                 ("%s%s" % (s, u), ((s, r(2, 9)), (u, r(2, 9))),
                  lambda v: v[s] * v[u]),
                 ("%d%s - %s" % (c3, g, h), ((g, r(2, 9)), (h, r(1, 9))),
                  lambda v: c3 * v[g] - v[h]),
                 ("%s%s + %d%s" % (i, j, c4, j), ((i, 0), (j, r(2, 9))),
                  lambda v: v[i] * v[j] + c4 * v[j])]
    codes = ("substitute.two_variables",) * 3 + ("substitute.zero",)
    return [evaluate(code, *c) for code, c in zip(codes, cases)]


def negatives(rng):
    if rng is None:
        cases = [("3x", (("x", -2),), lambda v: 3 * v["x"]),
                 ("x + 7", (("x", -4),), lambda v: v["x"] + 7),
                 ("10 - 3y", (("y", -2),), lambda v: 10 - 3 * v["y"]),
                 ("a - b", (("a", 4), ("b", -6)), lambda v: v["a"] - v["b"])]
    else:
        r = rng.randint
        p, q, s = rng.sample(LETTERS, 3)
        g, h = rng.choice(PAIRS)
        c1, k2, k3, c3 = r(2, 9), r(1, 12), r(5, 15), r(2, 5)
        cases = [("%d%s" % (c1, p), ((p, -r(2, 9)),), lambda v: c1 * v[p]),
                 ("%s + %d" % (q, k2), ((q, -r(2, 9)),),
                  lambda v: v[q] + k2),
                 ("%d - %d%s" % (k3, c3, s), ((s, -r(1, 6)),),
                  lambda v: k3 - c3 * v[s]),
                 ("%s - %s" % (g, h), ((g, r(1, 9)), (h, -r(1, 9))),
                  lambda v: v[g] - v[h])]
    codes = ("substitute.negative",) * 2 + ("substitute.subtract_negative",) * 2
    return [evaluate(code, *c) for code, c in zip(codes, cases)]


def decimals_fractions(rng):
    if rng is None:
        cases = [("4x + 1", (("x", "2.5"),), lambda v: 4 * v["x"] + 1),
                 ("3a - b", (("a", "1.5"), ("b", "0.5")),
                  lambda v: 3 * v["a"] - v["b"]),
                 ("6x", (("x", "1/2"),), lambda v: 6 * v["x"]),
                 ("4y - 1", (("y", "3/4"),), lambda v: 4 * v["y"] - 1)]
    else:
        r = rng.randint
        p, q, s = rng.sample(LETTERS, 3)
        g, h = rng.choice(PAIRS)
        c1, k1, c2 = r(2, 6), r(1, 9), r(2, 4)
        d3 = rng.choice((2, 3, 4))
        c3 = d3 * r(1, 4)
        d4 = rng.choice((2, 4, 5))
        c4, k4 = d4 * r(1, 3), r(1, 5)
        cases = [("%d%s + %d" % (c1, p, k1), ((p, rng.choice(DECIMALS)),),
                  lambda v: c1 * v[p] + k1),
                 ("%d%s - %s" % (c2, g, h),
                  ((g, rng.choice(DECIMALS)), (h, rng.choice(DECIMALS))),
                  lambda v: c2 * v[g] - v[h]),
                 ("%d%s" % (c3, q), ((q, "%d/%d" % (r(1, d3 - 1), d3)),),
                  lambda v: c3 * v[q]),
                 ("%d%s - %d" % (c4, s, k4),
                  ((s, "%d/%d" % (r(1, d4 - 1), d4)),),
                  lambda v: c4 * v[s] - k4)]
    codes = ("substitute.decimal",) * 2 + ("substitute.fraction",) * 2
    return [evaluate(code, *c) for code, c in zip(codes, cases)]


def squares(rng):
    if rng is None:
        cases = [("x² + 3", (("x", 4),), lambda v: v["x"] ** 2 + 3),
                 ("2x²", (("x", 3),), lambda v: 2 * v["x"] ** 2),
                 ("x²", (("x", -5),), lambda v: v["x"] ** 2),
                 ("3x² - x", (("x", -2),), lambda v: 3 * v["x"] ** 2 - v["x"])]
    else:
        r = rng.randint
        p, q, s, u = rng.sample(LETTERS, 4)
        k1, c2, c4 = r(1, 9), r(2, 5), r(2, 4)
        cases = [("%s² + %d" % (p, k1), ((p, r(2, 9)),),
                  lambda v: v[p] ** 2 + k1),
                 ("%d%s²" % (c2, q), ((q, r(2, 6)),),
                  lambda v: c2 * v[q] ** 2),
                 ("%s²" % s, ((s, -r(2, 9)),), lambda v: v[s] ** 2),
                 ("%d%s² - %s" % (c4, u, u), ((u, -r(1, 5)),),
                  lambda v: c4 * v[u] ** 2 - v[u])]
    codes = ("evaluate.positive_square",) * 2 + ("evaluate.negative_square",) * 2
    return [evaluate(code, *c) for code, c in zip(codes, cases)]


def brackets(rng):
    if rng is None:
        cases = [("3(x + 2)", (("x", 4),), lambda v: 3 * (v["x"] + 2)),
                 ("5(2y - 1)", (("y", 3),), lambda v: 5 * (2 * v["y"] - 1)),
                 ("(a + b)²", (("a", 2), ("b", 3)),
                  lambda v: (v["a"] + v["b"]) ** 2),
                 ("(x + 1)(x - 2)", (("x", 5),),
                  lambda v: (v["x"] + 1) * (v["x"] - 2))]
    else:
        r = rng.randint
        p, q, u = rng.sample(LETTERS, 3)
        g, h = rng.choice(PAIRS)
        c1, k1, c2, d2, k2 = r(2, 6), r(1, 9), r(2, 6), r(2, 4), r(1, 5)
        a4, b4 = r(1, 6), r(1, 6)
        cases = [("%d(%s + %d)" % (c1, p, k1), ((p, r(1, 9)),),
                  lambda v: c1 * (v[p] + k1)),
                 ("%d(%d%s - %d)" % (c2, d2, q, k2), ((q, r(2, 6)),),
                  lambda v: c2 * (d2 * v[q] - k2)),
                 ("(%s + %s)²" % (g, h), ((g, r(1, 6)), (h, r(1, 6))),
                  lambda v: (v[g] + v[h]) ** 2),
                 ("(%s + %d)(%s - %d)" % (u, a4, u, b4), ((u, r(b4 + 1, 10)),),
                  lambda v: (v[u] + a4) * (v[u] - b4))]
    return [evaluate("evaluate.brackets", *c) for c in cases]


def fractions_in(rng):
    if rng is None:
        cases = [("(x + 4)/3", (("x", 8),), lambda v: (v["x"] + 4) / 3),
                 ("(a² + 1)/5", (("a", 3),), lambda v: (v["a"] ** 2 + 1) / 5),
                 ("12/(x - 2)", (("x", 5),), lambda v: 12 / (v["x"] - 2)),
                 ("30/(a + b)", (("a", 3), ("b", 2)),
                  lambda v: 30 / (v["a"] + v["b"]))]
    else:
        r = rng.randint
        p, q, s = rng.sample(LETTERS, 3)
        g, h = rng.choice(PAIRS)
        d1, k1 = r(2, 6), r(1, 9)
        x1 = d1 * r(2, 9) - k1
        need(x1 > 0)
        a2, k2 = r(2, 7), r(1, 9)
        divisors = [d for d in range(2, 10) if (a2 * a2 + k2) % d == 0]
        need(divisors)
        d2 = rng.choice(divisors)
        k3, step3 = r(1, 6), r(2, 6)
        n3 = step3 * r(2, 9)
        a4, b4 = r(1, 6), r(1, 6)
        n4 = (a4 + b4) * r(2, 8)
        cases = [("(%s + %d)/%d" % (p, k1, d1), ((p, x1),),
                  lambda v: (v[p] + k1) / F(d1)),
                 ("(%s² + %d)/%d" % (q, k2, d2), ((q, a2),),
                  lambda v: (v[q] ** 2 + k2) / F(d2)),
                 ("%d/(%s - %d)" % (n3, s, k3), ((s, step3 + k3),),
                  lambda v: F(n3) / (v[s] - k3)),
                 ("%d/(%s + %s)" % (n4, g, h), ((g, a4), (h, b4)),
                  lambda v: F(n4) / (v[g] + v[h]))]
    codes = ("evaluate.quotient",) * 2 + ("evaluate.denominator",) * 2
    return [evaluate(code, *c) for code, c in zip(codes, cases)]


def roots_three(rng):
    def root(value):
        top = int(value.numerator ** 0.5 + 0.5)
        need(top * top == value.numerator and value.denominator == 1)
        return F(top)

    if rng is None:
        cases = [("√(x + 7)", (("x", 9),), lambda v: root(v["x"] + 7)),
                 ("2√x + 1", (("x", 16),), lambda v: 2 * root(v["x"]) + 1),
                 ("ab + c", (("a", 3), ("b", 4), ("c", -5)),
                  lambda v: v["a"] * v["b"] + v["c"]),
                 ("a² - bc", (("a", 4), ("b", 2), ("c", 3)),
                  lambda v: v["a"] ** 2 - v["b"] * v["c"])]
    else:
        r = rng.randint
        p, q = rng.sample(LETTERS, 2)
        s1, k1 = r(3, 9), r(1, 15)
        x1 = s1 * s1 - k1
        need(x1 > 0)
        c2, k2, s2 = r(2, 5), r(1, 9), r(2, 9)
        cases = [("√(%s + %d)" % (p, k1), ((p, x1),),
                  lambda v: root(v[p] + k1)),
                 ("%d√%s + %d" % (c2, q, k2), ((q, s2 * s2),),
                  lambda v: c2 * root(v[q]) + k2),
                 ("ab + c", (("a", r(2, 6)), ("b", r(2, 6)), ("c", -r(2, 9))),
                  lambda v: v["a"] * v["b"] + v["c"]),
                 ("a² - bc", (("a", r(2, 7)), ("b", r(2, 5)), ("c", r(2, 5))),
                  lambda v: v["a"] ** 2 - v["b"] * v["c"])]
    codes = ("evaluate.root",) * 2 + ("evaluate.three_variables",) * 2
    return [evaluate(code, *c) for code, c in zip(codes, cases)]


def tables_mistakes(rng):
    if rng is None:
        c1, k1, k2 = 2, 1, 2
        c3, x3 = 2, 3
        x4 = -4
    else:
        r = rng.randint
        c1, k1, k2 = r(2, 4), r(1, 5), r(1, 5)
        c3, x3 = r(2, 5), r(2, 5)
        x4 = -r(2, 9)
    return [
        table("substitute.table", "%dx - %d" % (c1, k1), (-1, 0, 1, 2, 3),
              lambda v: c1 * v["x"] - k1),
        table("substitute.table", "x² - %d" % k2, (-2, -1, 0, 1, 2),
              lambda v: v["x"] ** 2 - k2),
        mistake("substitute.error", "%dx²" % c3, (("x", x3),),
                lambda v: c3 * v["x"] ** 2, (c3 * x3) ** 2,
                "Only x is squared: %dx² = %d × %d² = %d. The student worked "
                "out (%d × %d)² instead." % (c3, c3, x3, c3 * x3 * x3, c3, x3)),
        mistake("substitute.error", "x²", (("x", x4),),
                lambda v: v["x"] ** 2, -(x4 * x4),
                "A negative number squared is positive: (%d)² = %d."
                % (x4, x4 * x4)),
    ]


def comparison_case(rng, letter):
    """Two expressions at a whole-number value; either may be larger."""
    r = rng.randint
    kind = rng.choice(("square_multiple", "multiple_square", "cube_square",
                       "square_cube", "sum_product"))
    if kind == "square_multiple":
        c, x = r(2, 5), -r(2, 6)
        pair = ("%s²" % letter, "%d%s" % (c, letter))
        rules = (lambda v: v[letter] ** 2, lambda v: c * v[letter])
    elif kind == "multiple_square":
        c = r(3, 6)
        x = r(1, c - 1)
        pair = ("%d%s" % (c, letter), "%s²" % letter)
        rules = (lambda v: c * v[letter], lambda v: v[letter] ** 2)
    elif kind == "cube_square":
        x = -r(1, 4)
        pair = ("%s³" % letter, "%s²" % letter)
        rules = (lambda v: v[letter] ** 3, lambda v: v[letter] ** 2)
    elif kind == "square_cube":
        x = r(2, 4)
        pair = ("%s²" % letter, "%s³" % letter)
        rules = (lambda v: v[letter] ** 2, lambda v: v[letter] ** 3)
    else:
        c = r(2, 6)
        x = rng.choice([n for n in range(-4, 5) if n and n + c != c * n])
        pair = ("%s + %d" % (letter, c), "%d%s" % (c, letter))
        rules = (lambda v: v[letter] + c, lambda v: c * v[letter])
    return pair, ((letter, x),), rules


def fraction_case(rng, letter):
    """Powers and reciprocals of a fraction between 0 and 1."""
    raw = rng.choice(("1/2", "1/3", "1/4", "2/3", "3/4", "2/5"))
    kind = rng.choice(("square", "cube", "reciprocal"))
    if kind == "square":
        pair = ("%s²" % letter, letter)
        rules = (lambda v: v[letter] ** 2, lambda v: v[letter])
    elif kind == "cube":
        pair = (letter, "%s³" % letter)
        rules = (lambda v: v[letter], lambda v: v[letter] ** 3)
    else:
        pair = ("1/%s" % letter, letter)
        rules = (lambda v: 1 / v[letter], lambda v: v[letter])
    return pair, ((letter, raw),), rules


def formulas_comparisons(rng):
    if rng is None:
        first = (("u", "12.5"), ("a", "9.8"), ("t", "2.4"))
        second = (("l", "4.35"), ("w", "2.8"))
        third = (("x²", "3x"), (("x", -3),),
                 (lambda v: v["x"] ** 2, lambda v: 3 * v["x"]))
        fourth = (("a²", "a"), (("a", "1/2"),),
                  (lambda v: v["a"] ** 2, lambda v: v["a"]))
    else:
        r = rng.randint
        first = (("u", show(F(r(10, 200), 10))),
                 ("a", rng.choice(("9.8", "2.5", "1.5", "0.5"))),
                 ("t", show(F(r(10, 60), 10))))
        second = (("l", show(F(r(100, 999), 100))),
                  ("w", show(F(r(10, 99), 10))))
        third = comparison_case(rng, rng.choice(LETTERS))
        fourth = fraction_case(rng, rng.choice(LETTERS))
    return [
        formula("evaluate.formula_decimal", "v = u + at", first,
                lambda v: v["u"] + v["a"] * v["t"]),
        formula("evaluate.formula_decimal", "P = 2(l + w)", second,
                lambda v: 2 * (v["l"] + v["w"])),
        compare("evaluate.compare", *third),
        compare("evaluate.compare", *fourth),
    ]


def mixed(rng):
    if rng is None:
        c1, d1, x1 = 2, 5, -3
        c2, k2, x2 = 2, 4, 1
        c3, k3, x3 = 3, 1, -3
        x4 = -2
    else:
        r = rng.randint
        c1, d1, x1 = r(2, 4), r(2, 6), -r(2, 5)
        c2, k2, x2 = r(2, 5), r(2, 7), r(-3, 3)
        c3 = rng.choice((1, 3, 5))
        x3 = -r(1, 7)
        k3 = rng.choice([k for k in range(1, 10) if (c3 * x3 + k) % 2 == 0])
        x4 = -r(2, 4)
    return [
        evaluate("evaluate.negative_square", "%dx² - %dx" % (c1, d1),
                 (("x", x1),), lambda v: c1 * v["x"] ** 2 - d1 * v["x"]),
        evaluate("evaluate.brackets", "-%d(x - %d)" % (c2, k2), (("x", x2),),
                 lambda v: -c2 * (v["x"] - k2)),
        evaluate("evaluate.quotient", "(%dx + %d)/2" % (c3, k3)
                 if c3 != 1 else "(x + %d)/2" % k3, (("x", x3),),
                 lambda v: (c3 * v["x"] + k3) / F(2)),
        compare("evaluate.compare", *(
            (("x³", "x²"), (("x", x4),),
             (lambda v: v["x"] ** 3, lambda v: v["x"] ** 2))
            if rng is None else comparison_case(rng, rng.choice(LETTERS)))),
    ]


# ---- Public teaching stages ---------------------------------------------

BUILDERS = (
    one_term,
    linear,
    two_letters,
    negatives,
    decimals_fractions,
    squares,
    brackets,
    fractions_in,
    roots_three,
    tables_mistakes,
    formulas_comparisons,
    mixed,
)


signature = ladder_kit.signature


def sections(seed):
    if len(BUILDERS) != len(plan.STAGES):
        raise ValueError("Substitution builders and plan disagree")
    yield from ladder_kit.vary(
        "substitution", BUILDERS, plan.STAGES, seed, plan.expected_form,
        retry=(ValueError, ZeroDivisionError))