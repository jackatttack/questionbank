"""Curriculum forms for the Rotations ladder.

Role: settings · Part of: questionbank/transformations · Pure

GCSE G7 (transformations), with G24 where a vector is written, at both tiers.
Grades are teaching estimates.
"""

from .catalogue import APPLIED, BOTH, PROBLEM, REASONING, TECHNIQUE
from .moves_plan import JOURNEY
from .turn_plan import CENTRE, DESCRIBE, ROTATE, TOPIC, TURNING


# (skill, key, title, specification, grades, marks, objective)
FORMS = (
    (TURNING, "string_length", "Read a radius from a grid", "G7", (1, 2), 1,
     TECHNIQUE),
    (TURNING, "string_reach", "Sketch every point one distance from a pin",
     "G7", (2, 3), 1, REASONING),
    (TURNING, "string_test", "Test whether a point is on a circle", "G7",
     (3, 4), 1, REASONING),
    (TURNING, "clock_turn", "Turn the hand of a clock", "G7", (1, 2), 1,
     TECHNIQUE),
    (TURNING, "turn_arrow", "Follow an arrow through a quarter turn", "G7",
     (1, 2), 1, TECHNIQUE),
    (TURNING, "trace_corner", "Rotate one vertex with tracing paper", "G7",
     (2, 3), 1, TECHNIQUE),
    (TURNING, "trace_shape", "Rotate a triangle with tracing paper", "G7",
     (3, 4), 2, TECHNIQUE),
    (TURNING, "same_radius", "Check a rotation with equal distances", "G7",
     (4, 5), 2, REASONING),

    (ROTATE, "turn_point", "Rotate a point", "G7", (3, 4), 1, TECHNIQUE),
    (ROTATE, "half_direction", "Know that a half turn needs no direction",
     "G7", (2, 3), 1, REASONING),
    (ROTATE, "centre_vector", "Write the vector from a centre to a point",
     ("G7", "G24"), (2, 3), 1, TECHNIQUE),
    (ROTATE, "turn_vector", "Rotate a vector through 90°", ("G7", "G24"),
     (3, 4), 1, TECHNIQUE),
    (ROTATE, "still_corner", "Find the vertex that stays still", "G7",
     (2, 3), 1, TECHNIQUE),
    (ROTATE, "turn_shape", "Rotate a triangle about a point", "G7", (3, 5), 2,
     TECHNIQUE),
    (ROTATE, "same_turn", "Write the same turn the other way round", "G7",
     (2, 3), 1, TECHNIQUE),
    (ROTATE, "shortest_turn", "Find the angle and direction of a turn", "G7",
     (3, 4), 1, TECHNIQUE),
    (ROTATE, "before_turn", "Draw a triangle before a rotation", "G7", (4, 5),
     2, PROBLEM),

    (CENTRE, "radius_length", "Find the distance from a centre", "G7",
     (2, 3), 1, TECHNIQUE),
    (CENTRE, "radii_triangle", "Classify the triangle made by two radii",
     "G7", (3, 4), 1, REASONING),
    (CENTRE, "radii_equal", "Know that a rotation keeps the radius", "G7",
     (3, 4), 1, REASONING),
    (CENTRE, "centre_test", "Test a possible centre of rotation", "G7",
     (4, 5), 2, REASONING),
    (CENTRE, "crease_midpoint", "Find the midpoint of a point and its turned "
     "image", "G7", (3, 4), 1, TECHNIQUE),
    (CENTRE, "crease_line", "Draw the perpendicular bisector of a point and "
     "its image", "G7", (4, 5), 2, TECHNIQUE),
    (CENTRE, "many_centres", "Know that one pair allows many centres", "G7",
     (5, 5), 1, REASONING),
    (CENTRE, "why_crease", "Explain why a centre lies on the bisector", "G7",
     (5, 5), 1, REASONING),
    (CENTRE, "creases_meet", "Find a centre where two bisectors meet", "G7",
     (5, 5), 2, PROBLEM),
    (CENTRE, "corner_fits", "Test a vertex against a rotation", "G7", (4, 5),
     1, REASONING),
    (CENTRE, "corner_repair", "Correct a rotated vertex", "G7", (4, 5), 1,
     TECHNIQUE),
    (CENTRE, "half_centre", "Find the centre of a half turn", "G7", (3, 5), 1,
     TECHNIQUE),
    (CENTRE, "half_why", "Explain why a midpoint is a centre", "G7", (4, 5),
     1, REASONING),
    (CENTRE, "same_crease", "Notice when two pairs share a bisector", "G7",
     (5, 5), 1, REASONING),
    (CENTRE, "find_centre", "Find the centre of a rotation", "G7", (5, 5), 2,
     PROBLEM),

    (DESCRIBE, "name_rotation", "Describe a rotation from its centre", "G7",
     (4, 5), 2, APPLIED),
    (DESCRIBE, "describe_rotation", "Describe a rotation fully", "G7",
     (4, 5), 3, APPLIED),
)


def build(bank):
    skill = bank.skill
    skill(TURNING, "Turn points and shapes by tracing", "Geometry", TOPIC)
    skill(ROTATE, "Rotate points and shapes", "Geometry", TOPIC,
          (TURNING, JOURNEY))
    skill(CENTRE, "Find a centre of rotation", "Geometry", TOPIC, (ROTATE,))
    skill(DESCRIBE, "Describe rotations", "Geometry", TOPIC,
          (ROTATE, CENTRE))
    for owner, key, title, spec, grade, marks, objective in FORMS:
        bank.form(owner, key, title, spec, grade, marks, tier=BOTH,
                  ao=objective, model="transformation", state="implemented")
    return bank
