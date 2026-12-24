"""Solving quadratic equations v1: all 24 stages (blocks A-F).

Role: generate · Part of: questionbank/quadratics · Pure

Built to docs/QUADRATICS_SOLVING.txt. Every builder takes rng: None
returns the authored Set A; a Random gives a fresh set that keeps each
position's teaching purpose. Equations are built backwards from their
solutions.

linked(seed) holds what several stages return to. Stage 18 reuses the
quadratics from Factorising stages 19, 20 and 24, and stage 24 uses the
family's shared example, so both ladders match for the same seed.

Public figures:
    zero_product    a product equal to zero and a column of working for
                    each factor (None is a blank for the student)
    rectangle_area  the stage 22 rectangle, used by three questions
Key only:
    lost_root       factorising against dividing by x
"""

from functools import partial
from math import gcd
from random import Random

from . import ladder_kit
from . import quadratic_model as model
from . import quadratic_search as search
from . import quadratics_factorising as factorising
from . import quadratics_solving_plan as plan
from .expanding_questions import maths, words
from .expansion import linear, polynomial, terms
from .factors_model import factor_pairs
from .quadratics_factorising import chosen, joined, need, two


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION


# ---- Settings (editable) ---------------------------------------------

SET_A_LINK = {
    "split": ((1, -3, 1, -8), (1, 4, 1, 9), (1, -5, 1, 2)),   # stages 9 and 10
}


# ---- Small shared pieces ---------------------------------------------

def question(code, prompt, result, steps, figure=None, worked=None):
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


def factored(product):
    """The brackets, with a lone x written without a bracket."""
    a, b, c, d = product
    if (a, b) == (1, 0):
        return "x(%s)" % linear(c, d)
    return search.bracket_text(product)


def branch_steps(product, reason=False):
    """The complete zero-product argument, from brackets to solutions."""
    steps = [maths("%s = 0" % factored(product))]
    if reason:
        steps.append(words("At least one factor must be zero."))
    found = model.roots(product)
    equations = model.zero_equations(product)
    if len(found) == 1:
        steps.append(maths(equations[0]))
    else:
        steps.append(words(" or ".join(equations)))
    return steps


def solve(code, equation, product, steps=None, ask="Solve", **figures):
    """An equation whose solutions come from the brackets in product."""
    return question(code, [ask, equation],
                    model.solution_text(model.roots(product)),
                    branch_steps(product) if steps is None else steps, **figures)


def equals_zero(product):
    return search.quadratic_text(product) + " = 0"


def branches(product, solved=False, blank=False):
    """The figure for one product and the two equations it splits into."""
    columns = [[equation] for equation in model.zero_equations(product)]
    if solved:
        for column, value in zip(columns, model.roots(product)):
            column.append("x = " + model.exact(value))
    if blank:
        columns = [[None], [None]]
    return {"kind": "zero_product", "product": "%s = 0" % factored(product),
            "columns": columns}


def square_steps(a, b, size):
    """(ax + b)² = size², one linear equation for each sign."""
    inside = linear(a, b)
    if not size:
        return [maths("%s = 0" % inside)]
    return [words("%s = %d or %s = %d" % (inside, size, inside, -size))]


def square_roots(a, b, size):
    """Solutions of (ax + b)² = size², positive root first."""
    found = [model.root(a, b - size)]
    if size:
        found.append(model.root(a, b + size))
    return found


def squared(a, b, right):
    return "(%s)² = %d" % (linear(a, b), right)


# ---- Examples shared between stages ----------------------------------

def make_split(r):
    a, b = two(2, 12)(r)
    c, d = two(2, 12)(r)
    e, f = r.sample(range(2, 12), 2)
    return ((1, -a, 1, -b), (1, c, 1, d), (1, -e, 1, f))


def linked(seed):
    """Everything a later stage returns to, drawn once per seed."""
    constant, middle = search.shared_case(seed)
    family = factorising.linked(seed)
    link = {"constant": constant, "middle": middle, "two": family["two"],
            "signed": family["signed"], "four": family["four"]}
    if seed == 0:
        link.update(SET_A_LINK)
    else:
        link["split"] = make_split(Random("quadratics.solving.linked.%d" % seed))
    return link


# ---- Block A: squaring and reversing ---------------------------------

