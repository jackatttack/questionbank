"""Completing the square v1: all 29 stages (blocks A-G).

Role: generate · Part of: questionbank/quadratics · Pure

Built to docs/QUADRATICS_SQUARE.txt. Every builder takes rng: None
returns the authored Set A; a Random gives a fresh set that keeps each
position's teaching purpose. Expressions are built backwards from
a(x + p)² + q, held as the square (a, p, q).

An unadjusted bracket is never printed as equal to the original. The key
says "Try 2(x + 3)²" and only writes an equality after the adjustment.

Examples that several stages return to come from linked(seed):
    goal       stage 5's numbers, which stage 6 reuses with algebra
    teacher    stages 10-12, 19 Q3 and 26 Q3
    outside    stage 10 Q2-Q4, then the brackets in stage 11
    reference  stage 21, then 25 Q4
    solving    stage 24
    shared     the family's equation that integer brackets cannot solve

Figures:
    missing_corner   (x + n)² as x², two strips and the corner, printed
                     above stage 6. corner says whether to show its value.
    copies           a copies of the same square, above stage 12
    adjustment       the constant made, the goal and the step (key only)
    expansion_grid   the shared multiplication grid (key only)
    graph_task       the approved graph
"""

from fractions import Fraction
from functools import partial
from math import isqrt
from random import Random

from . import ladder_kit
from . import quadratic_model as model
from . import quadratic_search as search
from . import quadratics_square_plan as plan
from .expanding_questions import maths, words
from .expansion import linear, polynomial
from .quadratics_factorising import chosen, need
from .quadratics_graphs import (BLANK_AXES, around, at, curve, sketch_answer, task,
                                turn_note)


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION


# ---- Settings (editable) ---------------------------------------------

HALF = Fraction(1, 2)
SQUARE_FREE = (2, 3, 5, 6, 7, 10, 11, 13, 14, 15, 17, 19)
SET_A_LINK = {
    "goal": (3, (13, 5, 0, -7)),
    "teacher": (2, 3, -11),
    "outside": ((3, 2, -17), (4, -3, -35), (-2, -4, 35)),
    "reference": (3, 2),                   # (x - 3)² - 2², roots 1 and 5
    "solving": (1, 3, -7),
}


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


def expanded(square):
    return polynomial(*model.from_square(square))


def equation(square):
    return expanded(square) + " = 0"


def wrapped(value):
    """A number that is safe to subtract or multiply by."""
    text = model.exact(value)
    return "(%s)" % text if Fraction(value) < 0 else text


def difference(goal, made):
    return "%s - %s = %s" % (model.exact(goal), wrapped(made),
                             model.exact(goal - made))


def taken_out(square):
    """2(x² + 6x) + 7"""
    a, p, _ = square
    goal = model.from_square(square)[2]
    return "%s(%s)%s" % (model.multiplier(a), polynomial(1, model.plain(2 * p), 0),
                         model.signed(goal))


def made_line(a, p):
    """2 × 9 = 18"""
    return "%s × %s = %s" % (a, model.exact(p * p), model.exact(a * p * p))


def adjusting(square):
    """The full argument: choose, see what is made, then adjust."""
    a, p, q = square
    _, b, goal = model.from_square(square)
    made = a * p * p
    middle = model.plain(2 * p)
    if a == 1:
        steps = [words("Half of %s is %s, so try %s."
                       % (middle, model.exact(p), model.square_text((1, p, 0)))),
                 words("This makes the constant %s. The goal is %s."
                       % (model.exact(made), goal))]
    else:
        steps = [maths(taken_out(square)),
                 words("Half of %s is %s, so try %s."
                       % (middle, model.exact(p), model.square_text((a, p, 0)))),
                 words("The constant it makes is %s." % made_line(a, p)),
                 words("The goal is %s." % goal)]
    return steps + [maths(difference(goal, made))]


def completing(code, square, ask="Complete the square."):
    return question(code, [ask, expanded(square)], model.square_text(square),
                    adjusting(square))


def zero_input(square):
    return "x = " + model.exact(-square[1])


def extreme(square):
    kind = "Minimum" if square[0] > 0 else "Maximum"
    return "%s %s, when %s" % (kind, model.exact(square[2]), zero_input(square))


def square_size(square):
    """The value of the squared bracket at a root."""
    return Fraction(-square[2], square[0])


