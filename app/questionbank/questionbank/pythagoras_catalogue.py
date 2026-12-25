"""Curriculum classifications for the Pythagoras ladder.

Role: settings · Part of: questionbank/pythagoras · Pure

G20 covers Pythagoras' theorem; exact surd answers also use N8 (Higher).
Later blocks add their forms here.
"""

from .catalogue import TECHNIQUE, REASONING, APPLIED, NON_CALC, CALC, HIGHER


# (key, title, specification, grades, marks, objective)
FORMS = (
    ("squares", "Add the squares of the two shorter sides and compare them "
     "with the longest", "G20", (3, 4), 1, TECHNIQUE),
    ("error", "Diagnose a mistake with Pythagoras", "G20", (4, 5), 2,
     REASONING),
    ("triple", "Check whether three numbers form a Pythagorean triple",
     "G20", (3, 4), 1, TECHNIQUE),
    ("square_areas", "Relate the areas of the squares on the sides of a "
     "right-angled triangle", "G20", (3, 4), 1, REASONING),
    ("can_use", "Decide whether Pythagoras can find a missing side",
     "G20", (4, 5), 1, REASONING),
    ("hypotenuse", "Identify the hypotenuse of a right-angled triangle",
     "G20", (3, 4), 1, TECHNIQUE),
    ("equation", "Write a Pythagoras equation for an unknown side",
     "G20", (4, 5), 1, TECHNIQUE),
    ("hypotenuse_find", "Find the hypotenuse from the two shorter sides",
     "G20", (4, 5), 2, TECHNIQUE),
    ("leg_find", "Find a shorter side from the hypotenuse and the other side",
     "G20", (4, 5), 2, TECHNIQUE),
    ("add_subtract", "Decide whether to add or subtract the squares",
     "G20", (4, 5), 1, REASONING),
    ("check", "Judge a student's Pythagoras working", "G20", (4, 6), 2,
     REASONING),
    ("converse", "Test whether a triangle is right-angled", "G20", (5, 6), 2,
     REASONING),
    ("hidden", "Find a hidden right-angled triangle in a shape", "G20",
     (4, 5), 1, REASONING),
    ("hidden_use", "Use a Pythagoras length to find an area or perimeter",
     ("G20", "G16"), (5, 6), 3, APPLIED),
    ("grid_distance", "Find a distance on a coordinate grid", ("G20", "A8"),
     (4, 5), 2, TECHNIQUE),
    ("distance", "Find the distance between two points from their "
     "coordinates", ("G20", "A8"), (5, 6), 2, TECHNIQUE),
    ("connected_plan", "Choose the first right-angled triangle in a connected "
     "figure", "G20", (5, 6), 1, REASONING),
    ("connected", "Find lengths, perimeter and area through connected right "
     "triangles", "G20", (5, 6), 3, APPLIED),
    ("algebraic", "Form and solve an equation from algebraic side lengths",
     ("G20", "A17"), (6, 7), 3, TECHNIQUE),
    ("mixed", "Choose a strategy for an unfamiliar Pythagoras problem",
     "G20", (5, 7), 3, APPLIED),
    ("backwards", "Use Pythagoras between a perimeter and an area",
     ("G20", "G16"), (6, 8), 4, APPLIED),
)

# Calculator forms.
CALC_FORMS = (
    ("non_integer", "Find a non-integer length to 1 decimal place",
     "G20", (4, 5), 2, TECHNIQUE),
)

# Exact surds are Higher content.
HIGHER_FORMS = (
    ("exact", "Give a length as an exact simplified surd", ("G20", "N8"),
     (6, 7), 2, TECHNIQUE),
    ("semicircle", "Use the angle in a semicircle with Pythagoras",
     ("G10", "G20"), (7, 8), 2, REASONING),
    ("tangent", "Use a tangent and a radius with Pythagoras", ("G10", "G20"),
     (7, 8), 2, REASONING),
    ("chord", "Use the perpendicular from the centre to a chord with "
     "Pythagoras", ("G10", "G20"), (7, 8), 2, REASONING),
    ("solid_name", "Identify face and space diagonals of a cuboid", "G20",
     (6, 7), 1, TECHNIQUE),
    ("solid_triangle", "Find the right-angled triangle inside a cuboid",
     "G20", (6, 7), 1, REASONING),
    ("solid_length", "Find a diagonal of a cuboid", "G20", (6, 7), 2,
     TECHNIQUE),
    ("solid_formula", "Show the three-dimensional Pythagoras relationship",
     "G20", (7, 8), 2, REASONING),
    ("solid_exact", "Find exact lengths in cubes, cuboids and pyramids",
     ("G20", "N8"), (7, 8), 3, TECHNIQUE),
    ("challenge", "Form and solve a quadratic from a right-angled triangle",
     ("G20", "A18"), (8, 9), 4, APPLIED),
)


def build(bank):
    skill = bank.skill(
        "geometry.pythagoras",
        "Use Pythagoras' theorem",
        "Geometry",
        "Pythagoras",
        (),
    )
    for key, title, spec, grade, marks, objective in FORMS:
        bank.form(skill, key, title, spec, grade, marks,
                  calc=NON_CALC, ao=objective, model="right_triangle",
                  state="implemented")
    for key, title, spec, grade, marks, objective in CALC_FORMS:
        bank.form(skill, key, title, spec, grade, marks,
                  calc=CALC, ao=objective, model="right_triangle",
                  state="implemented")
    for key, title, spec, grade, marks, objective in HIGHER_FORMS:
        bank.form(skill, key, title, spec, grade, marks,
                  calc=NON_CALC, ao=objective, model="right_triangle",
                  state="implemented", tier=HIGHER)
    return bank