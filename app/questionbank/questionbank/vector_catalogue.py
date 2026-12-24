"""Curriculum forms for the Vectors ladder.

Role: settings · Part of: questionbank/transformations · Pure

GCSE G25 (vector arithmetic at both tiers, geometric arguments and proofs at
Higher) with G24 for column vectors. Grades are teaching estimates.
"""

from .catalogue import (
    APPLIED, BOTH, HIGHER, PROBLEM, REASONING, TECHNIQUE)
from .moves_plan import JOURNEY
from .vector_plan import COLUMN, COMBINE, PROOF, RATIO, ROUTE, TOPIC


# (skill, key, title, grades, marks, objective)
FORMS = (
    (COLUMN, "between_points", "Write the vector between two points", (2, 3),
     1, TECHNIQUE),
    (COLUMN, "equal_vectors", "Decide whether two vectors are equal", (3, 4),
     1, REASONING),
    (COLUMN, "opposite_vector", "Compare a vector with its reverse", (3, 4),
     1, REASONING),
    (COLUMN, "reverse_vector", "Reverse a vector", (3, 3), 1, TECHNIQUE),
    (COLUMN, "find_start", "Find where a vector starts", (3, 4), 2, PROBLEM),
    (COLUMN, "vector_length", "Find the length of a vector", (4, 5), 2,
     TECHNIQUE),
    (COLUMN, "draw_journey", "Draw vectors tip to tail", (3, 4), 2,
     TECHNIQUE),
    (COLUMN, "add_columns", "Add column vectors", (3, 4), 1, TECHNIQUE),
    (COLUMN, "close_journey", "Find the vector back to the start", (4, 4), 2,
     PROBLEM),
    (COLUMN, "multiply_column", "Multiply a column vector", (3, 4), 1,
     TECHNIQUE),
    (COLUMN, "negative_column", "Multiply a column vector by a negative "
     "number", (3, 4), 1, TECHNIQUE),
    (COLUMN, "subtract_columns", "Subtract column vectors", (4, 5), 2,
     TECHNIQUE),
    (COLUMN, "zero_column", "Know the zero vector", (3, 4), 1, REASONING),
    (COLUMN, "missing_move", "Find a vector from two others", (4, 5), 1,
     REASONING),
    (COLUMN, "solve_simple", "Find an unknown vector", (4, 5), 2, PROBLEM),
)