def solving_steps(square, start=True):
    """From the completed square to the last line before the answer."""
    a, p, q = square
    size = square_size(square)
    alone = model.square_text((1, p, 0))
    steps = [maths("%s = 0" % model.square_text(square))] if start and q else []
    if a != 1 and q:
        steps.append(maths("%s = %s" % (model.square_text((a, p, 0)), model.exact(-q))))
    steps.append(maths("%s = %s" % (alone, model.exact(size))))
    if size <= 0:
        return steps
    top, bottom = isqrt(size.numerator), isqrt(size.denominator)
    left = model.bracket(p)
    if top * top == size.numerator and bottom * bottom == size.denominator:
        return steps + [maths("%s = ±%s" % (left, model.exact(Fraction(top, bottom))))]
    if bottom * bottom == size.denominator and bottom > 1:
        return steps + [maths("%s = ±(sqrt(%d))/%d" % (left, size.numerator, bottom))]
    return steps + [maths("%s = ±sqrt(%s)" % (left, model.exact(size)))]


def solving(code, square, shown=None, ask="Solve"):
    """An equation solved from its completed square."""
    steps = solving_steps(square)
    return question(code, [ask, shown or equation(square)],
                    model.surd_roots(square) or "No real solutions.", steps)


# ---- Figures ----------------------------------------------------------

def corner_figure(n, shown):
    return {"kind": "missing_corner", "n": n, "corner": shown}


def bracket_grid(p, focus):
    """(x + p)² in the shared multiplication grid. p may be negative."""
    middle = linear(p, 0)
    return {"kind": "expansion_grid", "rows": ["x", str(p)], "columns": ["x", str(p)],
            "cells": [["x²", middle], [middle, str(p * p)]], "focus": focus}


def copies_figure(a, n, shown):
    return {"kind": "copies", "copies": a, "n": n, "corner": shown}


def adjustment_figure(made, goal):
    return {"kind": "adjustment", "made": made, "goal": goal}


def square_graph(square, **extra):
    """The approved graph with its turning point marked and named."""
    rule = model.from_square(square)
    h, k = model.turning_point(rule)
    marks = [[model.plain(h), model.plain(k)]]
    return task(curve(rule, points=marks, notes=[turn_note(rule)], **extra))


def two_ways_graph(square):
    """Two roots the same distance either side of the axis."""
    rule = model.from_square(square)
    found = model.crossings(rule)
    _, p, _ = square
    marks = [[x, 0] for x in found]
    reach = max(3, int(found[1] + p) + 2)
    return task(curve(rule, around(rule, reach), points=marks, axis=-p))


# ---- Squares with a chosen shape -------------------------------------

def any_sign(r, low, high):
    return r.choice((-1, 1)) * r.randint(low, high)


def make_square(multipliers, brackets, adjustments):
    def make(r):
        square = r.choice(multipliers), r.choice(brackets), r.choice(adjustments)
        need(abs(model.from_square(square)[2]) <= 60)
        return square
    return make


def spread(low, high, sign=1):
    return [sign * n for n in range(low, high + 1)]


def both(low, high):
    return spread(low, high) + spread(low, high, -1)


def make_goal(r):
    n = r.randint(3, 7)
    size = n * n
    return n, (size + r.randint(2, 9), r.randint(1, size - 1), 0, -r.randint(2, 9))


def make_outside(r):
    """Three expressions whose goal numbers stay small."""
    rows = []
    for a, sign in ((3, 1), (4, -1), (-2, -1)):
        p = sign * r.randint(2, 5)
        goal = r.choice((-1, 1)) * r.randint(1, 9)
        rows.append((a, p, goal - a * p * p))
    need(len({abs(p) for _, p, _ in rows}) == 3)
    return tuple(rows)


def make_teacher(r):
    """Two copies of the square, a small positive goal and irrational roots."""
    p, goal = r.randint(2, 6), r.randrange(1, 10, 2)
    square = 2, p, goal - 2 * p * p
    need(square[2] < 0)
    need(isqrt(2 * p * p - goal) ** 2 != 2 * p * p - goal)
    return square


def linked(seed):
    """Everything a later stage returns to, drawn once per seed."""
    constant, middle = search.shared_case(seed)
    link = {"shared": model.complete((1, middle, constant))}
    if seed == 0:
        link.update(SET_A_LINK)
        return link
    rng = Random("quadratics.square.linked.%d" % seed)
    link["goal"] = chosen(rng, None, make_goal)
    link["teacher"] = chosen(rng, None, make_teacher)
    link["outside"] = chosen(rng, None, make_outside)
    link["reference"] = chosen(rng, None, lambda r: r.choice(
        ((2, 1), (3, 2), (4, 2), (4, 3), (5, 3), (5, 4), (6, 3), (7, 3))))
    link["solving"] = chosen(rng, None, lambda r: make_irrational(
        (1,), spread(2, 6))(r))
    return link


def make_irrational(multipliers, brackets):
    """Whole p, and (x + p)² equal to a number with no square factor."""
    def make(r):
        a, p, size = r.choice(multipliers), r.choice(brackets), r.choice(SQUARE_FREE)
        square = a, p, -a * size
        goal = model.from_square(square)[2]
        need(goal != 0 and abs(goal) <= 40)
        return square
    return make


# ---- Block A: understanding squared brackets -------------------------

