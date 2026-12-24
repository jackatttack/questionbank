"""The quadratic formula v1: all 16 stages (blocks A-E).

Role: generate · Part of: questionbank/quadratics · Pure

Built to docs/QUADRATICS_FORMULA.txt. Every builder takes rng: None
returns the authored Set A; a Random gives a fresh set that keeps each
position's teaching purpose. An equation ax² + bx + c = 0 is the rule
(a, b, c). quadratic_model writes the formula, the calculator lines and
the exact answers, and says what each notation means.

Equations that several stages return to come from linked(seed):
    pair      stage 4 Q1-Q2 and stage 7 Q1-Q2 (one sign of b changed),
              then the entry mistakes in stages 9 and 15
    main      stage 4 Q3 and stage 5, then with b changed in 8 and 9
    shared    the family's equation that integer brackets cannot solve
    two, four the factorised quadratics from Factorising 19 and 20

Public figures, printed across the page above the questions:
    formula_card      the formula on its own
    formula_example   the complete worked example before stage 1
Key only: graph_task, the approved graph.
"""

from functools import partial
from math import gcd, isqrt
from random import Random

from . import ladder_kit
from . import quadratic_model as model
from . import quadratic_search as search
from . import quadratics_factorising as factorising
from . import quadratics_formula_plan as plan
from .expanding_questions import maths, words
from .expansion import linear, polynomial, terms
from .quadratics_factorising import chosen, need, two
from .quadratics_graphs import curve, task


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION


# ---- Settings (editable) ---------------------------------------------

LARGEST_DISCRIMINANT = 160
FORMULA_CARD = {"kind": "formula_card", "above": True}
SET_A_LINK = {"pair": (1, 5, 2), "main": (2, -3, -4)}


# ---- Small shared pieces ---------------------------------------------

def question(code, prompt, result, steps=(), figure=None, worked=None):
    lines = list(prompt)
    item = {
        "form": plan.form_id(code),
        "version": VERSION,
        "expression": lines[-1],
        "prompt": lines,
        "result": str(result),
        "teaching_steps": list(steps),
    }
    if figure is not None:
        item["figure"] = figure
    if worked is not None:
        item["explanation_figure"] = worked
    return item


def equation(rule):
    return polynomial(*rule) + " = 0"


def opposite(rule):
    """The same equation with the sign of b changed."""
    a, b, c = rule
    return a, -b, c


def negated(rule):
    return tuple(-n for n in rule)


def letters(rule):
    return "a = %d, b = %d and c = %d" % tuple(rule)


def expanded(product):
    return search.expand(product)


def formula_steps(rule):
    return [maths(model.substituted(rule))] + [
        maths(line) for line in model.formula_lines(rule)]


def solved(code, ask, shown, rule, before=()):
    """Two irrational solutions, to two decimal places."""
    return question(code, [ask, shown], model.decimal_text(rule),
                    list(before) + formula_steps(rule))


def rational_steps(rule):
    """The formula when the number under the root is a square number."""
    a, b, c = rule
    root = isqrt(model.discriminant(rule))
    return [maths(model.substituted(rule)),
            maths("x = (%d ± sqrt(%d))/%d" % (-b, root * root, 2 * a)),
            maths("x = (%d ± %d)/%d" % (-b, root, 2 * a))]


def largest_first(product):
    """The + version of the formula gives the larger solution."""
    return model.solution_text(sorted(model.roots(product), reverse=True))


def discriminant_line(rule):
    a, b, c = rule

    def put(n):
        return "(%d)" % n if n < 0 else str(n)

    return "%s² - 4 × %s × %s = %d" % (put(b), put(a), put(c),
                                       model.discriminant(rule))


def solution_graph(rule):
    """The key's graph, with its real roots or its turning point marked."""
    found = [model.plain(round(x, 6)) if x == round(x) else x
             for x in model.crossings(rule)]
    h, k = model.turning_point(rule)
    marks = [[x, 0] for x in found] or [[model.plain(h), model.plain(k)]]
    return task(curve(rule, points=marks))


