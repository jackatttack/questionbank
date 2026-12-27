"""Inequalities worksheet settings and drawing sizes.

Role: present · Part of: worksheet_studio/inequalities · Pure

Shared stage composition lives in stage_paper and the notation for signs and
expressions in number_notation.
"""

from questionbank import inequalities_plan as plan, inequality_moves

from . import inequalities_scene, stage_paper
from .geometry_typst import render_coordinate
from .number_notation import prose


# ---- Settings (editable) ---------------------------------------------

# Working lines for each kind of question.
LINES = {
    "compare": 2, "test_value": 3, "from_words": 3, "turn_round": 3,
    "one_solution": 3, "no_largest": 6, "keep_order": 4, "reverse_order": 4,
    "read_ray": 3, "draw_ray": 1, "test_between": 3, "draw_interval": 1,
    "list_integers": 3, "one_step": 4, "two_step": 6, "negative_step": 5,
    "negative_two_step": 7, "first_step": 7, "both_sides": 8, "brackets": 9,
    "integer_limit": 7, "integer_claim": 7, "decision": 10, "double": 7,
    "combine": 3, "test_point": 4, "shade_side": 1, "shade_region": 1,
    "count_pairs": 10, "read_graph": 3, "quadratic": 10, "repeated_root": 6,
    "quadratic_context": 13, "leading": 12,
}
SIZE = {"lines": 232, "reflect": 222, "grid": 214, "curve": 215}   # a question
IN_KEY = {"lines": 216, "reflect": 216, "grid": 186, "curve": 150}
SKETCH = 132
FOUR_LINES = 330             # several lines above a stage
CURVE_ABOVE = 235
CARD_WIDTH = 262

INSIDE, ABOVE_ALL, KEY = (1, 1), (2, 1), (3, 1)    # places a drawing is printed


# ---- Drawings --------------------------------------------------------

def drawing(fig, max_width, max_height):
    where, study = (max_width, max_height), fig["study"]
    if where == ABOVE_ALL:
        width = CURVE_ABOVE if study == "curve" else FOUR_LINES
    elif where == INSIDE:
        width = SIZE[study]
    elif where == KEY:
        width = SKETCH if fig.get("sketch") else IN_KEY[study]
    else:
        width = max_width
    scene = inequalities_scene.build(fig)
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
    steps=inequality_moves.inequality,
    prose=prose,
    key_figure_space=(8, 5),
    key_row_gap=18,
    common=(21,),
)


def source(sheet, style, **options):
    return RENDERER.source(sheet, style, **options)
