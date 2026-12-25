"""Curriculum classifications for Sine rule.

Role: settings · Part of: questionbank/trigonometry · Pure
"""

from .catalogue import APPLIED, CALC, HIGHER, NON_CALC, REASONING, TECHNIQUE
from .trig_sine_plan import PREFIX


# pairs, check and from_sine are only in sheets saved from version 1.
# (key, title, specification, grades, marks, calculator, objective)
FORMS = (
    ("opposite", "Match a side with the angle opposite it", "G22", (5, 6), 1,
     NON_CALC, TECHNIQUE),
    ("letters", "Label the sides with small letters", "G22", (5, 6), 2,
     NON_CALC, TECHNIQUE),
    ("error", "Correct a mistake with the sine rule", "G22", (6, 7), 2, CALC,
     REASONING),
    ("complete", "Decide if a side and its opposite angle are known", "G22",
     (6, 7), 2, NON_CALC, REASONING),
    ("pairs", "Choose the two pairs for the sine rule", "G22", (6, 7), 2,
     NON_CALC, REASONING),
    ("why", "Derive the sine rule from a height", ("G22", "G20"), (7, 8), 2,
     NON_CALC, REASONING),
    ("formula", "Complete the sine rule in letters", "G22", (6, 7), 1,
     NON_CALC, TECHNIQUE),
    ("equation", "Put numbers into the sine rule", "G22", (6, 7), 2,
     NON_CALC, TECHNIQUE),
    ("reason", "Explain a step in the sine rule", "G22", (7, 8), 2, CALC,
     REASONING),
    ("check", "Check an equation from the sine rule", "G22", (6, 7), 2,
     NON_CALC, REASONING),
    ("subject", "Solve an equation between two fractions", "A17", (5, 6), 2,
     NON_CALC, TECHNIQUE),
    ("side", "Find a side with the sine rule", "G22", (6, 7), 3, CALC,
     TECHNIQUE),
    ("predict", "Compare two sides by their opposite angles", "G22", (6, 7),
     3, CALC, REASONING),
    ("third", "Find the third angle and then a side", "G22", (6, 7), 4, CALC,
     TECHNIQUE),
    ("from_sine", "Find an acute angle from its sine", "G20", (5, 6), 1,
     CALC, TECHNIQUE),
    ("angle", "Find an angle with the sine rule", "G22", (6, 7), 3, CALC,
     TECHNIQUE),
    ("same_sine", "Find two angles with the same sine", ("G22", "A12"),
     (7, 8), 2, CALC, TECHNIQUE),
    ("how_many", "Count the places where a corner can be",
     ("G22", "G2"), (8, 9), 2, NON_CALC, REASONING),
    ("both", "Solve both triangles that fit", "G22", (8, 9), 4, CALC,
     TECHNIQUE),
    ("reject", "Decide which angle is possible", "G22", (7, 8), 2, CALC,
     REASONING),
    ("possible", "Find every possible angle", "G22", (8, 9), 4, CALC,
     REASONING),
    ("shared", "Use the sine rule in two joined triangles", "G22", (7, 8), 4,
     CALC, APPLIED),
    ("around", "Find lengths and area in a quadrilateral",
     ("G22", "G23"), (7, 8), 5, CALC, APPLIED),
    ("crossing", "Use the sine and cosine rules in crossing triangles",
     ("G22", "G23"), (8, 9), 4, CALC, APPLIED),
    ("bearings", "Turn bearings into the angles of a triangle",
     ("G22", "G15"), (6, 7), 2, NON_CALC, APPLIED),
    ("distance", "Find a distance from two bearings", ("G22", "G15"), (7, 8),
     5, CALC, APPLIED),
    ("review", "Solve a sine rule problem without hints", "G22", (7, 8), 4,
     CALC, APPLIED),
    ("challenge", "Reason with the sine rule and exact values",
     ("G22", "G21"), (8, 9), 5, NON_CALC, REASONING),
)


def build(bank):
    skill = bank.skill(PREFIX.rstrip("."), "Use the sine rule", "Geometry",
                       "Trigonometry")
    for key, title, spec, grade, marks, calc, objective in FORMS:
        bank.form(skill, key, title, spec, grade, marks, calc=calc,
                  ao=objective, render="composite_geometry",
                  model="triangle_pairs", state="implemented", tier=HIGHER)
    return bank
