"""Curriculum forms for the Exact trigonometric values ladder.

Role: settings · Part of: questionbank/trigonometry · Pure

GCSE G21 (exact values, both tiers) with G20 for lengths and N8 for exact
arithmetic with roots, which is Higher. Every question is done without a
calculator. Grades are teaching estimates.
"""

from .catalogue import (
    APPLIED, BOTH, HIGHER, NON_CALC, PROBLEM, REASONING, TECHNIQUE)
from .exact_trig_plan import (
    LENGTH, RECALL, TOPIC, TRIANGLE, UNIT, VALUE, WORK)


# (skill, key, title, grades, marks, objective)
FORMS = (
    (TRIANGLE, "equal_sides", "Use the equal sides of an equilateral "
     "triangle", (2, 3), 1, TECHNIQUE),
    (TRIANGLE, "equal_angles", "Find the angles of an equilateral triangle",
     (2, 3), 1, REASONING),
    (TRIANGLE, "midpoint_halves", "Halve the base of a triangle", (2, 3), 1,
     TECHNIQUE),
    (TRIANGLE, "congruent_halves", "Show that two halves are congruent",
     (4, 5), 2, REASONING),
    (TRIANGLE, "half_angle", "Find an angle in half an equilateral triangle",
     (3, 4), 1, TECHNIQUE),
    (TRIANGLE, "half_angles_all", "Write the angles of half an equilateral "
     "triangle", (3, 4), 1, TECHNIQUE),
    (TRIANGLE, "half_sides_wrong", "Correct the sides of half an equilateral "
     "triangle", (3, 4), 1, REASONING),
    (TRIANGLE, "name_hypotenuse", "Identify the hypotenuse", (3, 3), 1,
     TECHNIQUE),
    (TRIANGLE, "height_equation", "Use Pythagoras for the height of a "
     "triangle", (4, 5), 1, TECHNIQUE),
    (TRIANGLE, "height_exact", "Find the height of a triangle exactly",
     (4, 5), 2, TECHNIQUE),
    (TRIANGLE, "height_rounded", "Tell an exact length from a rounded one",
     (4, 5), 1, REASONING),
    (TRIANGLE, "square_facts", "Use the sides and angles of a square",
     (1, 2), 1, TECHNIQUE),
    (TRIANGLE, "square_isosceles", "Explain why half a square is isosceles",
     (3, 4), 1, REASONING),
    (TRIANGLE, "square_angles", "Find the angles of half a square", (3, 4),
     1, TECHNIQUE),
    (TRIANGLE, "square_diagonal", "Find the diagonal of a unit square",
     (4, 5), 2, TECHNIQUE),
    (TRIANGLE, "bigger_diagonal", "Find the diagonal of a larger square",
     (4, 5), 2, TECHNIQUE),
    (TRIANGLE, "missing_height", "Recall the height of an equilateral "
     "triangle", (4, 5), 2, TECHNIQUE),
    (TRIANGLE, "missing_halves", "Recall the angles of half an equilateral "
     "triangle", (3, 4), 1, TECHNIQUE),
    (TRIANGLE, "missing_square", "Recall the length and angles of half a "
     "square", (4, 5), 2, TECHNIQUE),
    (TRIANGLE, "repair_angle", "Correct the position of an angle", (4, 5), 2,
     REASONING),
    (TRIANGLE, "draw_half", "Draw the 30° and 60° triangle from memory",
     (4, 5), 3, TECHNIQUE),
    (TRIANGLE, "draw_square", "Draw the 45° triangle from memory", (4, 5), 3,
     TECHNIQUE),

    (VALUE, "role_and_length", "Name a side from an angle, with its length",
     (3, 4), 1, TECHNIQUE),
    (VALUE, "write_three", "Write sin, cos and tan from a triangle", (4, 5),
     3, TECHNIQUE),
    (VALUE, "same_hypotenuse", "Know that the hypotenuse does not change",
     (3, 4), 1, REASONING),
    (VALUE, "equal_values", "Explain why sin and cos values match", (5, 5), 1,
     REASONING),
    (VALUE, "tan_product", "Multiply two tan values", (5, 5), 1, TECHNIQUE),
    (VALUE, "swap_mistake", "Correct a claim about a changed angle", (4, 5),
     2, REASONING),
    (VALUE, "write_value", "Write an exact value from a triangle", (4, 5), 1,
     TECHNIQUE),
    (VALUE, "equal_legs", "Explain why sin(45°) equals cos(45°)", (4, 5), 1,
     REASONING),
    (VALUE, "size_mistake", "Explain why size does not change a value",
     (4, 5), 1, REASONING),
    (VALUE, "from_drawing", "Write exact values from your own drawing",
     (4, 5), 2, TECHNIQUE),

    (UNIT, "part_as_trig", "Write a length using sin or cos", (4, 5), 1,
     TECHNIQUE),
    (UNIT, "unit_point", "Write the coordinates of a point 1 from the origin",
     (5, 5), 2, TECHNIQUE),
    (UNIT, "draw_radius", "Draw a line of length 1 on an axis", (4, 5), 2,
     TECHNIQUE),
    (UNIT, "read_endpoint", "Write sin and cos of 0° or 90°", (4, 5), 2,
     TECHNIQUE),
    (UNIT, "tan_from_parts", "Find tan from sin and cos", (5, 5), 1,
     TECHNIQUE),
    (UNIT, "tan_undefined", "Explain why tan(90°) is undefined", (5, 5), 2,
     REASONING),
    (UNIT, "tan_mistake", "Correct a claim about tan(90°)", (5, 5), 1,
     REASONING),

    (RECALL, "complete_row", "Complete a row of exact values", (4, 5), 3,
     TECHNIQUE),
    (RECALL, "compare_rows", "Compare the sin and cos rows", (5, 5), 2,
     REASONING),
    (RECALL, "recall_values", "Recall exact values", (4, 5), 3, TECHNIQUE),
    (RECALL, "find_theta", "Find an angle from an exact value", (4, 5), 1,
     TECHNIQUE),
    (RECALL, "equal_theta", "Find the angle with equal sin and cos", (5, 5),
     2, REASONING),
    (RECALL, "check_value", "Check a student's exact value", (4, 5), 1,
     REASONING),
)