def s01_same_output(rng):
    a, b, c = chosen(rng, (5, 8, 7), lambda r: tuple(r.sample(range(2, 13), 3)))
    code = "squares"
    rows = [question(code, ["Work out %d² and (-%d)²." % (n, n)],
                     "%d and %d" % (n * n, n * n),
                     [maths("%d × %d = %d" % (n, n, n * n)),
                      maths("(-%d) × (-%d) = %d" % (n, n, n * n))])
            for n in (a, b)]
    rows.append(question(code, ["Find two different numbers whose square is %d."
                                % (c * c)],
                         "%d and -%d" % (c, c),
                         [words("Two different inputs give the same output.")]))
    rows.append(question("explain_square",
                         ["Can you find two different numbers whose square is 0? "
                          "Explain."],
                         "No. Only 0 has a square of 0.",
                         [words("The square of any other number is positive.")]))
    return rows


def s02_square(rng):
    a, b, c, d = chosen(rng, (4, 9, 1, 6),
                        lambda r: tuple(r.sample(range(1, 13), 4)))
    rows = [question("square", ["Solve", "x² = %d" % (n * n)],
                     model.solution_text((n, -n)),
                     [words("Both can be written together:"), maths("x = ±%d" % n)])
            for n in (a, b, c)]
    rows.append(question(
        "explain_square",
        ["Mia solves x² = %d and writes x = %d." % (d * d, d),
         "Is her answer complete? Explain."],
        "No. x = -%d is also a solution, because (-%d)² = %d." % (d, d, d * d),
        [words("The square root symbol means only the root that is not negative."),
         maths("sqrt(%d) = %d" % (d * d, d)),
         words("The equation still has two solutions.")]))
    return rows


def s03_isolate(rng):
    a, p = chosen(rng, (5, 5), lambda r: (r.randint(1, 12), r.randint(2, 10)))
    b, q = chosen(rng, (7, 7), lambda r: (r.randint(1, 12), r.randint(2, 10)))
    k, s = chosen(rng, (3, 6), lambda r: (r.randint(2, 6), r.randint(2, 8)))
    m, c, t = chosen(rng, (2, 3, 4), lambda r: (
        r.randint(2, 5), r.randint(1, 12), r.randint(2, 7)))
    need(len({p, q, s, t}) == 4)

    def row(equation, lines, n):
        return question("isolate", ["Solve", equation], model.solution_text((n, -n)),
                        [maths(line) for line in lines] + [maths("x = ±%d" % n)])

    return [
        row("x² + %d = %d" % (a, p * p + a), ["x² = %d" % (p * p)], p),
        row("x² - %d = %d" % (b, q * q - b), ["x² = %d" % (q * q)], q),
        row("%dx² = %d" % (k, k * s * s), ["x² = %d" % (s * s)], s),
        row("%dx² + %d = %d" % (m, c, m * t * t + c),
            ["%dx² = %d" % (m, m * t * t), "x² = %d" % (t * t)], t),
    ]


def s04_whole_bracket(rng):
    a, p = chosen(rng, (3, 4), lambda r: (r.randint(1, 9), r.randint(2, 9)))
    b, q = chosen(rng, (2, 5), lambda r: (r.randint(1, 9), r.randint(2, 9)))
    c = chosen(rng, 6, lambda r: r.randint(2, 12))
    need(p != q and a != p and b != q)
    first, code = squared(1, -a, p * p), "bracket_square"
    return [
        question(code, ["Look at %s." % first,
                        "What two values could the bracket have?"],
                 "%d or -%d" % (p, p),
                 [words("Both %d and -%d have a square of %d." % (p, p, p * p))]),
        question(code, ["Use those two values to solve", first],
                 model.solution_text(square_roots(1, -a, p)), square_steps(1, -a, p)),
        question(code, ["Solve", squared(1, b, q * q)],
                 model.solution_text(square_roots(1, b, q)), square_steps(1, b, q)),
        question(code, ["Solve", squared(1, -c, 0)],
                 model.solution_text(square_roots(1, -c, 0)),
                 [words("Only 0 has a square of 0.")] + square_steps(1, -c, 0)),
    ]


# ---- Block B: why zero is useful -------------------------------------

