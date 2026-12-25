"""Pages for Fractions, percentages and ratio.

Role: present · Part of: worksheet_studio/number · Pure

StagePaper owns the page. Bars in the answers are from share_bars_scene, and
the wording is that of the Ratio ladders.
"""

import re

from questionbank import mixed_plan as plan

from . import share_bars_scene, stage_paper, worksheet_notation
from .geometry_typst import render_coordinate


TITLE = "Fractions, percentages and ratio"

# ---- Settings (editable) ---------------------------------------------

LINES = {
    "compare": 8, "share_error": 7, "one_whole": 8, "find_whole": 8,
    "nested": 8, "from_ratio": 8, "spend": 9, "rounding": 8,
    "ratio_cost": 9, "units": 8, "two_changes": 8, "pay": 9, "profit": 10,
    "three_shares": 10, "groups": 11, "whole_numbers": 8, "work_back": 11,
    "no_total": 11, "letters": 13,
}
CELL = (205, 110)
CARD = (290, 150)
KEY = (205, 70)

art = stage_paper.art


# ---- Wording ---------------------------------------------------------

# Letters that stand for numbers. A unit follows a digit: 25p, 12 m, 14 m².
LETTER = r"(?<![A-Za-z’\d])(?<!\d )[knmpty](?![A-Za-z])"
ONE_OVER = re.compile(r"(?<!\d)1/([a-z])(²?)(?![a-z])")


def words(value, size):
    pieces = re.split("(%s)" % LETTER, value)
    return "".join(
        "#text(%spt)[$%s$]" % (size, piece) if i % 2
        else worksheet_notation.ratio_line(piece, size)
        for i, piece in enumerate(pieces) if piece)


def prose(value, size=11.5):
    """Ratio wording, with p, n and 1/n set as mathematics."""
    value = re.sub(r"(?<=\w) : (?=[\w?])", "\u00a0:\u00a0", value)
    pieces, start = [], 0
    for match in ONE_OVER.finditer(value):
        if match.start() > start:
            pieces.append(words(value[start:match.start()], size))
        pieces.append("#text(%spt)[$1/%s%s$]" % (
            size, match[1], "^2" if match[2] else ""))
        start = match.end()
    if start < len(value):
        pieces.append(words(value[start:], size))
    return "".join(pieces)


# ---- Drawings --------------------------------------------------------

def drawing(figure, max_width, max_height):
    scene = share_bars_scene.build(figure)
    width = min(max_width, max_height * scene["width"] / scene["height"])
    return "#align(center)[%s]" % render_coordinate(scene, width)


RENDERER = stage_paper.StagePaper(
    plan, TITLE, drawing, LINES,
    shared_size=CELL, cell_size=CELL, card_size=CARD, key_size=KEY,
    default_lines=8, prose=prose, key_figure_space=(6, 4), key_row_gap=16,
)


def source(sheet, style, **options):
    return RENDERER.source(sheet, style, **options)
