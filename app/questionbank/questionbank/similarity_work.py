"""Shared pieces for the Similarity ladder: numbers, questions and pictures.

Role: contracts, generate · Part of: questionbank/similarity · Pure

Every builder takes rng. None gives the authored Set A; a Random gives a
fresh set (pick, chosen and need come from probability_work). Lengths and
scale factors are exact Fractions, so a root is only taken when it is exact.

Figures are public drawing data with kind "similarity" and a study name:

    table      rows of text; the first row is headings, "" is an empty box
    cards      rectangles on one scale, with side labels and optional cuts
    overlay    pairs of rectangles sharing a corner, with both diagonals
    triangles  triangles on one scale, each with three side labels
    plane      named points (geometry_figure) with a list of other givens
    shadow     vertical objects, their shadows and parallel rays
    solids     cuboids on one scale, or fitted separately, with optional cells
    layers     one cuboid pulled apart into its layers
    plans      each layer of a cube seen from above
    grids      a 10 cm square and a 1 m square, both cut ten by ten
    cone       a cone with a cut parallel to its base

A figure with "above" is printed once over its stage. Every question of the
stage carries it, so each one can also be printed alone.
"""

from fractions import Fraction as F
import math

from . import geometry_composite as composite
from . import geometry_constructions as geo
from . import similarity_plan as plan
from .expanding_questions import words
from .geometry_figure import figure, group, segment
from .probability_work import need
from .standard_form_model import full


VERSION = plan.VERSION


# ---- Numbers as text -------------------------------------------------

def ends(value):
    """Whether a number has a finite decimal."""
    rest = F(value).denominator
    for prime in (2, 5):
        while rest % prime == 0:
            rest //= prime
    return rest == 1


def places(value, most):
    """Require a decimal of at most this many places."""
    need((F(value) * 10 ** most).denominator == 1)
    return F(value)


def show(value):
    """A decimal if it ends, or an exact fraction. Commas from 10,000."""
    value = F(value)
    if not ends(value):
        return "%d/%d" % (value.numerator, value.denominator)
    text = full(value)
    whole, dot, after = text.partition(".")
    if value >= 10000:
        whole = "{:,}".format(int(whole))
    return whole + dot + after


def factor(value):
    """A scale factor: a whole number or a fraction such as 3/2."""
    value = F(value)
    return str(value.numerator) if value.denominator == 1 else "%d/%d" % (
        value.numerator, value.denominator)


def unit(value, name="cm"):
    return "%s %s" % (show(value), name)


def ratio(a, b):
    """a : b in its simplest form."""
    value = F(a) / F(b)
    return "%d : %d" % (value.numerator, value.denominator)


def times(value, by, name="cm"):
    """One line of working for a scale factor, up or down."""
    return "%s × %s = %s" % (show(value), factor(by), unit(value * by, name))


# ---- Questions -------------------------------------------------------

def question(code, prompt, result, steps=(), figure=None, worked=None):
    lines = [prompt] if isinstance(prompt, str) else list(prompt)
    item = {
        "form": plan.form_id(code),
        "version": VERSION,
        "expression": lines[-1],
        "prompt": lines,
        "result": str(result),
        "teaching_steps": [words(step) for step in steps],
    }
    if figure is not None:
        item["figure"] = figure
    if worked is not None:
        item["explanation_figure"] = worked
    return item


# ---- Pictures --------------------------------------------------------

def picture(study, above=False, **data):
    found = {"kind": "similarity", "study": study}
    found.update(data)
    if above:
        found["above"] = True
    return found


def table(*rows, above=True):
    return picture("table", above=above, rows=[list(row) for row in rows])


def card(name, wide, high, across="", up="", cuts=None):
    """A rectangle. across and up are its printed lengths. cuts is (columns,
    rows) of seams, for the answer key."""
    found = {"name": name, "size": [float(wide), float(high)],
             "across": across, "up": up}
    if cuts:
        found["cuts"] = list(cuts)
    return found


def cards(*items, above=True):
    return picture("cards", above=above, cards=list(items))


def plane(shape, givens=(), above=True):
    """Named points, with givens that are listed beside the drawing."""
    return picture("plane", above=above, shape=shape, givens=list(givens))


def solid(name, size, cells=None, edge="", note=""):
    """A cuboid (across, back, up). edge labels its front bottom edge."""
    found = {"name": name, "size": [float(v) for v in size], "edge": edge,
             "note": note}
    if cells:
        found["cells"] = list(cells)
    return found


# ---- Triangles -------------------------------------------------------

def sides(ab, ac, bc, letters="ABC", turn=0, flip=False, size=1, at=(0, 0)):
    """Named corners of a triangle from its three sides."""
    corners = [tuple(size * v for v in p)
               for p in geo.triangle_sss(float(ab), float(ac), float(bc))]
    found = composite.transform(dict(zip(letters, corners)), turn, flip)
    left = min(x for x, _ in found.values())
    low = min(y for _, y in found.values())
    return {name: (x - left + at[0], y - low + at[1])
            for name, (x, y) in found.items()}


def nested(ab, ac, bc, part, letters="ABCDE", flip=False):
    """Triangle ABC on a level base BC, with D on AB and E on AC."""
    a, b, c, d, e = letters
    base = geo.triangle_sss(float(bc), float(ab), float(ac))
    points = dict(zip((b, c, a), base))
    points[d] = composite.interpolate(points[a], points[b], float(part))
    points[e] = composite.interpolate(points[a], points[c], float(part))
    return composite.transform(points, 0, flip)


def nested_figure(points, labels=None, givens=(), letters="ABCDE", fills=(),
                  angles=(), above=True):
    """labels is {"AD": "4 cm"}: a part of a side, or DE or BC. The length of
    a whole side goes in givens, because D and E lie on the sides."""
    a, b, c, d, e = letters
    labels = labels or {}
    # The length of DE goes below it, or above when the strip below is thin.
    part = math.dist(points[a], points[d]) / math.dist(points[a], points[b])
    beside = {a + d: e, d + b: c, a + e: d, e + c: b,
              d + e: b if part > .65 else a, b + c: a}
    rows = [segment(name, label=labels.get(name),
                    away=beside[name] if labels.get(name) else None)
            for name in beside]
    return plane(figure(points, rows, names_visible=letters, fills=fills,
                        angles=angles, parallels=[group([d + e, b + c])]),
                 givens, above=above)


def crossing(ao, bo, ab, by):
    """AB above CD, with AD and BC crossing at O. by is the scale factor."""
    ao, bo, ab, by = (float(v) for v in (ao, bo, ab, by))
    across = (ao * ao + ab * ab - bo * bo) / (2 * ab)
    need(0.12 * ab < across < 0.88 * ab)
    high = math.sqrt(ao * ao - across * across)
    return composite.hourglass(
        math.degrees(math.atan2(high, across)),
        math.degrees(math.atan2(high, ab - across)), high, by * high)


def crossing_figure(points, labels=None, givens=(), fills=(), bold=(),
                    above=True):
    labels = labels or {}
    beside = {"AO": "B", "BO": "A", "AB": "O", "OD": "C", "OC": "D",
              "CD": "O"}
    rows = []
    for name in beside:
        rows.append(segment(
            name, "highlight" if name in bold else "boundary",
            label=labels.get(name),
            away=beside[name] if labels.get(name) else None))
    return plane(figure(points, rows, names_visible="ABCDO", fills=fills,
                        parallels=[group(["AB", "CD"])]),
                 givens, above=above)