def s05_product_zero(rng):
    a, b = chosen(rng, (7, 12), lambda r: tuple(r.sample(range(2, 16), 2)))
    fill = "Fill in the missing number."
    return [
        question("zero_number", [fill, "%d × □ = 0" % a], 0,
                 [words("%d is not zero, so the other number must be." % a)]),
        question("zero_number", [fill, "□ × (-%d) = 0" % b], 0,
                 [words("-%d is not zero, so the other number must be." % b)]),
        question("zero_number",
                 ["How many different numbers could go in the box?", "0 × □ = 0"],
                 "Infinitely many. Any number works.",
                 [words("One factor is already zero, and that is enough.")]),
        question("explain_zero",
                 ["Can two numbers that are not zero multiply together to make 0? "
                  "Explain."],
                 "No. Dividing 0 by one of them would show that the other is 0.",
                 [words("So a product of zero always has a factor of zero.")]),
    ]


def s06_conclude(rng):
    a, b = chosen(rng, (7, 3), lambda r: tuple(r.sample(range(2, 13), 2)))
    c = chosen(rng, 5, lambda r: r.randint(2, 12))
    return [
        question("zero_letters", ["AB = 0 and A = %d." % a, "Find B."], "B = 0",
                 [words("A is not zero, so B must be.")]),
        question("zero_letters", ["AB = 0 and B = -%d." % b, "Find A."], "A = 0",
                 [words("B is not zero, so A must be.")]),
        question("zero_letters",
                 ["AB = 0", "You are not told anything else. What can you say "
                  "about A and B?"],
                 "A = 0 or B = 0, or both.",
                 [words("At least one of them is zero.")]),
        question("explain_zero",
                 ["Sam says that if AB = 0, then A and B must both be zero.",
                  "Give an example to show this is not true."],
                 "For example, A = 0 and B = %d." % c,
                 [maths("0 × %d = 0" % c)]),
    ]


def s07_when(rng):
    b, c = chosen(rng, (3, 4), two(2, 9))
    d = chosen(rng, 5, lambda r: r.randint(2, 12))
    k = chosen(rng, 4, lambda r: r.randint(2, 9))
    ask = "Must at least one of A and B be zero? Explain."
    return [question("zero_letters", [ask, statement], answer, [words(reason)])
            for statement, answer, reason in (
                ("AB = 0", "Yes. A product of zero always has a factor of zero.",
                 "Multiplying two numbers that are not zero never gives zero."),
                ("AB = %d" % (b * c), "No. For example, %d × %d = %d."
                 % (b, c, b * c), "The product must be zero for this idea to work."),
                ("A + B = 0", "No. For example, %d + (-%d) = 0." % (d, d),
                 "This is a sum, not a product."),
                ("%dAB = 0" % k, "Yes. %d is not zero, so A or B must be." % k,
                 "One of the three factors must be zero."))]


def s08_bracket_zero(rng):
    a, b = chosen(rng, (4, 7), lambda r: tuple(r.sample(range(2, 13), 2)))
    k, n = chosen(rng, (3, 4), lambda r: (r.randint(2, 6), r.randint(2, 9)))
    c = chosen(rng, 5, lambda r: r.randint(2, 12))
    need(c != a)
    ask = "Find the value of x that makes this equal to zero."
    return [question("zero_linear", [ask, text], "x = %d" % value,
                     [words("Check:"), maths(check)])
            for text, value, check in (
                (linear(1, -a), a, "%d - %d = 0" % (a, a)),
                (linear(1, b), -b, "-%d + %d = 0" % (b, b)),
                (linear(k, -k * n), n, "%d × %d - %d = 0" % (k, n, k * n)),
                ("%d - x" % c, c, "%d - %d = 0" % (c, c)))]


# ---- Block C: solving from existing brackets -------------------------

def make_harder_split(r):
    a, c = r.sample((2, 3, 4, 5), 2)
    b, d = r.randint(2, 9), r.randint(2, 9)
    need(gcd(a, b) == 1 and gcd(c, d) == 1)
    return (a, -b, c, d)


def s09_split(rng, link):
    last = chosen(rng, (2, -7, 3, 4), make_harder_split)
    ask = "Write the two linear equations that could make this true. Do not solve them."
    rows = []
    for i, product in enumerate(link["split"] + (last,)):
        helped = i < 3
        rows.append(question(
            "split", [ask, "%s = 0" % factored(product)],
            " or ".join(model.zero_equations(product)),
            [words("At least one bracket must be zero.")],
            branches(product, blank=True) if helped else None,
            branches(product) if helped else None))
    return rows


