"""Percentages worksheet settings and drawing sizes.

Role: present · Part of: worksheet_studio/percentages · Pure

Shared stage composition lives in stage_paper and the notation for money,
percentages and multipliers in number_notation.
"""

from questionbank import percentages_plan as plan

from . import percentages_scene, stage_paper
from .geometry_typst import render_coordinate
from .number_notation import prose, table_source


# ---- Settings (editable) ---------------------------------------------

# Working lines for each kind of question.
LINES = {
    "read_grid": 2, "read_strip": 3, "from_fraction": 3, "from_decimal": 3,
    "to_decimal": 3, "to_fraction": 4, "beyond_whole": 4, "familiar": 4,
    "ten": 3, "one": 3, "build": 6, "below_one": 5, "fractional": 5,
    "operator": 2, "decimal": 4, "above_hundred": 4, "change_amount": 4,
    "new_amount": 5, "new_percentage": 2, "multiplier": 3,
    "read_multiplier": 3, "apply_change": 7, "change_claim": 7,
    "as_percentage": 5, "percent_change": 6, "compare_gain": 5,
    "compare_rate": 5, "reverse_part": 6, "before_change": 8,
    "divide_back": 7, "up_and_down": 7, "restore": 8, "simple_interest": 5,
    "simple_balance": 5, "simple_time": 7, "compound_balance": 6,
    "compound_year": 6, "repeated_change": 7, "claim": 7, "discount": 8,
    "reverse_remaining": 9, "overall_change": 7, "repeated_back": 9,
    "find_rate": 9, "first_year": 11, "area_change": 9, "weighted": 11,
}
WIDE = 415                   # drawings above a stage
IN_CELL = {"strips": 232, "grids": 200, "bars": 232}
IN_KEY = 222
CARD_WIDTH = 262
TABLE_ABOVE = 400
TABLE_IN_CELL = 176          # two columns, inside one question

INSIDE, ABOVE_ALL, KEY = (1, 1), (2, 1), (3, 1)    # places a drawing is printed


# ---- Drawings --------------------------------------------------------

def drawing(fig, max_width, max_height):
    where = max_width, max_height
    if fig["study"] == "table":
        rows = fig["rows"]
        cell = TABLE_IN_CELL if len(rows[0]) == 2 else 226
        width = {INSIDE: cell, ABOVE_ALL: TABLE_ABOVE, KEY: cell}.get(
            where, min(max_width, cell))
        return "#v(4pt)" + table_source(rows, width)
    width = {INSIDE: IN_CELL[fig["study"]], ABOVE_ALL: WIDE, KEY: IN_KEY}.get(
        where, max_width)
    options = {}
    if fig["study"] == "grids" and where != ABOVE_ALL:
        options["columns"] = 2           # squares stay large enough to count
    scene = percentages_scene.build(fig, **options)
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
)


def source(sheet, style, **options):
    return RENDERER.source(sheet, style, **options)