HIGHER_FORMS = (
    (WORK, "rationalise_value", "Rationalise an exact value", (6, 7), 2,
     TECHNIQUE),
    (WORK, "same_value", "Know that two exact forms are equal", (6, 7), 2,
     REASONING),
    (WORK, "repair_value", "Correct an exact value using a triangle", (6, 6),
     2, REASONING),
    (WORK, "combine_values", "Calculate with exact values", (6, 7), 2,
     TECHNIQUE),
    (WORK, "square_value", "Square an exact value", (6, 7), 1, TECHNIQUE),
    (WORK, "square_identity", "Add the squares of sin and cos", (6, 7), 2,
     TECHNIQUE),
    (WORK, "square_mistake", "Correct a claim about sin squared", (7, 7), 2,
     REASONING),
    (WORK, "rounded_value", "Explain why rounding loses the exact answer",
     (6, 7), 2, REASONING),
    (WORK, "any_square", "Prove the value of sin(45°)", (7, 8), 3, REASONING),
    (WORK, "any_triangle", "Prove the value of cos(30°)", (8, 9), 4,
     REASONING),
    (WORK, "explain_swap", "Explain why sin(θ) = cos(90° − θ)", (7, 8), 2,
     REASONING),
    (WORK, "prove_identity", "Prove that the squares of sin and cos add to 1",
     (8, 9), 3, REASONING),

    (LENGTH, "exact_length", "Find a side of a triangle exactly", (6, 7), 2,
     TECHNIQUE),
    (LENGTH, "exact_hypotenuse", "Find the hypotenuse of a triangle exactly",
     (6, 7), 2, TECHNIQUE),
    (LENGTH, "exact_height", "Find the exact height of an equilateral "
     "triangle", (6, 7), 2, TECHNIQUE),
    (LENGTH, "exact_area", "Find the exact area of an equilateral triangle",
     (7, 7), 3, PROBLEM),
    (LENGTH, "side_from_diagonal", "Find the exact side of a square from its "
     "diagonal", (6, 7), 2, PROBLEM),
    (LENGTH, "square_measures", "Find an exact perimeter and area", (7, 7), 3,
     PROBLEM),
    (LENGTH, "exact_context", "Find an exact height in context", (6, 7), 3,
     APPLIED),
)


def build(bank):
    skill = bank.skill
    skill(TRIANGLE, "Build the two special right-angled triangles",
          "Geometry", TOPIC)
    skill(VALUE, "Read exact values from a triangle", "Geometry", TOPIC,
          (TRIANGLE,))
    skill(UNIT, "Find exact values at 0° and 90°", "Geometry", TOPIC,
          (VALUE,))
    skill(RECALL, "Recall exact trigonometric values", "Geometry", TOPIC,
          (VALUE, UNIT))
    skill(WORK, "Calculate and prove with exact values", "Geometry", TOPIC,
          (RECALL,))
    skill(LENGTH, "Find exact lengths", "Geometry", TOPIC, (RECALL,))
    for forms, tier in ((FORMS, BOTH), (HIGHER_FORMS, HIGHER)):
        for owner, key, title, grade, marks, objective in forms:
            spec = {WORK: ("G21", "N8"), LENGTH: ("G21", "G20")}.get(
                owner, "G21")
            bank.form(owner, key, title, spec, grade, marks, tier=tier,
                      calc=NON_CALC, ao=objective, model="exact_trig",
                      state="implemented")
    return bank
