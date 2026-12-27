"""Pages for Circles and sectors.

Role: present · Part of: worksheet_studio/measures · Pure

Drawings come from round_scene. The wording sets fractions such as 5π/2 one
over the other. StagePaper owns the page.
"""

import re

from questionbank import circle_area_plan as plan
from questionbank import sector_moves

from . import round_scene, stage_paper
from .geometry_typst import render_coordinate


TITLE = "Circles and sectors"

# ---- Settings (editable) ---------------------------------------------

LINES = {
    "parts": 3, "names": 2, "ratio": 3, "around": 3, "around_decimal": 4,
    "radius": 4, "rearrange": 3, "area": 4, "area_decimal": 4,
    "part_area": 5, "part_edge": 6, "applied": 9, "fraction": 3, "arc": 5,
    "sector": 5, "sector_edge": 6, "error": 7, "find_angle": 7,
    "find_radius": 7, "ring": 6, "compound": 7, "proof": 8, "mixed": 9,
    "theorem": 7, "segment": 8, "overlap": 11,
}
CELL = (205, 122)
CARD = (290, 170)
KEY = (165, 95)

art = stage_paper.art


# ---- Wording ---------------------------------------------------------

TOP = r"(?:\d*√)?\d+π?|π"
OVER = re.compile(r"(?<![\w√(£.])(%s)/(\d+)(?!\d)" % TOP)
# x = 7.1 cm stays on one line.
SHORT = re.compile(r"[A-Z]{2} = \d+ cm|\([^()]* [+−] [^()]*\) cm²?|"
                   r"[\dπ] (?:cm²?|m²?)(?!\w)")


def maths(top):
    top = re.sub(r"√(\d+)", r"sqrt(\1)", top)
    return re.sub(r"(\d+)(?=sqrt)", r"\1 ", top).replace("π", " pi")


def prose(value, size=11.5):
    """The usual wording, with fractions set one over the other."""
    value = SHORT.sub(lambda m: m[0].replace(" ", "\u00a0"), value)
    pieces, start = [], 0
    for match in OVER.finditer(value):
        if match.start() > start:
            pieces.append(art.prose(value[start:match.start()], size))
        pieces.append("#text(%spt)[$display(frac(%s, %s))$]" % (
            size, maths(match[1]), match[2]))
        start = match.end()
    if start < len(value):
        pieces.append(art.prose(value[start:], size))
    return "".join(pieces)


# ---- Drawings --------------------------------------------------------

def drawing(figure, max_width, max_height):
    scene = round_scene.build(figure)
    width = min(max_width, max_height * scene["width"] / scene["height"])
    return "#align(center)[%s]" % render_coordinate(scene, width)


RENDERER = stage_paper.StagePaper(
    plan, TITLE, drawing, LINES,
    shared_size=CELL, cell_size=CELL, card_size=CARD, key_size=KEY,
    default_lines=6, prose=prose, key_figure_space=(6, 4), key_row_gap=16,
    steps=sector_moves.steps,
    once={13: ("All lengths are in centimetres.", "Leave π in your answer.")},
)


def source(sheet, style, **options):
    return RENDERER.source(sheet, style, **options)
