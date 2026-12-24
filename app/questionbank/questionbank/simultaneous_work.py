"""Shared pieces for the simultaneous equations builders.

Role: generate · Part of: questionbank/simultaneous · Pure

question() makes one position. solve_pair() makes one that ends in a complete
elimination. The makers return a function of a Random: they draw the answer
and the coefficients, build both equations back from them, and refuse a draw
that would change what the question is for.

Figures (a student figure never holds an answer unless the plan supplies it)
    equations     one or more equations, large, above a stage or in colour
    collections   rows of objects with totals
    columns       objects above matching columns of algebra
    grid_table    a table with a heading for each column. None is a blank
    working       aligned rows and lines. See simultaneous_model.eliminate
    line_graph    straight lines on a numbered grid
    rectangle_area, graph_task  shared with the Quadratics family
"""

from math import gcd

from . import simultaneous_model as model
from . import simultaneous_plan as plan
from .expanding_questions import maths, words
from .quadratics_factorising import chosen, need
from .simultaneous_model import Equation


LARGEST_TOTAL = 60       # an original equation's number, for easy arithmetic


# ---- Questions -------------------------------------------------------

def question(code, prompt, result, steps=(), figure=None, worked=None):
    item = {
        "form": plan.form_id(code),
        "version": plan.VERSION,
        "expression": prompt[-1],
        "prompt": list(prompt),
        "result": str(result),
        "teaching_steps": list(steps),
    }
    if figure is not None:
        item["figure"] = figure
    if worked is not None:
        item["explanation_figure"] = worked
    return item


def values(x, y, names=("x", "y")):
    return "%s = %s, %s = %s" % (names[0], model.number(x),
                                 names[1], model.number(y))


def working(lines, names=("x", "y")):
    """The worked drawing. names are the letters in the two columns."""
    figure = {"kind": "working", "lines": list(lines)}
    if tuple(names) != ("x", "y"):
        figure["names"] = list(names)
    return figure


def rows(*equations, **marks):
    """Aligned equations. marks: under, strike, match ("x" or "y")."""
    return working([dict({"row": e.stored()}, **marks) for e in equations])


def texts(*lines):
    """Lines of working lined up on their equals signs."""
    return working([{"line": line} for line in lines])


def solve_pair(code, first, second, unknown, prompt=None, result=None,
               figure=None, before=(), notes=(), **options):
    """A question whose answer is a complete elimination.

    prompt   lines to print. The two equations unless the question adds words
    before   steps that come first, such as organising the equations
    notes    the same for the worked drawing
    """
    way = model.eliminate(first, second, unknown, **options)
    names = options.get("names", ("x", "y"))
    return question(
        code, prompt or [first.text(), second.text()],
        result or values(*way.solution, names=names),
        list(before) + way.steps, figure, working(list(notes) + way.lines, names))


def note(text):
    return {"note": text}


# ---- Drawing pairs of equations --------------------------------------

def total_fits(*equations):
    return all(abs(e.c) <= LARGEST_TOTAL for e in equations)


def signs_of(equations):
    return tuple(1 if e.c > 0 else -1 if e.c < 0 else 0 for e in equations)


def build(coefficients, x, y):
    return tuple(Equation.through(a, b, x, y) for a, b in coefficients)


def matched(unknown="y", signs=(1, 1), sizes=(2, 5), kept=(1, 7), gap=None,
            kept_signs=(1, 1), xs=(1, 6), ys=(1, 6), totals=(1, 1), test=None):
    """Pairs with exactly one matching variable, so nothing needs multiplying.

    unknown     the variable whose coefficients match, signs its two signs
    kept        the range for the other variable's coefficients
    gap         what is left after combining: a function of that coefficient
    totals      the signs wanted on the right-hand sides, or None
    """
    def make(r):
        size = r.randint(*sizes)
        p, q = r.randint(*kept) * kept_signs[0], r.randint(*kept) * kept_signs[1]
        same = [(p, signs[0] * size), (q, signs[1] * size)]
        if unknown == "x":
            same = [(b, a) for a, b in same]
        x, y = r.randint(*xs), r.randint(*ys)
        need((x, y) != (1, 1))           # too easy to guess
        first, second = build(same, x, y)
        need(list(model.matching(first, second)) == [unknown])
        left = p - q if signs[0] == signs[1] else p + q
        need(left and (gap is None or gap(left)))
        need(total_fits(first, second))
        need(totals is None or signs_of((first, second)) == totals)
        need(test is None or test(first, second, x, y))
        return first, second
    return make


