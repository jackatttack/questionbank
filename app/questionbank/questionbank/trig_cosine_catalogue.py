"""Curriculum classifications for Cosine rule.

Role: settings · Part of: questionbank/trigonometry · Pure
"""

from .catalogue import APPLIED, CALC, HIGHER, NON_CALC, REASONING, TECHNIQUE
from .trig_cosine_plan import PREFIX


# (key, title, specification, grades, marks, calculator, objective)
FORMS = (
    ("arms", "Name the two sides at an angle", "G22", (5, 6), 1, NON_CALC,
     TECHNIQUE),
    ("across", "Name the side across from an angle", "G22", (5, 6), 1,
     NON_CALC, TECHNIQUE),
    ("letters", "Name the arms of an angle and the side across", "G22",
     (5, 6), 2, NON_CALC, TECHNIQUE),
    ("error", "Correct a mistake with the cosine rule", "G22", (6, 7), 2,
     CALC, REASONING),
    ("complete", "Decide if two sides and the angle between are known",
     "G22", (6, 7), 2, NON_CALC, REASONING),
    ("opening", "Describe how a side changes as an angle opens", "G22",
     (6, 7), 2, NON_CALC, REASONING),
    ("pythagoras", "Link the cosine rule to Pythagoras",
     ("G22", "G20"), (6, 7), 3, NON_CALC, REASONING),
    ("square", "Find a squared length with the cosine rule", "G22", (6, 7),
     2, NON_CALC, TECHNIQUE),
    ("reason", "Explain a fact about the cosine rule", "G22", (7, 8), 3,
     CALC, REASONING),
    ("predict", "Compare a side with the right-angled case", "G22", (6, 7),
     2, NON_CALC, REASONING),
    ("formula", "Complete the cosine rule in letters", "G22", (6, 7), 1,
     NON_CALC, TECHNIQUE),
    ("equation", "Put numbers into the cosine rule", "G22", (6, 7), 2,
     NON_CALC, TECHNIQUE),
    ("check", "Check an equation from the cosine rule", "G22", (6, 7), 2,
     NON_CALC, REASONING),
    ("exact", "Find an exact side with the cosine rule", ("G22", "G21"),
     (7, 8), 3, NON_CALC, TECHNIQUE),
    ("side", "Find a side with the cosine rule", "G22", (6, 7), 3, CALC,
     TECHNIQUE),
    ("applied", "Use the cosine rule in a problem", "G22", (6, 7), 3, CALC,
     APPLIED),
    ("rearrange", "Rearrange an equation with a product taken away", "A17",
     (5, 6), 2, NON_CALC, TECHNIQUE),
    ("subject", "Make the cosine the subject of the cosine rule",
     ("G22", "A5"), (7, 8), 2, NON_CALC, TECHNIQUE),
    ("write_cosine", "Write a cosine from three sides", "G22", (7, 8), 2,
     NON_CALC, TECHNIQUE),
    ("from_cosine", "Find an angle from its cosine", "G22", (6, 7), 1, CALC,
     TECHNIQUE),
    ("angle", "Find an angle with the cosine rule", "G22", (7, 8), 3, CALC,
     TECHNIQUE),
    ("which_angle", "Choose the side opposite the largest angle", "G22",
     (6, 7), 1, NON_CALC, REASONING),
    ("extreme", "Find the largest or smallest angle", "G22", (7, 8), 4,
     CALC, APPLIED),
    ("classify", "Decide if a triangle is acute, right-angled or obtuse",
     ("G22", "G20"), (7, 8), 2, NON_CALC, REASONING),
    ("limits", "Find the limits for a third side", "G22", (6, 7), 2,
     NON_CALC, REASONING),
    ("journey", "Turn bearings into an angle inside a triangle",
     ("G22", "G15"), (6, 7), 2, NON_CALC, APPLIED),
    ("distance", "Find a direct distance from two bearings",
     ("G22", "G15"), (7, 8), 5, CALC, APPLIED),
    ("bearing", "Find a bearing with the cosine rule", ("G22", "G15"),
     (7, 8), 4, CALC, APPLIED),
    ("shared", "Use the cosine rule in two joined triangles", "G22", (7, 8),
     4, CALC, APPLIED),
    ("diagonal", "Find the diagonals of a parallelogram", "G22", (7, 8), 4,
     CALC, APPLIED),
    ("find_x", "Form and solve an equation with the cosine rule",
     ("G22", "A18"), (8, 9), 5, NON_CALC, APPLIED),
    ("review", "Solve a cosine rule problem without hints", "G22", (7, 8),
     4, CALC, APPLIED),
    ("challenge", "Prove a result with the cosine rule", ("G22", "A6"),
     (8, 9), 5, NON_CALC, REASONING),
)


def build(bank):
    skill = bank.skill(PREFIX.rstrip("."), "Use the cosine rule", "Geometry",
                       "Trigonometry")
    for key, title, spec, grade, marks, calc, objective in FORMS:
        bank.form(skill, key, title, spec, grade, marks, calc=calc,
                  ao=objective, render="composite_geometry",
                  model="triangle_vee", state="implemented", tier=HIGHER)
    return bank
