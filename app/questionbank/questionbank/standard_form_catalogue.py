"""Curriculum forms for the Standard form ladder.

Role: settings · Part of: questionbank/standard_form · Pure

number_advanced.py already owns 24 forms for this topic. These are the ones
it lacks: shifting digits, meeting the notation, common powers and contexts.
Grades are teaching estimates.
"""

from .catalogue import (
    APPLIED, BOTH, CALC, CONNECTED, HIGHER, PROBLEM, REASONING, TECHNIQUE)
from .standard_form_plan import APPLY, CALCULATE, FORM, PLACE, TOPIC


# (skill, key, title, specification, grades, marks, objective)
FORMS = (
    (PLACE, "write_big", "Read a very large number and count its zeros", "N2",
     (1, 2), 2, TECHNIQUE),
    (PLACE, "copy_big", "Find an error in copying a very large number", "N2",
     (2, 3), 2, REASONING),
    (PLACE, "compare_tiny", "Compare two very small numbers", "N1", (2, 3), 2,
     REASONING),
    (PLACE, "count_zeros", "Count the zeros in a very small number", "N2",
     (2, 3), 2, REASONING),
    (PLACE, "shift_up", "Multiply by a power of ten", "N2", (1, 2), 1,
     TECHNIQUE),
    (PLACE, "shift_down", "Divide by a power of ten", "N2", (1, 2), 1,
     TECHNIQUE),
    (PLACE, "shift_missing", "Find a missing power of ten", "N2", (2, 3), 1,
     TECHNIQUE),
    (PLACE, "digit_value", "Give the value of a digit", "N2", (1, 2), 1,
     TECHNIQUE),
    (PLACE, "digit_times", "Compare the values of a digit", "N2", (2, 3), 2,
     REASONING),
    (PLACE, "shift_rule", "Judge a rule for multiplying by a power of ten",
     "N2", (2, 3), 2, REASONING),
    (PLACE, "power_value", "Write a power of ten in full", "N6", (2, 3), 1,
     TECHNIQUE),
    (PLACE, "power_pattern", "Continue the powers of ten below one", "N7",
     (3, 4), 1, TECHNIQUE),
    (PLACE, "power_shift", "Multiply by a power written with an index", "N9",
     (3, 4), 1, TECHNIQUE),
    (PLACE, "power_missing", "Find the index that makes a shift", "N9", (3, 4),
     1, TECHNIQUE),
    (PLACE, "power_error", "Explain what a negative index does", "N7", (3, 4),
     2, REASONING),

    (FORM, "is_standard", "Decide whether a number is in standard form", "N9",
     (3, 4), 1, REASONING),
    (FORM, "same_product", "See a product stay the same", "N2", (2, 3), 1,
     TECHNIQUE),
    (FORM, "value_and_form", "Separate the value from the form", "N9", (4, 5),
     2, REASONING),
    (FORM, "compare", "Compare two numbers in standard form", "N9", (3, 4), 1,
     TECHNIQUE),
    (FORM, "compare_claim", "Judge a comparison in standard form", "N9",
     (4, 5), 2, REASONING),
    (FORM, "times_as_large", "Compare by multiplying", "N9", (3, 4), 1,
     TECHNIQUE),
    (FORM, "display", "Read a calculator display", "N9", (3, 4), 1, TECHNIQUE),
    (FORM, "round", "Round a number in standard form", ("N9", "N15"), (4, 5),
     1, TECHNIQUE),
    (FORM, "round_finished", "Decide whether a rounded answer is finished",
     ("N9", "N15"), (4, 5), 2, REASONING),

    (CALCULATE, "group", "Group coefficients and powers of ten", "N9", (4, 5),
     1, TECHNIQUE),
    (CALCULATE, "collect", "Collect multiples of the same power", "N9", (3, 4),
     1, TECHNIQUE),
    (CALCULATE, "match_powers", "Rewrite with a common power of ten", "N9",
     (4, 5), 2, TECHNIQUE),
    (CALCULATE, "check_working", "Check a calculation in standard form", "N9",
     (4, 5), 2, REASONING),
    (CALCULATE, "early_rounding", "Explain the effect of rounding too soon",
     ("N9", "N15"), (4, 5), 2, REASONING),
    (CALCULATE, "missing_index", "Find a missing index in a calculation", "N9",
     (5, 6), 2, PROBLEM),

    (APPLY, "light", "Find how far light travels", ("N9", "R11"), (4, 5), 2,
     APPLIED),
    (APPLY, "travel_time", "Find the time a signal takes", ("N9", "R11"),
     (4, 5), 2, APPLIED),
    (APPLY, "count_fit", "Find how many fit exactly", ("N9", "R1"), (4, 5), 3,
     APPLIED),
    (APPLY, "scale_model", "Use a scale with very large or small lengths",
     ("N9", "R2"), (4, 5), 2, APPLIED),
    (APPLY, "density_compare", "Compare two population densities",
     ("N9", "R11"), (4, 5), 3, CONNECTED),
    (APPLY, "density_total", "Find a combined population density",
     ("N9", "R11"), (5, 5), 3, PROBLEM),
    (APPLY, "area", "Use an area in standard form", ("N9", "G16"), (4, 5), 2,
     APPLIED),
    (APPLY, "volume", "Find a volume in standard form", ("N9", "G16"), (4, 5),
     2, APPLIED),
    (APPLY, "rate", "Use a rate with large numbers", ("N9", "R11"), (4, 5), 3,
     PROBLEM),
    (APPLY, "percentage", "Find a percentage change of a large number",
     ("N9", "R9"), (4, 5), 2, APPLIED),
    (APPLY, "claim", "Decide whether a target is reached", "N9", (4, 5), 3,
     PROBLEM),
    (APPLY, "bound", "Find a bound for a small or large measurement",
     ("N9", "N15"), (5, 6), 1, TECHNIQUE),
    (APPLY, "interval", "Write an error interval in standard form",
     ("N9", "N15"), (5, 6), 2, TECHNIQUE),
)

HIGHER_FORMS = (
    ("root_length", "Recover a length from an area or a volume",
     ("N9", "G16"), (6, 7), 3, PROBLEM),
    ("bound_perimeter", "Find a bound for a perimeter in standard form",
     ("N9", "N16"), (6, 7), 3, CONNECTED),
    ("bound_area", "Find a bound for an area in standard form",
     ("N9", "N16"), (6, 7), 3, CONNECTED),
    ("bound_claim", "Test a claim against a bound", ("N9", "N16"), (7, 7), 3,
     REASONING),
    ("bound_ratio", "Find a bound for a ratio of lengths", ("N9", "N16"),
     (7, 8), 3, PROBLEM),
)


def build(bank):
    bank.skill(PLACE, "Shift numbers through place value", "Number", TOPIC,
               ("number.place_value",))
    for skill, key, title, spec, grade, marks, objective in FORMS:
        bank.form(skill, key, title, spec, grade, marks, tier=BOTH,
                  ao=objective, model="standard_form", state="implemented")
    for key, title, spec, grade, marks, objective in HIGHER_FORMS:
        bank.form(APPLY, key, title, spec, grade, marks, tier=HIGHER,
                  calc=CALC if key.startswith("bound") else "either",
                  ao=objective, model="standard_form", state="implemented")
    return bank