def s01_itself(rng):
    n = chosen(rng, 3, lambda r: r.randint(2, 9))
    plus, minus = "(x + %d)" % n, "(x - %d)" % n
    return [
        question("expand", ["Write %s² as two brackets multiplied together." % plus],
                 plus + plus),
        question("expand", ["Expand and simplify", plus + plus],
                 polynomial(1, 2 * n, n * n),
                 [maths("x² + %dx + %dx + %d" % (n, n, n * n))]),
        question("expand", ["Expand and simplify", minus + "²"],
                 polynomial(1, -2 * n, n * n),
                 [maths(minus + minus),
                  maths("x² - %dx - %dx + %d" % (n, n, n * n))]),
        question("expand_error",
                 ["A student writes %s² = x² + %d." % (plus, n * n),
                  "What is missing? Explain."],
                 "The middle term, %dx, is missing." % (2 * n),
                 [words("Two of the four products contain x."),
                  maths("%dx + %dx = %dx" % (n, n, 2 * n))],
                 worked=bracket_grid(n, [[0, 1], [1, 0]])),
    ]


def s02_middle(rng):
    a, b, c = chosen(rng, (4, 7, 10), lambda r: tuple(r.sample(range(2, 13), 3)))
    return [question("middle", ["What is the coefficient of x?",
                                model.square_text((1, p, 0))], 2 * p,
                     [maths("%dx %s %dx = %dx" % (p, "+" if p > 0 else "-", abs(p),
                                                  2 * p))])
            for p in (a, b, -a, -c)]


def s03_backwards(rng):
    a, b, c, d = chosen(rng, (5, 8, 6, 9),
                        lambda r: tuple(r.sample(range(2, 13), 4)))
    fill = "Fill in the missing number."
    rows = [question("half", [fill, "(x %s □)² has the middle term %dx."
                              % ("+" if p > 0 else "-", 2 * p)], abs(p),
                     [words("Squaring the bracket doubles the number, so halve %d."
                            % abs(2 * p))]) for p in (a, b, -c)]
    rows.append(question("half", ["Write the squared bracket that has the middle term "
                                  "-%dx." % (2 * d)], "(x - %d)²" % d,
                         [words("Half of -%d is -%d." % (2 * d, d))]))
    return rows


def s04_constant(rng):
    a, b, c = chosen(rng, (5, 8, 6), lambda r: tuple(r.sample(range(2, 13), 3)))
    rows = [question("constant", ["What constant does this make?",
                                  model.square_text((1, p, 0))], p * p,
                     [maths("%s × %s = %d" % (wrapped(p), wrapped(p), p * p))])
            for p in (a, -a, -b)]
    rows.append(question("constant_error",
                         ["A student says that (x - %d)² makes the constant -%d."
                          % (c, c * c), "Explain the mistake."],
                         "Two negatives multiply to make a positive. The constant is %d."
                         % (c * c), [maths("(-%d) × (-%d) = %d" % (c, c, c * c))]))
    return rows


# ---- Block B: making adjustments -------------------------------------

def s05_goal(rng, link):
    n, goals = link["goal"]
    made = n * n
    return [question("goal", ["Fill in the missing number.", "%d + □ = %d" % (made, g)],
                     g - made, [words("Goal number minus the number you have:"),
                                maths(difference(g, made))],
                     worked=adjustment_figure(made, g)) for g in goals]


def s06_adjust(rng, link):
    n, goals = link["goal"]
    made = n * n
    rows = []
    for g in goals:
        square = 1, n, g - made
        rows.append(question(
            "adjust", ["Fill in the missing number.",
                       "%s = (x + %d)² + □" % (expanded(square), n)], g - made,
            [maths("(x + %d)² = x² + %dx + %d" % (n, 2 * n, made)),
             maths(difference(g, made)),
             maths("%s = %s" % (expanded(square), model.square_text(square)))]))
    rows[0]["figure"] = dict(corner_figure(n, True), above=True)
    return rows


def s07_choose(rng):
    p, over, under = chosen(rng, (4, 3, -9), lambda r: (
        r.randint(3, 8), r.randint(1, 9), -r.randint(2, 15)))
    need(p * p + under != 0)
    first, second = (1, p, over), (1, p, under)
    start = polynomial(1, 2 * p, 0)
    ask = "Complete the square."
    return [
        question("bracket", ["Which squared bracket starts with %s when you expand it?"
                             % start], model.square_text((1, p, 0)),
                 [words("Half of %d is %d." % (2 * p, p))]),
        question("constant", ["Expand your squared bracket for %s." % start,
                              "What constant does it make?"], p * p,
                 [maths("(x + %d)² = %s" % (p, polynomial(1, 2 * p, p * p)))]),
        question("monic", ["Use your squared bracket to complete the square.",
                           expanded(first)], model.square_text(first), adjusting(first)),
        completing("monic", second, ask),
    ]


