"""Curriculum classifications added for the Laws of indices ladder.

Role: settings · Part of: questionbank/indices · Pure

number_core classifies the index laws themselves. These forms are the
teaching steps around them that the ladder needs and the catalogue
lacked: power notation, writing a number as a power, letters in index
notation and choosing the law.
"""

from .catalogue import TECHNIQUE, REASONING, NON_CALC, HIGHER


# (key, title, specification, grades, marks, objective, model)
FORMS = (
    ("notation", "Write repeated multiplication as a power and evaluate it",
     "N7", (2, 3), 1, TECHNIQUE, "power"),
    ("as_power", "Write a number as a power of a given base",
     "N7", (3, 4), 1, TECHNIQUE, "power"),
    ("letters", "Write products of a letter in index notation",
     ("N7", "A4"), (2, 3), 1, TECHNIQUE, "expression"),
    ("which_law", "Choose the index law an expression needs",
     ("N7", "A4"), (3, 4), 1, REASONING, "expression"),
)


# Higher: the teacher's root, power, flip reading of a fractional index.
FRACTIONAL_FORMS = (
    ("operations", "Name the operations a fractional index asks for, in order",
     "N7", (6, 7), 1, REASONING, "power"),
    ("brackets", "Write a fractional power as a root in brackets raised to "
     "a power", "N7", (6, 7), 1, TECHNIQUE, "power"),
)


def build(bank):
    for key, title, spec, grade, marks, objective, model in FORMS:
        bank.form("number.indices", key, title, spec, grade, marks,
                  calc=NON_CALC, ao=objective, model=model,
                  state="implemented")
    for key, title, spec, grade, marks, objective, model in FRACTIONAL_FORMS:
        bank.form("number.fractional_indices", key, title, spec, grade, marks,
                  tier=HIGHER, calc=NON_CALC, ao=objective, model=model,
                  state="implemented")
    return bank