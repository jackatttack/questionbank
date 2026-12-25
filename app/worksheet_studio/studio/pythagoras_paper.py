"""Pythagoras worksheet settings and specialist diagram sizing.

Role: present · Part of: worksheet_studio/pythagoras · Pure

StagePaper owns composition. The Pythagoras scene builder retains
the mathematical illustrations and enlarged squares-on-sides treatment.
"""

from questionbank import pythagoras_plan as plan

from . import stage_paper
from . import pythagoras_scene
from .geometry_typst import render_coordinate


TITLE = "Pythagoras"

# ---- Settings (editable) ---------------------------------------------

# Diagram sizes in pt: drawn at the height, unless that is wider than the cap.
SHARED_HEIGHT, SHARED_MAX_WIDTH = 170, 210    # beside a stage's questions
CELL_HEIGHT, CELL_MAX_WIDTH = 110, 200        # inside one question
SQUARES_HEIGHT, SQUARES_MAX_WIDTH = 190, 220  # squares on the sides
CARD_HEIGHT, CARD_MAX_WIDTH = 160, 290
KEY_HEIGHT, KEY_MAX_WIDTH = 90, 160

# Working lines by form: explanations of a mistake get 6, harder
# calculations 5-6, nothing below 2 (the teacher wants real room).
WORK_LINES = {
    "squares": 3, "error": 6, "triple": 3, "square_areas": 4, "can_use": 4,
    "hypotenuse": 2, "equation": 3, "hypotenuse_find": 5, "leg_find": 5,
    "add_subtract": 3, "non_integer": 6, "check": 5, "converse": 5, "exact": 6,
    "hidden": 3, "hidden_use": 6, "grid_distance": 4, "distance": 5,
    "connected_plan": 3, "connected": 6, "semicircle": 5, "tangent": 5,
    "chord": 5, "solid_name": 2, "solid_triangle": 4, "solid_length": 5,
    "solid_formula": 4, "solid_exact": 6, "algebraic": 7, "mixed": 7,
    "challenge": 9, "backwards": 11,
}

art = stage_paper.art


def drawing(fig, max_width, max_height):
    scene = pythagoras_scene.build(fig)
    width = min(max_width, max_height * scene["width"] / scene["height"])
    return "#align(center)[%s]" % render_coordinate(scene, width)


def shared_size(fig):
    if fig["kind"] == "pythagoras_squares":
        return SQUARES_MAX_WIDTH, SQUARES_HEIGHT
    return SHARED_MAX_WIDTH, SHARED_HEIGHT


RENDERER = stage_paper.StagePaper(
    plan, TITLE, drawing, WORK_LINES,
    shared_size=(SHARED_MAX_WIDTH, SHARED_HEIGHT),
    cell_size=(CELL_MAX_WIDTH, CELL_HEIGHT),
    card_size=(CARD_MAX_WIDTH, CARD_HEIGHT),
    key_size=(KEY_MAX_WIDTH, KEY_HEIGHT),
    default_lines=4,
    shared_figure_size=shared_size,
)


# ---- Existing public interfaces ---------------------------------------

shared_figure = stage_paper.shared_figure
grid_of = stage_paper.grid_of
work_lines = RENDERER.work_lines
practice_cell = RENDERER.practice_cell
key_cell = RENDERER.key_cell


def source(sheet, style, key=False, cards=False, grades=True, stages=None):
    return RENDERER.source(sheet, style, key, cards, grades, stages)