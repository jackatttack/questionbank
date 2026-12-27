"""Pages for Cosine rule.

Role: present · Part of: worksheet_studio/trigonometry · Pure

Triangles and larger shapes are drawn as in Area of any triangle, and journeys
as in Bearings. StagePaper owns the page.
"""

import re

from questionbank import trig_cosine_plan as plan
from questionbank.trig_moves import reworded

from . import bearings_scene, stage_paper, trig_area_paper
from .geometry_typst import render_coordinate


TITLE = "Cosine rule"

# ---- Settings (editable) ---------------------------------------------

LINES = {
    "arms": 2, "across": 2, "letters": 3, "error": 6, "complete": 4,
    "opening": 5, "pythagoras": 6, "square": 5, "reason": 7, "predict": 4,
    "formula": 2, "equation": 4, "check": 5, "exact": 7, "side": 7,
    "applied": 10, "rearrange": 5, "subject": 6, "write_cosine": 5,
    "from_cosine": 4, "angle": 8, "which_angle": 3, "extreme": 9,
    "classify": 6, "limits": 4, "journey": 6, "distance": 10, "bearing": 6,
    "shared": 8, "diagonal": 8, "find_x": 13, "review": 10, "challenge": 15,
}
CELL = (205, 118)
CARD = (290, 165)
KEY = (185, 105)

art = stage_paper.art


# ---- Wording ---------------------------------------------------------

L = "[a-fp-r]"                       # a side with a small letter
SIDE = "|".join(pattern.replace("L", L) for pattern in (
    r"(?<![A-Za-z])L(?=²)", r"(?<=2)L{2}(?=\u00a0cos|\))",
    r"(?<=[Ss]ide )L\b", r"(?<=sides )L\b", r"(?<=length )L\b",
    r"(?<=lengths )L\b", r"(?<=are )L(?= and )", r"(?<=and )L(?=[ .]|$)"))
NUMBER = r"(?<![A-Za-z])[nkmtx](?![A-Za-z’])"
TOP = r"−?√?\d+/\d+(?!\w)|\([^()]*\)/\([^()]*\)"
MATHS = re.compile("(?P<over>%s)|(?P<letter>%s|%s)" % (TOP, SIDE, NUMBER))


def symbols(value):
    """5² + 7² or 2bc, as Typst mathematics."""
    value = re.sub(r"√(\d+)", r"sqrt(\1)", value.strip("()"))
    value = value.replace("²", "^2 ").replace("×", " times ")
    value = value.replace("−", "-")
    return re.sub(r"(?<![a-z])([a-fp-r])([a-fp-r])(?![a-z])", r" \1 \2 ",
                  value)


def prose(value, size=11.5):
    """The usual wording, with fractions and small letters set as maths."""
    if re.fullmatch(L + "{2}", value):               # an answer such as ab
        return "#text(%spt)[$%s$]" % (size, " ".join(value))
    value = reworded(value)
    value = value.replace(" cos(", "\u00a0cos(")       # kept with its 2bc
    pieces, start = [], 0
    for match in MATHS.finditer(value):
        if match.start() > start:
            pieces.append(art.prose(value[start:match.start()], size))
        if match["over"]:
            top, bottom = re.split(r"/(?=[\d(])", match["over"], maxsplit=1)
            sign = "-" if top.startswith("−") else ""
            maths = "%sdisplay(frac(%s, %s))" % (
                sign, symbols(top.lstrip("−")), symbols(bottom))
        else:
            maths = " ".join(match["letter"])
        pieces.append("#text(%spt)[$%s$]" % (size, maths))
        start = match.end()
    if start < len(value):
        pieces.append(art.prose(value[start:], size))
    return "".join(pieces)


# ---- Drawings --------------------------------------------------------

def drawing(figure, max_width, max_height):
    if figure["kind"] != "bearing_map":
        return trig_area_paper.drawing(figure, max_width, max_height)
    scene = bearings_scene.build(figure)
    width = trig_area_paper.fitted_width(scene, max_width, max_height)
    return "#align(center)[%s]" % render_coordinate(scene, width)


RENDERER = stage_paper.StagePaper(
    plan, TITLE, drawing, LINES,
    shared_size=CELL, cell_size=CELL, card_size=CARD, key_size=KEY,
    default_lines=8, prose=prose, key_figure_space=(6, 4), key_row_gap=16,
)


def source(sheet, style, **options):
    return RENDERER.source(sheet, style, **options)