# ---- Drawing equations with a known kind of solution -----------------

def make_surd(leads, middles, constants, even=False):
    """A rule with two irrational solutions that round clearly."""
    def make(r):
        rule = r.choice(leads), r.choice(middles), r.choice(constants)
        a, b, c = rule
        square = model.discriminant(rule)
        need(gcd(gcd(a, b), c) == 1 and (b % 2 == 0 or not even))
        need(0 < square <= LARGEST_DISCRIMINANT
             and isqrt(square) ** 2 != square)
        need(model.clear_rounding(rule))
        return rule
    return make


def spread(low, high, sign=1):
    return [sign * n for n in range(low, high + 1)]


def make_pair(r):
    """Both signs of b must round clearly; one is the other's mirror."""
    return make_surd((1,), spread(3, 9), spread(1, 9))(r)


def make_main(r):
    return make_surd((2, 3), spread(3, 7, -1), spread(1, 5, -1))(r)


def linked(seed):
    """Everything a later stage returns to, drawn once per seed."""
    constant, middle = search.shared_case(seed)
    family = factorising.linked(seed)
    link = {"shared": (1, middle, constant),
            "two": family["two"], "four": family["four"]}
    if seed == 0:
        link.update(SET_A_LINK)
    else:
        rng = Random("quadratics.formula.linked.%d" % seed)
        link["pair"] = chosen(rng, None, make_pair)
        link["main"] = chosen(rng, None, make_main)
    return link


def worked_example(rule):
    """The complete method on the equation that brackets could not solve."""
    values = model.decimals(rule)
    return {
        "kind": "formula_example", "above": True,
        "coefficients": list(rule),
        "equation": equation(rule),
        "entries": [model.entry(rule, sign, True) for sign in "+-"],
        "values": ["x ≈ " + model.rounded(v, 9) for v in values],
        "rounded": model.decimal_text(rule),
        "exact": model.formula_lines(rule)[-1],
        "estimates": " and ".join("x ≈ " + model.rounded(v, 1)
                                  for v in reversed(values)),
    }


# ---- Block A: substitution and calculator entry ----------------------

def s01_coefficients(rng, link):
    rules = chosen(rng, ((2, 5, 7), (3, -4, 8), (1, -7, -3), (-1, 1, -6)),
                   lambda r: ((r.randint(2, 6), r.randint(2, 9), r.randint(2, 9)),
                              (r.randint(2, 6), -r.randint(2, 9), r.randint(2, 9)),
                              (1, -r.randint(2, 9), -r.randint(2, 9)),
                              (-1, r.choice((1, -1)),
                               r.choice((1, -1)) * r.randint(2, 9))))
    rows = [question("coefficients", ["Write down a, b and c.", equation(rule)],
                     letters(rule)) for rule in rules]
    rows[0]["figure"] = worked_example(link["shared"])
    rows[2]["teaching_steps"] = [words("x² means 1x², so a = 1.")]
    rows[3]["teaching_steps"] = [
        words("-x² means -1x², and %s means %dx."
              % (terms([(rules[3][1], "x")]), rules[3][1]))]
    return rows


