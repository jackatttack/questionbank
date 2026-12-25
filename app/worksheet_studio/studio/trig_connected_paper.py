"""Pages for Connected right triangles.

Role: present · Part of: worksheet_studio/trigonometry · Pure

Flat triangles use composite_scene, the drawings of Connected angles. Solids
use pythagoras_scene. StagePaper owns the page.
"""

import re

from questionbank import trig_connected_plan as plan

from . import composite_scene, pythagoras_scene, stage_paper
from .geometry_typst import render_coordinate


TITLE = "Connected right triangles"

# ---- Settings (editable) ---------------------------------------------

LINES = {
    "shared": 3, "error": 9, "roles": 4, "first": 5, "first_equation": 4,
    "pass_on": 8, "two_steps": 9, "angle": 9, "choose": 5, "combine": 9,
    "isosceles": 8, "height": 8, "rectangle": 8, "independent": 11,
    "useful": 12, "solid": 11, "challenge": 15,
}
CELL = (205, 125)
CARD = (290, 170)
KEY = (190, 112)

art = stage_paper.art


# ---- Wording ---------------------------------------------------------

# tan(35°) = h/8, or 8 cm over 2 letters: only what the questions write.
FRACTION = re.compile(r"(?<![\w.])(\d+|[hx]|[A-Z]{2})/(\d+|[hx])(?![\w.])")
LETTER = re.compile(r"(?<![A-Za-z])([hpq])(?![A-Za-z])")


def part(value):
    return '"%s"' % value if value.isupper() else value


def prose(value, size=11.5):
    """The usual wording, with trigonometric fractions and h set as maths."""
    pieces, start = [], 0
    marks = sorted(list(FRACTION.finditer(value))
                   + list(LETTER.finditer(value)), key=lambda m: m.start())
    for match in marks:
        if match.start() < start:
            continue
        if match.start() > start:
            pieces.append(art.prose(value[start:match.start()], size))
        if match.re is FRACTION:
            pieces.append("#text(%spt)[$display(frac(%s, %s))$]" % (
                size, part(match[1]), part(match[2])))
        else:
            pieces.append("#text(%spt)[$%s$]" % (size, match[1]))
        start = match.end()
    if start < len(value):
        pieces.append(art.prose(value[start:], size))
    return "".join(pieces)


# ---- Drawings --------------------------------------------------------

def drawing(figure, max_width, max_height):
    if figure["kind"] == "composite_geometry":
        result = composite_scene.fitted(figure, max_width, max_height)
        scene, width = result["scene"], result["width"]
    else:
        scene = pythagoras_scene.build(figure)
        width = min(max_width, max_height * scene["width"] / scene["height"])
    return "#align(center)[%s]" % render_coordinate(scene, width)


RENDERER = stage_paper.StagePaper(
    plan, TITLE, drawing, LINES,
    shared_size=CELL, cell_size=CELL, card_size=CARD, key_size=KEY,
    default_lines=8, prose=prose, key_figure_space=(6, 4), key_row_gap=16,
    once={5: ("Find h.", "Write an equation for x that uses h.")},
)


def source(sheet, style, **options):
    return RENDERER.source(sheet, style, **options)