def s08_negative(rng):
    p, over, under = chosen(rng, (3, 3, -5), lambda r: (
        r.randint(2, 8), r.randint(1, 9), -r.randint(1, 12)))
    third = chosen(rng, (1, -5, -27), lambda r: (
        lambda n: (1, -n, -r.randint(1, 9) - n * n))(r.randint(2, 7)))
    n, goal = chosen(rng, (4, 3), lambda r: (r.randint(3, 8), r.randint(1, 8)))
    need(p * p + under != 0 and -third[1] != p and n not in (p, -third[1]))
    right = (1, -n, goal - n * n)
    wrong = (1, -n, goal + n * n)
    rows = [
        completing("monic", (1, -p, over)), completing("monic", (1, -p, under)),
        completing("monic", third),
        question("monic_error",
                 ["A student writes", "%s = %s" % (expanded(right),
                                                   model.square_text(wrong)),
                  "Find the mistake and correct it."],
                 "They added %d instead of taking it away. The answer is %s."
                 % (n * n, model.square_text(right)),
                 [words("The square makes %d. The goal is %d." % (n * n, goal)),
                  maths(difference(goal, n * n))]),
    ]
    rows[0]["explanation_figure"] = bracket_grid(-p, [[1, 1]])
    return rows


def s09_practice(rng):
    a, q = chosen(rng, (6, 4), lambda r: (r.randint(5, 9), r.randint(1, 9)))
    b, s = chosen(rng, (7, -19), lambda r: (r.randint(5, 9), -r.randint(2, 20)))
    c = chosen(rng, 2, lambda r: r.randint(2, 9))
    d = chosen(rng, 8, lambda r: r.randint(4, 10))
    need(len({a, b, c, d}) == 4)
    rows = [completing("monic", square, "Complete the square.") for square in
            ((1, a, q), (1, -b, s), (1, c, -c * c), (1, -d, 0))]
    rows[3]["teaching_steps"].append(words("No adjustment is needed. It is already a "
                                           "perfect square."))
    return rows


# ---- Block C: non-monic quadratics -----------------------------------

def s10_multiplier(rng, link):
    return [question("multiplier", ["Take %d out of the x² and x terms." % square[0],
                                    expanded(square)], taken_out(square),
                     [words("Leave %s outside. It is still the goal number."
                            % model.exact(model.from_square(square)[2]))])
            for square in (link["teacher"],) + link["outside"]]


def s11_remember(rng, link):
    return [question("scaled", ["What constant does this make?",
                                model.square_text((a, p, 0))], made_line(a, p),
                     [words("The bracket makes %d. Then multiply by %d." % (p * p, a))])
            for a, p, _ in (link["teacher"],) + link["outside"]]


def s12_step_by_step(rng, link):
    square = link["teacher"]
    a, p, q = square
    goal = model.from_square(square)[2]
    made, text = a * p * p, expanded(square)
    rows = [
        question("multiplier", ["Start to complete the square. Take %d out of the x² and "
                                "x terms." % a, text], taken_out(square)),
        question("candidate", ["Which squared bracket, with %d in front, makes the right "
                               "x² and x terms?" % a, text],
                 model.square_text((a, p, 0)),
                 [words("Half of %d is %d." % (2 * p, p)),
                  words("This is only a try. It does not equal the original yet.")]),
        question("adjustment", ["What constant does your squared bracket make? What is "
                                "the goal? What adjustment do you need?", text],
                 "It makes %d. The goal is %d. The adjustment is %d." % (made, goal, q),
                 [maths(made_line(a, p)), maths(difference(goal, made))],
                 worked=copies_figure(a, p, True)),
        question("verify", ["Write the completed square. Then expand it to check.", text],
                 model.square_text(square),
                 [maths("%d(%s)%s" % (a, polynomial(1, 2 * p, p * p), model.signed(q))),
                  maths("= %s%s" % (polynomial(a, 2 * a * p, made), model.signed(q))),
                  maths("= " + text)]),
    ]
    rows[0]["figure"] = dict(copies_figure(a, p, False), above=True)
    return rows


def make_general(sign):
    def make(r):
        a, p = r.choice((2, 3, 4, 5)), sign * r.randint(1, 5)
        goal = r.choice(both(1, 15))
        need(a * p * p <= 60 and goal != a * p * p)
        return a, p, goal - a * p * p
    return make


