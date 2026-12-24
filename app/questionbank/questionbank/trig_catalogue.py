"""Curriculum classifications for right-angled trigonometry.

Role: settings · Part of: questionbank/trigonometry · Pure
"""

from .catalogue import TECHNIQUE, REASONING, NON_CALC, CALC
from .catalogue import APPLIED, CONNECTED


FORMS = (
    ("identify", "Identify sides relative to a marked angle",
     (3, 4), 1, TECHNIQUE),
    ("check_sides", "Explain an incorrect side classification",
     (3, 5), 2, REASONING),
    ("choose", "Choose a trigonometric ratio from two sides",
     (3, 5), 1, TECHNIQUE),
    ("check_ratio", "Assess a proposed trigonometric ratio",
     (4, 5), 2, REASONING),
    ("relationship", "Write a trigonometric relationship",
     (4, 5), 1, TECHNIQUE),
    ("angle_equation", "Substitute an angle into a trigonometric ratio",
     (4, 5), 1, TECHNIQUE),
    ("part_equation", "Substitute a given side length",
     (4, 5), 1, TECHNIQUE),
    ("numerator_equation", "Form an equation with an unknown numerator",
     (4, 5), 2, TECHNIQUE),
    ("denominator_equation", "Form an equation with an unknown denominator",
     (4, 5), 2, TECHNIQUE),
    ("equation", "Construct a trigonometric equation independently",
     (4, 6), 2, TECHNIQUE),
    ("check_equation", "Assess a proposed trigonometric equation",
     (4, 6), 2, REASONING),
)


LENGTH_FORMS = (
    ("number_top", "Solve a numerical ratio with x in the numerator",
     (3, 4), 1, NON_CALC, TECHNIQUE, "maths"),
    ("trig_top", "Evaluate a length from a supplied trigonometric equation",
     (4, 5), 2, CALC, TECHNIQUE, "maths"),
    ("length_top", "Calculate a length in the numerator from a diagram",
     (4, 5), 3, CALC, TECHNIQUE, "right_triangle"),
    ("check_length_top", "Check multiplication by a trigonometric value",
     (4, 6), 3, CALC, REASONING, "right_triangle"),
    ("compare_top", "Predict the effect of multiplying by a proper fraction",
     (3, 5), 2, NON_CALC, REASONING, "maths"),
    ("compare_bottom", "Predict the effect of dividing by a proper fraction",
     (3, 5), 2, NON_CALC, REASONING, "maths"),
    ("number_bottom", "Solve a numerical ratio with x in the denominator",
     (4, 5), 2, NON_CALC, TECHNIQUE, "maths"),
    ("trig_bottom", "Rearrange a supplied trigonometric equation",
     (4, 6), 2, CALC, TECHNIQUE, "maths"),
    ("length_bottom", "Calculate a length in the denominator from a diagram",
     (4, 6), 3, CALC, TECHNIQUE, "right_triangle"),
    ("check_length_bottom", "Check division by a trigonometric value",
     (4, 6), 3, CALC, REASONING, "right_triangle"),
    ("length_mixed", "Choose and rearrange a trigonometric relationship",
     (4, 6), 3, CALC, TECHNIQUE, "right_triangle"),
)


ANGLE_FORMS = (
    ("reverse_angle", "Recover an acute angle from a known relationship",
     (3, 5), 1, NON_CALC, TECHNIQUE, "maths"),
    ("inverse_decimal", "Use an inverse function on a decimal ratio",
     (4, 5), 2, CALC, TECHNIQUE, "maths"),
    ("inverse_fraction", "Use an inverse function on a fraction",
     (4, 5), 2, CALC, TECHNIQUE, "maths"),
    ("angle_diagram", "Find an acute angle from two side lengths",
     (4, 6), 3, CALC, TECHNIQUE, "right_triangle"),
    ("angle_rotated", "Find an angle in an unfamiliar orientation",
     (4, 6), 3, CALC, TECHNIQUE, "right_triangle"),
    ("check_angle", "Assess a proposed angle and explain the method",
     (4, 6), 3, CALC, REASONING, "right_triangle"),
    ("mixed_target", "Choose a method to find a length or angle",
     (4, 6), 3, CALC, TECHNIQUE, "right_triangle"),
)


TRAPEZIUM_FORMS = (
    ("trap_difference", "Recover the horizontal difference in a trapezium",
     (3, 4), 1, NON_CALC, TECHNIQUE, ("G17",)),
    ("trap_height", "Find the perpendicular height using tangent",
     (4, 6), 3, CALC, APPLIED, ("G17", "G20")),
    ("trap_slope", "Find a sloping boundary using cosine",
     (4, 6), 3, CALC, APPLIED, ("G17", "G20")),
    ("trap_perimeter", "Calculate a trapezium perimeter using trigonometry",
     (5, 7), 5, CALC, APPLIED, ("G17", "G20")),
    ("check_trap_perimeter", "Distinguish an internal construction from a boundary",
     (5, 7), 5, CALC, CONNECTED, ("G17", "G20")),
    ("trap_area", "Calculate area using a trigonometric height",
     (5, 7), 4, CALC, APPLIED, ("G17", "G20")),
    ("check_trap_area", "Explain which height gives the correct area",
     (5, 7), 5, CALC, CONNECTED, ("G17", "G20")),
    ("trap_independent", "Choose a construction and calculate a measurement",
     (5, 7), (3, 5), CALC, APPLIED, ("G17", "G20")),
    ("check_trap_independent", "Assess a perimeter after choosing a construction",
     (5, 7), 5, CALC, CONNECTED, ("G17", "G20")),
)


def build(bank):
    skill = bank.skill(
        "geometry.trig_right",
        "Use trigonometric ratios in right-angled triangles",
        "Geometry", "Trigonometry")

    for key, title, grade, marks, objective in FORMS:
        bank.form(
            skill, key, title, "G20", grade, marks,
            calc=NON_CALC, ao=objective,
            render="right_triangle",
            model="right_triangle", state="implemented")

    for key, title, grade, marks, calc, objective, render in (
            LENGTH_FORMS + ANGLE_FORMS):
        bank.form(
            skill, key, title, "G20", grade, marks,
            calc=calc, ao=objective, render=render,
            model="equation" if render == "maths" else "right_triangle",
            state="implemented")

    for key, title, grade, marks, calc, objective, spec in TRAPEZIUM_FORMS:
        bank.form(
            skill, key, title, spec, grade, marks,
            calc=calc, ao=objective,
            render="right_trapezium",
            model=("polygon", "right_triangle"),
            state="implemented")

    return bank