def s02_missing(rng):
    a, c = chosen(rng, (5, 12), lambda r: (r.randint(2, 9), r.randint(2, 15)))
    d, e = chosen(rng, (3, 7), lambda r: (r.randint(2, 9), r.randint(2, 9)))
    f, g, h = chosen(rng, (2, 4, 8), lambda r: tuple(r.sample(range(2, 10), 3)))
    k = chosen(rng, 7, lambda r: r.randint(2, 15))
    ask, code = "Write down a, b and c.", "coefficients"
    return [
        question(code, [ask, "%dx² - %d = 0" % (a, c)], letters((a, 0, -c)),
                 [words("There is no x term, so b = 0.")]),
        question(code, [ask, "%dx² + %dx = 0" % (d, e)], letters((d, e, 0)),
                 [words("There is no number term, so c = 0.")]),
        question(code, [ask, "%d - %dx + %dx² = 0" % (h, g, f)], letters((f, -g, h)),
                 [maths(equation((f, -g, h)))]),
        question("coefficient_error",
                 ["A student looks at %d - x² = 0. They write a = %d, b = -1 and c = 0."
                  % (k, k), "Explain the mistake and write the correct values."],
                 "a goes with x², whatever order the terms are in. The correct values "
                 "are a = -1, b = 0 and c = %d." % k,
                 [maths("-x² + 0x + %d = 0" % k)]),
    ]


def s03_calculator(rng):
    m, n, b, d = chosen(rng, (3, 5, 7, 4),
                        lambda r: tuple(r.sample(range(2, 13), 4)))
    return [
        question("calculator", ["Work out both of these. Write down both answers.",
                                "-%d² and (-%d)²" % (m, m)],
                 "%d and %d" % (-m * m, m * m)),
        question("calculator", ["Work out -%d² and (-%d)². Explain why the answers are "
                                "different." % (n, n)],
                 "%d and %d. Without brackets, only the %d is squared."
                 % (-n * n, n * n, n),
                 [words("With brackets, the whole of -%d is squared." % n),
                  maths("(-%d) × (-%d) = %d" % (n, n, n * n))]),
        question("calculator", ["If b = -%d, work out -b and b²." % b],
                 "-b = %d and b² = %d" % (b, b * b),
                 [maths("-(-%d) = %d" % (b, b)), maths("(-%d)² = %d" % (b, b * b))]),
        question("calculator_error",
                 ["A student wants to find b² when b = -%d. They type -%d² and get %d."
                  % (d, d, -d * d), "Has the calculator made a mistake? Explain."],
                 "No. The student typed a different calculation. They needed (-%d)² = %d."
                 % (d, d * d)),
    ]


def s04_substitute(rng, link):
    last = chosen(rng, (3, 1, -7), make_surd((3, 4, 5), (1, 2, 3), spread(2, 7, -1)))
    rules = (link["pair"], opposite(link["pair"]), link["main"], last)
    rows = [question("substitute", ["Substitute into the formula. Do not work it out.",
                                    equation(rule)], model.substituted(rule),
                     [words(letters(rule))]) for rule in rules]
    rows[0]["figure"] = dict(FORMULA_CARD)
    return rows


def s05_two_answers(rng, link):
    rule = link["main"]
    shown = equation(rule)
    more, less = [model.rounded(v) for v in model.decimals(rule)]
    return [
        question("entry", ["Write the calculation that uses the plus sign, as you would "
                           "type it into a calculator.", shown],
                 model.entry(rule, "+", True), [words(letters(rule))]),
        question("branch", ["Type in the calculation with the plus sign. Give the answer "
                            "to two decimal places.", shown],
                 "x ≈ " + more, [maths(model.entry(rule, "+", True))]),
        question("branch", ["Change the plus sign to a minus sign. Find the other "
                            "solution to two decimal places.", shown],
                 "x ≈ " + less,
                 [maths(model.entry(rule, "-", True)),
                  words("Only the sign in front of the square root changes.")]),
        question("explain_branch", ["Explain what the ± symbol tells you to do."],
                 "Do the calculation twice. Add the square root the first time and "
                 "subtract it the second time.",
                 [words("Together, the two answers are"),
                  maths(model.formula_lines(rule)[-1])]),
    ]


# ---- Block B: using the complete formula -----------------------------