def s13_positive(rng):
    first = chosen(rng, (2, 2, 5), make_general(1))
    second = chosen(rng, (3, -2, -7), make_general(-1))
    third = chosen(rng, (4, 3, -38), make_general(1))
    last = chosen(rng, (3, 3, -23), make_general(1))
    a, p, q = last
    goal = model.from_square(last)[2]
    need(p > 1 and len({first[:2], third[:2], last[:2]}) == 3)
    wrong = a, p, goal - p * p
    rows = [completing("general", s) for s in (first, second, third)]
    rows.append(question(
        "general_error", ["A student writes", "%s = %s" % (expanded(last),
                                                           model.square_text(wrong)),
                          "Explain the mistake and correct it."],
        "They forgot to multiply %d by %d. The answer is %s."
        % (p * p, a, model.square_text(last)),
        [words("The constant it makes is %s." % made_line(a, p)),
         maths(difference(goal, a * p * p))]))
    return rows


def make_half(a, signs=(1, -1)):
    """A bracket ending in a half, such as x + 5/2."""
    def make(r):
        p = r.choice(signs) * r.choice((1, 3, 5, 7)) * HALF
        goal = r.choice(both(1, 7))
        return a, p, goal - a * p * p
    return make


def s14_harder(rng):
    first = chosen(rng, (-1, -4, 19), make_square((-1,), spread(2, 7, -1), both(2, 20)))
    second = chosen(rng, (-2, 3, 19), make_square((-2, -3), spread(1, 5), both(2, 20)))
    third = chosen(rng, (1, 5 * HALF, Fraction(-21, 4)), make_half(1))
    fourth = chosen(rng, (2, 3 * HALF, Fraction(-7, 2)), make_half(2))
    need(all(model.from_square(s)[2] for s in (first, second)))
    return [completing("general", first), completing("general", second),
            completing("fraction", third), completing("fraction", fourth)]


# ---- Block D: clever input choice ------------------------------------

def s15_smallest(rng):
    a, b, c = chosen(rng, (3, 5, 7), lambda r: tuple(r.sample(range(2, 12), 3)))
    step = chosen(rng, 2, lambda r: r.randint(1, 4))
    ask = "What is the smallest possible value? Which input gives it?"
    rows = [question("smallest", [ask, model.square_text((1, p, 0))],
                     "0, when %s" % zero_input((1, p, 0)),
                     [words("Every other input gives a positive answer.")])
            for p in (0, -a, b)]
    rows.append(question("smallest_error",
                         ["A student says that (x - %d)² is negative when x is smaller "
                          "than %d." % (c, c), "Explain the mistake."],
                         "The bracket is negative, but its square is not.",
                         [words("For example, x = %d gives (-%d)² = %d."
                                % (c - step, step, step * step))]))
    return rows


def s16_controlling(rng):
    h, k = chosen(rng, (3, 5), lambda r: (r.randint(2, 6), r.randint(1, 9)))
    step = chosen(rng, 1, lambda r: r.choice([n for n in (1, 2, 3) if n != h]))
    square = 1, -h, k
    rule = "y = " + model.square_text(square)
    either = step * step + k
    return [
        question("output", [rule, "Find y when x = 0."], "y = %d" % (h * h + k),
                 [maths("(-%d)² + %d = %d" % (h, k, h * h + k))]),
        question("output", [rule, "Find y when x = %d and when x = %d."
                            % (h - step, h + step)], "y = %d both times" % either,
                 [maths("(-%d)² + %d = %d" % (step, k, either)),
                  maths("%d² + %d = %d" % (step, k, either))]),
        question("input", [rule, "Which input makes the squared bracket zero?"],
                 "x = %d" % h, [maths("%d - %d = 0" % (h, h))]),
        question("explain_minimum", [rule, "What is the smallest possible output? "
                                     "Explain why it cannot be any smaller."],
                 "%d. The square is never negative, so it can never take y below %d."
                 % (k, k), [words("At x = %d the square is zero, so y = %d." % (h, k))],
                 worked=square_graph(square)),
    ]


def s17_minimum(rng):
    first = chosen(rng, (1, 2, 7), make_square((1,), spread(1, 9), spread(1, 12)))
    second = chosen(rng, (1, -6, -4), make_square((1,), spread(1, 9, -1),
                                                  spread(1, 12, -1)))
    third = chosen(rng, (3, 4, 1), lambda r: (r.randint(2, 6), r.randint(1, 9),
                                              r.randint(1, 9)))
    a, h, k = chosen(rng, (5, 8, 3), lambda r: (r.randint(2, 6), r.randint(1, 9),
                                                r.randint(2, 9)))
    last = a, -h, k
    rows = [question("extreme", ["Find the minimum value of y, and the value of x that "
                                 "gives it.", "y = " + model.square_text(square)],
                     extreme(square)) for square in (first, second, third)]
    rows.append(question("extreme_error",
                         ["A student says that the minimum value of y = %s is %d, because "
                          "the %d multiplies the %d."
                          % (model.square_text(last), a * k, a, k),
                          "Explain the mistake and correct it."],
                         "The %d only multiplies the square. %s." % (a, extreme(last)),
                         [words("When x = %d, the square is zero and y = %d." % (h, k))]))
    return rows


