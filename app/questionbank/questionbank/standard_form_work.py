"""Shared pieces for the Standard form ladder: draws, working and pictures.

Role: contracts, generate · Part of: questionbank/standard_form · Pure

Every builder takes rng. None gives the authored Set A; a Random gives a
fresh set, as in Probability (probability_work holds pick, chosen and need).

Figures are public drawing data with kind "standard_form" and a study name:

    places    digits in fixed place-value columns, one row for each value
    powers    10³ down to 10⁻³, with None for a value left blank
    count     a number in separate cells, with "marks" or empty boxes below
    products  one value kept while a coefficient and a power change
    scale     powers of ten at equal steps, each ten times the last
    orbits    two planets on one line through their star, for the worked key
    table     rows of text; the first row and column are headings
"""

from fractions import Fraction as F

from . import standard_form_plan as plan
from .expanding_questions import words
from .standard_form_model import (
    full, is_standard, power, signed, split, standard, ten, times_ten)


VERSION = plan.VERSION
WORDS = ("no", "one", "two", "three", "four", "five", "six", "seven", "eight",
         "nine", "ten")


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


def picture(study, shared=False, above=False, **data):
    figure = {"kind": "standard_form", "study": study}
    figure.update(data)
    if shared:
        figure["shared"] = True
    if above:
        figure["above"] = True
    return figure


# ---- Draws -----------------------------------------------------------

def digits(rng, count):
    """Different non-zero digits."""
    return rng.sample(range(1, 10), count)


def coefficient(rng, places=1, low=1, high=9):
    """A number such as 4.7 or 3.07 with a non-zero last digit."""
    whole = rng.randint(low, high)
    after = rng.randrange(1, 10 ** places)
    while after % 10 == 0:
        after = rng.randrange(1, 10 ** places)
    return whole + F(after, 10 ** places)


def plural(n, word):
    return "%s %s%s" % (WORDS[n] if n < len(WORDS) else n, word,
                        "" if n == 1 else "s")


# ---- Working ---------------------------------------------------------

def shift_step(n):
    """Multiplying or dividing as a movement of the digits."""
    return ["%s by %s moves every digit %s to the %s." % (
        "Multiplying" if n > 0 else "Dividing", full(ten(abs(n))),
        plural(abs(n), "place"), "left" if n > 0 else "right")]


def convert_steps(value):
    """Count, then check by shifting back."""
    value = abs(F(value))
    first, n = split(value)
    if n >= 0:
        count = n + 1
        part = " before the decimal point" if value.denominator != 1 else ""
        lines = ["%s%s, so the exponent is %d − 1 = %d." % (
            plural(count, "digit").capitalize(), part, count, n)]
        lines.append("Check: %s × %s = %s" % (full(first), full(ten(n)),
                                              full(value)))
    else:
        lines = ["%s before the first non-zero digit, counting the one before "
                 "the point, so the exponent is −%d." % (
                     plural(-n, "zero").capitalize(), -n),
                 "Check: %s ÷ %s = %s" % (full(first), full(ten(-n)),
                                          full(value))]
    return lines


def adjust(first, n):
    """From any first number to standard form, one line of working."""
    if is_standard(first):
        return []
    if first >= 10:
        return ["The coefficient is too large. Divide it by %s and multiply "
                "the power by %s." % ((full(ten(split(first)[1])),) * 2),
                "= " + standard(first * ten(n))]
    return ["The coefficient is too small. Multiply it by %s and divide the "
            "power by %s." % ((full(ten(-split(first)[1])),) * 2),
            "= " + standard(first * ten(n))]


def bracket(n):
    return "(%s)" % signed(n) if n < 0 else str(n)


def multiply_steps(a, m, b, n):
    raw = F(a) * F(b)
    return ["(%s × %s) × (%s × %s)" % (full(a), full(b), power(m), power(n)),
            "%s × %s = %s and %s + %s = %s" % (
                full(a), full(b), full(raw), signed(m), bracket(n),
                signed(m + n)),
            "= " + times_ten(raw, m + n)] + adjust(raw, m + n)


def divide_steps(a, m, b, n):
    raw = F(a) / F(b)
    return ["(%s ÷ %s) × (%s ÷ %s)" % (full(a), full(b), power(m), power(n)),
            "%s ÷ %s = %s and %s − %s = %s" % (
                full(a), full(b), full(raw), signed(m), bracket(n),
                signed(m - n)),
            "= " + times_ten(raw, m - n)] + adjust(raw, m - n)


def common_steps(a, m, b, n, sign="+"):
    """Add or subtract with the larger power of ten in both numbers."""
    top = max(m, n)
    first, second = a * ten(m - top), b * ten(n - top)
    raw = first + second if sign == "+" else first - second
    lines = []
    if m != n:
        lines.append("Use %s in both: %s %s %s" % (
            power(top), times_ten(first, top), sign, times_ten(second, top)))
    lines.append("(%s %s %s) × %s = %s" % (
        full(first), sign, full(second), power(top), times_ten(raw, top)))
    return lines + adjust(raw, top)


def ordinary_steps(x, sign, y, answer):
    return ["%s %s %s = %s" % (full(x), sign, full(y), full(answer))]


# ---- Pictures --------------------------------------------------------

def row(value, label="", band=None):
    """One value in its columns, or an empty row when value is None.

    band is (highest, lowest) column of the digits that travelled. Zeros
    outside it only hold a place.
    """
    if value is None:
        return {"label": label, "digits": [], "band": None}
    text = full(value)
    whole, _, after = text.partition(".")
    found = [[len(whole) - 1 - i, digit] for i, digit in enumerate(whole)]
    found += [[-1 - i, digit] for i, digit in enumerate(after)]
    return {"label": label, "digits": found,
            "band": list(band) if band else None}


def travelling(value, shift=0):
    """The columns from the first to the last non-zero digit, after a shift."""
    text = full(value)
    whole, _, after = text.partition(".")
    columns = [len(whole) - 1 - i for i, d in enumerate(whole) if d != "0"]
    columns += [-1 - i for i, d in enumerate(after) if d != "0"]
    return max(columns) + shift, min(columns) + shift


def table(rows, **more):
    return picture("table", rows=rows, **more)
