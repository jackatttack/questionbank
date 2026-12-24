"""Curriculum forms for the Enlargements ladder.

Role: settings · Part of: questionbank/transformations · Pure

GCSE G7 (transformations), with G19 for lengths and areas and G24 where a
vector is written. Positive scale factors are at both tiers and negative ones
are Higher. Grades are teaching estimates.
"""

from .catalogue import (
    APPLIED, BOTH, HIGHER, PROBLEM, REASONING, TECHNIQUE)
from .moves_plan import JOURNEY
from .scale_plan import (
    DESCRIBE, ENLARGE, LENGTH, NEGATIVE, READ, TOPIC, VECTOR)

SIZES = ("G7", "G19")
VECTORS = ("G7", "G24")

# (skill, key, title, specification, grades, marks, objective)
FORMS = (
    (VECTOR, "walk_from_centre", "Describe the journey from a centre",
     VECTORS, (1, 2), 1, TECHNIQUE),
    (VECTOR, "vector_from_centre", "Write the vector from the centre",
     VECTORS, (2, 3), 1, TECHNIQUE),
    (VECTOR, "vector_times", "Multiply a vector by a scale factor", VECTORS,
     (3, 4), 1, TECHNIQUE),
    (VECTOR, "land_times", "Repeat a vector along a ray", VECTORS, (2, 3), 1,
     TECHNIQUE),
    (VECTOR, "step_length", "Find the length of one step along a ray",
     VECTORS, (4, 5), 2, TECHNIQUE),

    (ENLARGE, "enlarge_point", "Enlarge a point from a centre", "G7", (3, 4),
     1, TECHNIQUE),
    (ENLARGE, "wrong_centre", "Spot an enlargement from the origin", "G7",
     (4, 4), 1, REASONING),
    (ENLARGE, "side_after", "Compare a side with its image", SIZES, (3, 4), 1,
     TECHNIQUE),
    (ENLARGE, "centre_corner", "Write the vector from a centre to itself",
     VECTORS, (3, 4), 1, TECHNIQUE),
    (ENLARGE, "centre_stays", "Know that the centre does not move", "G7",
     (3, 4), 1, REASONING),
    (ENLARGE, "other_corners", "Enlarge a triangle from one vertex", "G7",
     (3, 4), 2, TECHNIQUE),
    (ENLARGE, "angle_after", "Know that enlargement keeps angles", SIZES,
     (3, 4), 1, REASONING),
    (ENLARGE, "wrong_start", "Spot a vector started at the wrong point", "G7",
     (4, 4), 1, REASONING),
    (ENLARGE, "segment_midpoint", "Connect a half with a midpoint", "G7",
     (3, 4), 1, TECHNIQUE),
    (ENLARGE, "between_lines", "Know that an image can be off the grid",
     "G7", (3, 4), 1, REASONING),
    (ENLARGE, "enlarge_shape", "Enlarge a triangle", "G7", (3, 5), 2,
     TECHNIQUE),
    (ENLARGE, "base_after", "Find a side of an enlarged triangle", SIZES,
     (3, 4), 1, TECHNIQUE),
    (ENLARGE, "centre_inside", "Say where a centre is", "G7", (3, 4), 1,
     REASONING),
    (ENLARGE, "parallel_sides", "Know that matching sides are parallel", "G7",
     (4, 5), 1, REASONING),
    (ENLARGE, "point_before", "Find a point before an enlargement", "G7",
     (4, 5), 2, PROBLEM),

    (READ, "read_factor", "Find the scale factor from a centre", "G7", (4, 5),
     1, TECHNIQUE),
    (READ, "ray_line", "Draw the line through a point and its image", "G7",
     (3, 4), 1, TECHNIQUE),
    (READ, "rays_meet", "Find a centre of enlargement", "G7", (4, 5), 2,
     TECHNIQUE),
    (READ, "pair_factor", "Find the scale factor from two pairs", "G7",
     (4, 5), 1, TECHNIQUE),
    (READ, "centre_beyond", "Know that the centre is not between the points",
     "G7", (4, 5), 1, REASONING),
    (READ, "undo_factor", "Find the scale factor that undoes one", "G7",
     (4, 5), 1, TECHNIQUE),

    (LENGTH, "length_factor", "Find a scale factor from matching lengths",
     SIZES, (3, 4), 1, TECHNIQUE),
    (LENGTH, "length_after", "Find a length after an enlargement", SIZES,
     (3, 4), 1, TECHNIQUE),
    (LENGTH, "length_before", "Find a length before an enlargement", SIZES,
     (4, 5), 1, TECHNIQUE),
    (LENGTH, "lengths_only", "Know that lengths do not give the centre",
     SIZES, (4, 5), 1, REASONING),
    (LENGTH, "sides_after", "Enlarge the sides of a rectangle", SIZES, (3, 4),
     1, TECHNIQUE),
    (LENGTH, "perimeter_after", "Find a perimeter after an enlargement",
     SIZES, (3, 4), 2, TECHNIQUE),
    (LENGTH, "area_after", "Find an area after an enlargement", SIZES, (4, 5),
     2, TECHNIQUE),
    (LENGTH, "why_area", "Explain how an area grows", SIZES, (4, 5), 1,
     REASONING),

    (DESCRIBE, "describe_enlargement", "Describe an enlargement fully", "G7",
     (4, 5), 3, APPLIED),
)