def s18_maximum(rng):
    h = chosen(rng, 3, lambda r: r.randint(2, 9))
    third = chosen(rng, (-1, 2, 9), make_square((-1,), spread(1, 9), spread(1, 12)))
    fourth = chosen(rng, (-4, -5, -3), lambda r: (
        -r.randint(2, 6), -r.randint(1, 9), -r.randint(1, 9)))
    ask = "Find the maximum value of y, and the value of x that gives it."
    return [
        question("extreme", ["What is the largest possible value? Which input gives it?",
                             "-x²"], "0, when x = 0",
                 [words("x² is never negative, so -x² is never positive.")]),
        question("compare", ["Compare the smallest possible value of (x - %d)² with the "
                             "largest possible value of -(x - %d)²." % (h, h)],
                 "They are both 0, when x = %d." % h,
                 [words("The same input makes both brackets zero.")]),
        question("extreme", [ask, "y = " + model.square_text(third)], extreme(third),
                 [words("Every other input takes something away.")]),
        question("extreme", [ask, "y = " + model.square_text(fourth)], extreme(fourth)),
    ]


def s19_why(rng, link):
    first = chosen(rng, (1, 3, 2), make_square((1,), spread(2, 7), spread(1, 12)))
    second = chosen(rng, (1, -4, -9), make_square((1,), spread(2, 7, -1),
                                                  spread(2, 15, -1)))
    last = chosen(rng, (-1, -5, 17), make_square((-1,), spread(2, 6, -1),
                                                 spread(2, 20)))
    need(all(model.from_square(s)[2] for s in (first, second, last)))
    return [question("optimise", ["Complete the square. Then find the minimum value of y."
                                  if square[0] > 0 else
                                  "Complete the square. Then find the maximum value of y.",
                                  "y = " + expanded(square)],
                     "y = %s. %s." % (model.square_text(square), extreme(square)),
                     adjusting(square))
            for square in (first, second, link["teacher"], last)]


# ---- Block E: graphical interpretation -------------------------------

def turning_answer(square):
    a, p, q = square
    return "(%s, %s), %s. Axis %s." % (
        model.exact(-p), model.exact(q), "minimum" if a > 0 else "maximum",
        zero_input(square))


def s20_turning(rng):
    first = chosen(rng, (1, -3, 5), make_square((1,), spread(1, 4, -1), spread(1, 6)))
    second = chosen(rng, (1, 4, -7), make_square((1,), spread(1, 4), spread(1, 8, -1)))
    third = chosen(rng, (-2, -1, 6), make_square((-2, -3), spread(1, 6, -1),
                                                 spread(1, 9)))
    fourth = chosen(rng, (3, 5 * HALF, -4), lambda r: (
        r.randint(2, 4), r.choice((1, 3, 5, 7, 9)) * HALF, -r.randint(1, 9)))
    return [question("turning", ["Write the turning point, its type and the axis of "
                                 "symmetry.", "y = " + model.square_text(square)],
                     turning_answer(square), [words("The bracket is zero when %s."
                                                    % zero_input(square))],
                     worked=square_graph(square) if i < 2 else None)
            for i, square in enumerate((first, second, third, fourth))]


def s21_connecting(rng, link):
    h, reach = link["reference"]
    low, high = h - reach, h + reach
    square = 1, -h, -reach * reach
    rule = model.from_square(square)
    text = "y = " + polynomial(*rule)
    return [
        question("roots", ["Factorise, then write down the roots.", text],
                 "y = (x - %d)(x - %d). The roots are %d and %d."
                 % (low, high, low, high)),
        question("axis", ["Use the roots to find the axis of symmetry.", text],
                 "x = %d" % h, [words("The axis is halfway between the roots."),
                                maths("(%d + %d)/2 = %d" % (low, high, h))]),
        question("monic", ["Complete the square.", text],
                 "y = " + model.square_text(square), adjusting(square)),
        question("sketch", ["Write down the turning point. Sketch the graph and label "
                            "every point where it meets an axis.", text],
                 "Turning point %s. It meets the axes at %s, %s and %s."
                 % (at(h, square[2]), at(low, 0), at(high, 0), at(0, rule[2])),
                 [words("Both routes give the same axis of symmetry, x = %d." % h)],
                 task(dict(BLANK_AXES)), sketch_answer(rule, True)),
    ]


