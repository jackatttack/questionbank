"""Shared pieces for the Inequalities ladder: signs, solving and pictures.

Role: contracts, generate · Part of: questionbank/inequalities · Pure

Every builder takes rng. None gives the authored Set A; a Random gives a
fresh set, as in Probability (probability_work holds pick, chosen and need).
Boundaries are exact: whole numbers or Fractions. A solution carries its sign,
so an endpoint is never included by accident.

An interval is (low, low included, high, high included). None is no limit.

Figures are public drawing data with kind "inequalities" and a study name:

    lines    number lines from "low" to "high". Each has a "name" and a list
             of intervals; an empty list is a blank line for the student
    reflect  two numbers on one line and where a multiplier sends them
    grid     axes from −5 to 5 with "bounds", a "shade" polygon and "points",
             or nothing for a blank grid
    curve    a quadratic "rule" with its "roots" labelled; "sketch" has no
             scale
"""

from fractions import Fraction as F
from math import ceil, floor

from . import inequalities_plan as plan
from .expanding_questions import words
from .sequences_work import num, plus


VERSION = plan.VERSION
FLIP = {"<": ">", ">": "<", "≤": "≥", "≥": "≤"}
MEANS = {"<": "less than", "≤": "less than or equal to",
         ">": "greater than", "≥": "greater than or equal to"}


# ---- Numbers and expressions as text ---------------------------------

def ans(value):
    """An exact answer: 5, −3 or 12/5."""
    value = F(value)
    if value.denominator == 1:
        return num(value)
    return "%s%d/%d" % ("−" if value < 0 else "", abs(value.numerator),
                        value.denominator)


def br(value):
    """A number after a sign: 3 or (−3)."""
    return "(%s)" % num(value) if value < 0 else num(value)


def lin(a, b=0, first=False):
    """3x + 2, or 10 − 2x when the constant comes first."""
    if not a:
        return num(b)
    x = "x" if abs(a) == 1 else num(abs(a)) + "x"
    if not b:
        return ("−" if a < 0 else "") + x
    if first:
        return "%s %s %s" % (num(b), "−" if a < 0 else "+", x)
    return "%s%s %s" % ("−" if a < 0 else "", x, plus(b))


def holds(left, sign, right):
    return {"<": left < right, "≤": left <= right, ">": left > right,
            "≥": left >= right}[sign]


# ---- Solving ---------------------------------------------------------

def undo(b):
    return "%s %s" % ("Subtract" if b > 0 else "Add", num(abs(b)))


def solve(a, b, sign, c):
    """(sign, boundary, worked lines) for ax + b against c."""
    lines = []
    if b:
        c = F(c) - b
        lines.append("%s: %s %s %s" % (undo(b), lin(a), sign, num(c)))
    end = F(c) / a
    if a != 1:
        if a < 0:
            sign = FLIP[sign]
        lines.append("Divide by %s%s: x %s %s" % (
            num(a), " and reverse the sign" if a < 0 else "", sign, ans(end)))
    return sign, end, lines


def answer(sign, end):
    return "x %s %s" % (sign, ans(end))


def ray(sign, end):
    """The interval for one sign and boundary."""
    inside = sign in "≤≥"
    if sign in "<≤":
        return None, False, end, inside
    return end, inside, None, False


def between(low, low_in, high, high_in):
    return "%s %s x %s %s" % (ans(low), "≤" if low_in else "<",
                              "≤" if high_in else "<", ans(high))


def outside(low, high, included):
    return "x %s %s or x %s %s" % ("≤" if included else "<", ans(low),
                                   "≥" if included else ">", ans(high))


def integers(low, low_in, high, high_in):
    first = ceil(low) if low_in or F(low).denominator != 1 else low + 1
    last = floor(high) if high_in or F(high).denominator != 1 else high - 1
    return list(range(int(first), int(last) + 1))


def describe(part):
    """An interval in words, as a teacher would check a drawing."""
    low, low_in, high, high_in = part
    circle = lambda inside: "Closed" if inside else "Open"
    if high is None:
        return "%s circle at %s, arrow to the right" % (circle(low_in),
                                                        ans(low))
    if low is None:
        return "%s circle at %s, arrow to the left" % (circle(high_in),
                                                       ans(high))
    return "%s circle at %s, %s circle at %s, joined" % (
        circle(low_in), ans(low), circle(high_in).lower(), ans(high))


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


def picture(study, above=False, **data):
    figure = {"kind": "inequalities", "study": study}
    figure.update(data)
    if above:
        figure["above"] = True
    return figure


def interval(part):
    low, low_in, high, high_in = part
    return {"from": None if low is None else float(low), "from_in": low_in,
            "to": None if high is None else float(high), "to_in": high_in}


def number_line(*parts, low=-6, high=6):
    return picture("lines", low=low, high=high, lines=[
        {"name": "", "parts": [interval(part) for part in parts]}])


def grid(bounds=(), shade=(), points=()):
    """bounds: ("x", 2, strict) or ("y", gradient, intercept, strict)."""
    return picture("grid", bounds=[list(b) for b in bounds],
                   shade=[list(p) for p in shade],
                   points=[list(p) for p in points])


def drawn(code, prompt, part, steps=(), result=None):
    """A question answered on a blank number line."""
    parts = part if isinstance(part, list) else [part]
    return question(code, prompt, result or describe(parts[0]), steps,
                    figure=number_line(), worked=number_line(*parts))
