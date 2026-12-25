"""Curriculum classifications for Circles and sectors.

Role: settings · Part of: questionbank/measures · Pure
"""

from .catalogue import APPLIED, CALC, HIGHER, NON_CALC, REASONING, TECHNIQUE
from .circle_area_plan import PREFIX, TOPIC


# (key, title, specification, grades, marks, calculator, objective)
FOUNDATION_FORMS = (
    ("parts", "Find a radius or another length", "G9", (2, 3), 1, NON_CALC,
     TECHNIQUE),
    ("names", "Name a part of a circle", "G9", (1, 3), 1, NON_CALC,
     TECHNIQUE),
    ("ratio", "Compare a circumference with its diameter", "G17", (3, 4), 1,
     CALC, REASONING),
    ("around", "Find an exact circumference", "G17", (3, 4), 1, NON_CALC,
     TECHNIQUE),
    ("around_decimal", "Find a circumference as a decimal", "G17", (3, 4), 2,
     CALC, TECHNIQUE),
    ("radius", "Find a radius or diameter from a circle", "G17", (4, 5), 2,
     NON_CALC, TECHNIQUE),
    ("rearrange", "See why the area is π times radius squared", "G17",
     (4, 5), 1, NON_CALC, REASONING),
    ("area", "Find the exact area of a circle", "G17", (3, 4), 2, NON_CALC,
     TECHNIQUE),
    ("area_decimal", "Find the area of a circle as a decimal", "G17", (3, 4),
     2, CALC, TECHNIQUE),
    ("part_area", "Find the area of half or a quarter of a circle", "G17",
     (4, 5), 2, NON_CALC, TECHNIQUE),
    ("part_edge", "Find the perimeter of half or a quarter of a circle",
     "G17", (4, 5), 3, NON_CALC, TECHNIQUE),
    ("applied", "Solve a real problem with a circle", "G17", (4, 5), 4, CALC,
     APPLIED),
    ("fraction", "Find the angle or fraction of a sector", "G18", (4, 5), 1,
     NON_CALC, TECHNIQUE),
    ("arc", "Find an arc length", "G18", (4, 5), 2, CALC, TECHNIQUE),
    ("sector", "Find the area of a sector", "G18", (4, 5), 2, CALC,
     TECHNIQUE),
    ("sector_edge", "Find the perimeter of a sector", "G18", (5, 5), 3, CALC,
     TECHNIQUE),
    ("error", "Correct a mistake with a circle", ("G17", "G18"), (4, 5), 2,
     CALC, REASONING),
    ("find_angle", "Find the angle of a sector", "G18", (5, 5), 3, NON_CALC,
     TECHNIQUE),
    ("find_radius", "Find the radius of a sector", "G18", (5, 5), 3,
     NON_CALC, TECHNIQUE),
    ("ring", "Find the area between two circles", "G17", (4, 5), 3, NON_CALC,
     APPLIED),
    ("compound", "Find an edge or area of a shape with arcs", "G17", (5, 5),
     3, CALC, APPLIED),
    ("proof", "Explain a fact about circles", ("G17", "G20"), (5, 5), 3,
     NON_CALC, REASONING),
    ("mixed", "Choose a method for a circle problem", ("G17", "G18"), (5, 5),
     4, NON_CALC, APPLIED),
)
HIGHER_FORMS = (
    ("theorem", "Use a circle theorem to find a sector", ("G10", "G18"),
     (6, 7), 3, CALC, APPLIED),
    ("segment", "Find the area of a segment", ("G18", "G23"), (7, 8), 4,
     CALC, APPLIED),
    ("overlap", "Find the area where circles overlap", ("G18", "G23"),
     (8, 9), 5, NON_CALC, REASONING),
)


def build(bank):
    skill = bank.skill(PREFIX.rstrip("."), "Measure circles and sectors",
                       "Geometry", TOPIC)
    for forms, extra in ((FOUNDATION_FORMS, {}),
                         (HIGHER_FORMS, {"tier": HIGHER})):
        for key, title, spec, grade, marks, calc, objective in forms:
            bank.form(skill, key, title, spec, grade, marks, calc=calc,
                      ao=objective, render="round_shape",
                      model="circle_measures", state="implemented", **extra)
    return bank
