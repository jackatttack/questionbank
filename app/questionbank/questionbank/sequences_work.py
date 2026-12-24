"""Shared pieces for the Sequences ladder: terms, rules, working and pictures.

Role: contracts, generate · Part of: questionbank/sequences · Pure

Every builder takes rng. None gives the authored Set A; a Random gives a
fresh set, as in Probability (probability_work holds pick, chosen and need).
Numbers are exact: whole numbers or Fractions. Positions begin at 1.

Figures are public drawing data with kind "sequences" and a study name:

    tiles        pictures of n columns, "height" tiles tall, with "fixed"
                 separate tiles below
    matches      rows of joined squares; "worked" picks out the first upright
    dots         triangular numbers as rows of dots
    pairs        terms in boxes, with each pair that makes the next term
    differences  terms with first and second differences; "" is an empty box
    given        a line of facts the whole stage shares
    table        rows of text; the first row is headings, "" is an empty box
"""

from fractions import Fraction as F

from . import sequences_plan as plan
from .expanding_questions import words
from .standard_form_model import full


VERSION = plan.VERSION
WORDS = ("no", "one", "two", "three", "four", "five", "six", "seven", "eight",
         "nine", "ten")


# ---- Numbers and rules as text ---------------------------------------

def num(value):
    """3, −5, 2.5, or 4/3 when the decimal would not end."""
    value = F(value)
    rest = value.denominator
    for prime in (2, 5):
        while rest % prime == 0:
            rest //= prime
    if rest == 1:
        return full(value)
    return "%s%d/%d" % ("−" if value < 0 else "", abs(value.numerator),
                        value.denominator)


def high(power):
    """A whole-number power as raised digits."""
    return str(power).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹"))


def show(terms, more=True):
    """4, 7, 10, … or 4, 7, 10 for a list that is not promised a rule."""
    return ", ".join([num(t) if t != "" else "□" for t in terms]
                     + ["…"] * more)


def both(terms):
    return " and ".join(num(t) for t in terms)


def piece(size, letters):
    if not letters:
        return num(size)
    if F(size).denominator == 3:
        top = letters if size.numerator == 1 else "(%d%s)" % (size.numerator,
                                                              letters)
        return top + "/3"
    return letters if size == 1 else num(size) + letters


def rule(*sizes):
    """rule(3, 1) is 3n + 1 and rule(2, −1, 5) is 2n² − n + 5.

    A falling linear rule with a positive constant is written 12 − 3n.
    """
    names = ("n²", "n", "")[-len(sizes):]
    parts = [(F(s), n) for s, n in zip(sizes, names) if s]
    if len(sizes) == 2 and len(parts) == 2 and parts[0][0] < 0 < parts[1][0]:
        parts.reverse()
    if not parts:
        return "0"
    text = ("−" if parts[0][0] < 0 else "") + piece(abs(parts[0][0]),
                                                    parts[0][1])
    for size, letters in parts[1:]:
        text += " %s %s" % ("−" if size < 0 else "+",
                            piece(abs(size), letters))
    return text


def half_rule(p, q, r):
    """(p n² + q n + r)/2, or c − (…)/2 when the sequence turns down."""
    if p > 0:
        return "(%s)/2" % rule(p, q, r)
    return "%s − (%s)/2" % (num(F(r, 2)), rule(-p, -q, 0))


def value(sizes, n):
    """The term at position n."""
    total = F(0)
    for size in sizes:
        total = total * n + size
    return total


def terms(sizes, count, start=1):
    return [value(sizes, n) for n in range(start, start + count)]


def gaps(row):
    return [b - a for a, b in zip(row, row[1:])]


def plus(value):
    """+ 3 or − 3, to follow a number."""
    return "%s %s" % ("−" if value < 0 else "+", num(abs(value)))


def moves(step):
    return "%s %s" % ("add" if step > 0 else "subtract", num(abs(step)))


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
    figure = {"kind": "sequences", "study": study}
    figure.update(data)
    if above:
        figure["above"] = True
    return figure


def tiles(height, fixed, pictures=(1, 2, 3), above=False):
    return picture("tiles", above, height=height, fixed=fixed,
                   pictures=list(pictures))


def given(text):
    return picture("given", True, text=text)


def differences(row, first, second, above=False):
    return picture("differences", above, rows=[
        [num(t) if t != "" else "" for t in line]
        for line in (row, first, second)])


# ---- Working ---------------------------------------------------------

def nth_steps(step, first, check=None):
    """Compare with multiples of the step, using term 1."""
    lines = ["The terms go %s by %s, so start with %s." % (
        "up" if step > 0 else "down", num(abs(step)), rule(step, 0))]
    extra = F(first) - step
    if extra:
        lines.append("Term 1 is %s, and %s %s = %s." % (
            num(first), num(first), plus(-step), num(extra)))
    else:
        lines.append("Term 1 is %s, so nothing is added." % num(first))
    if check:
        lines.append("Check: when n = %d, %s = %s." % (
            check, rule(step, extra), num(value((step, extra), check))))
    return lines


def quadratic_steps(row, a, b, c):
    """Second difference, the square part, then what is left."""
    second = gaps(gaps(row))[0]
    square = "n²/2" if a == F(1, 2) else rule(a, 0, 0)
    lines = ["The second difference is %s, and half of it is %s." % (
        num(second), num(a))]
    left = [t - a * n * n for n, t in enumerate(row, 1)]
    if not any(left):
        return lines + ["%s gives every term." % square]
    lines.append("Taking away %s leaves %s" % (square, show(left[:4])))
    if b:
        lines.append("The nth term of what is left is %s." % rule(b, c))
    return lines


def not_multiple(target, step, extra):
    """Why step × n + extra never reaches target."""
    gap = F(target) - extra
    return ["%s = %s, so %s = %s." % (rule(step, extra), num(target),
                                      rule(step, 0), num(gap)),
            "%s is not a multiple of %s." % (num(gap), num(step))]