def s10_brackets(rng, link):
    a, b = chosen(rng, (6, 1), lambda r: tuple(r.sample(range(1, 11), 2)))
    wrong = (1, a, 1, -b)
    rows = [solve("brackets", "%s = 0" % factored(p), p,
                  [words("At least one factor must be zero.")],
                  worked=branches(p, solved=True))
            for p in link["split"]]
    rows.append(question(
        "error",
        ["A student solves %s = 0 and writes x = %d or x = -%d."
         % (factored(wrong), a, b), "Explain the mistake and correct it."],
        "Each bracket must equal zero. The solutions are %s."
        % model.solution_text(model.roots(wrong)),
        [words("%s gives x = %s" % (equation, model.exact(value)))
         for equation, value in zip(model.zero_equations(wrong), model.roots(wrong))]))
    return rows


def s11_repeated(rng):
    a, b = chosen(rng, (7, 4), lambda r: tuple(r.sample(range(2, 13), 2)))
    c, d = chosen(rng, (5, 3), lambda r: tuple(r.sample(range(2, 13), 2)))
    first, second = (1, 0, 1, -a), (1, 0, 1, b)
    twice = "(%s)" % linear(1, -c)
    return [
        solve("brackets", "%s = 0" % factored(first), first),
        solve("brackets", "%s = 0" % factored(second), second),
        question("brackets", ["Solve", "%s%s = 0" % (twice, twice)], "x = %d" % c,
                 [words("Both brackets give the same solution."),
                  words("This is called a repeated root.")]),
        question("brackets", ["Solve this equation. How many different solutions "
                              "does it have?", squared(1, d, 0)],
                 "x = -%d. It has one solution." % d,
                 [maths("%s = 0" % linear(1, d)), words("This is a repeated root.")]),
    ]


def s12_checking(rng):
    p, q = chosen(rng, (3, 7), lambda r: tuple(r.sample(range(2, 11), 2)))
    e, f = chosen(rng, (2, 5), lambda r: tuple(r.sample(range(1, 10), 2)))
    product = (1, -p, 1, q)
    look = "Look at %s = 0." % factored(product)

    def test(value, tail):
        return question(
            "check", [look, "Is x = %d a solution?%s" % (value, tail)],
            {p: "Yes. The first bracket is zero, so the product is zero.",
             -q: "Yes. The second bracket is zero, so the product is zero.",
             q: "No. The brackets are %d and %d, so neither is zero."
                % (q - p, 2 * q)}[value],
            [maths("%d - %d = %d" % (value, p, value - p)),
             maths("%d + %d = %d" % (value, q, value + q))])

    wrong = (1, -e, 1, f)
    return [
        test(p, " Explain without expanding."), test(-q, " Explain."),
        test(q, " Explain."),
        question("error",
                 ["A student solves %s = 0. They say x must equal %d and -%d at the "
                  "same time, so there is no solution." % (factored(wrong), e, f),
                  "Explain the mistake."],
                 "Only one bracket needs to be zero. The solutions are %s."
                 % model.solution_text(model.roots(wrong)),
                 [words("The two equations are joined by “or”, not “and”.")]),
    ]


# ---- Block D: constructing the brackets ------------------------------

def s13_factorise_solve(rng):
    a, b = chosen(rng, (3, 4), two(2, 9))
    first, second, third = (1, a, 1, b), (1, -a, 1, -b), (1, -b, 1, a)
    return [
        question("factorise", ["Factorise", search.quadratic_text(first)],
                 factored(first), [maths(search.cross_text(first))]),
        solve("monic", equals_zero(first), first, branch_steps(first, True),
              ask="Use your factorisation to solve"),
        solve("monic", equals_zero(second), second),
        solve("monic", equals_zero(third), third),
    ]


def make_moved_constant(r):
    """x² + 5x = 14: a positive middle term and a negative constant."""
    small, large = two(1, 9)(r)
    return (1, large, 1, -small)


def make_positive_roots(r):
    """x² + 12 = 7x: both solutions positive."""
    small, large = two(2, 9)(r)
    return (1, -small, 1, -large)


def make_moved_both(r):
    """x² = 2x + 15: everything starts on the right."""
    small, large = two(1, 9)(r)
    return (1, -large, 1, small)


