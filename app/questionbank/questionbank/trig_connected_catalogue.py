"""Curriculum classifications for Connected right triangles.

Role: settings · Part of: questionbank/trigonometry · Pure
"""

from .catalogue import APPLIED, CALC, HIGHER, NON_CALC, REASONING, TECHNIQUE
from .trig_connected_plan import PREFIX


# (key, title, specification, grades, marks, calculator, objective)
FORMS = (
    ("shared", "Find the side two right-angled triangles share", "G20",
     (4, 5), 1, NON_CALC, REASONING),
    ("error", "Correct a mistake with connected right-angled triangles",
     "G20", (5, 6), 2, CALC, REASONING),
    ("roles", "Name one side for two different angles", "G20", (4, 5), 2,
     NON_CALC, TECHNIQUE),
    ("first", "Choose the triangle to solve first", "G20", (4, 5), 1,
     NON_CALC, REASONING),
    ("first_equation", "Write a trigonometric equation for a shared side",
     "G20", (5, 6), 1, NON_CALC, TECHNIQUE),
    ("pass_on", "Use a length from one triangle in another", "G20", (5, 6),
     3, CALC, TECHNIQUE),
    ("two_steps", "Find a length through two right-angled triangles", "G20",
     (5, 6), 4, CALC, TECHNIQUE),
    ("angle", "Find an angle through two right-angled triangles", "G20",
     (5, 6), 4, CALC, TECHNIQUE),
    ("choose", "Choose between Pythagoras and trigonometry", "G20", (5, 6),
     1, NON_CALC, REASONING),
    ("combine", "Use Pythagoras and trigonometry together", "G20", (5, 6),
     4, CALC, APPLIED),
    ("isosceles", "Split an isosceles triangle to use trigonometry", "G20",
     (5, 6), 3, CALC, APPLIED),
    ("height", "Find a height and an area with trigonometry", ("G20", "G16"),
     (5, 6), 3, CALC, APPLIED),
    ("rectangle", "Use trigonometry with the diagonal of a rectangle",
     ("G20", "G16"), (5, 6), 3, CALC, APPLIED),
    ("independent", "Solve a connected triangle problem without hints",
     "G20", (6, 7), 4, CALC, APPLIED),
)
HIGHER_FORMS = (
    ("useful", "Find or make a right-angled triangle in a shape", "G20",
     (6, 7), 4, CALC, APPLIED),
    ("solid", "Find the angle between a line and a plane", "G20", (7, 8), 4,
     CALC, APPLIED),
    ("challenge", "Form two equations for one height", ("G20", "A17"),
     (8, 9), 5, CALC, APPLIED),
)


def build(bank):
    skill = bank.skill(
        PREFIX.rstrip("."), "Connect right-angled triangles", "Geometry",
        "Trigonometry")
    for rows, options in ((FORMS, {}), (HIGHER_FORMS, {"tier": HIGHER})):
        for key, title, spec, grade, marks, calc, objective in rows:
            bank.form(skill, key, title, spec, grade, marks, calc=calc,
                      ao=objective, render="composite_geometry",
                      model="right_triangle", state="implemented", **options)
    return bank
