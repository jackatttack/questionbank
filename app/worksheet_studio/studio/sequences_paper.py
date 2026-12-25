"""Sequences worksheet settings and drawing sizes.

Role: present · Part of: worksheet_studio/sequences · Pure

Shared stage composition lives in stage_paper. Rules use number_notation, and
every term of a list is set in the same figures, so 3, 0, −3 matches.
"""

import re

from questionbank import sequences_plan as plan

from . import sequences_scene, stage_paper
from .geometry_typst import render_coordinate
from .number_notation import convert, prose as line_of
from .number_notation import table_source


# ---- Settings (editable) ---------------------------------------------

# Working lines for each kind of question.
LINES = {
    "count_pieces": 2, "draw_next": 9, "pattern_step": 2, "later_picture": 5,
    "fixed_part": 3, "why_growth": 4, "pattern_part": 4, "pattern_rule": 4,
    "next_terms": 4, "missing_terms": 4, "find_rule": 4, "special": 4,
    "add_two": 4, "add_two_back": 5, "add_two_later": 6, "multiply": 5,
    "continue_claim": 6, "term_at": 4, "position_of": 2,
    "position_or_term": 4, "first_terms": 5, "substitute": 4, "why_offset": 5,
    "difference": 3, "multiples": 3, "offset": 3, "nth_term": 6,
    "nth_falling": 6, "nth_fraction": 6, "is_term": 6, "step_between": 5,
    "first_term": 5, "rule_from_two": 8, "rule_claim": 7, "row_size": 6,
    "row_position": 6, "row_possible": 7, "terms_match": 10,
    "first_differences": 2, "second_differences": 2, "next_difference": 2,
    "next_term": 3, "square_rule": 6, "square_coefficient": 4,
    "remove_square": 6, "quadratic_rule": 11, "quadratic_half": 12,
    "quadratic_member": 8, "quadratic_later": 13, "equal_terms": 11,
    "area_possible": 11, "jump_count": 4, "geometric_term": 6,
    "geometric_rule": 6,
}
SCALE = {"tiles": 0.92, "matches": 0.92, "dots": 0.8, "pairs": 0.72,
         "differences": 0.9}
WIDE = 415                   # drawings above a stage
IN_CELL = 232
CARD_WIDTH = 262
TABLE_ABOVE = 400

INSIDE, ABOVE_ALL, KEY = (1, 1), (2, 1), (3, 1)    # places a drawing is printed


# ---- Lists of terms --------------------------------------------------

TERM = r"(?:−?\d+(?:\.\d+)?(?:/\d+)?|□)"
# Not "n = 4, 4n = 16" or "5 − 3 = 2, 7 − 5 = 2", where the comma ends a sum.
LIST = re.compile(r"(?<![\w.])(?<!= )%s(?:, %s)+(?![\w/.]\w| [−+=×÷]|[a-z])"
                  % (TERM, TERM))


def term(text, alone):
    if text == "□":
        return convert(text)
    source = "$%s$" % convert(text)
    if "/" in text and alone:
        source = "$display(%s)$" % convert(text)
    return "#box[%s]" % source


def prose(value, size=11, colour=None):
    """number_notation, with each term of a list set as mathematics."""
    value = str(value)
    parts, cursor = [], 0
    alone = bool(re.fullmatch(LIST.pattern + r"(?:, …)?", value))
    if alone and size > 10:
        size += 1.5
    for match in LIST.finditer(value):
        if match.start() > cursor:
            parts.append(line_of(value[cursor:match.start()], size, colour))
        parts.append("#text(%gpt%s)[%s]" % (
            size, ",fill:" + colour if colour else "",
            ", ".join(term(t, alone) for t in match.group().split(", "))))
        cursor = match.end()
    if not parts:
        return line_of(value, size, colour)
    if cursor < len(value):
        parts.append(line_of(value[cursor:], size, colour))
    return "".join(parts)


# ---- Drawings --------------------------------------------------------

def drawing(fig, max_width, max_height):
    where = max_width, max_height
    room = {INSIDE: IN_CELL, ABOVE_ALL: WIDE, KEY: 222}.get(where, max_width)
    if fig["study"] == "given":
        return ("#align(center)[#box(fill:rgb(\"#eef4ec\"),inset:(x:16pt,"
                "y:9pt),radius:4pt)[%s]]" % prose(fig["text"], 12.5))
    if fig["study"] == "table":
        return "#v(4pt)" + table_source(
            fig["rows"], TABLE_ABOVE if where == ABOVE_ALL else min(room, 232))
    scene = sequences_scene.build(fig)
    width = min(room, scene["width"] * SCALE[fig["study"]])
    if where not in (INSIDE, ABOVE_ALL, KEY):
        width = min(width, max_height * scene["width"] / scene["height"])
    return "#align(center)[%s]" % render_coordinate(scene, width)


def size_in_question(fig, cards):
    return (CARD_WIDTH, 300) if cards else INSIDE


RENDERER = stage_paper.StagePaper(
    plan, plan.TOPIC, drawing, LINES,
    shared_size=INSIDE,
    cell_size=INSIDE,
    card_size=(CARD_WIDTH, 300),
    key_size=KEY,
    above_size=ABOVE_ALL,
    figure_size=size_in_question,
    steps=stage_paper.teaching_steps,
    prose=prose,
    key_figure_space=(8, 5),
    key_row_gap=18,
    common=(19, 30),
)


def source(sheet, style, **options):
    return RENDERER.source(sheet, style, **options)