def s14_one_side(rng):
    first = chosen(rng, (1, 7, 1, -2), make_moved_constant)
    second = chosen(rng, (1, -3, 1, -4), make_positive_roots)
    third = chosen(rng, (1, -5, 1, 3), make_moved_both)
    _, b, c = search.expand(first)
    _, d, e = search.expand(second)
    _, f, g = search.expand(third)
    moved = "%s = %d" % (polynomial(1, b, 0), -c)
    return [
        question("rearrange",
                 ["Rearrange this so that one side is zero. Do not solve it.", moved],
                 equals_zero(first), [words("Subtract %d from both sides." % -c)]),
        solve("rearranged", moved, first,
              [maths(equals_zero(first))] + branch_steps(first),
              ask="Use your rearrangement to solve"),
        solve("rearranged", "x² + %d = %s" % (e, terms([(-d, "x")])), second,
              [maths(equals_zero(second))] + branch_steps(second)),
        solve("rearranged", "x² = %s" % linear(-f, -g), third,
              [maths(equals_zero(third))] + branch_steps(third)),
    ]


def s15_disappears(rng):
    a, b = chosen(rng, (6, 9), lambda r: tuple(r.sample(range(2, 13), 2)))
    k, c = chosen(rng, (3, 4), lambda r: (r.randint(2, 6), r.randint(2, 8)))
    need(len({a, b, c}) == 3)
    first, second = (1, 0, 1, a), (1, 0, 1, -b)
    equation = "x² = %dx" % b
    return [
        solve("common", "x² + %dx = 0" % a, first),
        solve("common", equation, second,
              [maths("x² - %dx = 0" % b)] + branch_steps(second)),
        question("error",
                 ["A student solves %s by dividing both sides by x. They get x = %d."
                  % (equation, b), "What has gone wrong?"],
                 "They have lost the solution x = 0. Dividing by x only works if x "
                 "is not zero.",
                 [words("Check x = 0:"), maths("0 = %d × 0" % b)],
                 worked={"kind": "lost_root", "multiple": b}),
        solve("common", "%dx² = %dx" % (k, k * c), (1, 0, 1, -c),
              [maths("%dx² - %dx = 0" % (k, k * c)),
               maths("%dx(%s) = 0" % (k, linear(1, -c))),
               words("Check x = 0: both sides are 0."),
               words("Check x = %d: both sides are %d." % (c, k * c * c))],
              ask="Solve, then check that every answer works"),
    ]


def make_opposite_roots(r):
    small, large = two(2, 11)(r)
    return (1, large, 1, -small)


def s16_review(rng):
    k, c, n = chosen(rng, (2, 8, 5), lambda r: (
        r.randint(2, 5), r.randint(2, 12), r.randint(3, 8)))
    second = chosen(rng, (1, 7, 1, -4), make_opposite_roots)
    third = chosen(rng, (1, -4, 1, -5), make_positive_roots)
    d = chosen(rng, 5, lambda r: r.randint(3, 12))
    _, e, f = search.expand(third)
    square = (1, d, 1, d)
    right = k * n * n - c
    return [
        question("isolate", ["Solve", "%dx² - %d = %d" % (k, c, right)],
                 model.solution_text((n, -n)),
                 [maths("%dx² = %d" % (k, k * n * n)), maths("x² = %d" % (n * n)),
                  maths("x = ±%d" % n)]),
        solve("monic", equals_zero(second), second),
        solve("rearranged", "x² + %d = %s" % (f, terms([(-e, "x")])), third,
              [maths(equals_zero(third))] + branch_steps(third)),
        question("error",
                 ["A student says %s must have two different solutions, because it "
                  "is a quadratic equation." % equals_zero(square),
                  "Are they correct? Explain."],
                 "No. It is %s, so x = -%d is the only solution."
                 % (squared(1, d, 0), d),
                 [words("This is a repeated root.")]),
    ]


# ---- Block E: more demanding equations -------------------------------

def make_fraction_bracket(r, sign, leads=(2, 3, 4, 5)):
    a, b = r.choice(leads), r.randint(1, 9)
    need(gcd(a, b) == 1)
    return a, sign * b


def make_supplied(r):
    k, n = r.randint(2, 5), r.randint(2, 6)
    a, b = make_fraction_bracket(r, -1)
    c, d = make_fraction_bracket(r, 1)
    e, f = r.sample(range(1, 9), 2)
    g, h = r.randint(2, 5), r.randint(1, 9)
    m, p = make_fraction_bracket(r, -1)
    need(gcd(g, h) == 1 and a != c)
    need(model.root(-g, h) != model.root(m, p) and n != e)
    return ((k, -k * n, 1, e), (a, b, 1, f), (a, b, c, d), (-g, h, m, p))


