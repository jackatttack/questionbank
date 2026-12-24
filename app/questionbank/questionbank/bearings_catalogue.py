"""Curriculum classifications for the Bearings ladder.

Role: settings · Part of: questionbank/bearings · Pure

G15 covers bearings; the direct distance also uses Pythagoras (G20).
"""

from .catalogue import TECHNIQUE, REASONING, APPLIED, NON_CALC, CALC, HIGHER


# (key, title, specification, grades, marks, objective)
FORMS = (
    ("displacement", "Describe a position by east and north movements on a "
     "grid", "G15", (1, 3), 1, TECHNIQUE),
    ("direct_route", "Draw the direct route and recognise the right-angled "
     "triangle it makes", "G15", (2, 3), 1, TECHNIQUE),
    ("direct_distance", "Find a direct distance from east and north "
     "movements", ("G15", "G20"), (4, 5), 2, TECHNIQUE),
    ("information", "Explain what information fixes a destination",
     "G15", (2, 4), 1, REASONING),
    ("direction_distance", "Read a direction and a distance from a diagram",
     "G15", (3, 4), 1, TECHNIQUE),
    ("starting_point", "Identify the starting point and destination of a "
     "bearing", "G15", (3, 4), 1, TECHNIQUE),
    ("north_line", "Place the north line at the starting point",
     "G15", (3, 4), 1, TECHNIQUE),
    ("clockwise", "Mark the clockwise angle from north", "G15", (3, 4), 1,
     TECHNIQUE),
    ("three_figure", "Write a direction as a three-figure bearing",
     "G15", (3, 4), 1, TECHNIQUE),
    ("error", "Diagnose a mistake with bearings", "G15", (3, 5), 2,
     REASONING),
    ("measure", "Measure a bearing with a protractor", "G15", (3, 4), 1,
     TECHNIQUE),
    ("reflex", "Write a reflex bearing from a turn past a main direction",
     "G15", (3, 5), 1, TECHNIQUE),
    ("reverse", "Find the bearing back (a reverse bearing)", "G15", (4, 5), 1,
     TECHNIQUE),
    ("reverse_reason", "Explain a reverse bearing with parallel north lines",
     "G15", (5, 6), 2, REASONING),
    ("construct", "Draw a journey to scale from a bearing and a distance",
     ("G15", "R2"), (4, 5), 2, TECHNIQUE),
    ("scale", "Convert between map lengths and real distances",
     ("G15", "R2"), (3, 4), 1, TECHNIQUE),
    ("interior", "Find the interior angle where a journey turns",
     "G15", (5, 6), 2, REASONING),
    ("strategy", "Plan a bearings problem before calculating",
     "G15", (5, 7), 2, REASONING),
    ("sketch", "Sketch a journey from a description", "G15", (5, 6), 2,
     APPLIED),
)

# Calculator forms; the sine and cosine rule challenge is Higher.
# (key, title, specification, grades, marks, objective, tier)
CALC_FORMS = (
    ("trig_bearing", "Find a bearing from east and north movements",
     ("G15", "G20"), (5, 6), 3, TECHNIQUE, None),
    ("components", "Find the east and north movements of a journey",
     ("G15", "G20"), (5, 7), 3, TECHNIQUE, None),
    ("cosine_distance", "Find a direct distance with the cosine rule",
     ("G15", "G22"), (7, 8), 3, APPLIED, HIGHER),
    ("challenge_bearing", "Find a final bearing with the sine rule",
     ("G15", "G22"), (8, 9), 4, APPLIED, HIGHER),
)


def build(bank):
    skill = bank.skill(
        "geometry.bearings",
        "Use three-figure bearings",
        "Geometry",
        "Bearings",
        (),
    )
    for key, title, spec, grade, marks, objective in FORMS:
        bank.form(skill, key, title, spec, grade, marks,
                  calc=NON_CALC, ao=objective, model="bearing",
                  state="implemented")
    for key, title, spec, grade, marks, objective, tier in CALC_FORMS:
        options = dict(calc=CALC, ao=objective, model="bearing",
                       state="implemented")
        if tier:
            options["tier"] = tier
        bank.form(skill, key, title, spec, grade, marks, **options)
    return bank