HIGHER_FORMS = (
    (NEGATIVE, "reverse_vector", "Multiply a vector by a negative number",
     VECTORS, (6, 7), 1, TECHNIQUE),
    (NEGATIVE, "negative_point", "Enlarge a point by a negative scale factor",
     "G7", (6, 7), 1, TECHNIQUE),
    (NEGATIVE, "centre_midpoint", "Place the centre between a point and its "
     "image", "G7", (6, 7), 1, REASONING),
    (NEGATIVE, "negative_shape", "Enlarge a triangle by a negative scale "
     "factor", "G7", (6, 7), 3, TECHNIQUE),
    (NEGATIVE, "half_turn", "Rotate a triangle to compare it", "G7", (4, 5),
     2, TECHNIQUE),
    (NEGATIVE, "why_half_turn", "Explain why −1 is a half turn", "G7", (7, 7),
     1, REASONING),
    (NEGATIVE, "no_reflection", "Explain why −1 is not a reflection", "G7",
     (7, 7), 1, REASONING),
    (NEGATIVE, "negative_length", "Find a length for a negative scale factor",
     SIZES, (6, 7), 1, REASONING),
    (NEGATIVE, "perimeter_times", "Find how a perimeter grows", SIZES, (6, 7),
     1, TECHNIQUE),
    (NEGATIVE, "area_times", "Find how an area grows", SIZES, (6, 7), 1,
     TECHNIQUE),
    (NEGATIVE, "minus_means", "Explain what a minus sign changes", "G7",
     (6, 7), 1, REASONING),
    (NEGATIVE, "undo_negative", "Undo a negative scale factor", "G7", (7, 7),
     1, TECHNIQUE),
    (NEGATIVE, "centre_between", "Find the sign of a scale factor", "G7",
     (6, 7), 1, REASONING),
    (NEGATIVE, "other_name", "Describe −1 as another transformation", "G7",
     (7, 7), 2, APPLIED),
    (NEGATIVE, "negative_before", "Find a point before a negative "
     "enlargement", "G7", (7, 8), 2, PROBLEM),

    (DESCRIBE, "describe_half_turn", "Describe an enlargement by −1", "G7",
     (6, 7), 3, APPLIED),
    (DESCRIBE, "describe_signed", "Describe an enlargement with its sign",
     "G7", (6, 8), 3, APPLIED),
)


def build(bank):
    skill = bank.skill
    skill(VECTOR, "Multiply vectors from a centre", "Geometry", TOPIC,
          (JOURNEY,))
    skill(ENLARGE, "Enlarge points and shapes", "Geometry", TOPIC, (VECTOR,))
    skill(READ, "Find the centre and the scale factor", "Geometry", TOPIC,
          (ENLARGE,))
    skill(LENGTH, "Use scale factors with lengths and areas", "Geometry",
          TOPIC, (ENLARGE,))
    skill(NEGATIVE, "Enlarge by a negative scale factor", "Geometry", TOPIC,
          (ENLARGE, READ))
    skill(DESCRIBE, "Describe enlargements", "Geometry", TOPIC, (READ,))
    for forms, tier in ((FORMS, BOTH), (HIGHER_FORMS, HIGHER)):
        for owner, key, title, spec, grade, marks, objective in forms:
            bank.form(owner, key, title, spec, grade, marks, tier=tier,
                      ao=objective, model="transformation",
                      state="implemented")
    return bank
