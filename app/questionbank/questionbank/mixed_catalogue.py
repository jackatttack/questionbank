"""Curriculum classifications for Fractions, percentages and ratio.

Role: settings · Part of: questionbank/number · Pure
"""

from .catalogue import APPLIED, CALC, HIGHER, NON_CALC, REASONING
from .mixed_plan import PREFIX, TOPIC


# (key, title, specification, grades, marks, calculator, objective)
FORMS = (
    ("compare", "Compare a fraction, a percentage and a ratio",
     ("R9", "R5"), (3, 4), 3, NON_CALC, REASONING),
    ("share_error", "Explain a mistake about a share", ("R9", "R5"), (4, 5),
     3, NON_CALC, REASONING),
    ("one_whole", "Take a fraction and a percentage of one amount",
     ("N12", "R9"), (3, 4), 3, NON_CALC, APPLIED),
    ("find_whole", "Find a total from the share that is left",
     ("N12", "R9"), (4, 5), 3, NON_CALC, APPLIED),
    ("nested", "Find a share of a share", ("N12", "R9"), (4, 5), 3, CALC,
     APPLIED),
    ("from_ratio", "Share in a ratio, then take a fraction or percentage",
     ("R5", "R9"), (4, 5), 4, CALC, APPLIED),
    ("spend", "Share money in a ratio, then spend some", ("R5", "N12"),
     (4, 5), 4, NON_CALC, APPLIED),
    ("rounding", "Decide which way to round in a problem", ("N15", "R9"),
     (4, 5), 4, CALC, APPLIED),
    ("ratio_cost", "Use a ratio to find a cost", ("R5", "R10"), (4, 5), 4,
     CALC, APPLIED),
    ("units", "Solve a multi-step problem with a change of units",
     ("R1", "R9"), (4, 5), 4, CALC, APPLIED),
    ("two_changes", "Follow a fraction change and a percentage change",
     ("R9", "N12"), (4, 5), 3, CALC, APPLIED),
    ("pay", "Solve a problem about pay", ("N12", "R9"), (4, 5), 4, CALC,
     APPLIED),
    ("profit", "Find or use a percentage profit", ("R9", "N12"), (4, 5), 4,
     CALC, APPLIED),
    ("three_shares", "Use a fraction, a percentage and a ratio together",
     ("R5", "R9", "N12"), (5, 6), 5, CALC, APPLIED),
    ("groups", "Organise groups given as shares", ("R5", "R9"), (5, 6), 5,
     CALC, APPLIED),
    ("whole_numbers", "Use the fact that a number must be whole",
     ("N4", "R5"), (5, 6), 3, NON_CALC, REASONING),
)
HIGHER_FORMS = (
    ("work_back", "Work back from a share of a share to the whole",
     ("R9", "N12"), (6, 7), 4, CALC, APPLIED),
    ("no_total", "Combine shares when no total is given", ("R5", "R9"),
     (6, 7), 4, CALC, REASONING),
    ("letters", "Use letters in a problem about shares", ("R9", "A21"),
     (7, 8), 4, CALC, REASONING),
)


def build(bank):
    skill = bank.skill(PREFIX.rstrip("."),
                       "Use fractions, percentages and ratio together",
                       "Number", TOPIC)
    for rows, options in ((FORMS, {}), (HIGHER_FORMS, {"tier": HIGHER})):
        for key, title, spec, grade, marks, calc, objective in rows:
            bank.form(skill, key, title, spec, grade, marks, calc=calc,
                      ao=objective, model=("fraction", "percentage", "ratio"),
                      state="implemented", **options)
    return bank