def s22_how_many(rng):
    h, up, down = chosen(rng, (2, 3, 3), lambda r: (
        r.randint(1, 4), r.randint(1, 5), r.randint(1, 5)))
    last = chosen(rng, (-1, 4, -1), make_square((-1, -2), spread(1, 6),
                                                spread(1, 6, -1)))
    need(isqrt(down) ** 2 != down or rng is None)
    ask = "How many different real roots does this have? Explain."
    first, second, third = (1, -h, up), (1, -h, 0), (1, -h, -down)
    rows = []
    for square, answer in (
            (first, "No real roots. The smallest output is %d, which is above zero." % up),
            (second, "One real root. The smallest output is 0, so the graph touches the x-axis."),
            (third, "Two real roots. The smallest output is -%d and the graph opens upwards."
             % down),
            (last, "No real roots. The largest output is %d, which is below zero." % last[2])):
        rule = model.from_square(square)
        marks = [[x, 0] for x in model.crossings(rule)] or [[-square[1], square[2]]]
        rows.append(question("root_count", [ask, "y = " + model.square_text(square)],
                             answer, (), None, task(curve(rule, points=marks))))
    rows[3].pop("explanation_figure")
    return rows


# ---- Block F: solving equations --------------------------------------

def s23_undoing(rng):
    p, size = chosen(rng, (3, 5), lambda r: (r.randint(1, 9), r.randint(2, 9)))
    third = chosen(rng, (1, -4, -7), make_irrational((1,), spread(1, 9, -1)))
    fourth = chosen(rng, (2, -3, -10), make_irrational((2, 3, 4), spread(1, 9, -1)))
    need(p != size)
    first = 1, p, -size * size
    return [
        question("undo", ["Solve", "(x + %d)² = %d" % (p, size * size)],
                 model.surd_roots(first), [maths("x + %d = ±%d" % (p, size))]),
        question("undo", ["Solve", "%s = 0" % model.square_text(first)],
                 model.surd_roots(first), solving_steps(first, False)),
        question("undo", ["Solve", "%s = 0" % model.square_text(third)],
                 model.surd_roots(third), solving_steps(third, False)),
        question("undo", ["Solve", "%s = 0" % model.square_text(fourth)],
                 model.surd_roots(fourth), solving_steps(fourth, False)),
    ]


def s24_ourselves(rng, link):
    square = link["solving"]
    _, p, q = square
    text, left = equation(square), model.bracket(p)
    root = "sqrt(%d)" % -q
    return [
        completing("monic", square, "Complete the square for this expression."),
        question("rewrite", ["Use your completed square to rewrite this equation.", text],
                 "%s = 0" % model.square_text(square)),
        question("isolate", ["Get the squared bracket on its own. Then write both "
                             "possible values of %s." % left, text],
                 "%s = %s or %s = -%s" % (left, root, left, root),
                 [maths("%s = %d" % (model.square_text((1, p, 0)), -q))]),
        question("finish", ["Write both exact solutions.", text],
                 model.surd_roots(square),
                 [words("The whole solution:"), maths(text)]
                 + solving_steps(square), worked=two_ways_graph(square)),
    ]


def s25_independent(rng, link):
    rules = [chosen(rng, authored, make_irrational((1,), brackets))
             for authored, brackets in (((1, 2, -7), spread(1, 5)),
                                        ((1, -4, -11), spread(2, 6, -1)),
                                        ((1, 5, -7), spread(3, 7)))]
    h, reach = link["reference"]
    return [solving("solve", square) for square in rules
            + [(1, -h, -reach * reach)]]


def make_fraction_root(r):
    """-2(x - 2)² + 13: the square equals a half."""
    p, q = -r.randint(1, 5), r.randrange(3, 24, 2)
    square = -2, p, q
    need(model.from_square(square)[2] != 0)
    return square


def s26_non_monic(rng, link):
    first = chosen(rng, (2, 3, -10), make_irrational((2, 3), spread(1, 4)))
    second = chosen(rng, (3, -2, -9), make_irrational((2, 3, 4), spread(1, 4, -1)))
    last = chosen(rng, (-2, -2, 13), make_fraction_root)
    return [solving("solve_general", square)
            for square in (first, second, link["teacher"], last)]


def s27_everything(rng, link):
    n = chosen(rng, 5, lambda r: r.randint(2, 9))
    second = chosen(rng, (1, 2, 5), make_square((1,), both(1, 6), spread(1, 9)))
    third = chosen(rng, (1, -4, -7), make_irrational((1,), spread(2, 7, -1)))
    ask = "Solve by completing the square."
    whole = model.surd_roots(third)
    return [
        question("solve", ["Solve", equation((1, -n, 0))], "x = %d" % n,
                 [maths("(x - %d)² = 0" % n), words("Only 0 has a square of 0.")]),
        question("no_solution", [ask, equation(second)], "No real solutions.",
                 solving_steps(second)
                 + [words("A square is never negative.")]),
        question("unfinished", ["A student solves %s and gets %s."
                                % (equation(third), whole.replace("±", "+")),
                                "Check their work. Have they finished?"],
                 "Their solution is correct, but one is missing. %s." % whole,
                 solving_steps(third)),
        solving("solve_fraction", link["shared"], ask=ask),
    ]


# ---- Block G: independent consolidation ------------------------------

