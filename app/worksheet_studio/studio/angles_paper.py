"""Shared presentation settings for the Angles teaching ladders.

Role: present · Part of: worksheet_studio/angles · Pure

Each teaching plan uses StagePaper with the same Angles drawing
and sizing conventions. Measurement figures retain additional room
for real protractors.
"""

from questionbank import (angles_plan, angles_parallel_plan,
                          angles_triangles_plan, angles_polygons_plan,
                          angles_connected_plan)

from . import stage_paper
from . import angles_scene
from .geometry_typst import render_coordinate


PLANS = {
    angles_plan.KEY: (angles_plan, "Angle Foundations"),
    angles_parallel_plan.KEY: (angles_parallel_plan, "Parallel Lines"),
    angles_triangles_plan.KEY: (angles_triangles_plan,
                                "Triangles & Quadrilaterals"),
    angles_polygons_plan.KEY: (angles_polygons_plan, "Polygon Angles"),
    angles_connected_plan.KEY: (angles_connected_plan, "Connected Angles"),
}

# ---- Settings (editable) ---------------------------------------------

SHARED_HEIGHT, SHARED_MAX_WIDTH = 175, 210
CELL_HEIGHT, CELL_MAX_WIDTH = 110, 200
MEASURE_HEIGHT, MEASURE_MAX_WIDTH = 155, 230
PAIR_HEIGHT, PAIR_MAX_WIDTH = 95, 215
CARD_HEIGHT, CARD_MAX_WIDTH = 160, 290
KEY_HEIGHT, KEY_MAX_WIDTH = 90, 160

# Connected Angles only: tall drawings and worked diagrams get more height.
TALL_HEIGHT, TALL_RATIO = 140, 0.8
CONNECTED_KEY_HEIGHT, CONNECTED_KEY_MAX_WIDTH = 135, 200

WORK_LINES = {
    "turn": 2, "turn_degrees": 2, "direction": 2, "direction_reason": 4,
    "classify": 2, "estimate": 2, "measure": 2, "arm_length": 2,
    "arm_length_reason": 4, "right_split": 3, "line_pair": 3,
    "line_multi": 3, "point_sum": 3, "choose_total": 3,
    "crossing_build": 3, "crossing_pattern": 4, "opposite_proof": 5,
    "crossing_find": 3, "error": 6, "equation": 3, "solve": 5, "explore": 5,
    "parallel_structure": 2, "parallel_copy": 3, "parallel_families": 3,
    "parallel_find": 3, "corresponding": 3, "alternate": 3, "co_interior": 3,
    "parallel_name": 2, "parallel_reason": 4, "parallel_limit": 4,
    "multi_transversal": 4, "prove_parallel": 4, "parallel_equation": 3,
    "parallel_solve": 5, "parallel_shape": 4, "parallel_explore": 5,
    "parallel_review": 4,
    "tri_sum": 3, "tri_reason": 4, "tri_proof": 4, "tri_find": 3,
    "tri_right": 3, "tri_reflect": 3, "tri_symmetry": 4, "iso_base": 3,
    "iso_apex": 3, "iso_mixed": 4, "tri_special": 3, "ext_pair": 3,
    "ext_discover": 3, "ext_proof": 5, "ext_apply": 3, "quad_sum": 3,
    "quad_special": 4, "tri_algebra": 5, "quad_algebra": 5,
    "tri_explore": 5, "tri_review": 5,
    "poly_slice": 3, "poly_sum": 3, "poly_formula": 4, "poly_reason": 4,
    "poly_irregular": 4, "poly_ext_pair": 3, "poly_walk": 3,
    "poly_ext_sum": 3, "poly_reg_ext": 3, "poly_reg_int": 4,
    "poly_sides_ext": 3, "poly_sides_int": 4, "poly_reg_mixed": 4,
    "poly_exist": 4, "poly_sides_sum": 4, "poly_algebra": 5,
    "poly_fit": 4, "poly_explore": 5, "poly_challenge": 5,
    "poly_gap": 9, "poly_between": 7, "poly_hidden": 10, "poly_extended": 9,
    "connect_explore": 6, "connect_enough": 5, "connect_fact": 4,
    "connect_nested": 3, "connect_apex": 4, "connect_between": 5,
    "connect_cross": 5, "connect_equal": 6, "connect_route": 6,
    "connect_shared": 4, "connect_polygon": 4, "connect_diagonal": 4,
    "connect_reverse": 6, "connect_proof": 8, "connect_challenge": 7,
}

art = stage_paper.art


def drawing(fig, max_width, max_height):
    if fig["kind"] == "composite_geometry":
        from . import composite_scene
        result = composite_scene.fitted(fig, max_width, max_height)
        return "#align(center)[%s]" % render_coordinate(
            result["scene"], result["width"])
    scene = angles_scene.build(fig)
    width = min(max_width, max_height * scene["width"] / scene["height"])
    return "#align(center)[%s]" % render_coordinate(scene, width)


def is_tall(fig):
    """True when a named-point drawing is nearly as tall as it is wide."""
    xs, ys = zip(*fig["points"].values())
    return max(ys) - min(ys) >= TALL_RATIO * (max(xs) - min(xs))


def key_size(plan):
    """Connected Angles prints larger worked diagrams in its answers."""
    if plan is angles_connected_plan:
        return CONNECTED_KEY_MAX_WIDTH, CONNECTED_KEY_HEIGHT
    return KEY_MAX_WIDTH, KEY_HEIGHT


def cell_size(fig, cards):
    if cards:
        return CARD_MAX_WIDTH, CARD_HEIGHT
    if fig.get("measure"):
        return MEASURE_MAX_WIDTH, MEASURE_HEIGHT
    if fig["kind"] == "angle_pair":
        return PAIR_MAX_WIDTH, PAIR_HEIGHT
    if fig["kind"] == "composite_geometry" and is_tall(fig):
        return CELL_MAX_WIDTH, TALL_HEIGHT
    return CELL_MAX_WIDTH, CELL_HEIGHT


def make_renderer(plan, title):
    """Give each Angles ladder its own plan and shared presentation."""
    return stage_paper.StagePaper(
        plan, title, drawing, WORK_LINES,
        shared_size=(SHARED_MAX_WIDTH, SHARED_HEIGHT),
        cell_size=(CELL_MAX_WIDTH, CELL_HEIGHT),
        card_size=(CARD_MAX_WIDTH, CARD_HEIGHT),
        key_size=key_size(plan),
        default_lines=3,
        figure_size=cell_size,
    )


RENDERERS = {
    key: make_renderer(plan, title)
    for key, (plan, title) in PLANS.items()
}


# ---- Existing public interfaces ---------------------------------------

shared_figure = stage_paper.shared_figure
grid_of = stage_paper.grid_of

# Cell formatting is identical across the Angles family.
work_lines = RENDERERS[angles_plan.KEY].work_lines
practice_cell = RENDERERS[angles_plan.KEY].practice_cell
key_cell = RENDERERS[angles_plan.KEY].key_cell


def source(sheet, style, key=False, cards=False, grades=True, stages=None):
    renderer = RENDERERS.get(sheet["ladder"])
    if renderer is None:
        raise ValueError("Expected an Angles ladder")
    return renderer.source(sheet, style, key, cards, grades, stages)