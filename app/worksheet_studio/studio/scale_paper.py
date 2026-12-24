"""Working space and grid sizes for the Enlargements ladder.

Role: settings, present · Part of: worksheet_studio/transformations · Pure

Enlargements travel further than turns, so a grid above a stage can be wider
than it is tall. Squares are still 6 mm there, and at least 5 mm in a question.
"""

from questionbank import scale_plan as plan

from . import transform_paper


# Working lines for each kind of question. A question with its own grid only
# needs room to write coordinates or a description.
LINES = {
    "walk_from_centre": 3, "vector_from_centre": 4, "vector_times": 4,
    "land_times": 4, "step_length": 6, "enlarge_point": 5, "wrong_centre": 6,
    "side_after": 5, "centre_corner": 4, "centre_stays": 4,
    "other_corners": 6, "angle_after": 5, "wrong_start": 6,
    "segment_midpoint": 5, "between_lines": 6, "enlarge_shape": 2,
    "base_after": 4, "centre_inside": 4, "parallel_sides": 4,
    "point_before": 6, "read_factor": 6, "ray_line": 4, "rays_meet": 4,
    "pair_factor": 6, "centre_beyond": 6, "undo_factor": 6,
    "length_factor": 7, "length_after": 7, "length_before": 7,
    "lengths_only": 7, "sides_after": 7, "perimeter_after": 7,
    "area_after": 7, "why_area": 7, "describe_enlargement": 3,
    "reverse_vector": 4, "negative_point": 5, "centre_midpoint": 5,
    "negative_shape": 2, "half_turn": 2, "why_half_turn": 8,
    "no_reflection": 8, "negative_length": 6, "perimeter_times": 6,
    "area_times": 6, "minus_means": 7, "undo_negative": 5,
    "centre_between": 6, "describe_half_turn": 6, "other_name": 6,
    "negative_before": 6, "describe_signed": 3,
}

RENDERER = transform_paper.renderer(
    plan, LINES, above=(370, 268), cell=(228, 233), key=(240, 240),
    card=(370, 280))


def source(sheet, style, **options):
    return RENDERER.source(sheet, style, **options)
