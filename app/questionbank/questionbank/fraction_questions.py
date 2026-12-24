"""Shared question construction for Fractions teaching material.

Role: clean, contracts · Part of: questionbank/fractions · Pure

Question figures describe public mathematical information.
Private models, solutions and teaching steps remain separate.
Fractions retain their authored numerator and denominator.
"""

from fractions import Fraction
from copy import deepcopy

from .fraction_model import representation, reduced
from .fraction_plan import form_id


# ---- Mathematical notation ------------------------------------------

def notation(numerator, denominator):
    representation(numerator, denominator)
    return "%d/%d" % (numerator, denominator)


def exact(number):
    return str(Fraction(number))


def working(*lines):
    return [
        {"kind": "text", "value": str(line)}
        for line in lines
    ]


# ---- Public mathematical figures ------------------------------------

def partition(shape, parts, shaded=(), rows=1, rotation=0):
    """Describe equal pieces and their visible shading."""
    if shape not in ("bar", "grid", "circle"):
        raise ValueError("Unknown partition shape")

    if type(parts) is not int or parts < 2:
        raise ValueError("A partition needs at least two parts")

    if type(rows) is not int or rows < 1 or parts % rows:
        raise ValueError("Grid rows must divide the number of parts")

    if shape != "grid" and rows != 1:
        raise ValueError("Only grids use multiple rows")

    indices = list(shaded)

    if any(type(i) is not int or not 0 <= i < parts for i in indices):
        raise ValueError("Shading outside partition")

    if len(indices) != len(set(indices)):
        raise ValueError("Repeated shaded piece")

    if type(rotation) is not int:
        raise TypeError("Rotation must use integer degrees")

    return {
        "shape": shape,
        "parts": parts,
        "shaded": sorted(indices),
        "rows": rows,
        "rotation": rotation % 360,
    }


def unequal_bar(widths, shaded):
    """Widths are exact relative units, independent of drawing size."""
    widths = list(widths)
    indices = list(shaded)

    if len(widths) < 2 or len(set(widths)) < 2:
        raise ValueError("Expected unequal pieces")

    if any(type(w) is not int or w <= 0 for w in widths):
        raise ValueError("Widths must be positive integers")

    if len(indices) != len(set(indices)):
        raise ValueError("Repeated shaded piece")

    if any(type(i) is not int or not 0 <= i < len(widths) for i in indices):
        raise ValueError("Unknown shaded piece")

    return {
        "shape": "unequal_bar",
        "widths": widths,
        "shaded": sorted(indices),
    }


def illustration(drawing, role="essential", teaching=True):
    """Attach the public purpose of a mathematical illustration."""
    if role not in ("essential", "supporting"):
        raise ValueError("Explanatory drawings belong in solutions")

    return {
        "kind": "fractions",
        "role": role,
        "teaching": bool(teaching),
        "drawing": deepcopy(drawing),
    }


# ---- Question construction ------------------------------------------

def question(code, prompt, result, model, steps,
             figure=None, explanation_figure=None):
    """Build an ordinary QuestionBank item with exact private data."""
    if not isinstance(prompt, str) or not prompt.strip():
        raise ValueError("A fraction question needs a prompt")

    if not steps:
        raise ValueError("A fraction question needs worked reasoning")

    item = {
        "form": form_id(code),
        "expression": prompt,
        "prompt": [prompt],
        "result": str(result),
        "fraction_model": deepcopy(model),
        "teaching_steps": deepcopy(steps),
    }

    if figure is not None:
        item["figure"] = deepcopy(figure)

    if explanation_figure is not None:
        item["explanation_figure"] = deepcopy(explanation_figure)

    return item


def read_partition(code, drawing, unshaded=False):
    parts = drawing["parts"]
    count = len(drawing["shaded"])
    chosen = parts - count if unshaded else count
    target = "unshaded" if unshaded else "shaded"

    if not 0 < chosen < parts:
        raise ValueError("Expected a proper non-zero fraction")

    prompt = (
        "What fraction of the shape is %s? "
        "Use the number of equal parts shown as your denominator."
        % target
    )

    result = notation(chosen, parts)

    return question(
        code, prompt, result,
        {
            "task": "read_partition",
            "target": target,
            "authored": representation(chosen, parts),
            "value": reduced(Fraction(chosen, parts)),
        },
        working(
            "The whole is divided into %d equal parts." % parts,
            "%d of those parts are %s." % (chosen, target),
            result,
        ),
        figure=illustration(drawing),
    )


def shade_partition(drawing, count):
    parts = drawing["parts"]

    if drawing["shaded"]:
        raise ValueError("The student needs an unshaded drawing")

    if type(count) is not int or not 0 < count < parts:
        raise ValueError("Invalid shading request")

    answer = deepcopy(drawing)
    answer["shaded"] = list(range(count))

    return question(
        "meaning.shade",
        "Shade %s of the grid." % notation(count, parts),
        "Shade any %d of the %d equal cells." % (count, parts),
        {
            "task": "shade",
            "required_shaded": count,
            "parts": parts,
            "value": reduced(Fraction(count, parts)),
        },
        working(
            "The denominator tells us there are %d equal cells." % parts,
            "The numerator tells us to shade %d of them." % count,
            "Any arrangement of %d shaded cells is correct." % count,
        ),
        figure=illustration(drawing),
        explanation_figure=answer,
    )