def s17_two_linear(rng):
    rows = []
    for product in chosen(rng, ((2, -6, 1, 5), (3, -7, 1, 2), (3, -7, 2, 5),
                                (-2, 5, 4, -3)), make_supplied):
        a, b, c, d = product
        if a > 0:
            brackets = factored(product)
            equations = model.zero_equations(product)
        else:                                   # (5 - 2x), number first
            first = terms([(b, ""), (a, "x")])
            brackets = "(%s)(%s)" % (first, linear(c, d))
            equations = [first + " = 0", linear(c, d) + " = 0"]
        columns = []
        for equation, lead, number, value in zip(
                equations, (abs(a), c), (-b if a > 0 else b, -d),
                model.roots(product)):
            column = [equation]
            if lead != 1:
                column.append("%dx = %d" % (lead, number))
            columns.append(column + ["x = " + model.exact(value)])
        rows.append(question(
            "rational_brackets", ["Solve", brackets + " = 0"],
            model.solution_text(model.roots(product)),
            [words("At least one factor must be zero.")],
            worked={"kind": "zero_product", "product": brackets + " = 0",
                    "columns": columns}))
    return rows


def s18_non_monic(rng, link):
    third = chosen(rng, (2, 5, 2, -3), factorising.make_signed(((2, 2), (3, 2)), 9))
    return [solve("non_monic", equals_zero(p), p)
            for p in (link["two"], link["signed"], third, link["four"])]


def make_not_zero(r):
    """(x + a)(x + b) = c with a whole-number solution above zero."""
    a, b = two(1, 7)(r)
    return a, b, r.randint(1, 4)


def make_not_zero_signed(r):
    """(x - a)(x + b) = c with a whole-number solution above a."""
    a, b = r.sample(range(1, 8), 2)
    return -a, b, a + r.randint(1, 3)


def not_zero(a, b, n):
    """(right side, brackets after rearranging) for (x + a)(x + b)."""
    other = -(a + b) - n
    need(other != 0)
    return (n + a) * (n + b), (1, -other, 1, -n)


def s19_misleading(rng):
    a, b, n = chosen(rng, (2, 5, 1), make_not_zero)
    c, d, m = chosen(rng, (-2, 3, 3), make_not_zero_signed)
    right, first = not_zero(a, b, n)
    other, second = not_zero(c, d, m)
    left = search.bracket_text((1, a, 1, b))
    last = search.bracket_text((1, c, 1, d))
    code = "nonzero_product"
    expanded = search.quadratic_text((1, a, 1, b))
    return [
        question(code, ["Look at %s = %d." % (left, right),
                        "Can you set each bracket equal to zero straight away? "
                        "Explain."],
                 "No. The product is %d, not zero." % right,
                 [words("If a bracket were zero, the product would be zero too.")]),
        question(code, ["Expand and rearrange this so that one side is zero.",
                        "%s = %d" % (left, right)],
                 equals_zero(first), [maths("%s = %d" % (expanded, right))]),
        solve(code, "%s = %d" % (left, right), first, ask="Use your rearrangement to solve"),
        solve(code, "%s = %d" % (last, other), second,
              [maths("%s = %d" % (search.quadratic_text((1, c, 1, d)), other)),
               maths(equals_zero(second))] + branch_steps(second)),
    ]


def make_square_pair(r):
    a, b = r.randint(2, 6), r.randint(1, 9)
    need(gcd(a, b) == 1)
    return a, b


def make_double_bracket(r):
    """(2x - 1)² = 49: both solutions whole numbers."""
    b, size = r.choice((1, 3, 5, 7)), r.choice((3, 5, 7, 9))
    need(b != size)
    return 2, -b, size


def s20_routes(rng):
    a, b = chosen(rng, (3, 5), make_square_pair)
    k, c, size = chosen(rng, (2, -1, 7), make_double_bracket)
    d, e = chosen(rng, (4, 3), lambda r: tuple(r.sample(range(2, 10), 2)))
    f, g = chosen(rng, (13, 2), lambda r: (r.randint(11, 20), r.randint(2, 9)))
    pair = (a, -b, a, b)
    expanded = (1, d - e, 1, d + e)
    return [
        solve("two_methods", equals_zero(pair), pair,
              [words("Isolate the square:"), maths("x² = %d/%d" % (b * b, a * a)),
               words("Or factorise:")] + branch_steps(pair),
              ask="Solve this in two different ways"),
        question("bracket_root", ["Solve this without expanding.",
                                  squared(k, c, size * size)],
                 model.solution_text(square_roots(k, c, size)),
                 square_steps(k, c, size)),
        question("bracket_root", ["Solve this, then check your answer by expanding.",
                                  squared(1, d, e * e)],
                 model.solution_text(square_roots(1, d, e)),
                 square_steps(1, d, e) + [words("Check:"),
                                          maths(equals_zero(expanded)),
                                          maths("%s = 0" % factored(expanded))]),
        question("bracket_root",
                 ["A student starts to solve %s by expanding the bracket."
                  % squared(1, -f, g * g),
                  "Is this a valid method? Suggest a quicker one and solve the "
                  "equation."],
                 "Yes, but taking square roots is quicker. %s."
                 % model.solution_text(square_roots(1, -f, g)),
                 square_steps(1, -f, g)),
    ]