def s06_familiar(rng, link):
    a, b = chosen(rng, (2, 3), two(1, 7))
    c, d = chosen(rng, (3, 4), two(1, 8))
    ask = "Solve with the quadratic formula."
    rows = []
    for product in ((1, -a, 1, -b), (1, c, 1, d), link["two"]):
        rule = expanded(product)
        rows.append(question("agree", [ask, equation(rule)], largest_first(product),
                             rational_steps(rule)
                             + [words("Check:"),
                                maths(search.bracket_text(product) + " = 0")]))
    product = link["four"]
    rule = expanded(product)
    rows.append(question(
        "agree_both", ["Solve this by factorising. Then solve it with the quadratic "
                       "formula.", equation(rule)],
        "%s. Both methods agree." % largest_first(product),
        [maths(search.bracket_text(product) + " = 0")] + rational_steps(rule)))
    return rows


TWO_PLACES = "Solve. Give your answers to two decimal places."


def s07_not_integers(rng, link):
    third = chosen(rng, (1, 4, -1), make_surd((1,), (2, 4, 6, 8), spread(1, 9, -1)))
    fourth = chosen(rng, (1, -6, 2), make_surd((1,), (-4, -6, -8, -10), spread(1, 9)))
    return [solved("decimals", TWO_PLACES, equation(rule), rule)
            for rule in (link["pair"], opposite(link["pair"]), third, fourth)]


def s08_non_monic(rng, link):
    second = chosen(rng, (3, -4, -2), make_surd((3, 4), (-2, -4, -5), spread(1, 5, -1)))
    third = chosen(rng, (5, 2, -6), make_surd((4, 5, 6), (1, 2, 3, 4), spread(1, 7, -1)))
    fourth = chosen(rng, (4, -7, 1), make_surd((3, 4, 5), spread(5, 9, -1), (1, 2, 3)))
    return [solved("decimals_general", TWO_PLACES, equation(rule), rule)
            for rule in (opposite(link["main"]), second, third, fourth)]


def s09_entries(rng, link):
    first = opposite(link["pair"])
    second = chosen(rng, (3, 2, -7), make_surd((3, 4, 5), (1, 2, 3, 5),
                                               spread(1, 7, -1)))
    third = chosen(rng, (2, -7, 4), make_surd((2, 3), spread(5, 9, -1), (1, 2, 3, 4)))
    fourth = opposite(link["main"])
    a, b, c = first
    k, m, n = second
    p, q, s = third
    top = -b * b - 4 * a * c
    more, less = [model.rounded(v) for v in model.decimals(fourth)]
    typed = "To solve %s, a student types this."
    code = "entry_error"
    return [
        question(code, [typed % equation(first),
                        "(%d + sqrt(%d² - 4×%d×%d)) ÷ (2×%d)" % (-b, b, a, c, a),
                        "What is wrong? Write the correct entry."],
                 "It should have (%d)², with brackets. The number under the root should "
                 "be %d." % (b, model.discriminant(first)),
                 [maths(model.entry(first, "+")),
                  words("As typed, the number under the root is %d." % top)]),
        question(code, [typed % equation(second),
                        "(%d + sqrt(%d² - 4×%d×(%d))) ÷ 2 × %d" % (-m, m, k, n, k),
                        "What is wrong? Write the correct entry."],
                 "The whole of 2 × %d must be in brackets. As typed, the calculator "
                 "divides by 2 and then multiplies by %d." % (k, k),
                 [maths(model.entry(second, "+"))]),
        question(code, [typed % equation(third),
                        "(%d + sqrt((%d)² - 4×%d×%d)) ÷ (2×%d)" % (q, q, p, s, p),
                        "Which sign is wrong? Explain."],
                 "The sign of the first number. b = %d, so -b = %d." % (q, -q),
                 [maths(model.entry(third, "+"))]),
        question("incomplete",
                 ["To solve %s, Priya types this and gets %s." % (equation(fourth), more),
                  model.entry(fourth, "+"),
                  "Is her calculation correct? Has she finished solving the equation?"],
                 "Her calculation is correct, but she has not finished. The other "
                 "solution is x ≈ %s." % less,
                 [maths(model.entry(fourth, "-"))]),
    ]


