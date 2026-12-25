"""Pages for Area of any triangle.

Role: present · Part of: worksheet_studio/trigonometry · Pure

Plain triangles use triangle_scene and the looks picked in GALLERY_REGISTER
05A. Heights and larger shapes use composite_scene. StagePaper owns the page.
"""

import re

from questionbank import trig_area_plan as plan

from . import composite_scene, stage_paper, triangle_scene
from .geometry_typst import coordinate_label, render_coordinate


TITLE = "Area of any triangle"

# ---- Settings (editable) ---------------------------------------------

LINES = {
    "height": 4, "error": 5, "sine": 4, "build": 7, "obtuse": 7,
    "included": 2, "expression": 3, "check": 4, "exact": 6, "calculate": 5,
    "applied": 9, "opening": 6, "largest": 6, "length": 6, "find_sine": 6,
    "find_angle": 7, "backwards": 8, "parallelogram": 6,
    "quadrilateral": 7, "review": 9, "challenge": 10,
}
CELL = (205, 118)
CARD = (290, 165)
KEY = (185, 105)
COMPARE = (.98, .98)       # each of two triangles, as a share of a cell

art = stage_paper.art


# ---- Wording ---------------------------------------------------------

# AD/10, 3/4 and √3/2: the only fractions the questions write.
FRACTION = re.compile(r"(?<![\w.])(√?\d+|[A-Z]{2})/(\d+)(?![\w.])")
# A side called a, b or c, and never the word "a".
SIDE = re.compile(
    r"(?<== )[abc]\b|(?<=length )a(?= and b)|(?<=length a and )b\b"
    r"|(?<=terms of )c\b|(?<=÷ )c\b|(?<=½)a[bc]\b|(?<![A-Za-z])c(?= sin)"
    r"|(?<=½ × )a(?= ×)")


def part(value):
    if value.startswith("√"):
        return "sqrt(%s)" % value[1:]
    return '"%s"' % value if value.isupper() else value


def prose(value, size=11.5):
    """The usual wording, with these fractions and sides set as maths."""
    pieces, start = [], 0
    marks = list(FRACTION.finditer(value)) + list(SIDE.finditer(value))
    for match in sorted(marks, key=lambda m: m.start()):
        if match.start() > start:
            pieces.append(art.prose(value[start:match.start()], size))
        if match.re is FRACTION:
            pieces.append("#text(%spt)[$display(frac(%s, %s))$]" % (
                size, part(match[1]), part(match[2])))
        else:
            pieces.append("#text(%spt)[$%s$]" % (size, " ".join(match[0])))
        start = match.end()
    if start < len(value):
        pieces.append(art.prose(value[start:], size))
    return "".join(pieces)


# ---- Drawings --------------------------------------------------------

def label(value):
    """a, 2x and x + 4 as mathematics. Corners and numbers as they were."""
    text = str(value).translate({ord("𝑎"): "a", ord("𝑏"): "b",
                                 ord("𝑐"): "c"})
    if re.fullmatch(r"[\d.]*[a-z](?: [+−] \d+)?", text):
        return "$%s$" % text.replace("−", "-")
    return coordinate_label(value)


def drawn(scene, width):
    return render_coordinate(scene, width, label)


def fitted_width(scene, max_width, max_height):
    return min(max_width, max_height * scene["width"] / scene["height"])


def triangle(figure, max_width, max_height):
    width = fitted_width(triangle_scene.raw_scene(figure), max_width,
                         max_height)
    return drawn(triangle_scene.layout(figure, width), width)


def stacked(group, max_width, max_height):
    """Linked triangles at one scale, one above the other."""
    width = fitted_width(triangle_scene.comparison(group)[0],
                         max_width * COMPARE[0], max_height * COMPARE[1])
    rows = [drawn(scene, width)
             for scene in triangle_scene.comparison(group, width)]
    return "#stack(spacing: 2pt, %s)" % ", ".join(
        "[%s]" % one for one in rows)


def drawing(figure, max_width, max_height):
    if figure["kind"] == "triangle_comparison":
        body = stacked(figure, max_width, max_height)
    elif figure["kind"] == "triangle_geometry":
        body = triangle(figure, max_width, max_height)
    else:
        result = composite_scene.fitted(figure, max_width, max_height)
        body = drawn(result["scene"], result["width"])
    return "#align(center)[%s]" % body


RENDERER = stage_paper.StagePaper(
    plan, TITLE, drawing, LINES,
    shared_size=CELL, cell_size=CELL, card_size=CARD, key_size=KEY,
    default_lines=6, prose=prose, key_figure_space=(6, 4), key_row_gap=16,
)


def source(sheet, style, **options):
    return RENDERER.source(sheet, style, **options)
