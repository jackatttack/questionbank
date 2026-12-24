"""Shared question construction for Ratio teaching material.

Role: clean, contracts · Part of: questionbank/ratio · Pure

Mirrors fraction_questions. Figures describe public information only:
counters by colour and arrangement. The private ratio_model keeps the
exact quantities, the requested order and anything needed to check the
answer; teaching_steps hold the worked reasoning.
"""

from copy import deepcopy
from fractions import Fraction

from . import ratio_model
from .ratio_plan import form_id


# ---- Rules (do not tune) ---------------------------------------------

# Counter colours, matching worksheet_studio's ratio_scene palette
# (green GREEN, orange RUST, pink PEACH).
COLOURS = ("green", "orange", "pink")
LAYOUTS = ("row", "scattered", "grid", "groups")


# ---- Mathematical notation ------------------------------------------

def notation(parts):
    ratio_model.components(list(parts))
    return " : ".join(str(part) for part in parts)


def fraction_text(value):
    value = Fraction(value)
    return "%d/%d" % (value.numerator, value.denominator)


def working(*lines):
    return [
        {"kind": "text", "value": str(line)}
        for line in lines
    ]


# ---- Public mathematical figures ------------------------------------

def counters(sequence, layout="row", group_size=None):
    """Describe a public arrangement of coloured counters."""
    sequence = list(sequence)

    if len(sequence) < 2:
        raise ValueError("Draw at least two counters")

    unknown = set(sequence) - set(COLOURS)
    if unknown:
        raise ValueError("Unknown counter colour: "
                         + ", ".join(sorted(unknown)))

    if layout not in LAYOUTS:
        raise ValueError("Unknown counter layout: " + str(layout))

    drawing = {"shape": "counters", "layout": layout, "colours": sequence}

    if layout == "groups":
        if (type(group_size) is not int or group_size < 2
                or len(sequence) % group_size):
            raise ValueError("Groups must divide the counters exactly")
        drawing["group_size"] = group_size
    elif group_size is not None:
        raise ValueError("Only grouped layouts have a group size")

    return drawing


def piles(groups, per_pile=None, above=None, arrangement="line",
          difference=None):
    """Describe equal-sized piles: stacks of counters or one square each.

    groups: [{"name", "colour", "piles", "value"}] in ratio order.
    per_pile draws each pile as a stack of that many counters.
    above labels the whole line (a total). arrangement "rows" puts each
    share on its own row; difference (from, to, text) brackets the extra
    piles of one row against another.
    """
    if arrangement not in ("line", "rows"):
        raise ValueError("Unknown pile arrangement: " + str(arrangement))

    cleaned = []
    for group in groups:
        if group["colour"] not in COLOURS:
            raise ValueError("Unknown pile colour: " + str(group["colour"]))
        if type(group["piles"]) is not int or group["piles"] < 1:
            raise ValueError("Every share needs at least one pile")
        value = group.get("value")
        cleaned.append({
            "name": str(group.get("name") or ""),
            "colour": group["colour"],
            "piles": group["piles"],
            "value": "" if value is None else str(value),
        })

    if sum(group["piles"] for group in cleaned) > 14:
        raise ValueError("Too many piles to draw clearly")

    if per_pile is not None and (
            type(per_pile) is not int or not 1 <= per_pile <= 8):
        raise ValueError("Stacks hold between one and eight counters")

    drawing = {
        "shape": "piles",
        "arrangement": arrangement,
        "groups": cleaned,
        "per_pile": per_pile,
    }

    if above is not None:
        drawing["above"] = str(above)

    if difference is not None:
        first, second, text = difference
        drawing["difference"] = {
            "from": first, "to": second, "text": str(text),
        }

    return drawing


def table(rows, columns):
    """A ratio table: two named rows and columns of paired values or ?."""
    if len(rows) != 2:
        raise ValueError("A ratio table has two rows")
    cleaned = []
    for column in columns:
        if len(column) != 2:
            raise ValueError("Each column pairs two values")
        cleaned.append([str(value) for value in column])
    return {"shape": "table", "rows": [str(row) for row in rows],
            "columns": cleaned}


def number_line(symbols, steps, marks):
    """A double number line: equal steps, labelled marks, ? allowed."""
    if len(symbols) != 2 or type(steps) is not int or not 2 <= steps <= 10:
        raise ValueError("A double number line has two scales of 2-10 steps")
    cleaned = []
    for index, top, bottom in marks:
        if type(index) is not int or not 0 <= index <= steps:
            raise ValueError("Mark outside the number line")
        cleaned.append([index, str(top), str(bottom)])
    return {"shape": "number_line", "symbols": list(symbols),
            "steps": steps, "marks": cleaned}


def graph(x_label, y_label, x_max, y_max, x_step, y_step, line,
          points=()):
    """A straight-line graph on labelled axes with marked points."""
    for value in (x_max, y_max, x_step, y_step):
        if float(value) <= 0:
            raise ValueError("Graph scales must be positive")
    if len(line) != 2:
        raise ValueError("A line needs two ends")
    return {
        "shape": "graph",
        "x_label": str(x_label), "y_label": str(y_label),
        "x_max": str(x_max), "y_max": str(y_max),
        "x_step": str(x_step), "y_step": str(y_step),
        "line": [[str(x), str(y)] for x, y in line],
        "points": [[str(x), str(y)] for x, y in points],
    }


def linked(first, second, names):
    """Two ratios sharing a middle quantity, drawn as linked bars."""
    if len(first) != 2 or len(second) != 2 or len(names) != 3:
        raise ValueError("Link two two-part ratios through one name")
    return {"shape": "linked", "first": list(first),
            "second": list(second), "names": list(names)}


def change(rows, above=None, mark=None):
    """Rows of coloured cells before and after a change.

    rows: [(name, [colour, ...])]. mark: (row, first cell, end cell, text)
    brackets the cells that changed.
    """
    cleaned = []
    for name, cells in rows:
        if any(colour not in COLOURS for colour in cells):
            raise ValueError("Unknown cell colour")
        if not 1 <= len(cells) <= 10:
            raise ValueError("Rows hold between one and ten cells")
        cleaned.append({"name": str(name), "cells": list(cells)})
    drawing = {"shape": "change", "rows": cleaned}
    if above is not None:
        drawing["above"] = str(above)
    if mark is not None:
        row, start, end, text = mark
        drawing["mark"] = {"row": row, "from": start, "to": end,
                           "text": str(text)}
    return drawing


def illustration(drawing, role="essential", teaching=True):
    """Attach the public purpose of a ratio illustration."""
    if role not in ("essential", "supporting"):
        raise ValueError("Explanatory drawings belong in solutions")

    return {
        "kind": "ratio",
        "role": role,
        "teaching": bool(teaching),
        "drawing": deepcopy(drawing),
    }


# ---- Question construction ------------------------------------------

def question(code, prompt, result, model, steps,
             figure=None, explanation_figure=None, demand=None):
    """Build an ordinary QuestionBank item with exact private data."""
    if not isinstance(prompt, str) or not prompt.strip():
        raise ValueError("A ratio question needs a prompt")

    if not steps:
        raise ValueError("A ratio question needs worked reasoning")

    item = {
        "form": form_id(code),
        "expression": prompt,
        "prompt": [prompt],
        "result": str(result),
        "ratio_model": deepcopy(model),
        "teaching_steps": deepcopy(steps),
    }

    if figure is not None:
        item["figure"] = deepcopy(figure)

    if explanation_figure is not None:
        item["explanation_figure"] = deepcopy(explanation_figure)

    if demand is not None:
        item["demand"] = deepcopy(demand)

    return item