# ---- Block C: rearranging and choosing -------------------------------

def s10_one_side(rng):
    first = chosen(rng, (1, 5, -3), make_surd((1,), spread(2, 9), spread(2, 9, -1)))
    third = chosen(rng, (2, -7, -3), make_surd((2, 3), spread(3, 9, -1),
                                               spread(1, 6, -1)))
    fourth = chosen(rng, (4, -9, 3), make_surd((3, 4, 5), spread(7, 11, -1),
                                               (1, 2, 3, 4)))
    shown = "%s = %d" % (polynomial(first[0], first[1], 0), -first[2])
    return [
        question("standard", ["Rearrange so that one side is zero. Then write down a, b "
                              "and c.", shown],
                 letters(first), [maths(equation(first))]),
        solved("rearranged", "Use your rearrangement to solve this. Give your answers to "
               "two decimal places.", shown, first, [maths(equation(first))]),
        solved("rearranged", TWO_PLACES, "%dx² = %s"
               % (third[0], linear(-third[1], -third[2])), third,
               [maths(equation(third))]),
        solved("rearranged", TWO_PLACES, "%dx² + %d = %dx"
               % (fourth[0], fourth[2], -fourth[1]), fourth, [maths(equation(fourth))]),
    ]


def s11_negative(rng):
    first = chosen(rng, (2, -5, -4), make_surd((2, 3), spread(3, 8, -1),
                                               spread(1, 6, -1)))
    last = chosen(rng, (1, -4, -3), make_surd((1,), spread(2, 8, -1), spread(1, 8, -1)))
    shown = equation(negated(first))
    return [
        question("standard", ["Write down a, b and c.", shown], letters(negated(first))),
        question("standard", ["Multiply every term by -1. Then write down the new values "
                              "of a, b and c.", shown],
                 letters(first), [maths(equation(first))]),
        question("negative", ["Solve, using either version of the equation. Give your "
                              "answers to two decimal places.", shown],
                 model.decimal_text(first), formula_steps(first)),
        question("equivalent",
                 ["Two students solve %s. One uses %s. The other uses %s."
                  % (equation(negated(last)), letters(negated(last)), letters(last)),
                  "Can both be correct? Explain, then solve the equation to two decimal "
                  "places."],
                 "Yes. Multiplying every term by -1 keeps the solutions the same. %s."
                 % model.decimal_text(last),
                 formula_steps(last)
                 + [words("The two solutions may come out in the other order.")]),
    ]


def make_ready_brackets(r):
    a, b, d = r.choice((2, 3, 5)), r.randint(1, 9), r.randint(1, 9)
    need(gcd(a, b) == 1)
    return 1, -d, a, b


def s12_tools(rng):
    n = chosen(rng, 7, lambda r: r.randint(4, 12))
    brackets = chosen(rng, (1, -4, 3, 5), make_ready_brackets)
    c, d = chosen(rng, (3, 5), two(1, 9))
    last = chosen(rng, (3, 7, -2), make_surd((2, 3, 5), spread(3, 8), spread(1, 5, -1)))
    monic = (1, c, 1, d)
    ask, code = "Solve. Say which method you chose, and why.", "choose"
    first, second = model.zero_equations(brackets)
    return [
        question(code, [ask, "x² = %d" % (n * n)],
                 "Take square roots. %s." % model.solution_text((n, -n)),
                 [words("The square is already on its own.")]),
        question(code, [ask, "%s = 0" % search.bracket_text(brackets)],
                 "Make each bracket zero. %s."
                 % model.solution_text(model.roots(brackets)),
                 [words("%s or %s" % (first, second))]),
        question(code, [ask, equation(expanded(monic))],
                 "Factorise. %s." % model.solution_text(model.roots(monic)),
                 [maths("%s = 0" % search.bracket_text(monic))]),
        question(code, [ask.replace("Solve.", "Solve to two decimal places."),
                        equation(last)],
                 "Use the formula. %s." % model.decimal_text(last),
                 [words("No integer brackets work.")] + formula_steps(last)),
    ]