def make_simple_signed(r):
    a = r.choice((2, 3))
    b, d = r.randint(1, 5), r.randint(1, 5)
    need(gcd(a, b) == 1)
    product = (a, -b, 1, d)
    need(search.expand(product)[1] > 0)
    return product


def make_scaled(r):
    """kx(x + m) = kn, so dividing by k leaves a monic quadratic."""
    small, large = two(1, 8)(r)
    return r.randint(2, 5), (1, large, 1, -small)


def make_both_sides(r):
    """(2x + 1)(x + 4) = 4x + 7: brackets on the left, a line on the right."""
    left = (2, r.choice((1, 3, 5)), 1, r.randint(1, 6))
    result = (2, r.choice((-1, -3, -5)), 1, r.randint(1, 6))
    _, b, c = search.expand(left)
    _, d, e = search.expand(result)
    need(b - d >= 2 and c - e >= 1 and d != 0 and gcd(*left[:2]) == 1)
    return left, result


def make_shared_bracket(r):
    a, b = r.sample(range(1, 8), 2)
    k = r.randint(2, 9)
    need(k > a)
    return a, b, k


def s21_complicated(rng):
    first = chosen(rng, (2, -1, 1, 2), make_simple_signed)
    k, second = chosen(rng, (3, (1, 3, 1, -1)), make_scaled)
    left, third = chosen(rng, ((2, 1, 1, 4), (2, -1, 1, 3)), make_both_sides)
    a, b, m = chosen(rng, (1, 5, 2), make_shared_bracket)
    _, p, q = search.expand(first)
    _, s, t = search.expand(second)
    _, u, v = search.expand(left)
    _, w, y = search.expand(third)
    last = (1, b, 1, a - m)
    code = "hard_rearranged"
    shared = "(%s)" % linear(1, b)
    return [
        solve(code, "%s = %d" % (polynomial(first[0], p, 0), -q), first,
              [maths(equals_zero(first))] + branch_steps(first)),
        solve(code, "%dx(%s) = %d" % (k, linear(1, s), -k * t), second,
              [words("Divide both sides by %d, then expand:" % k),
               maths(equals_zero(second))] + branch_steps(second)),
        solve(code, "%s = %s" % (search.bracket_text(left), linear(u - w, v - y)),
              third, [maths("%s = %s" % (search.quadratic_text(left),
                                         linear(u - w, v - y))),
                      maths(equals_zero(third))] + branch_steps(third)),
        solve(code, "(%s)%s = %d%s" % (linear(1, a), shared, m, shared), last,
              [maths(equals_zero(last))] + branch_steps(last)
              + [words("Dividing by %s straight away would lose x = -%d."
                       % (shared, b))]),
    ]


# ---- Block F: independent reasoning and transition -------------------

def make_rectangle(r):
    extra, width = r.randint(2, 9), r.randint(3, 9)
    return extra, width


def s22_meaning(rng):
    extra, width = chosen(rng, (3, 5), make_rectangle)
    n = chosen(rng, 8, lambda r: r.randint(5, 12))
    area = width * (width + extra)
    side = linear(1, extra)
    product = (1, width + extra, 1, -width)
    equation = "x(%s) = %d" % (side, area)
    rectangle = {"kind": "rectangle_area",
                 "labels": {"width": side, "height": "x"}}
    given = "The rectangle has area %d cm². Its sides are x cm and (%s) cm." % (
        area, side)
    numbers = (1, n + 1, 1, -n)
    return [
        question("form", [given, "Write an equation for the area. Do not solve it."],
                 equation, [words("Area is length multiplied by width.")], rectangle),
        question("context", ["Find both solutions of the equation for this rectangle.",
                             equation],
                 model.solution_text(model.roots(product)),
                 [maths(equals_zero(product))] + branch_steps(product), rectangle),
        question("context", [given, "Which solution makes sense here? Write down the "
                             "lengths of the two sides."],
                 "x = %d. The sides are %d cm and %d cm." % (width, width, width + extra),
                 [words("x = -%d would give a negative length." % (width + extra))],
                 rectangle),
        question("context", ["Two consecutive positive integers have a product of %d."
                             % (n * (n + 1)),
                             "Form and solve a quadratic equation to find them."],
                 "%d and %d" % (n, n + 1),
                 [maths("x(x + 1) = %d" % (n * (n + 1))), maths(equals_zero(numbers))]
                 + branch_steps(numbers)
                 + [words("%s. The integers are positive, so use x = %d."
                          % (model.solution_text(model.roots(numbers)), n))]),
    ]


