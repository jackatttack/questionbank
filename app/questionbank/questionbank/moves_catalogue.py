"""Curriculum forms for the Translations and reflections ladder.

Role: settings · Part of: questionbank/transformations · Pure

GCSE G7 (transformations) and G24 (translation vectors), at both tiers.
Grades are teaching estimates.
"""

from .catalogue import APPLIED, BOTH, PROBLEM, REASONING, TECHNIQUE
from .moves_plan import DESCRIBE, JOURNEY, REFLECT, TOPIC, TRANSLATE


# (skill, key, title, specification, grades, marks, objective)
FORMS = (
    (JOURNEY, "read_point", "Compare positions on a grid", "G7", (1, 2), 1,
     TECHNIQUE),
    (JOURNEY, "read_height", "Find points at the same height", "G7", (1, 2),
     1, TECHNIQUE),
    (JOURNEY, "read_gap", "Count squares between two points", "G7", (1, 2), 1,
     TECHNIQUE),
    (JOURNEY, "walk", "Describe a journey on a grid", "G24", (1, 2), 1,
     TECHNIQUE),
    (JOURNEY, "move_point", "Follow a journey from a point", "G24", (1, 2), 1,
     TECHNIQUE),
    (JOURNEY, "find_move", "Find the journey to a point", "G24", (2, 3), 1,
     TECHNIQUE),
    (JOURNEY, "vector_words", "Read a column vector in words", "G24", (2, 3),
     1, TECHNIQUE),
    (JOURNEY, "vector_draw", "Draw a column vector", "G24", (2, 3), 1,
     TECHNIQUE),
    (JOURNEY, "vector_apply", "Move a point by a column vector", "G24",
     (2, 3), 1, TECHNIQUE),
    (JOURNEY, "vector_back", "Reverse a column vector", "G24", (3, 4), 1,
     TECHNIQUE),
    (JOURNEY, "write_vector", "Write a move as a column vector", "G24",
     (2, 3), 1, TECHNIQUE),
    (JOURNEY, "vector_between", "Find the vector between two points", "G24",
     (3, 4), 1, TECHNIQUE),

    (TRANSLATE, "translate_corner", "Translate one vertex", ("G7", "G24"),
     (2, 3), 1, TECHNIQUE),
    (TRANSLATE, "translate_why", "Explain where a vertex lands",
     ("G7", "G24"), (3, 4), 1, REASONING),
    (TRANSLATE, "translate_shape", "Translate a triangle", ("G7", "G24"),
     (3, 3), 2, TECHNIQUE),
    (TRANSLATE, "corner_vector", "Find the vector for one vertex",
     ("G7", "G24"), (3, 4), 1, TECHNIQUE),
    (TRANSLATE, "translation_test", "Test whether a move is a translation",
     ("G7", "G24"), (4, 4), 2, REASONING),
    (TRANSLATE, "translation_repair", "Correct a translated vertex",
     ("G7", "G24"), (4, 4), 1, TECHNIQUE),
    (TRANSLATE, "name_translation", "Describe a translation fully",
     ("G7", "G24"), (3, 4), 2, TECHNIQUE),
    (TRANSLATE, "undo_vector", "Find the vector that undoes a translation",
     ("G7", "G24"), (3, 4), 1, TECHNIQUE),
    (TRANSLATE, "original_corner", "Find a vertex before a translation",
     ("G7", "G24"), (4, 4), 1, TECHNIQUE),
    (TRANSLATE, "original_shape", "Draw a triangle before a translation",
     ("G7", "G24"), (4, 5), 2, PROBLEM),
    (TRANSLATE, "original_check", "Check a translated vertex",
     ("G7", "G24"), (4, 4), 1, REASONING),

    (REFLECT, "reflect_point", "Reflect a point in a line", "G7", (2, 4), 1,
     TECHNIQUE),
    (REFLECT, "on_mirror", "Know that points on the mirror stay fixed", "G7",
     (3, 4), 1, REASONING),
    (REFLECT, "wrong_mirror", "Find the mirror line used by mistake", "G7",
     (3, 4), 1, REASONING),
    (REFLECT, "reflect_shape", "Reflect a triangle in a line", "G7", (3, 4),
     2, TECHNIQUE),
    (REFLECT, "fixed_corner", "Find the vertex that stays fixed", "G7",
     (3, 4), 1, TECHNIQUE),
    (REFLECT, "swap_coordinates", "Describe a reflection in y = x", "G7",
     (4, 4), 1, REASONING),
    (REFLECT, "order_reversed", "Know that reflections reverse order", "G7",
     (4, 5), 1, REASONING),
    (REFLECT, "find_mirror", "Find the equation of a mirror line", "G7",
     (4, 5), 2, TECHNIQUE),
    (REFLECT, "mirror_midpoint", "Find the midpoint of a point and its image",
     "G7", (3, 4), 1, TECHNIQUE),
    (REFLECT, "mirror_test", "Test a third vertex in a mirror line", "G7",
     (4, 5), 2, REASONING),
    (REFLECT, "mirror_only", "Explain why a mirror line is the only one",
     "G7", (5, 5), 1, REASONING),
    (REFLECT, "length_test", "Use a length to reject a reflection", "G7",
     (5, 5), 2, REASONING),

    (DESCRIBE, "same_perimeter", "Know that perimeters stay the same", "G7",
     (3, 4), 1, TECHNIQUE),
    (DESCRIBE, "same_area", "Know that areas stay the same", "G7", (3, 4), 1,
     TECHNIQUE),
    (DESCRIBE, "which_reverses", "Choose the transformation that reverses "
     "order", "G7", (4, 5), 1, REASONING),
    (DESCRIBE, "one_translation", "Compare a mirror image with a translation",
     "G7", (4, 5), 1, REASONING),
    (DESCRIBE, "describe", "Describe a translation or reflection fully",
     ("G7", "G24"), (4, 5), 2, APPLIED),
)


def build(bank):
    skill = bank.skill
    skill(JOURNEY, "Read and write moves on a grid", "Geometry", TOPIC)
    skill(TRANSLATE, "Translate shapes with column vectors", "Geometry",
          TOPIC, (JOURNEY,))
    skill(REFLECT, "Reflect shapes in lines", "Geometry", TOPIC, (JOURNEY,))
    skill(DESCRIBE, "Describe translations and reflections", "Geometry",
          TOPIC, (TRANSLATE, REFLECT))
    for owner, key, title, spec, grade, marks, objective in FORMS:
        bank.form(owner, key, title, spec, grade, marks, tier=BOTH,
                  ao=objective, model="transformation", state="implemented")
    return bank
