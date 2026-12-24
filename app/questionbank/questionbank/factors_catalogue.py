"""Curriculum forms added for the Factors, multiples and primes ladder.

Role: settings · Part of: questionbank/factors · Pure

number_core already classifies factors, multiples, primes, trees, index
form, HCF and LCM (listing, Venn, given factors, missing powers) and the
perfect-power and context forms. These are the authored needs it lacks.
"""

from .catalogue import TECHNIQUE, REASONING, NON_CALC

# (skill, key, title, specification, grades, marks, objective)
FORMS = (
    ("number.factors", "pairs", "Find factor pairs of a positive integer",
     "N4", (1, 2), 1, TECHNIQUE),
    ("number.factors", "error",
     "Diagnose a mistake about factors, multiples or primes",
     "N4", (2, 5), 2, REASONING),
    ("number.primes", "definition", "Explain the definition of a prime number",
     "N4", (1, 3), 1, REASONING),
)


def build(bank):
    for skill, key, title, spec, grade, marks, objective in FORMS:
        bank.form(skill, key, title, spec, grade, marks, calc=NON_CALC,
                  ao=objective, model="arithmetic", state="implemented")
    return bank