# ---- Block D: exact answers and interpretation -----------------------

def make_exact(leads, middles, constants, bottom):
    """The surd must simplify and leave this denominator."""
    draw = make_surd(leads, middles, constants, even=True)

    def make(r):
        rule = draw(r)
        square = model.discriminant(rule)
        share = gcd(gcd(rule[1], model.surd(square)[0]), 2 * rule[0])
        need(2 * rule[0] // share == bottom)
        return rule
    return make


def make_halving(r):
    """(6 ± sqrt(20))/2, where halving 20 is the tempting mistake."""
    half, inside = r.randint(2, 7), r.choice((3, 5, 7, 11, 13))
    return half, inside


def s13_exact(rng):
    first = chosen(rng, (1, -4, 1), make_exact((1,), (-4, -6, -8), spread(1, 9), 1))
    second = chosen(rng, (1, 6, 2), make_exact((1,), (4, 6, 8, 10), spread(1, 9), 1))
    third = chosen(rng, (2, -4, -3), make_exact((2,), (-4, -8, 4, 8),
                                                (-1, -3, -5, 1, 3), 2))
    half, inside = chosen(rng, (3, 5), make_halving)
    top, square = 2 * half, 4 * inside
    rows = [question("exact", ["Solve. Give exact answers.", equation(rule)],
                     model.formula_lines(rule)[-1], formula_steps(rule)[:-1])
            for rule in (first, second, third)]
    rows.append(question(
        "exact_error",
        ["A student simplifies", "(%d ± sqrt(%d))/2" % (top, square),
         "and writes %d ± sqrt(%d). Explain the mistake and simplify it correctly."
         % (half, 2 * inside)],
        "They halved the number inside the root. The correct answer is %d ± sqrt(%d)."
        % (half, inside),
        [maths("sqrt(%d) = 2sqrt(%d)" % (square, inside)),
         maths("(%d ± 2sqrt(%d))/2 = %d ± sqrt(%d)" % (top, inside, half, inside))]))
    return rows


def make_constants(r):
    """h and two constants either side of h². The first gives whole roots."""
    h = r.randint(2, 5)
    return h, h * h - r.randint(1, h - 1) ** 2, h * h + r.randint(1, 5)


COUNTS = ("No real solutions.", "One real solution.", "Two different real solutions.")


def s14_inside_root(rng):
    h, low, high = chosen(rng, (3, 5, 12), make_constants)
    rows = []
    for c in (low, h * h, high):
        rule = (1, -2 * h, c)
        square = model.discriminant(rule)
        count = COUNTS[1 if not square else 2 if square > 0 else 0]
        rows.append(question(
            "discriminant", ["Work out b² - 4ac. How many different real solutions does "
                             "the equation have?", equation(rule)],
            "b² - 4ac = %d. %s" % (square, count),
            [maths(discriminant_line(rule))], worked=solution_graph(rule)))
    rows[0]["figure"] = dict(FORMULA_CARD)
    rows.append(question(
        "explain_discriminant",
        ["b² - 4ac is called the discriminant.",
         "Explain why ± gives only one answer when the discriminant is 0."],
        "Adding 0 and subtracting 0 give the same answer.",
        [maths("sqrt(0) = 0")]))
    return rows


def make_no_roots(r):
    b = r.randint(1, 6)
    c = r.randint(b * b // 4 + 1, b * b // 4 + 5)
    return 1, b, c


def make_repeated(r):
    k, n = r.choice((2, 3)), r.randint(1, 7)
    need(gcd(k, n) == 1)
    return k, -n


def s15_telling(rng, link):
    first = chosen(rng, (1, 2, 5), make_no_roots)
    second = opposite(link["pair"])
    k, n = chosen(rng, (2, -3), make_repeated)
    third = expanded((k, n, k, n))
    shared = link["shared"]
    square = model.discriminant(shared)
    return [
        question("interpret",
                 ["A student tries to solve %s. Their calculator shows an error."
                  % equation(first), "Work out the discriminant and explain the error."],
                 "The discriminant is %d. A negative number has no real square root, so "
                 "there are no real solutions." % model.discriminant(first),
                 [maths(discriminant_line(first))]),
        question("interpret",
                 ["A student tries to solve %s. They type %d² for b², and their "
                  "calculator shows an error." % (equation(second), second[1]),
                  "Does this equation have real solutions? Explain."],
                 "Yes, two. The discriminant is really %d. The error came from the "
                 "missing brackets." % model.discriminant(second),
                 [maths(discriminant_line(second))]),
        question("discriminant", ["Without solving, decide how many different real "
                                  "solutions this equation has.", equation(third)],
                 "One real solution, because the discriminant is 0.",
                 [maths(discriminant_line(third))]),
        question("interpret",
                 ["A student says that a positive discriminant means the equation can be "
                  "factorised with integers.", "Use %s to test this." % equation(shared)],
                 "The student is wrong. The discriminant is %d, so there are two real "
                 "solutions, but %d is not a square number." % (square, square),
                 [maths(discriminant_line(shared)),
                  words("The solutions are irrational, so no integer brackets work.")]),
    ]


# ---- Block E: independent review -------------------------------------

def make_above_axis(r):
    """y = a(x - h)² + k, expanded, with k above zero."""
    return model.from_turn(r.choice((2, 3, 4)), r.choice((-2, -1, 1, 2)), r.randint(1, 4))


def s16_review(rng):
    k, n = chosen(rng, (5, 4), lambda r: (r.randint(2, 7), r.randint(2, 9)))
    second = chosen(rng, (2, 5, -6), make_surd((2, 3), spread(3, 8), spread(1, 8, -1)))
    third = chosen(rng, (1, -8, 11), make_exact((1,), (-6, -8, -10), spread(3, 14), 1))
    last = chosen(rng, (3, -6, 4), make_above_axis)
    return [
        question("choose", ["Solve", "%dx² - %dx = 0" % (k, k * n)],
                 model.solution_text((0, n)), [maths("%dx(x - %d) = 0" % (k, n))]),
        solved("rearranged", TWO_PLACES, "%s = %d"
               % (polynomial(second[0], second[1], 0), -second[2]), second,
               [maths(equation(second))]),
        question("exact", ["Solve. Give exact answers.", equation(third)],
                 model.formula_lines(third)[-1], formula_steps(third)[:-1]),
        question("interpret",
                 ["A student sketches y = %s. Their graph crosses the x-axis twice."
                  % polynomial(*last),
                  "Without drawing the graph, decide whether the sketch can be correct."],
                 "It cannot be correct. The discriminant is %d, so there are no real "
                 "roots." % model.discriminant(last),
                 [maths(discriminant_line(last))], worked=solution_graph(last)),
    ]


# ---- Public teaching stages ------------------------------------------

BUILDERS = (
    s01_coefficients, s02_missing, s03_calculator, s04_substitute, s05_two_answers,
    s06_familiar, s07_not_integers, s08_non_monic, s09_entries,
    s10_one_side, s11_negative, s12_tools,
    s13_exact, s14_inside_root, s15_telling, s16_review,
)

# Builders that take the per-seed linked examples.
LINKED = (s01_coefficients, s04_substitute, s05_two_answers, s06_familiar,
          s07_not_integers, s08_non_monic, s09_entries, s15_telling)

signature = ladder_kit.signature


def sections(seed):
    link = linked(seed)
    builders = [partial(b, link=link) if b in LINKED else b for b in BUILDERS]
    yield from ladder_kit.vary(
        "quadratics.formula", builders, plan.STAGES, seed, plan.expected_form)
