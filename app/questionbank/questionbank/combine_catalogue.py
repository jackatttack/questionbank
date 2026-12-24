"""Curriculum forms for the Combined transformations ladder.

Role: settings · Part of: questionbank/transformations · Pure

GCSE G8 (combinations of transformations) with G7, Higher tier only. Grades
are teaching estimates.
"""

from .catalogue import APPLIED, HIGHER, PROBLEM, REASONING, TECHNIQUE
from .combine_plan import MIRRORS, ORDER, REPEAT, SINGLE, TOPIC, UNDO
from .moves_plan import REFLECT, TRANSLATE
from .scale_plan import NEGATIVE
from .turn_plan import ROTATE


# (skill, key, title, grades, marks, objective)
FORMS = (
    (ORDER, "first_step", "Do the first of two transformations", (5, 6), 1,
     TECHNIQUE),
    (ORDER, "two_steps", "Follow a point through two transformations", (6, 7),
     2, TECHNIQUE),
    (ORDER, "order_matters", "Decide whether the order matters", (6, 7), 1,
     REASONING),
    (ORDER, "why_same", "Explain why the order does not matter", (7, 7), 1,
     REASONING),
    (ORDER, "slide_changes", "Test the order for a new translation", (7, 7),
     2, REASONING),
    (ORDER, "add_vectors", "Combine two translations", (5, 6), 1, TECHNIQUE),

    (MIRRORS, "two_mirrors", "Follow a point through two reflections", (6, 7),
     2, TECHNIQUE),
    (MIRRORS, "mirror_pair", "Replace two reflections by one transformation",
     (7, 8), 2, APPLIED),
    (MIRRORS, "mirrors_swapped", "Swap the order of two reflections", (7, 8),
     2, APPLIED),
    (MIRRORS, "missing_mirror", "Find the second of two mirror lines", (7, 8),
     2, PROBLEM),

    (REPEAT, "add_turns", "Combine turns about one centre", (6, 7), 1,
     TECHNIQUE),
    (REPEAT, "multiply_factors", "Combine two scale factors", (6, 7), 1,
     TECHNIQUE),

    (UNDO, "undo_first", "Choose which step to undo first", (6, 7), 1,
     REASONING),
    (UNDO, "undo_point", "Find a point before two transformations", (7, 8), 2,
     PROBLEM),
    (UNDO, "undo_both", "Describe how to undo two transformations", (7, 8), 2,
     PROBLEM),
    (UNDO, "rotated_image", "Draw the first of two images", (5, 6), 2,
     TECHNIQUE),
    (UNDO, "missing_vector", "Find a missing translation", (6, 7), 2, PROBLEM),
    (UNDO, "check_corner", "Check a combined transformation", (6, 7), 1,
     REASONING),
    (UNDO, "still_congruent", "Decide whether an image is congruent", (6, 7),
     1, REASONING),

    (SINGLE, "combined_area", "Find an area after two transformations",
     (6, 7), 2, TECHNIQUE),
    (SINGLE, "combined_perimeter", "Find a perimeter after two "
     "transformations", (6, 7), 2, TECHNIQUE),
    (SINGLE, "combined_angles", "Know what happens to angles", (5, 6), 1,
     REASONING),
    (SINGLE, "combined_order", "Track the order round a shape", (7, 8), 1,
     REASONING),
    (SINGLE, "one_reflection", "Explain why one reflection is not enough",
     (8, 9), 2, REASONING),
    (SINGLE, "one_translation", "Explain why one translation is not enough",
     (7, 8), 1, REASONING),
    (SINGLE, "draw_two", "Draw a triangle after two transformations", (6, 7),
     3, TECHNIQUE),
    (SINGLE, "single_transformation", "Describe two transformations as one",
     (7, 9), 3, APPLIED),
)


def build(bank):
    skill = bank.skill
    skill(ORDER, "Follow two transformations in order", "Geometry", TOPIC,
          (TRANSLATE, REFLECT))
    skill(MIRRORS, "Combine two reflections", "Geometry", TOPIC,
          (ORDER, ROTATE))
    skill(REPEAT, "Combine turns or enlargements", "Geometry", TOPIC,
          (ROTATE, NEGATIVE))
    skill(UNDO, "Undo combined transformations", "Geometry", TOPIC,
          (ORDER, REPEAT))
    skill(SINGLE, "Describe combined transformations", "Geometry", TOPIC,
          (MIRRORS, REPEAT))
    for owner, key, title, grade, marks, objective in FORMS:
        bank.form(owner, key, title, ("G7", "G8"), grade, marks, tier=HIGHER,
                  ao=objective, model="transformation", state="implemented")
    return bank