def make_bracket_fraction(r):
    """(3x + 2)² = 25: at least one solution is a fraction."""
    a, b, size = 3, r.choice((1, 2, 4, 5, 7)), r.randint(2, 9)
    need(b != size and any(v.denominator > 1 for v in square_roots(a, b, size)))
    return a, b, size


def s23_mixed(rng):
    k, c = chosen(rng, (5, 3), lambda r: (r.randint(2, 7), r.randint(2, 9)))
    second = chosen(rng, (3, 1, 2, -3),
                    factorising.make_signed(((3, 2), (5, 2), (4, 3)), 7))
    a, b, size = chosen(rng, (3, 2, 5), make_bracket_fraction)
    d, e, n = chosen(rng, (1, 6, 2), make_not_zero)
    right, last = not_zero(d, e, n)
    other = model.roots(last)[0]
    return [
        solve("common", "%dx² = %dx" % (k, k * c), (1, 0, 1, -c),
              [maths("%dx(%s) = 0" % (k, linear(1, -c)))]),
        solve("non_monic", equals_zero(second), second),
        question("bracket_root", ["Solve", squared(a, b, size * size)],
                 model.solution_text(square_roots(a, b, size)),
                 square_steps(a, b, size)),
        question("nonzero_error",
                 ["A student solves %s = %d and writes x = -%d or x = -%d."
                  % (search.bracket_text((1, d, 1, e)), right, d, e),
                  "Explain the mistake, then solve the equation correctly."],
                 "The product is %d, not zero. The solutions are %s."
                 % (right, model.solution_text(model.roots(last))),
                 [maths("%s = %d" % (search.quadratic_text((1, d, 1, e)), right)),
                  maths(equals_zero(last))] + branch_steps(last)
                 + [words("Check:"),
                    maths("(%s)(%s) = %d" % (other + d, other + e, right)),
                    maths("%d × %d = %d" % (n + d, n + e, right))]),
    ]


def s24_stops_working(rng, link):
    n, middle = link["constant"], link["middle"]
    pairs = factor_pairs(n)
    rows = [solve("monic", equals_zero((1, a, 1, b)), (1, a, 1, b))
            for a, b in reversed(pairs)]
    rows.append(question(
        "exhaust",
        ["Investigate whether integer brackets can solve this equation.",
         "%s = 0" % polynomial(1, middle, n),
         "What have you found out? What do you still not know?"],
        "No integer brackets work. We do not know yet whether the equation has "
        "solutions.",
        [words("%s: sum %d" % (joined(pair), sum(pair))) for pair in pairs]
        + [words("No pair has a sum of %d." % middle),
           words("Solutions that are not whole numbers may still exist.")]))
    return rows


# ---- Public teaching stages ------------------------------------------

BUILDERS = (
    s01_same_output, s02_square, s03_isolate, s04_whole_bracket,
    s05_product_zero, s06_conclude, s07_when, s08_bracket_zero,
    s09_split, s10_brackets, s11_repeated, s12_checking,
    s13_factorise_solve, s14_one_side, s15_disappears, s16_review,
    s17_two_linear, s18_non_monic, s19_misleading, s20_routes,
    s21_complicated,
    s22_meaning, s23_mixed, s24_stops_working,
)

# Builders that take the per-seed linked examples.
LINKED = (s09_split, s10_brackets, s18_non_monic, s24_stops_working)

signature = ladder_kit.signature


def sections(seed):
    link = linked(seed)
    builders = [partial(b, link=link) if b in LINKED else b for b in BUILDERS]
    yield from ladder_kit.vary(
        "quadratics.solving", builders, plan.STAGES, seed, plan.expected_form)
