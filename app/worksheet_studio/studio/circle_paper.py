"""Shared presentation settings for the circle teaching ladders.

Role: present · Part of: worksheet_studio/circles · Pure

Circles are as tall as they are wide, so every drawing gets more height
than an ordinary angle diagram.
"""

import math

from questionbank import circle_connected_plan, circle_tangents_plan
from questionbank import circle_theorems_plan

from . import composite_scene
from . import stage_paper
from .geometry_typst import coordinate_label, render_coordinate


PLANS = {
    circle_theorems_plan.KEY: (circle_theorems_plan, "Circle Theorems"),
    circle_tangents_plan.KEY: (circle_tangents_plan, "Tangent Theorems"),
    circle_connected_plan.KEY: (circle_connected_plan,
                                "Connected Circle Theorems"),
}

# ---- Settings (editable) ---------------------------------------------

# Largest width and height of each kind of drawing, in points.
SHARED = (210, 175)
CELL = (200, 140)
CARD = (290, 200)
KEY_SIZE = (240, 200)
KEY_PLAIN = (170, 125)

# From stage 5 circles print larger, so narrow angles have room.
LABELLED = (240, 200)
LABELLED_RADIUS = 122      # circle size compared with its labels
WIDEST = 3.8               # a drawing wider than this many radii is reduced
REDUCED = 380              # to this overall size, so its labels stay readable
TWO_TANGENTS = (240, 240)  # taller, to reach the point P outside the circle

# Lines for writing under each kind of question.
WORK_LINES = {
    "circle_parts": 2,
    "circle_reason": 4,
    "circle_arcs": 2,
    "circle_draw": 1,
    "circle_chord": 2,
    "circle_stands": 2,
    "circle_error": 5,
    "circle_equal_radii": 3,
    "circle_isosceles": 4,
    "circle_exterior": 4,
    "circle_discover": 4,
    "circle_proof": 9,
    "circle_centre": 3,
    "circle_claim": 5,
    "circle_reflex": 3,
    "circle_other_centre": 5,
    "circle_diameter": 3,
    "circle_semicircle": 4,
    "circle_moving": 5,
    "circle_condition": 4,
    "circle_same_reason": 5,
    "circle_segment": 3,
    "circle_segment_name": 3,
    "circle_opposite_why": 7,
    "circle_opposite": 3,
    "circle_opposite_name": 2,
    "circle_exterior_quad": 3,
    "circle_exterior_why": 6,
    "circle_chord_why": 7,
    "circle_chord_half": 3,
    "circle_chord_length": 6,
    "circle_recognise": 4,
    "circle_explore": 4,
    "circle_explore_all": 8,
    "circle_routes": 8,
    "circle_chain": 6,
    "circle_algebra": 7,
    "circle_two_reasons": 9,
    "tangent_contact": 2,
    "tangent_decide": 4,
    "tangent_right": 3,
    "tangent_draw": 2,
    "tangent_chain": 5,
    "tangent_missing": 7,
    "tangent_halves": 4,
    "tangent_why": 7,
    "tangent_length": 3,
    "tangent_isosceles": 4,
    "tangent_pairs": 5,
    "tangent_perimeter": 4,
    "tangent_algebra": 7,
    "tangent_discover": 4,
    "tangent_compare": 6,
    "tangent_alternate": 3,
    "tangent_symbol": 4,
    "tangent_follow": 2,
    "tangent_match": 2,
    "tangent_applies": 5,
    "tangent_condition": 6,
    "tangent_two_angles": 7,
    "tangent_other": 5,
    "tangent_triangle": 6,
    "tangent_explore": 5,
    "tangent_routes": 10,
    "connected_explore": 5,
    "connected_routes": 9,
    "connected_first": 4,
    "connected_compare": 8,
    "connected_radii": 6,
    "connected_draw": 5,
    "connected_hidden": 6,
    "connected_inside": 6,
    "connected_outside": 6,
    "connected_why": 7,
    "connected_parallel": 5,
    "connected_crossing": 7,
    "connected_shape": 6,
    "connected_hexagon": 6,
    "connected_exact": 7,
    "connected_alternate": 4,
    "connected_sides": 5,
    "connected_tangents": 7,
    "connected_pythagoras": 7,
    "connected_area": 4,
    "connected_height": 8,
    "connected_equation": 8,
    "connected_challenge": 11,
}


def is_labelled(fig):
    """True for circles used to work with angles, not just to read."""
    return not fig.get("shared") and (
        bool({"O", "E", "P", "T"} & set(fig.get("names", ())))
        or (len(fig["segments"]) >= 3 and "angles" not in fig)
        or any("label" in row or (row.get("accent") and "tone" not in row)
               for row in fig.get("angles", ())))


def cell_size(fig, cards):
    if cards:
        return CARD
    if not fig.get("circles"):
        return CELL
    if {"A", "P"} <= set(fig.get("names", ())) and not fig.get("shared"):
        return TWO_TANGENTS
    return LABELLED if is_labelled(fig) else CELL


def circle_radius(fig):
    """Drawn radius. Smaller when a tangent runs far outside the circle."""
    centre, through = (fig["points"][n] for n in fig["circles"][0])
    radius = math.dist(centre, through)
    furthest = max(math.dist(centre, p) for p in fig["points"].values())
    across = furthest / radius + 1
    return LABELLED_RADIUS if across <= WIDEST else REDUCED / across


def fit(fig, max_width, max_height):
    """The finished drawing at print size, with its label diagnostics."""
    if not fig.get("circles"):
        return composite_scene.fitted(fig, max_width, max_height)
    if is_labelled(fig):
        return composite_scene.fitted(
            fig, max_width, max_height, circle_radius(fig))
    if (max_width, max_height) == KEY_SIZE:
        max_width, max_height = KEY_PLAIN
    return composite_scene.fitted(fig, max_width, max_height)


def label(text):
    """An unknown angle such as t is set as mathematics, like x."""
    return "$t$" if text == "t" else coordinate_label(text)


def drawing(fig, max_width, max_height):
    result = fit(fig, max_width, max_height)
    return "#align(center)[%s]" % render_coordinate(
        result["scene"], result["width"], label)


RENDERERS = {
    key: stage_paper.StagePaper(
        plan, title, drawing, WORK_LINES,
        shared_size=SHARED, cell_size=CELL, card_size=CARD,
        key_size=KEY_SIZE, default_lines=4, figure_size=cell_size,
        key_figure_space=(10, 8), key_row_gap=18)
    for key, (plan, title) in PLANS.items()
}


def source(sheet, style, key=False, cards=False, grades=True, stages=None):
    renderer = RENDERERS.get(sheet["ladder"])
    if renderer is None:
        raise ValueError("Expected a circle ladder")
    return renderer.source(sheet, style, key, cards, grades, stages)
