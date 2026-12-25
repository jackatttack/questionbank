"""Curriculum forms for the Inequalities ladder.

Role: settings · Part of: questionbank/inequalities · Pure

GCSE N1 (order) and A22. Linear inequalities in one variable and number lines
are shared content, including double inequalities, which are taught here after
the Foundation route. Set notation, regions and quadratic inequalities are
Higher. Grades are teaching estimates.
"""

from .catalogue import (
    BOTH, HIGHER, PROBLEM, REASONING, TECHNIQUE)
from .inequalities_plan import (
    DOUBLE, LINE, MEANING, QUADRATIC, REGION, SOLVE, TOPIC, WHOLE)


# (skill, key, title, specification, grades, marks, objective)
FORMS = (
    (MEANING, "compare", "Compare two integers with a symbol", "N1", (1, 1),
     1, TECHNIQUE),
    (MEANING, "test_value", "Test the boundary of an inequality",
     ("N1", "A22"), (2, 3), 1, REASONING),
    (MEANING, "from_words", "Write an inequality from words", "A22", (2, 3),
     1, TECHNIQUE),
    (MEANING, "turn_round", "Rewrite an inequality with x first", "A22",
     (2, 3), 1, TECHNIQUE),
    (MEANING, "one_solution", "Give one value that satisfies an inequality",
     "A22", (2, 3), 1, TECHNIQUE),
    (MEANING, "no_largest", "Explain why there is no largest solution", "A22",
     (4, 5), 2, REASONING),
    (MEANING, "keep_order", "Change both sides of a true comparison",
     ("N1", "A22"), (2, 3), 1, TECHNIQUE),
    (MEANING, "reverse_order", "Compare numbers after a negative multiplier",
     ("N1", "A22"), (3, 4), 1, TECHNIQUE),

    (LINE, "read_ray", "Read an inequality from a number line", "A22",
     (2, 3), 1, TECHNIQUE),
    (LINE, "draw_ray", "Show an inequality on a number line", "A22", (3, 4),
     2, TECHNIQUE),
    (LINE, "test_between", "Test a value against two conditions", "A22",
     (3, 4), 1, TECHNIQUE),
    (LINE, "draw_interval", "Show an interval on a number line", "A22",
     (3, 4), 2, TECHNIQUE),
    (LINE, "list_integers", "List the integers in an interval", "A22",
     (3, 4), 2, TECHNIQUE),

    (SOLVE, "one_step", "Solve a one-step inequality", "A22", (3, 4), 1,
     TECHNIQUE),
    (SOLVE, "two_step", "Solve a two-step inequality", "A22", (4, 4), 2,
     TECHNIQUE),
    (SOLVE, "negative_step", "Divide an inequality by a negative number",
     "A22", (4, 5), 2, TECHNIQUE),
    (SOLVE, "negative_two_step",
     "Solve an inequality with a negative coefficient", "A22", (4, 5), 2,
     TECHNIQUE),
    (SOLVE, "first_step", "Check and repair the first step of a solution",
     "A22", (4, 5), 3, REASONING),
    (SOLVE, "both_sides", "Solve an inequality with x on both sides", "A22",
     (5, 5), 3, TECHNIQUE),
    (SOLVE, "brackets", "Solve an inequality with brackets", "A22", (5, 5), 3,
     TECHNIQUE),

    (WHOLE, "integer_limit", "Find the largest or smallest integer solution",
     "A22", (4, 5), 2, TECHNIQUE),
    (WHOLE, "integer_claim", "Check a claim about an integer solution", "A22",
     (4, 5), 2, REASONING),
    (WHOLE, "decision", "Use an inequality to make a decision",
     ("A22", "A17"), (4, 5), 3, PROBLEM),

    (DOUBLE, "double", "Solve a double inequality", "A22", (5, 6), 3,
     TECHNIQUE),
)

HIGHER_FORMS = (
    (DOUBLE, "combine", "Combine two conditions with and or or", "A22",
     (6, 7), 2, REASONING),
    (REGION, "test_point", "Test a point against an inequality in x and y",
     "A22", (5, 6), 1, TECHNIQUE),
    (REGION, "shade_side", "Shade one side of a line", "A22", (5, 6), 2,
     TECHNIQUE),
    (REGION, "shade_region", "Shade a region with three boundaries", "A22",
     (6, 7), 4, TECHNIQUE),
    (REGION, "count_pairs", "Count the integer points in a region", "A22",
     (7, 7), 3, PROBLEM),
    (QUADRATIC, "read_graph", "Solve a quadratic inequality from its graph",
     "A22", (7, 8), 2, TECHNIQUE),
    (QUADRATIC, "quadratic", "Solve a quadratic inequality", "A22", (7, 8), 3,
     TECHNIQUE),
    (QUADRATIC, "repeated_root",
     "Solve a quadratic inequality with a repeated root", "A22", (8, 9), 2,
     REASONING),
    (QUADRATIC, "quadratic_context", "Use a quadratic inequality in context",
     ("A22", "A18"), (8, 9), 4, PROBLEM),
    (QUADRATIC, "leading",
     "Solve a quadratic inequality with a number in front of x²", "A22",
     (8, 9), 4, TECHNIQUE),
)


def build(bank):
    skill = bank.skill
    skill(MEANING, "Understand inequality symbols", "Algebra", TOPIC)
    skill(LINE, "Show solutions on a number line", "Algebra", TOPIC,
          (MEANING,))
    skill(SOLVE, "Solve linear inequalities", "Algebra", TOPIC, (MEANING,))
    skill(WHOLE, "Choose integer solutions", "Algebra", TOPIC, (SOLVE,))
    skill(DOUBLE, "Work with two conditions", "Algebra", TOPIC,
          (SOLVE, LINE))
    skill(REGION, "Show inequalities as regions", "Algebra", TOPIC,
          (DOUBLE,))
    skill(QUADRATIC, "Solve quadratic inequalities", "Algebra", TOPIC,
          (DOUBLE,))
    for forms, tier in ((FORMS, BOTH), (HIGHER_FORMS, HIGHER)):
        for owner, key, title, spec, grade, marks, objective in forms:
            bank.form(owner, key, title, spec, grade, marks, tier=tier,
                      ao=objective, model="inequality", state="implemented")
    return bank
