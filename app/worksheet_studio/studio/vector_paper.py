"""Pages for the Vectors ladder: arrows, bold letters and working space.

Role: present · Part of: worksheet_studio/transformations · Pure

Column vectors and grids come from the Transformations pages. The letters 𝐚 and
AB⃗ in a question are printed in upright bold and with an arrow over them, and
the letters in an equation such as t = 2/3 are printed as mathematics.
"""

import re

from questionbank import vector_plan as plan
from questionbank.vector_work import ARROW, ZERO

from . import stage_paper, transform_paper, vector_scene
from .geometry_typst import render_coordinate


# ---- Settings (editable) ---------------------------------------------

ABOVE = (370, 268)           # one grid for the whole stage
CELL = (228, 218)            # a grid to draw on, inside one question
KEY = (240, 240)
CARD = (370, 280)
PLANE_ABOVE = (300, 178)     # a diagram with no grid
PLANE = (206, 138)

# Working lines for each kind of question. A proof needs the most.
LINES = {
    "between_points": 5, "equal_vectors": 5, "opposite_vector": 5,
    "reverse_vector": 4, "find_start": 5, "vector_length": 5,
    "draw_journey": 3, "add_columns": 6, "close_journey": 6,
    "multiply_column": 5, "negative_column": 5, "subtract_columns": 6,
    "zero_column": 5, "missing_move": 7, "solve_simple": 7,
    "combine_columns": 7, "solve_column": 9, "parallel_multiple": 8,
    "collinear_test": 8, "off_the_line": 8, "both_vectors": 7,
    "parallel_test": 7, "same_line_test": 7, "slide_to_line": 7,
    "write_route": 6, "closed_route": 7, "through_other": 7,
    "count_parts": 7, "one_part": 7, "shared_vector": 7, "locate_point": 7,
    "divided_route": 8, "past_the_end": 8, "why_negative": 8,
    "one_unknown": 8, "two_unknowns": 9, "why_not_parallel": 9,
    "prove_parallel": 11, "compare_lengths": 8, "parallel_reason": 7,
    "restore_parallel": 7, "prove_collinear": 11, "find_division": 9,
    "prove_beyond": 11, "same_midpoint": 10, "unknown_route": 9,
    "compare_routes": 11, "what_follows": 9, "same_line_why": 9,
    "point_on_line": 11, "exam_divided": 11, "exam_proof": 11,
    "exam_midpoint": 18, "exam_crossing": 18,
}


# ---- Notation --------------------------------------------------------

BOLD = "[\U0001d41a-\U0001d433]"
VARIABLE = r"(?<![A-Za-z′])[kpqrstxy](?![a-z′])"
TOKEN = "|".join((
    "[A-Z]{2}" + ARROW, BOLD, ZERO, transform_paper.VECTOR.pattern,
    r"\d+/\d+", r"\d+(?:\.\d+)?", VARIABLE, r"[+−=×()]", r"\s"))
RUN = re.compile("(?:%s)+" % TOKEN)
MAIN = re.compile("%s|%s|%s|%s" % (ARROW, BOLD, ZERO, VARIABLE))
PIECE = re.compile(TOKEN)


def mathematics(run):
    """One stretch of vector algebra as Typst mathematics."""
    found, after_term = [], False
    for match in PIECE.finditer(run):
        text = match.group()
        if text.endswith(ARROW):
            found.append("arrow(%s %s)" % (text[0], text[1]))
        elif re.fullmatch(BOLD, text):
            letter = chr(ord(text) - 0x1D41A + ord("a"))
            found.append("upright(bold(%s))" % letter)
        elif text == ZERO:
            found.append("upright(bold(0))")
        elif text[0] == "[":
            across, up = transform_paper.VECTOR.fullmatch(text).groups()
            found.append("vec(%s, %s, gap:#0.35em)" % (
                transform_paper.entry(across), transform_paper.entry(up)))
        elif "/" in text:
            found.append("frac(%s, %s)" % tuple(text.split("/")))
        elif text in "()":
            found.append("\\" + text)        # never stretched
        elif text in "+−×" and after_term:
            found.append("med %s med" % text.replace("×", "times"))
        elif text == "=":
            found.append("thick = thick")
        elif text.strip():
            found.append(text)
        if text.strip():
            after_term = text not in "(+−×="
    return " ".join(found).removesuffix(" thick")


def balanced(run):
    """Drop a bracket at either end that belongs to the sentence."""
    start, end = 0, len(run)
    while run[start:end].count("(") > run[start:end].count(")"):
        end = start + run[start:end].rindex("(")
    while run[start:end].count(")") > run[start:end].count("("):
        start += run[start:end].index(")") + 1
    return start, end


def level(run, options, mathematics):
    """One statement, in line with the words round it.

    It can break after its equals sign, but nowhere else. class keeps a side
    together and level with the words, which a box does not.
    """
    return " ".join("#text(%s)[$class(\"normal\", %s)$]" % (
        options, mathematics(side))
        for side in re.split(r"(?<==)", run) if side.strip())


def prose(value, size=11, colour=None):
    """Words with vector algebra set as mathematics."""
    value = str(value)
    options = "%spt%s" % (size, ",fill:" + colour if colour else "")
    output, cursor = [], 0
    for match in RUN.finditer(value):
        run = match.group()
        start, end = balanced(run)
        start += len(run[start:end]) - len(run[start:end].lstrip())
        end -= len(run[start:end]) - len(run[start:end].rstrip())
        run = run[start:end]
        if not MAIN.search(run):
            continue
        first, last = match.start() + start, match.start() + end
        if first > cursor:
            output.append(transform_paper.prose(value[cursor:first], size,
                                                colour))
        output.append(level(run, options, mathematics))
        cursor = last
    if cursor < len(value):
        output.append(transform_paper.prose(value[cursor:], size, colour))
    return "".join(output)


def label(text):
    if re.fullmatch(BOLD, text):
        return "$%s$" % mathematics(text)
    return transform_paper.label(text)


# ---- Drawings --------------------------------------------------------

def drawing(fig, max_width, max_height):
    if fig["kind"] != "vectors":
        return transform_paper.drawing(fig, max_width, max_height, label)
    limit = PLANE_ABOVE if fig.get("above") and max_width > PLANE[0] + 40 \
        else PLANE
    scene = vector_scene.build(fig, min(max_width, limit[0]),
                               min(max_height, limit[1]))
    return "#align(center)[%s]" % render_coordinate(scene, scene["width"],
                                                    label)


RENDERER = stage_paper.StagePaper(
    plan, plan.TOPIC, drawing, LINES,
    shared_size=CELL, cell_size=CELL, card_size=CARD, key_size=KEY,
    above_size=ABOVE, steps=stage_paper.teaching_steps, prose=prose,
    key_figure_space=(8, 5), key_row_gap=18, own_page=True)


def source(sheet, style, **options):
    return RENDERER.source(sheet, style, **options)
