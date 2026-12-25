"""Connected quadratics v2: all 17 stages (blocks A-F).

Role: generate · Part of: questionbank/quadratics · Pure

Built to docs/QUADRATICS_CONNECTED.txt. Every builder takes rng: None
returns the authored Set A; a Random gives a fresh set that keeps each
position's teaching purpose. Lengths, meeting points and solutions are
chosen first and the equations are built back from them.

Stages 9-12, stage 15 Q3 and stage 17 Q1-3 solve a line and a curve simultaneously. Their
forms are registered in connections.py as "quadratics.simultaneous", so a
Simultaneous equations ladder can borrow them.

Stage 1 uses Completing the Square's reference quadratic for the same
seed. Stage 16 is one general argument, so it is the same in every set.

Figures (a student figure never holds an answer):
    three_forms     one quadratic in three forms, above stage 1
    rectangle_area  a rectangle with its public labels
    border          a rectangle inside a border of width x
    border_pieces   the same border cut into its nine areas (key only)
    right_triangle  labels for base, height and longest side
    circle_graph    x² + y² = r² on equal scales, with lines and points
    graph_task      the approved graph
"""

from fractions import Fraction
from math import gcd, isqrt
from random import Random

from . import ladder_kit
from . import quadratic_model as model
from . import quadratic_search as search
from . import quadratics_connected_plan as plan
from . import quadratics_square
from .expanding_questions import maths, words
from .expansion import linear, polynomial, terms
from .factors_model import factor_pairs
from .quadratics_factorising import chosen, need, two
from .quadratics_graphs import SQUARE, at, curve, line_text, make_meeting, task


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION
SAME_STAGES = plan.SAME_STAGES


# ---- Settings (editable) ---------------------------------------------

# (shorter, longer, longest) sides of right-angled triangles.
TRIPLES = ((3, 4, 5), (6, 8, 10), (5, 12, 13), (9, 12, 15), (8, 15, 17))
LARGER = TRIPLES + ((7, 24, 25),)          # stage 7 Q4 only
CIRCLES = ((3, 4, 5), (6, 8, 10), (5, 12, 13))
PRIMES = (3, 5, 7, 11, 13)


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


def factored(product, scale=1):
    """The brackets, with a lone x written without one: 3x(x - 4)."""
    a, b, c, d = product
    front = {1: "", -1: "-"}.get(scale, str(scale))
    if (a, b) == (1, 0):
        return "%sx(%s)" % (front, linear(c, d))
    return front + search.bracket_text(product)


def solved_lines(product):
    """The brackets, then the two solutions."""
    return [maths("%s = 0" % factored(product)),
            words(model.solution_text(model.roots(product)))]


def listed_points(points):
    return " and ".join(at(*p) for p in points)


def turning(rule):
    h, k = model.turning_point(rule)
    return "Turning point %s, a %s." % (at(h, k), "minimum" if rule[0] > 0 else "maximum")


def rectangle(width=None, height=None):
    labels = {name: text for name, text in (("width", width), ("height", height)) if text}
    return {"kind": "rectangle_area", "labels": labels}


def spread(low, high, sign=1):
    return [sign * n for n in range(low, high + 1)]


# ---- Block A: representations and choices ----------------------------

def s01_three_ways(rng, link):
    h, reach = link["reference"]
    low, high = h - reach, h + reach
    square = 1, -h, -reach * reach
    rule = model.from_square(square)
    forms = [polynomial(*rule), "(x - %d)(x - %d)" % (low, high),
             model.square_text(square)]
    figure = {"kind": "three_forms", "forms": forms, "above": True}
    rows = [
        question("compare_forms", ["Expand Form 2 and Form 3. What do you notice about "
                                   "all three forms?"],
                 "They are all equal to %s, so they give the same output for every input."
                 % forms[0],
                 [maths(terms([(1, "x²"), (-low, "x"), (-high, "x"), (low * high, "")])),
                  maths("x² - %dx + %d - %d" % (2 * h, h * h, reach * reach))]),
        question("read_form", ["Which form shows the roots most clearly? Write them "
                               "down."],
                 "Form 2. The roots are %d and %d." % (low, high),
                 [words("Each bracket is zero at one of the roots.")]),
        question("read_form", ["Which form shows the minimum value most clearly? Write "
                               "it down, with the input that gives it."],
                 "Form 3. The minimum is %d, when x = %d." % (square[2], h),
                 [words("The square is zero when x = %d." % h)]),
        question("read_form", ["Which form shows the y-intercept most clearly? Write "
                               "down its coordinates."],
                 "Form 1. The y-intercept is %s." % at(0, rule[2]),
                 [words("The x² and x terms are zero when x = 0.")]),
    ]
    for row in rows:
        row["figure"] = dict(figure)
    return rows


def make_even_gap(r):
    p, q = sorted(r.sample(range(1, 11), 2))
    need((p + q) % 2 == 0)
    return p, q


def make_square_roots(r):
    """-2(x + 3)² + 18: whole roots, opening downwards."""
    a, p, reach = -r.randint(2, 3), r.choice((-1, 1)) * r.randint(1, 5), r.randint(1, 4)
    return a, p, -a * reach * reach


