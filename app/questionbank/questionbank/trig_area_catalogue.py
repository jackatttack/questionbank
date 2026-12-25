"""Curriculum classifications for Area of any triangle.

Role: settings · Part of: questionbank/trigonometry · Pure
"""

from .catalogue import APPLIED, CALC, HIGHER, NON_CALC, REASONING, TECHNIQUE
from .trig_area_plan import PREFIX


# (key, title, grades, marks, calculator, objective)
FORMS = (
    ("height", "Choose the height of a triangle", (4, 5), 2, NON_CALC,
     TECHNIQUE),
    ("error", "Correct a mistake with the area of a triangle", (5, 6), 2,
     NON_CALC, REASONING),
    ("sine", "Find the height of a triangle with sine", (5, 6), 2, NON_CALC,
     TECHNIQUE),
    ("build", "Build the formula ½ab sin(C) from a height", (6, 7), 2,
     NON_CALC, REASONING),
    ("obtuse", "Find a height outside an obtuse-angled triangle", (7, 8), 3,
     NON_CALC, REASONING),
    ("included", "Find the angle between two sides", (5, 6), 1, NON_CALC,
     TECHNIQUE),
    ("expression", "Write an expression using ½ab sin(C)", (6, 7), 1,
     NON_CALC, TECHNIQUE),
    ("check", "Check an expression for the area of a triangle", (6, 7), 2,
     NON_CALC, REASONING),
    ("exact", "Find an exact area with ½ab sin(C)", (7, 8), 3, NON_CALC,
     TECHNIQUE),
    ("calculate", "Find an area with ½ab sin(C)", (6, 7), 2, CALC,
     TECHNIQUE),
    ("applied", "Use ½ab sin(C) in a problem", (6, 7), 3, CALC, APPLIED),
    ("opening", "Compare areas as an angle opens", (7, 8), 3, NON_CALC,
     REASONING),
    ("largest", "Find the largest area two sides can make", (7, 8), 2,
     NON_CALC, REASONING),
    ("length", "Find a side from an area", (6, 7), 3, CALC, TECHNIQUE),
    ("find_sine", "Find the sine of an angle from an area", (6, 7), 2,
     NON_CALC, TECHNIQUE),
    ("find_angle", "Find the angles that give an area", (7, 8), 3, NON_CALC,
     REASONING),
    ("backwards", "Find every angle or side that gives an area", (7, 8), 3,
     CALC, REASONING),
    ("parallelogram", "Find the area of a parallelogram with sine", (7, 8),
     3, CALC, APPLIED),
    ("quadrilateral", "Find the area of a quadrilateral with two triangles",
     (7, 8), 4, CALC, APPLIED),
    ("review", "Solve an area problem without hints", (7, 8), 3, CALC,
     APPLIED),
    ("challenge", "Compare two triangles with the same area", (8, 9), 4,
     NON_CALC, REASONING),
)
WITH_COSINE = ("challenge",)
WITH_AREA = ("height", "parallelogram")


def build(bank):
    skill = bank.skill(
        PREFIX.rstrip("."), "Use ½ab sin(C) for the area of a triangle",
        "Geometry", "Trigonometry")
    for key, title, grade, marks, calc, objective in FORMS:
        spec = (("G23", "G22") if key in WITH_COSINE
                else ("G23", "G16") if key in WITH_AREA else "G23")
        bank.form(skill, key, title, spec, grade, marks, calc=calc,
                  ao=objective, render="composite_geometry",
                  model="triangle_vee", state="implemented", tier=HIGHER)
    return bank