def make_rational(a):
    def make(r):
        p, reach = any_sign(r, 1, 5), r.randint(1, 4)
        need(abs(p) != reach or a < 0)
        need(p * p <= 6 * reach * reach)       # keeps the sketch's labels apart
        return a, p, -a * reach * reach
    return make


def s28_establish(rng):
    first = chosen(rng, (2, -3, -8), make_rational(2))
    second = chosen(rng, (-3, 2, 12), make_rational(-3))
    h, k = chosen(rng, (4, 7), lambda r: (r.randint(1, 9), r.randint(1, 12)))
    p, q = chosen(rng, (3, 5), lambda r: (r.randint(1, 9), r.randint(1, 12)))

    def ends(square):
        reach = isqrt(square_size(square).numerator)
        return -square[1] - reach, -square[1] + reach

    return [
        question("find_all", ["Find as much as you can about the graph of this rule.",
                              "y = " + model.square_text(first)],
                 "It opens upwards. %s. Axis %s. Roots %d and %d. y-intercept %d."
                 % ((extreme(first), zero_input(first)) + ends(first)
                    + (model.from_square(first)[2],)), solving_steps(first, False),
                 worked=sketch_answer(model.from_square(first), True)
                 if model.from_square(first)[2] else None),
        question("find_all", ["Find the maximum value of y and both roots.",
                              "y = " + model.square_text(second)],
                 "%s. Roots %d and %d." % ((extreme(second),) + ends(second)),
                 solving_steps(second, False)),
        question("create", ["A quadratic has a minimum value of %d when x = %d. Write one "
                            "possible rule for it." % (k, h)],
                 "For example, y = (x - %d)² + %d" % (h, k),
                 [words("Any positive number in front of the square also works.")]),
        question("create", ["A quadratic has the turning point (-%d, %d). A student says "
                            "its rule must be y = (x + %d)² + %d." % (p, q, p, q),
                            "Is this the only possible rule? Explain."],
                 "No. For example, y = 2(x + %d)² + %d has the same turning point."
                 % (p, q),
                 [words("A negative number in front would make it a maximum.")]),
    ]


def s29_review(rng):
    first = chosen(rng, (1, -6, -29), lambda r: (
        lambda n: (1, -n, r.randint(1, 12) - n * n))(r.randint(4, 9)))
    second = chosen(rng, (-2, -4, 7), make_square((-2, -3), spread(2, 4, -1),
                                                  spread(1, 12)))
    third = chosen(rng, (1, 7 * HALF, Fraction(-37, 4)), make_half_root)
    last = chosen(rng, (3, 2, 3), make_square((2, 3, 4), both(1, 3), spread(1, 9)))
    need(model.from_square(second)[2])
    a, p, q = last
    return [
        question("monic", ["Write this in the form (x + p)² + q.", expanded(first)],
                 model.square_text(first), adjusting(first)),
        question("optimise", ["Find the maximum value of this expression.",
                              expanded(second)], extreme(second),
                 adjusting(second) + [maths(model.square_text(second))]),
        solving("solve_fraction", third, ask="Solve by completing the square. Give exact "
                "answers."),
        question("prove", ["A student says that %s can never equal zero." % expanded(last),
                           "Complete the square to decide whether they are right."],
                 "They are right. The smallest possible value is %d." % q,
                 adjusting(last) + [maths(model.square_text(last)),
                                    words("The square is never negative.")]),
    ]


def make_half_root(r):
    """An odd middle term and two irrational solutions."""
    b, c = r.choice((3, 5, 7, 9)), r.randint(1, 9)
    square = b * b - 4 * c
    need(square > 0 and isqrt(square) ** 2 != square)
    return model.complete((1, b, c))


# ---- Public teaching stages ------------------------------------------

BUILDERS = (
    s01_itself, s02_middle, s03_backwards, s04_constant,
    s05_goal, s06_adjust, s07_choose, s08_negative, s09_practice,
    s10_multiplier, s11_remember, s12_step_by_step, s13_positive, s14_harder,
    s15_smallest, s16_controlling, s17_minimum, s18_maximum, s19_why,
    s20_turning, s21_connecting, s22_how_many,
    s23_undoing, s24_ourselves, s25_independent, s26_non_monic, s27_everything,
    s28_establish, s29_review,
)

# Builders that take the per-seed linked examples.
LINKED = (s05_goal, s06_adjust, s10_multiplier, s11_remember, s12_step_by_step,
          s19_why, s21_connecting, s24_ourselves, s25_independent, s26_non_monic,
          s27_everything)

signature = ladder_kit.signature


def sections(seed):
    link = linked(seed)
    builders = [partial(b, link=link) if b in LINKED else b for b in BUILDERS]
    yield from ladder_kit.vary(
        "quadratics.square", builders, plan.STAGES, seed, plan.expected_form)