def scaled_once(unknown, row, signs=(1, 1), times=(2, 4), kept=(1, 7),
                kept_signs=(1, 1), xs=(1, 6), ys=(1, 6), left=None,
                totals=(1, 1), test=None):
    """Pairs where multiplying one named row, and only that, makes a match."""
    def make(r):
        k, small = r.randint(*times), r.randint(1, 3)
        sizes = (small, small * k) if row == 0 else (small * k, small)
        p, q = r.randint(*kept) * kept_signs[0], r.randint(*kept) * kept_signs[1]
        pairs = [(p, signs[0] * sizes[0]), (q, signs[1] * sizes[1])]
        if unknown == "x":
            pairs = [(b, a) for a, b in pairs]
        x, y = r.randint(*xs), r.randint(*ys)
        need((x, y) != (1, 1))           # too easy to guess
        first, second = build(pairs, x, y)
        need(max(sizes) <= 9 and not model.matching(first, second))
        need(model.single_multipliers(first, second) == [(unknown, row, k)])
        scale = (k, 1) if row == 0 else (1, k)
        way = model.eliminate(first, second, unknown, scale)
        over = way.left.a or way.left.b
        need(left is None or left(over))
        need(abs(over) <= 25 and total_fits(first, second))
        need(totals is None or signs_of((first, second)) == totals)
        need(test is None or test(first, second, x, y))
        return first, second, scale
    return make


def least_scale(p, q):
    """The smallest multipliers that make two coefficients the same size."""
    p, q = abs(p), abs(q)
    shared = gcd(p, q)
    return q // shared, p // shared


def scaled_both(unknown, signs=(1, 1), shared=False, kept_signs=(1, 1),
                xs=(1, 6), ys=(1, 6), left=None, totals=(1, 1), test=None,
                most=7):
    """Pairs that need both rows multiplied, whichever variable goes.

    shared: the matching coefficients have a common factor, so the lowest
    common multiple is smaller than their product.
    """
    def make(r):
        p, q = r.randint(2, 9 if shared else 5), r.randint(2, 9 if shared else 5)
        s, t = r.randint(2, most), r.randint(2, most)
        need((gcd(p, q) > 1) == shared and max(p, q) * least_scale(p, q)[
            0 if p > q else 1] <= 36)
        pairs = [(kept_signs[0] * s, signs[0] * p), (kept_signs[1] * t, signs[1] * q)]
        if unknown == "x":
            pairs = [(b, a) for a, b in pairs]
        x, y = r.randint(*xs), r.randint(*ys)
        need((x, y) != (1, 1))           # too easy to guess
        first, second = build(pairs, x, y)
        need(model.determinant(first, second) and not model.matching(first, second))
        need(not model.single_multipliers(first, second))
        scale = least_scale(p, q)
        way = model.eliminate(first, second, unknown, scale)
        over = way.left.a or way.left.b
        need(left is None or left(over))
        need(abs(over) <= 30 and total_fits(first, second))
        need(totals is None or signs_of((first, second)) == totals)
        need(test is None or test(first, second, x, y))
        return first, second, scale
    return make


def signed_term(coefficient, letter):
    """+2y or -2y. The sign belongs to the term."""
    return ("+" if coefficient > 0 else "") + model.term(coefficient, letter)


def listed(first, second, unknown):
    """"+2y and +2y", or "4x and 4x" where x comes first in both rows."""
    p, q = first.coefficient(unknown), second.coefficient(unknown)
    show = signed_term if unknown == "y" or p < 0 or q < 0 else model.term
    return "%s and %s" % (show(p, unknown), show(q, unknown))