HIGHER_FORMS = (
    (COMBINE, "combine_columns", "Combine multiples of column vectors",
     (5, 5), 2, TECHNIQUE),
    (COMBINE, "solve_column", "Solve an equation with column vectors", (5, 6),
     3, PROBLEM),
    (COMBINE, "parallel_multiple", "Test for parallel vectors", (5, 6), 2,
     REASONING),
    (COMBINE, "collinear_test", "Test whether points are on one line", (6, 7),
     2, REASONING),
    (COMBINE, "off_the_line", "Show that a point is not on a line", (6, 7), 2,
     REASONING),
    (COMBINE, "both_vectors", "Write two vectors from a grid", (5, 5), 2,
     TECHNIQUE),
    (COMBINE, "parallel_test", "Show that two lines are parallel", (5, 6), 1,
     REASONING),
    (COMBINE, "same_line_test", "Tell parallel lines from one line", (6, 7),
     1, REASONING),
    (COMBINE, "slide_to_line", "Move a line onto a parallel line", (6, 7), 2,
     PROBLEM),

    (ROUTE, "write_route", "Write a vector using a route", (5, 7), 2,
     TECHNIQUE),
    (ROUTE, "closed_route", "Simplify a closed route", (6, 6), 1, REASONING),
    (ROUTE, "through_other", "Show that two routes agree", (6, 7), 2,
     REASONING),

    (RATIO, "count_parts", "Count the parts of a divided line", (5, 5), 1,
     TECHNIQUE),
    (RATIO, "one_part", "Find one part of a vector", (5, 6), 1, TECHNIQUE),
    (RATIO, "shared_vector", "Find a vector along a divided line", (5, 6), 1,
     TECHNIQUE),
    (RATIO, "locate_point", "Find a point that divides a line", (6, 7), 2,
     PROBLEM),
    (RATIO, "divided_route", "Write a route to a point that divides a line",
     (6, 7), 2, TECHNIQUE),
    (RATIO, "past_the_end", "Write a route past the end of a line", (7, 8), 2,
     TECHNIQUE),
    (RATIO, "why_negative", "Explain a negative coefficient", (7, 8), 1,
     REASONING),

    (PROOF, "one_unknown", "Compare coefficients for one unknown", (6, 7), 1,
     TECHNIQUE),
    (PROOF, "two_unknowns", "Compare coefficients for two unknowns", (7, 7),
     2, TECHNIQUE),
    (PROOF, "why_not_parallel", "Know when coefficients can be compared",
     (8, 9), 1, REASONING),
    (PROOF, "prove_parallel", "Prove that two lines are parallel", (7, 8), 3,
     REASONING),
    (PROOF, "compare_lengths", "Compare lengths from vectors", (6, 7), 1,
     REASONING),
    (PROOF, "parallel_reason", "Decide whether lines are parallel", (7, 8), 2,
     REASONING),
    (PROOF, "restore_parallel", "Find a value that makes lines parallel",
     (7, 8), 2, PROBLEM),
    (PROOF, "prove_collinear", "Prove that points are on one line", (7, 9), 3,
     REASONING),
    (PROOF, "find_division", "Find how a point divides a line", (7, 9), 2,
     PROBLEM),
    (PROOF, "prove_beyond", "Prove that a point is past the end of a line",
     (8, 9), 3, REASONING),
    (PROOF, "same_midpoint", "Prove that diagonals bisect each other", (8, 9),
     2, REASONING),
    (PROOF, "unknown_route", "Write a route with an unknown multiple", (8, 9),
     2, TECHNIQUE),
    (PROOF, "compare_routes", "Compare two routes to a crossing point",
     (9, 9), 4, PROBLEM),
    (PROOF, "what_follows", "Say what two vectors show", (6, 7), 1,
     REASONING),
    (PROOF, "same_line_why", "Say what two vectors do not show", (7, 8), 1,
     REASONING),
    (PROOF, "point_on_line", "Find a multiple that puts a point on a line",
     (8, 9), 3, PROBLEM),
    (PROOF, "exam_divided", "Vector route with a divided line", (7, 7), 3,
     APPLIED),
    (PROOF, "exam_proof", "Vector proof", (7, 9), 3, REASONING),
    (PROOF, "exam_midpoint", "Prove that a line goes through a midpoint",
     (9, 9), 4, REASONING),
    (PROOF, "exam_crossing", "Find how two lines divide each other", (9, 9),
     5, PROBLEM),
)


def build(bank):
    skill = bank.skill
    skill(COLUMN, "Calculate with column vectors", "Geometry", TOPIC,
          (JOURNEY,))
    skill(COMBINE, "Combine vectors and test for parallel", "Geometry", TOPIC,
          (COLUMN,))
    skill(ROUTE, "Write vectors using routes", "Geometry", TOPIC, (COLUMN,))
    skill(RATIO, "Use vectors with a divided line", "Geometry", TOPIC,
          (ROUTE,))
    skill(PROOF, "Prove geometry with vectors", "Geometry", TOPIC,
          (COMBINE, ROUTE, RATIO))
    for forms, tier in ((FORMS, BOTH), (HIGHER_FORMS, HIGHER)):
        for owner, key, title, grade, marks, objective in forms:
            spec = ("G24", "G25") if owner in (COLUMN, COMBINE) else "G25"
            bank.form(owner, key, title, spec, grade, marks, tier=tier,
                      ao=objective, model="transformation",
                      state="implemented")
    return bank