def make_no_roots(r):
    return 1, r.choice((-1, 1)) * r.randint(1, 5), r.randint(1, 9)


def s02_find(rng):
    p, q = chosen(rng, (2, 8), make_even_gap)
    second = chosen(rng, (-2, 3, 18), make_square_roots)
    third = chosen(rng, (1, 2, 3), make_no_roots)
    k, n = chosen(rng, (3, 4), lambda r: (r.randint(2, 5), 2 * r.randint(1, 4)))
    ask, code = "Find out as much as you can. Give reasons.", "explore"
    first = model.from_roots(1, p, q)
    down, up = model.from_square(second), model.from_square(third)
    reach = isqrt(-second[2] // second[0])
    left, right = -second[1] - reach, -second[1] + reach
    last = model.from_roots(k, 0, n)
    return [
        question(code, [ask, "y = (x - %d)(x - %d)" % (p, q)],
                 "Opens upwards. Roots %d and %d. Axis x = %d. %s y-intercept %d."
                 % (p, q, (p + q) // 2, turning(first), first[2]),
                 [words("Expanded form:"), maths("y = " + polynomial(*first))]),
        question(code, [ask, "y = " + model.square_text(second)],
                 "Opens downwards. Axis x = %d. %s Roots %d and %d. y-intercept %d."
                 % (-second[1], turning(down), left, right, down[2]),
                 [words("Expanded form:"), maths("y = " + polynomial(*down))]),
        question(code, [ask, "y = " + polynomial(*up)],
                 "Opens upwards. y-intercept %d. %s No real roots." % (up[2], turning(up)),
                 [words("Completed square:"), maths("y = " + model.square_text(third)),
                  words("The smallest output is above zero.")]),
        question(code, [ask, "y = " + factored((1, 0, 1, -n), k)],
                 "Opens upwards. Roots 0 and %d. Axis x = %d. %s y-intercept 0."
                 % (n, n // 2, turning(last)),
                 [words("Expanded form:"), maths("y = " + polynomial(*last))]),
    ]


def make_irrational_rule(leads, middles, constants):
    def make(r):
        rule = r.choice(leads), r.choice(middles), r.choice(constants)
        square = model.discriminant(rule)
        need(0 < square <= 160 and isqrt(square) ** 2 != square)
        need(gcd(gcd(rule[0], rule[1]), rule[2]) == 1)
        return rule
    return make


def make_ready(r):
    a, b, d = r.choice((2, 3, 5)), r.randint(1, 9), r.randint(1, 9)
    need(gcd(a, b) == 1)
    return a, -b, 1, d


def s03_method(rng):
    n = chosen(rng, 11, lambda r: r.randint(5, 13))
    ready = chosen(rng, (3, -4, 1, 7), make_ready)
    p, size = chosen(rng, (5, 13), lambda r: (r.randint(1, 9), r.choice(
        (2, 3, 5, 6, 7, 10, 11, 13))))
    last = chosen(rng, (3, 5, -4), make_irrational_rule((2, 3, 5), (1, 3, 5, 7),
                                                        spread(1, 5, -1)))
    code = "choose"
    first, second = model.zero_equations(ready)
    square = 1, p, -size
    return [
        question(code, ["Solve", "x² = %d" % (n * n)],
                 "Take square roots. %s." % model.solution_text((n, -n)),
                 [words("The square is already on its own.")]),
        question(code, ["Solve", "%s = 0" % search.bracket_text(ready)],
                 "Make each bracket zero. %s." % model.solution_text(model.roots(ready)),
                 [words("%s or %s" % (first, second))]),
        question(code, ["Solve", "(x + %d)² = %d" % (p, size)],
                 "Take square roots, then subtract %d. %s." % (p, model.surd_roots(square)),
                 [maths("x + %d = ±sqrt(%d)" % (p, size))]),
        question(code, ["Solve", equation(last)],
                 "Use the quadratic formula. %s." % model.formula_lines(last)[-1],
                 [words("No integer brackets work, and completing the square would need "
                        "fractions."), maths(model.substituted(last))]),
    ]


def make_stuck(r):
    """A prime constant, so there is only one factor pair to check."""
    c = r.choice(PRIMES)
    b = r.randint(3, 11)
    square = b * b - 4 * c
    need(b != c + 1 and square > 0 and isqrt(square) ** 2 != square)
    return 1, b, c


def s04_change(rng):
    rule = chosen(rng, (1, 7, 5), make_stuck)
    a, n = chosen(rng, (9, 6), lambda r: (r.randint(4, 12), r.randint(2, 9)))
    m = chosen(rng, 5, lambda r: r.randint(3, 12))
    need(a != n and m != n)
    text, c = polynomial(*rule), rule[2]
    return [
        question("exhaust", ["Sam tries to factorise %s." % text,
                             "List every pair of positive integers that multiply to make "
                             "%d. What can Sam conclude?" % c],
                 "The only pair is 1 and %d, with a sum of %d. No integer brackets work."
                 % (c, c + 1),
                 [words("The two numbers would need a sum of %d." % rule[1])]),
        question("exact", ["Use another method to solve this. Give exact answers.",
                           text + " = 0"], model.formula_lines(rule)[-1],
                 [maths(model.substituted(rule))]
                 + [maths(line) for line in model.formula_lines(rule)[:-1]]),
        question("quicker", ["Mia plans to use the quadratic formula to solve "
                             "(x - %d)² = %d." % (a, n * n),
                             "Would this work? Suggest a quicker method and use it."],
                 "Yes, after expanding. Taking square roots is quicker. x = %d or x = %d."
                 % (a + n, a - n), [maths("x - %d = ±%d" % (a, n))]),
        question("quicker", ["A student always uses the quadratic formula, because it "
                             "always works.",
                             "Give an example where another method is much quicker."],
                 "For example, x² = %d gives x = %d or x = -%d straight away."
                 % (m * m, m, m),
                 [words("Ready-made brackets are quick too, such as (x - 2)(x + 3) = 0.")]),
    ]


# ---- Block B: quadratics in geometry ---------------------------------

def s05_rectangle(rng):
    extra, width = chosen(rng, (5, 7), lambda r: (r.randint(2, 9), r.randint(3, 9)))
    a, b, x = chosen(rng, (2, 6, 4), lambda r: two(1, 9)(r) + (r.randint(2, 8),))
    length = width + extra
    area = width * length
    product = 1, length, 1, -width
    side = linear(1, extra)
    figure = rectangle(side, "x")
    sides = x + a, x + b
    total = sides[0] * sides[1]
    second = 1, a + b + x, 1, -x
    return [
        question("form_area", ["This rectangle has an area of %d cm². Its lengths are in cm."
                               % area,
                               "Form a quadratic equation with one side equal to zero."],
                 equation(search.expand(product)),
                 [maths("x(%s) = %d" % (side, area))], figure),
        question("solve_area", ["Solve your equation for the rectangle with area %d cm²."
                                % area],
                 model.solution_text(model.roots(product)),
                 [maths("%s = 0" % factored(product))], figure),
        question("interpret_area", ["The rectangle has area %d cm². Which solution makes "
                                    "sense?" % area,
                                    "Find its width, length and perimeter."],
                 "x = %d. It is %d cm by %d cm, with perimeter %d cm."
                 % (width, width, length, 2 * (width + length)),
                 [words("x = -%d would give a negative length." % length)], figure),
        question("area", ["This rectangle has an area of %d cm². Its lengths are in cm."
                          % total, "Find the lengths of its sides."],
                 "%d cm and %d cm" % sides,
                 [maths("(x + %d)(x + %d) = %d" % (a, b, total)),
                  maths(equation(search.expand(second)))] + solved_lines(second)
                 + [words("x = -%d would give negative lengths." % (a + b + x))],
                 rectangle("x + %d" % b, "x + %d" % a)),
    ]


def make_border(r):
    height = r.randint(3, 8)
    width = height + 2 * r.randint(1, 4)
    return width, height, r.randint(1, 4)


def s06_border(rng):
    w, h, x = chosen(rng, (10, 6, 2), make_border)
    inner, total = w * h, (w + 2 * x) * (h + 2 * x)
    half = (w + h) // 2
    product = 1, half + x, 1, -x
    whole = "(%d + 2x)(%d + 2x)" % (w, h)
    figure = {"kind": "border", "width": w, "height": h, "above": True}
    rows = [
        question("border_sides", ["The photograph is %d cm by %d cm. The border is x cm "
                                  "wide all the way round." % (w, h),
                                  "Write expressions for the outside length and width."],
                 "%d + 2x and %d + 2x" % (w, h),
                 [words("The border adds x at both ends, so it adds 2x.")]),
        question("form_border", ["The photograph and its border have a total area of %d "
                                 "cm²." % total, "Form an equation for x."],
                 "%s = %d" % (whole, total)),
        question("solve_border", ["Simplify your equation for the total area of %d cm². "
                                  "Then solve it." % total],
                 model.solution_text(model.roots(product)),
                 [maths("4x² + %dx + %d = %d" % (2 * (w + h), inner, total)),
                  words("Make one side zero, then divide by 4:"),
                  maths(equation(search.expand(product))),
                  maths("%s = 0" % factored(product))], None,
                 {"kind": "border_pieces", "width": w, "height": h}),
        question("interpret_border", ["The total area is %d cm². How wide is the border, "
                                      "and what is its area?" % total,
                                      "Check your answer using the outside lengths."],
                 "The border is %d cm wide. Its area is %d cm²." % (x, total - inner),
                 [maths("%d × %d = %d" % (w + 2 * x, h + 2 * x, total)),
                  maths("%d - %d = %d" % (total, inner, total - inner))]),
    ]
    rows[0]["figure"] = figure
    return rows


def triangle(base, height, longest):
    return {"kind": "right_triangle",
            "labels": {"base": base, "height": height, "longest": longest}}


def make_triples(r):
    first, second = r.choice(TRIPLES), r.choice(LARGER)
    need(first != second)
    return first, second


def s07_missing_sides(rng):
    first, second = chosen(rng, (TRIPLES[0], TRIPLES[2]),
                           make_triples)
    a, b, c = first
    gap = b - a
    product = 1, b, 1, -a
    side = linear(1, gap)
    figure = triangle(side, "x", str(c))
    p, q, s = second
    d, e = q - p, s - p
    other = Fraction(2 * (d - e)) + p            # minus the second solution
    last = 1, -p, 1, int(other)
    need(last[3] > 0)
    form = "x² + (%s)² = " % side
    rule = search.expand(product)
    return [
        question("form_triangle", ["The sides of this right-angled triangle are x cm, "
                                   "(%s) cm and %d cm." % (side, c),
                                   "Form an equation for x."],
                 form + str(c * c),
                 [words("Use Pythagoras. The longest side is %d cm." % c)], figure),
        question("solve_triangle", ["Expand and simplify your equation for the triangle "
                                    "with longest side %d cm. Then solve it." % c],
                 model.solution_text(model.roots(product)),
                 [maths("%s = 0" % polynomial(2, 2 * gap, gap * gap - c * c)),
                  maths(equation(rule)), maths("%s = 0" % factored(product))], figure),
        question("interpret_triangle", ["The longest side is %d cm. Write down the other "
                                        "two sides. Check that all three fit." % c],
                 "%d cm and %d cm" % (a, b),
                 [maths("%d + %d = %d" % (a * a, b * b, c * c)),
                  words("x = -%d would give a negative length." % b)], figure),
        question("triangle", ["The lengths on this right-angled triangle are in cm.",
                              "Find all three lengths."],
                 "%d cm, %d cm and %d cm" % second,
                 [maths("x² + (x + %d)² = (x + %d)²" % (d, e)),
                  maths(equation(search.expand(last)))] + solved_lines(last)
                 + [words("x = -%d would give a negative length." % last[3])],
                 triangle("x + %d" % d, "x", "x + %d" % e)),
    ]


def s08_greatest(rng):
    best = chosen(rng, 10, lambda r: r.randint(5, 15))
    half = 2 * best
    around = "The rectangle has a perimeter of %d cm." % (2 * half)
    area = "%dx - x²" % half
    square = -1, -best, best * best
    figure = rectangle(None, "x")
    return [
        question("side_expression", [around, "Write an expression for the side next to "
                                     "x."], "%d - x" % half,
                 [words("Two sides next to each other add up to half the perimeter, "
                        "%d cm." % half)], figure),
        question("area_expression", [around, "Show that its area in cm² is %s." % area],
                 "x(%d - x) = %s" % (half, area),
                 [words("Area is length multiplied by width.")], figure),
        question("area_square", ["Complete the square for the area.", area],
                 model.square_text(square),
                 [maths("-(x² - %dx)" % half),
                  words("Half of -%d is -%d. The constant it makes is -%d."
                        % (half, best, best * best))]),
        question("greatest", [around, "What is the greatest possible area? Which sides "
                              "give it?"],
                 "%d cm². It is a square with sides of %d cm." % (best * best, best),
                 [words("The square is zero when x = %d." % best),
                  words("x must be between 0 and %d, and %d is." % (half, best))]),
    ]


# ---- Block C: equations and graphical connections --------------------

def meeting_view(points):
    reach = max(3, max(abs(int(x)) for x, _ in points) + 1)
    return [-reach - 1, reach + 1, -3, reach * reach + 1]


def s09_same_output(rng):
    p, q = chosen(rng, (-1, 2), make_meeting)
    m, c = p + q, -p * q
    line = line_text(m, c)
    points = [[q, q * q], [p, p * p]]
    plot = curve(SQUARE, meeting_view(points), lines=[[m, c]])
    product = 1, -q, 1, -p
    return [
        question("read_meeting", ["The graph shows y = x² and y = %s." % line,
                                  "Estimate the coordinates of the points where they "
                                  "meet."], listed_points(points), (),
                 task(plot), task(dict(plot, points=points))),
        question("explain_meeting", ["Explain why solving x² = %s gives the x-coordinates "
                                     "of those points." % line],
                 "Where the graphs meet, both rules give the same output for the same "
                 "input.", [words("So x² and %s must be equal there." % line)]),
        question("solve_meeting", ["Solve this equation without using the graph.",
                                   "x² = %s" % line],
                 model.solution_text(model.roots(product)),
                 [maths(equation(search.expand(product))),
                  maths("%s = 0" % factored(product))]),
        question("coordinates", ["Put your solutions into y = %s. Write the coordinates "
                                 "of both meeting points." % line], listed_points(points),
                 [maths("%s = %d" % (substituted_line(m, c, x), y)) for x, y in points]
                 + [words("They match the points on the graph.")]),
    ]


def substituted_line(m, c, x):
    """2 × (-1) + 2"""
    inside = "(%d)" % x if x < 0 else str(x)
    if m == 1:
        first = str(x)
    elif m == -1:
        first = "-" + inside
    else:
        first = "%d × %s" % (m, inside)
    return first + model.signed(c)


def meeting(rule, line, product, ask=()):
    """A quadratic and a line, solved by making their outputs equal."""
    m, c = line
    a, b, k = rule
    xs = sorted(model.roots(product), reverse=True)
    points = [(x, m * x + c) for x in xs]
    difference = a, b - m, k - c
    return question(
        "intersect", list(ask) + ["y = " + polynomial(*rule),
                                  "y = " + (line_text(m, c) if m else str(c))],
        listed_exact(points),
        [maths(equation(difference)), maths("%s = 0" % factored(product)),
         words(model.solution_text(xs))]
        + ([words("There is only one solution, so they meet once.")]
           if len(xs) == 1 else []))


def listed_exact(points):
    return " and ".join("(%s, %s)" % (model.exact(x), model.exact(y)) for x, y in points)


def make_crossing(needs_middle):
    """(rule, line, brackets) with whole meeting points."""
    def make(r):
        p, q = r.randint(1, 5), -r.randint(1, 4)
        m = r.choice((-3, -2, 1, 2, 3, 4, 5))
        k = r.randint(-5, 5)
        b = m - (p + q)
        c = k - p * q
        need((b != 0) == needs_middle and abs(b) <= 6 and k != 0 and c != 0)
        need(p + q != 0)
        return (1, b, k if not needs_middle else 0), (
            m, c if not needs_middle else -p * q), (1, -p, 1, -q)
    return make


def make_fraction_crossing(r):
    """2x² + k meets a line at one whole number and one half."""
    p, half = r.randint(1, 4), r.choice((1, 3, 5))
    product = 1, -p, 2, half
    a, b, c = search.expand(product)
    k = r.randint(-5, 5)
    need(b != 0 and k != 0 and k != c)
    return (2, 0, k), (-b, k - c), product


def make_touching(r):
    t, k = r.choice((-3, -2, 2, 3)), r.randint(1, 6)
    return (1, 0, k), (2 * t, k - t * t), (1, -t, 1, -t)


def s10_meet(rng):
    first = chosen(rng, ((1, 0, -1), (2, 2), (1, -3, 1, 1)), make_crossing(False))
    second = chosen(rng, ((1, 2, 0), (5, 4), (1, -4, 1, 1)), make_crossing(True))
    third = chosen(rng, ((2, 0, -3), (1, 3), (1, -2, 2, 3)), make_fraction_crossing)
    last = chosen(rng, ((1, 0, 1), (4, -3), (1, -2, 1, -2)), make_touching)
    need(all(line[1] for _, line, _ in (first, second, third, last)))
    return [meeting(*item) for item in (first, second, third, last)]


def s11_how_many(rng):
    t = chosen(rng, 1, lambda r: r.choice((-3, -2, -1, 1, 2, 3)))
    below = chosen(rng, 2, lambda r: r.randint(1, 5))
    touch = -t * t
    levels = 0, touch, touch - below
    view = [min(0, 2 * t) - 2, max(0, 2 * t) + 2, touch - below - 2, 4 * t * t + 4]
    rows = []
    for c, answer in zip(levels, ("Twice", "Once", "They never meet")):
        rule = 1, -2 * t, -c
        square = model.discriminant(rule)
        marks = [[model.plain(round(x)), round(x) ** 2] for x in model.crossings(rule)]
        rows.append(question(
            "count_meeting", ["How many times does this line meet y = x²? Explain.",
                              "y = " + linear(2 * t, c)],
            "%s. The discriminant is %d." % (answer, square),
            [maths(equation(rule)),
             maths("(%d)² - 4 × 1 × %s = %d" % (
                 -2 * t, "(%d)" % -c if c > 0 else str(-c), square))
             if t > 0 else
             maths("%d² - 4 × 1 × %d = %d" % (-2 * t, -c, square))],
            None, task(curve(SQUARE, view, lines=[[2 * t, c]], points=marks))))
    rows.append(question(
        "find_k", ["Find the value of k for which this line meets y = x² exactly once.",
                   "y = %s + k" % terms([(2 * t, "x")])], "k = %d" % touch,
        [maths("x²%s - k = 0" % signed_term(-2 * t)),
         words("The discriminant must be 0:"),
         maths("%d + 4k = 0" % (4 * t * t))]))
    return rows


def signed_term(n):
    return " %s %dx" % ("-" if n < 0 else "+", abs(n))


def make_circle(r):
    a, b, radius = r.choice(CIRCLES)
    return (a, b, radius) if r.random() < 0.5 else (b, a, radius)


def s12_circle(rng):
    a, b, radius = chosen(rng, (3, 4, 5), make_circle)
    size = radius * radius
    circle = "x² + y² = %d" % size
    gap = b - a
    line = linear(1, gap)
    points = [[a, b], [-b, -a]]
    product = 1, -a, 1, b
    base = {"kind": "circle_graph", "radius": radius}
    level = [[b, a], [-b, a]]
    return [
        question("on_circle", ["A circle has the equation %s." % circle,
                               "Is the point %s on the circle? Show how you know."
                               % at(a, b)],
                 "Yes, because %d + %d = %d." % (a * a, b * b, size),
                 [maths("%d² + %d² = %d" % (a, b, size))]),
        question("circle_level", ["Find every point on the circle %s where y = %d."
                                  % (circle, a)], listed_points(level),
                 [maths("x² + %d = %d" % (a * a, size)), maths("x² = %d" % (b * b)),
                  maths("x = ±%d" % b)], None,
                 dict(base, lines=[[0, a]], points=level)),
        question("circle_line", ["Find the points where y = %s meets the circle %s."
                                 % (line, circle)], listed_points(points),
                 [maths("x² + (%s)² = %d" % (line, size)),
                  maths(equation((2, 2 * gap, gap * gap - size))),
                  maths(equation(search.expand(product)))] + solved_lines(product),
                 dict(base, lines=[[1, gap]]),
                 dict(base, lines=[[1, gap]], points=points)),
        question("explain_circle", ["Explain why the line y = %d meets the circle %s only "
                                    "once." % (radius, circle)],
                 "Putting y = %d into the equation gives x² = 0, so x = 0. The only point "
                 "is %s." % (radius, at(0, radius)),
                 [maths("x² + %d = %d" % (size, size))], None,
                 dict(base, lines=[[0, radius]], points=[[0, radius]])),
    ]


# ---- Block D: independent reasoning ----------------------------------

def make_signed_pair(r):
    p, q = -r.randint(1, 6), r.randint(1, 6)
    need(p + q != 0)
    return p, q


def s13_rebuild(rng):
    a, b = chosen(rng, (2, 7), two(1, 9))
    p, q = chosen(rng, (-3, 4), make_signed_pair)
    k = chosen(rng, 2, lambda r: r.choice((2, 3, -2)))
    n = chosen(rng, 2, lambda r: r.choice((2, 3)))
    h, low, m = chosen(rng, (2, -9, 2), lambda r: (
        r.randint(1, 4), -r.randint(2, 12), r.choice((2, 3))))
    pair = 1, -a, 1, -b
    other = 1, -p, 1, -q
    text = search.bracket_text(other)
    start = k * p * q
    turn = m, -h, low
    end = model.from_square(turn)[2]
    need(end != 0)
    return [
        question("rebuild", ["The number in front of x² in a quadratic is 1. The roots "
                             "are %d and %d." % (a, b),
                             "Write its rule in factorised form and in expanded form."],
                 "y = %s and y = %s" % (search.bracket_text(pair),
                                        search.quadratic_text(pair))),
        question("not_unique", ["A quadratic has roots %d and %d. Is there only one "
                                "possible quadratic? Justify your answer." % (p, q)],
                 "No. Multiplying the rule by any number except 0 keeps the same roots.",
                 [words("For example:"), maths("y = " + text),
                  maths("y = %d%s" % (n, text))]),
        question("rebuild_roots", ["A quadratic has roots %d and %d. Its graph goes "
                                   "through %s. Find its rule." % (p, q, at(0, start))],
                 "y = %d%s" % (k, text),
                 [maths("y = a" + text), words("Put in x = 0 and y = %d:" % start),
                  maths("%d = %da" % (start, p * q)), maths("a = %d" % k)]),
        question("rebuild_turn", ["A quadratic has the turning point %s. Its graph goes "
                                  "through %s. Find its rule." % (at(h, low), at(0, end))],
                 "y = " + model.square_text(turn),
                 [maths("y = a(x - %d)² - %d" % (h, -low)),
                  words("Put in x = 0 and y = %d:" % end),
                  maths("%d = %sa - %d" % (end, "" if h == 1 else h * h, -low)),
                  maths("a = %d" % m)]),
    ]


def claimed(claim, result, steps):
    return question("claim", [claim, "Is this true? " + plan.JUDGE], result, steps)


def s14_claims(rng):
    c = chosen(rng, 1, lambda r: r.randint(1, 9))
    h, k = chosen(rng, (3, 7), lambda r: (r.randint(1, 9), r.randint(1, 12)))
    n = chosen(rng, 2, lambda r: r.choice((2, 3, 5, 6, 7, 10, 11)))
    hidden = polynomial(-1, 2 * h, k - h * h)
    return [
        claimed("Every quadratic with a negative constant term has two different real "
                "roots.",
                "False. For example, y = -x² - %d is always negative, so it has no real "
                "roots." % c,
                [words("It is true when the number in front of x² is positive. Then ac is "
                       "negative, so b² - 4ac is positive.")]),
        claimed("If a quadratic graph has two different real roots, the x-coordinate of its "
                "turning point is the mean of the roots.",
                "True. The graph is symmetrical, so its axis goes through the middle of the "
                "roots.",
                [words("The turning point is on the axis of symmetry."),
                 words("One example with numbers would not prove this for every graph.")]),
        claimed("Completing the square can only help us to find a minimum value.",
                "False. For example, y = %s has a maximum value of %d." % (hidden, k),
                [maths("y = -(x - %d)² + %d" % (h, k)),
                 words("The square is never negative, so y is never more than %d." % k)]),
        claimed("If a quadratic cannot be factorised into brackets with integers, the "
                "equation has no real solutions.",
                "False. For example, x² - %d = 0 has the solutions x = ±sqrt(%d)." % (n, n),
                [words("No integer brackets work, because %d is not a square number."
                       % n)]),
    ]


def make_review_rectangle(r):
    """x by (kx + n), with a whole width and a fractional second solution."""
    x, k, n = r.randint(3, 8), r.choice((2, 3)), r.randint(1, 5)
    need(gcd(k, k * x + n) == 1)
    return x, k, n


def s15_review(rng):
    m, h = chosen(rng, (2, 6), lambda r: (r.randint(2, 4), r.randint(2, 7)))
    x, k, n = chosen(rng, (4, 2, 1), make_review_rectangle)
    p, q = chosen(rng, (3, -1), lambda r: (r.randint(2, 6), -r.randint(1, 5)))
    need(p + q != 0)
    g = chosen(rng, 3, lambda r: r.randint(2, 9))
    square = -m, -h, m * h * h
    length = k * x + n
    product = k, length, 1, -x
    return [
        question("maximum", ["Find the maximum value of this expression.",
                             "%dx - %dx²" % (2 * m * h, m)],
                 "%d, when x = %d" % (square[2], h),
                 [maths("-%d(x² - %dx)" % (m, 2 * h)), maths(model.square_text(square))]),
        question("area", ["A rectangle is x cm wide and (%s) cm long. Its area is %d cm²."
                          % (linear(k, n), x * length), "Find its perimeter."],
                 "%d cm" % (2 * (x + length)),
                 [maths("x(%s) = %d" % (linear(k, n), x * length)),
                  maths(equation(search.expand(product)))] + solved_lines(product)
                 + [words("So x = %d, and the sides are %d cm and %d cm."
                          % (x, x, length))]),
        meeting((1, -(p + q), 0), (0, -p * q), (1, -p, 1, -q),
                ["Find the coordinates of the points where these graphs meet."]),
        question("find_range", ["For which values of k does this graph never meet the "
                                "x-axis?", "y = x² + %dx + k" % (2 * g)],
                 "k > %d" % (g * g),
                 [maths("y = (x + %d)² + k - %d" % (g, g * g)),
                  words("The minimum, k - %d, must be greater than 0." % (g * g)),
                  words("Or use the discriminant:"),
                  maths("%d - 4k < 0" % (4 * g * g))]),
    ]


# ---- Block E: optional enrichment ------------------------------------

def s16_derive(rng):
    """The general argument. Multiplying by 4a² first avoids sqrt(4a²)."""
    return [
        question("derive_divide", ["Divide every term by a. Then move the constant to the "
                                   "other side.", "ax² + bx + c = 0"],
                 "x² + ((b)/(a))x = -(c)/(a)",
                 [words("a is not 0, so we can divide by it.")]),
        question("derive_square", ["Complete the square on the left. Write the right side "
                                   "as one fraction.", "x² + ((b)/(a))x = -(c)/(a)"],
                 "(x + (b)/(2a))² = (b² - 4ac)/(4a²)",
                 [words("Add the same amount to both sides:"),
                  maths("x² + ((b)/(a))x + (b²)/(4a²) = (b²)/(4a²) - (c)/(a)")]),
        question("derive_finish", ["Multiply both sides by 4a². Then find x.",
                                   "(x + (b)/(2a))² = (b² - 4ac)/(4a²)"],
                 model.FORMULA,
                 [maths("(2ax + b)² = b² - 4ac"),
                  maths("2ax + b = ±sqrt(b² - 4ac)"),
                  maths("2ax = -b ± sqrt(b² - 4ac)")]),
        question("derive", ["Cover your working. Start from ax² + bx + c = 0 and find the "
                            "quadratic formula on your own.",
                            "Explain why a cannot be 0, where the ± comes from, and what "
                            "happens when b² - 4ac is 0 or negative."],
                 "If a is 0 there is no x² term, and we cannot divide by 0. The ± comes from "
                 "taking square roots.",
                 [words("If b² - 4ac is 0, both signs give the same solution."),
                  words("If b² - 4ac is negative, it has no real square root, so there "
                        "are no real solutions.")]),
    ]


# ---- Block F: both letters squared -----------------------------------

def fractional_points(points):
    """(1, 3) and (-9/5, -13/5)."""
    return " and ".join("(%s, %s)" % (model.exact(x), model.exact(y))
                        for x, y in points)


def cleared(roots):
    """The two brackets, as (a, b, c, d), for two exact roots, 0 first."""
    return tuple(n for r in sorted(roots, key=bool) for n in (Fraction(r).denominator,
                                            -Fraction(r).numerator))


def second_input(p, q, m):
    """Where y = mx + (q - mp) meets the circle through (p, q) again."""
    c = q - m * p
    return Fraction(-2 * m * c, 1 + m * m) - p


def make_whole_line(r):
    """A steep line through two whole-number points of a circle."""
    m = r.choice((2, 3, -2))
    p, q = r.randint(-6, 6), r.randint(-6, 6)
    other = second_input(p, q, m)
    need(other.denominator == 1 and other != p and q - m * p)
    need(p * p + q * q > 4)
    return m, p, q


def make_fraction_line(r):
    """The same, but the second point is not whole."""
    m = r.choice((2, 3, -2))
    p, q = r.randint(1, 5), r.randint(-5, 5)
    other = second_input(p, q, m)
    need(other.denominator > 1 and q and q - m * p
         and abs(q - m * p) <= 9)
    return m, p, q


def make_both(r):
    """x² + ky² = n meets x = my + c at (a, b), with a second fraction."""
    k, m = r.choice((2, 3)), r.choice((2, -2, 3))
    a, b = r.randint(-5, 5), r.randint(1, 4)
    c = a - m * b
    other = Fraction(-2 * m * c, m * m + k) - b
    need(a and c and abs(c) <= 9 and (m > 0 or c > 0) and other != b and other.denominator > 1)
    return k, m, a, b


def mirror_lines():
    """(p, q, s, t): circle points P(p, q) and Q(-s, ±t), one line rising.

    t > q, so only Q(-s, -t) is below P's left. The y-intercept is whole.
    """
    found = []
    for p in range(1, 13):
        for q in range(1, 13):
            for s in range(1, 13):
                t = isqrt(max(p * p + q * q - s * s, 0))
                if s * s + t * t == p * p + q * q and t > q and (
                        p * (q + t)) % (p + s) == 0 and (p, q) != (5, 10):
                    found.append((p, q, s, t))
    return tuple(found)


MIRRORS = mirror_lines()


def line_and_circle(m, p, q):
    """A question on the circle through (p, q) and y = mx + c."""
    c, size = q - m * p, p * p + q * q
    other = second_input(p, q, m)
    points = [(Fraction(p), Fraction(q)), (other, m * other + c)]
    product = cleared([p, other])
    rule = 1 + m * m, 2 * m * c, c * c - size
    small = gcd(gcd(rule[0], rule[1]), rule[2])
    steps = [maths("x² + (%s)² = %d" % (linear(m, c), size)),
             maths(equation(rule))]
    if small > 1:
        steps.append(maths(equation(tuple(n // small for n in rule))))
    return question(
        "circle_line", ["Solve these simultaneous equations.",
                        "x² + y² = %d" % size, "y = %s" % linear(m, c)],
        fractional_points(points), steps + solved_lines(product)
        + [words("Put each value of x into the line to find y.")])


def s17_both_squared(rng):
    first = chosen(rng, (2, 4, 3), make_whole_line)
    second = chosen(rng, (2, 1, 3), make_fraction_line)
    k, m, a, b = chosen(rng, (2, 2, 1, 1), make_both)
    p, q, s, t = chosen(rng, (5, 5, 1, 7), lambda r: r.choice(MIRRORS))
    need(first[1] ** 2 + first[2] ** 2 != second[1] ** 2 + second[2] ** 2)

    c, size = a - m * b, a * a + k * b * b
    other = Fraction(-2 * m * c, m * m + k) - b
    points = [(Fraction(a), Fraction(b)), (m * other + c, other)]
    rule = m * m + k, 2 * m * c, c * c - size
    small = gcd(gcd(rule[0], rule[1]), rule[2])
    line = (linear(m, c) if m > 0 else "%d - %dx" % (c, -m)).replace("x", "y")
    in_y = lambda n: equation(n).replace("x", "y")
    product = cleared([b, other])
    third = question(
        "both_squared", ["Solve these simultaneous equations.",
                         "x² + %dy² = %d" % (k, size), "x = %s" % line],
        fractional_points(points),
        [words("x is already the subject, so replace x."),
         maths("(%s)² + %dy² = %d" % (line, k, size)), maths(in_y(rule))]
        + ([maths(in_y(tuple(n // small for n in rule)))] if small > 1 else [])
        + [maths("%s = 0" % factored(product).replace("x", "y")),
           words(model.solution_text(model.roots(product)).replace("x", "y"))])

    gradient = Fraction(q + t, p + s)
    k4 = q - gradient * p
    fourth = question(
        "circle_gradient",
        ["The centre of a circle is (0, 0). P(%d, %d) and Q are points on the "
         "circle. The x-coordinate of Q is %d." % (p, q, -s),
         "The straight line through P and Q has a positive gradient. It crosses "
         "the y-axis at (0, k). Find the value of k."],
        "k = %d" % k4,
        [maths("%d² + %d² = %d" % (p, q, p * p + q * q)),
         maths("y² = %d - %d = %d" % (p * p + q * q, s * s, t * t)),
         words("So Q is (%d, %d) or (%d, %d)." % (-s, t, -s, -t)),
         words("P is lower than (%d, %d), so that line goes down. Q must be "
               "(%d, %d)." % (-s, t, -s, -t)),
         maths("(%d + %d)/(%d + %d) = %s" % (q, t, p, s,
                                              model.exact(gradient))),
         maths("%d - %s × %d = %d" % (q, model.exact(gradient), p, k4))])
    return [line_and_circle(*first), line_and_circle(*second), third, fourth]


# ---- Public teaching stages ------------------------------------------

BUILDERS = (
    s01_three_ways, s02_find, s03_method, s04_change,
    s05_rectangle, s06_border, s07_missing_sides, s08_greatest,
    s09_same_output, s10_meet, s11_how_many, s12_circle,
    s13_rebuild, s14_claims, s15_review, s16_derive, s17_both_squared,
)

signature = ladder_kit.signature


def linked(seed):
    """Stage 1 returns to Completing the Square's reference quadratic."""
    return {"reference": quadratics_square.linked(seed)["reference"]}


def sections(seed):
    link = linked(seed)
    builders = [(lambda rng: s01_three_ways(rng, link)) if b is s01_three_ways else b
                for b in BUILDERS]
    yield from ladder_kit.vary(
        "quadratics.connected", builders, plan.STAGES, seed, plan.expected_form)
