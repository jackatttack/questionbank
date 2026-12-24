"""Curriculum forms for the Percentages ladder.

Role: settings · Part of: questionbank/percentages · Pure

number_fractions.py already owns percentages of amounts. These are the forms it
lacks: meaning, multipliers, change, working backwards and repeated change.
Ratio keeps its own percentage forms. Grades are teaching estimates.
"""

from .catalogue import (
    APPLIED, BOTH, HIGHER, PROBLEM, REASONING, TECHNIQUE)
from .percentages_plan import CHANGE, LINK, REPEAT, TOPIC


# (skill, key, title, specification, grades, marks, objective)
FORMS = (
    (LINK, "read_grid", "Read a percentage from a hundred square", "N12",
     (1, 1), 1, TECHNIQUE),
    (LINK, "read_strip", "Read a percentage from equal parts", "N12", (1, 2),
     1, TECHNIQUE),
    (LINK, "from_fraction", "Write a fraction as a percentage", "N12", (1, 3),
     1, TECHNIQUE),
    (LINK, "from_decimal", "Write a decimal as a percentage", "N12", (1, 3), 1,
     TECHNIQUE),
    (LINK, "to_decimal", "Write a percentage as a decimal", "N12", (2, 3), 1,
     TECHNIQUE),
    (LINK, "to_fraction", "Write a percentage above 100 as a fraction", "N12",
     (3, 4), 2, TECHNIQUE),
    (LINK, "beyond_whole", "Decide whether more than 100% makes sense", "R9",
     (2, 4), 2, REASONING),
    (LINK, "operator", "Write a percentage of an amount as a multiplication",
     "R9", (3, 4), 1, TECHNIQUE),

    (CHANGE, "change_amount", "Find the size of a percentage change", "R9",
     (2, 3), 1, APPLIED),
    (CHANGE, "new_amount", "Find a price after a percentage change", "R9",
     (3, 4), 2, APPLIED),
    (CHANGE, "new_percentage", "Compare a changed amount with the original",
     "R9", (3, 4), 1, TECHNIQUE),
    (CHANGE, "multiplier", "Write a percentage change as a multiplier", "R9",
     (3, 4), 1, TECHNIQUE),
    (CHANGE, "read_multiplier", "Read a percentage change from a multiplier",
     "R9", (3, 4), 1, TECHNIQUE),
    (CHANGE, "apply_change", "Increase or decrease by a percentage", "R9",
     (3, 4), 2, TECHNIQUE),
    (CHANGE, "change_claim", "Judge a statement about a percentage change",
     "R9", (3, 4), 2, REASONING),
    (CHANGE, "as_percentage", "Write one quantity as a percentage of another",
     "R9", (2, 4), 2, TECHNIQUE),
    (CHANGE, "percent_change", "Find a percentage change", "R9", (3, 4), 2,
     TECHNIQUE),
    (CHANGE, "compare_gain", "Compare two increases as numbers", "R9", (2, 3),
     1, TECHNIQUE),
    (CHANGE, "compare_rate", "Compare two rates in percentage points", "R9",
     (4, 5), 2, REASONING),
    (CHANGE, "before_change", "Find an amount before a percentage change",
     "R9", (4, 5), 2, PROBLEM),
    (CHANGE, "divide_back", "Divide by a multiplier to find the original",
     "R9", (4, 5), 2, TECHNIQUE),
    (CHANGE, "up_and_down", "Follow a rise and an equal percentage fall", "R9",
     (4, 5), 2, REASONING),
    (CHANGE, "restore", "Find or check the change that undoes a change", "R9",
     (4, 5), 2, REASONING),

    (REPEAT, "simple_interest", "Find simple interest", "R9", (3, 4), 2,
     TECHNIQUE),
    (REPEAT, "simple_balance", "Find a balance with simple interest", "R9",
     (3, 4), 2, APPLIED),
    (REPEAT, "simple_time", "Find how long simple interest takes", "R9",
     (4, 5), 3, PROBLEM),
    (REPEAT, "compound_balance", "Find a balance with compound interest",
     "R16", (4, 5), 3, TECHNIQUE),
    (REPEAT, "compound_year", "Find the interest in one later year", "R16",
     (4, 5), 2, APPLIED),
    (REPEAT, "repeated_change", "Apply more than one percentage change",
     "R16", (4, 5), 3, TECHNIQUE),
    (REPEAT, "overall_change", "Find one change equal to two", "R16", (5, 6),
     2, PROBLEM),
)

HIGHER_FORMS = (
    ("repeated_back", "Find the original before repeated changes", (6, 7), 3,
     PROBLEM),
    ("find_rate", "Find an annual percentage rate", (7, 7), 3, PROBLEM),
    ("first_year", "Find when a balance first passes a target", (6, 7), 3,
     PROBLEM),
    ("area_change", "Find a percentage change in area", (6, 7), 3, PROBLEM),
)


def build(bank):
    bank.skill(LINK, "Understand percentages as shares of a whole", "Number",
               TOPIC, ("number.fdp",))
    bank.skill(CHANGE, "Use percentage change in both directions", "Number",
               TOPIC, (LINK, "number.percent_amount"))
    bank.skill(REPEAT, "Use interest and repeated percentage change", "Number",
               TOPIC, (CHANGE,))
    for skill, key, title, spec, grade, marks, objective in FORMS:
        bank.form(skill, key, title, spec, grade, marks, tier=BOTH,
                  ao=objective, model="percentage", state="implemented")
    for key, title, grade, marks, objective in HIGHER_FORMS:
        bank.form(REPEAT, key, title,
                  ("R9", "G16") if key == "area_change" else "R16",
                  grade, marks, tier=HIGHER,
                  ao=objective, model="percentage", state="implemented")
    return bank
