"""Working space for the Translations and reflections ladder.

Role: settings, present · Part of: worksheet_studio/transformations · Pure

Grids, vectors and sizes are shared by the whole family, in transform_paper.
"""

from questionbank import moves_plan as plan

from . import transform_paper


# Working lines for each kind of question. A question with its own grid only
# needs room to write coordinates or a description.
LINES = {
    "read_point": 2, "read_height": 2, "read_gap": 3, "walk": 4,
    "move_point": 3, "find_move": 4, "vector_words": 4, "vector_draw": 4,
    "vector_apply": 4, "vector_back": 4, "write_vector": 4,
    "vector_between": 4, "translate_corner": 4, "translate_why": 7,
    "translate_shape": 3, "corner_vector": 5, "translation_test": 7,
    "translation_repair": 5, "name_translation": 3, "undo_vector": 5,
    "original_corner": 5, "original_shape": 3, "original_check": 6,
    "reflect_point": 4, "on_mirror": 6, "wrong_mirror": 7,
    "reflect_shape": 3, "fixed_corner": 3, "swap_coordinates": 5,
    "order_reversed": 7, "find_mirror": 3, "mirror_midpoint": 5,
    "mirror_test": 7, "mirror_only": 7, "length_test": 9,
    "same_perimeter": 8, "same_area": 8, "which_reverses": 8,
    "one_translation": 9, "describe": 3,
}

RENDERER = transform_paper.renderer(plan, LINES)


def source(sheet, style, **options):
    return RENDERER.source(sheet, style, **options)
