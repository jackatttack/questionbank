"""Shared pieces for the Percentages ladder: money, working and pictures.

Role: contracts, generate · Part of: questionbank/percentages · Pure

Every builder takes rng. None gives the authored Set A; a Random gives a
fresh set, as in Probability (probability_work holds pick, chosen and need).
Rates are exact Fractions of a hundred: 12.5% is F("12.5").

Figures are public drawing data with kind "percentages" and a study name:

    grids   hundred squares, each with a name and a number of shaded squares
    strips  equal wholes cut into equal parts, with some shaded
    bars    amounts on one shared scale, with the piece that was gained or lost
    table   rows of text; the first row is headings, "" is an empty box
"""

from fractions import Fraction as F

from . import percentages_plan as plan
from .expanding_questions import words
from .probability_work import need
from .standard_form_model import full


VERSION = plan.VERSION


# ---- Numbers as text -------------------------------------------------

def pct(rate):
    return full(rate) + "%"


def gbp(value):
    """Pounds: £48 or £20.80. Anything finer than a penny is refused."""
    value = F(value)
    need((value * 100).denominator == 1)
    if value.denominator == 1:
        return "£%d" % value
    return "£%d.%02d" % divmod(int(value * 100), 100)


def penny(value):
    """The nearest penny, half up, as text."""
    return gbp(F((F(value) * 100 + F(1, 2)).__floor__(), 100))


def money(value, unit="£"):
    return gbp(value) if unit == "£" else "%s %s" % (full(value), unit)


def factor(rate, up):
    """The multiplier for a rise or a fall."""
    return 1 + F(rate) / 100 if up else 1 - F(rate) / 100


def way(up):
    return "increase" if up else "decrease"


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
    figure = {"kind": "percentages", "study": study}
    figure.update(data)
    if above:
        figure["above"] = True
    return figure


def table(rows, **more):
    return picture("table", rows=rows, **more)


def bar(name, amount, text, extra=0, extra_text="", total=""):
    """One bar. extra is a gain (positive) or the part lost (negative).

    text is printed in the green part. With a gain, total names the whole bar.
    """
    return {"name": name, "amount": float(amount), "text": text,
            "extra": float(extra), "extra_text": extra_text, "total": total}


def bars(*rows):
    return picture("bars", rows=list(rows))


# ---- Working ---------------------------------------------------------

def pieces(rate, amount, parts, show=full):
    """A percentage from easy ones: parts is ((10, 1), (5, 1)) and so on."""
    lines = []
    for size, _ in parts:
        lines.append("%s of %s is %s." % (
            pct(size), show(amount), full(F(size) * amount / 100)))
    terms = [full(F(size) * amount / 100 * abs(times)) for size, times in parts]
    signs = ["" if times > 0 else " − " for _, times in parts]
    joined = terms[0]
    for sign, term in zip(signs[1:], terms[1:]):
        joined += (sign or " + ") + term
    lines.append("%s = %s" % (joined, full(F(rate) * amount / 100)))
    return lines


def by_multiplier(rate, amount):
    return ["%s = %s" % (pct(rate), full(F(rate) / 100)),
            "%s × %s = %s" % (full(F(rate) / 100), full(amount),
                              full(F(rate) * amount / 100))]


def change_steps(old, new, unit="£"):
    """Difference over original."""
    gap = abs(F(new) - old)
    return ["The change is %s." % money(gap, unit),
            "Divide by the original: %s ÷ %s = %s" % (
                full(gap), full(old), full(gap / old))]


def back_steps(rate, up, final, unit="£"):
    """From the final amount to 100% through 1%, or one easier step."""
    now = 100 + (F(rate) if up else -F(rate))
    one = F(final) / now
    lines = ["The new amount is 100%% %s %s = %s of the original." % (
        "+" if up else "−", pct(rate), pct(now))]
    lines.append("%s is %s, so 1%% is %s." % (pct(now), money(final, unit),
                                              full(one)))
    lines.append("100%% is %s." % money(one * 100, unit))
    return lines
