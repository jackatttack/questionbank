"""Working space for the Rotations ladder.

Role: settings, present · Part of: worksheet_studio/transformations · Pure

Grids, vectors and sizes are shared by the whole family, in transform_paper.
"""

from questionbank import turn_plan as plan

from . import transform_paper


# Working lines for each kind of question. A question with its own grid only
# needs room to write coordinates or a description.
LINES = {
    "string_length": 3, "string_reach": 3, "string_test": 6, "clock_turn": 4,
    "turn_arrow": 3, "trace_corner": 3, "trace_shape": 5, "same_radius": 7,
    "turn_point": 5, "half_direction": 6, "centre_vector": 4,
    "turn_vector": 4, "still_corner": 3, "turn_shape": 3, "same_turn": 6,
    "shortest_turn": 3, "before_turn": 2, "radius_length": 3,
    "radii_triangle": 6, "radii_equal": 6, "centre_test": 7,
    "crease_midpoint": 5, "crease_line": 5, "many_centres": 6,
    "why_crease": 7, "creases_meet": 6, "name_rotation": 6, "corner_fits": 6,
    "corner_repair": 6, "half_centre": 3, "half_why": 8, "same_crease": 6,
    "find_centre": 3, "describe_rotation": 3,
}

RENDERER = transform_paper.renderer(plan, LINES)


def source(sheet, style, **options):
    return RENDERER.source(sheet, style, **options)
