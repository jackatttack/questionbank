"""Pages for every Transformations ladder: grids, column vectors and settings.

Role: present · Part of: worksheet_studio/transformations · Pure

    renderer(plan, lines)   the StagePaper for one ladder of the family. A
                            ladder with larger grids can give its own sizes

[3, −2] in a question is printed as a column vector. Each ladder has its own
short module with its working lines, such as moves_paper.py.
"""

import re

from . import number_notation, stage_paper, transform_scene
from .geometry_typst import render_coordinate


# ---- Settings (editable) ---------------------------------------------

ABOVE = (240, 240)           # one grid for the whole stage
CELL = (228, 228)            # a grid to draw on, inside one question
KEY = (206, 206)
CARD = (250, 250)


# ---- Notation --------------------------------------------------------

PART = r"−?(?:\d+(?:\.\d+)?|\d+/\d+)"
VECTOR = re.compile(r"\[(%s), (%s)\]" % (PART, PART))
ROOT = re.compile(r"√(\d+)")
POINT = re.compile(r"\((%s), (%s)\)" % (PART, PART))


def entry(text):
    sign, text = ("−", text[1:]) if text.startswith("−") else ("", text)
    top, slash, low = text.partition("/")
    return sign + ("frac(%s, %s)" % (top, low) if slash else text)


SPECIAL = re.compile(VECTOR.pattern + "|" + ROOT.pattern)


def prose(value, size=11, colour=None):
    """Number notation, with column vectors and square roots."""
    value = POINT.sub("(\\1,\u00a0\\2)", str(value))    # kept on one line
    options = "%spt%s" % (size, ",fill:" + colour if colour else "")
    output, cursor = [], 0
    for match in SPECIAL.finditer(value):
        if match.start() > cursor:
            output.append(number_notation.prose(value[cursor:match.start()],
                                                size, colour))
        across, up, inside = match.groups()
        source = ("sqrt(%s)" % inside if inside else
                  "vec(%s, %s, gap:#0.35em)" % (entry(across), entry(up)))
        output.append("#text(%s)[#box[$%s$]]" % (options, source))
        cursor = match.end()
    if not output:
        return number_notation.prose(value, size, colour)
    if cursor < len(value):
        output.append(number_notation.prose(value[cursor:], size, colour))
    return "".join(output)


def label(text):
    """Names on a grid. The axes and equations are set as mathematics."""
    if text in ("x", "y"):
        return "$%s$" % text
    if " = " in text:
        return number_notation.prose(text, transform_scene.SMALL_NAME)
    return number_notation.art.text(text)


# ---- Pages -----------------------------------------------------------

def drawing(fig, max_width, max_height, typeset=label):
    scene = transform_scene.build(fig, max_width, max_height)
    return "#align(center)[%s]" % render_coordinate(scene, scene["width"],
                                                    typeset)


def homework_size(fig, half, full):
    """Room for a grid in homework: half the page, or its natural width.

    Up to 14 squares fit in half the page, at 4.7 mm or more each.
    """
    if fig["kind"] == "vectors":             # a diagram with no grid
        return half, 140
    left, right = fig["box"][:2] if "box" in fig else (0, 0)
    if right - left <= 14:
        return half, 240
    edges = 2 * transform_scene.EDGE
    return min(full, (right - left) * transform_scene.SQUARE + edges), 268


def renderer(plan, lines, above=ABOVE, cell=CELL, key=KEY, card=CARD,
             **settings):
    return stage_paper.StagePaper(
        plan, plan.TOPIC, drawing, lines,
        shared_size=cell, cell_size=cell, card_size=card, key_size=key,
        above_size=above, steps=stage_paper.teaching_steps, prose=prose,
        key_figure_space=(8, 5), key_row_gap=18, own_page=True,
        **settings)
