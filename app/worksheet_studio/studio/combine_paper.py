"""Working space and grid sizes for the Combined transformations ladder.

Role: settings, present · Part of: worksheet_studio/transformations · Pure

Two steps can travel a long way, so a grid above a stage can be wider than it
is tall, as in the Enlargements ladder.
"""

from questionbank import combine_plan as plan

from . import transform_paper


# Working lines for each kind of question. A question with its own grid only
# needs room to write coordinates or a description.
LINES = {
    "first_step": 4, "two_steps": 6, "order_matters": 7, "why_same": 7,
    "slide_changes": 7, "add_vectors": 7, "two_mirrors": 5, "mirror_pair": 4,
    "mirrors_swapped": 4, "missing_mirror": 4, "add_turns": 8,
    "multiply_factors": 7, "undo_first": 6, "undo_point": 7, "undo_both": 7,
    "rotated_image": 5, "missing_vector": 5, "check_corner": 6,
    "still_congruent": 6, "combined_area": 8, "combined_perimeter": 8,
    "combined_angles": 8, "combined_order": 8, "one_reflection": 8,
    "one_translation": 8, "draw_two": 2, "single_transformation": 3,
}

RENDERER = transform_paper.renderer(
    plan, LINES, above=(370, 268), cell=(228, 218), key=(240, 240),
    card=(370, 280),
    common=(10, 11), once={14: (plan.SECOND_MIRROR,)})


def source(sheet, style, **options):
    return RENDERER.source(sheet, style, **options)
