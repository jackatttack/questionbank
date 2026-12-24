"""Curriculum classifications for the Averages and range ladder.

Role: settings · Part of: questionbank/averages · Pure

GCSE S4 covers averages, range and comparing distributions. One form per
kind of task in docs/AVERAGES_TEACHING_PLAN.txt, so the ladder's teaching
steps (towers, redistribution, recovering totals, reconstruction) are
classified individually. Grade ranges are teaching estimates, not
official grades. No Foundation/Higher boundaries are published yet:
the plan asks for tier eligibility to be decided per form first.
"""

from .catalogue import TECHNIQUE, REASONING, PROBLEM, APPLIED, NON_CALC, EITHER


SKILL = "statistics.averages"

# (key, title, grades, marks, objective, calculator)
FORMS = (
    ("observations", "Read the number of observations, a value and the total "
     "from block towers", (1, 2), 1, TECHNIQUE, NON_CALC),
    ("ordering", "Put observations in order and read the middle and the "
     "extremes", (1, 2), 1, TECHNIQUE, NON_CALC),
    ("describe", "Write down facts that can be found from a set of "
     "observations", (1, 3), 2, REASONING, NON_CALC),
    ("conserve", "Decide how adding or moving blocks changes the total",
     (1, 3), 1, REASONING, NON_CALC),
    ("mode", "Find the mode or modes, or state that there is no mode",
     (1, 2), 1, TECHNIQUE, NON_CALC),
    ("median_odd", "Find the median of an odd number of observations",
     (2, 3), 1, TECHNIQUE, NON_CALC),
    ("median_even", "Find the median of an even number of observations",
     (2, 3), 1, TECHNIQUE, NON_CALC),
    ("range", "Find the range as a measure of spread", (1, 2), 1,
     TECHNIQUE, NON_CALC),
    ("redistribute", "Equalise towers by moving surplus blocks into empty "
     "spaces", (2, 3), 1, REASONING, NON_CALC),
    ("mean", "Find the mean by sharing the total equally", (2, 3), 2,
     TECHNIQUE, NON_CALC),
    ("error", "Diagnose a claim or mistake about averages", (3, 5), 2,
     REASONING, NON_CALC),
    ("outlier", "Predict and explain how one changed observation affects "
     "the mean and median", (3, 5), 2, REASONING, NON_CALC),
    ("choose", "Choose an appropriate average for a purpose and justify it",
     (3, 5), 2, REASONING, NON_CALC),
    ("total", "Recover a total from a mean and the number of observations",
     (3, 4), 1, TECHNIQUE, NON_CALC),
    ("relationship", "Use total, mean and number of observations in any "
     "direction", (3, 4), 1, REASONING, NON_CALC),
    ("missing", "Find a missing observation from a total or a mean",
     (3, 5), 2, TECHNIQUE, NON_CALC),
    ("change_group", "Find a new total or mean when an observation joins or "
     "leaves", (4, 5), 2, TECHNIQUE, EITHER),
    ("two_means", "Find the value that joined or left from two means",
     (4, 6), 3, APPLIED, EITHER),
    ("combine", "Find the mean of combined groups through their totals",
     (5, 6), 3, APPLIED, EITHER),
    ("frequency_table", "Record observations in a frequency table and read "
     "it back", (2, 3), 1, TECHNIQUE, NON_CALC),
    ("table_mean", "Find the mean from a frequency table", (4, 5), 3,
     TECHNIQUE, EITHER),
    ("table_median", "Find the median, mode and range from a frequency table",
     (4, 5), 2, TECHNIQUE, EITHER),
    ("grouped", "Estimate a mean from grouped data using class midpoints",
     (5, 6), 3, TECHNIQUE, EITHER),
    ("compare", "Compare two distributions with an average and the range, "
     "backed up with data", (3, 5), 2, REASONING, EITHER),
    ("reverse", "Find a missing value from a stated median, mode, range or "
     "mean", (3, 5), 2, REASONING, NON_CALC),
    ("clues", "Combine several measures to reconstruct a list", (5, 7), 3,
     PROBLEM, NON_CALC),
    ("enough", "Decide whether the information determines a list, with a "
     "construction or a bound", (6, 8), 3, PROBLEM, NON_CALC),
)


def build(bank):
    skill = bank.skill(
        SKILL,
        "Find and interpret averages and range",
        "Statistics",
        "Averages and range",
        (),
    )
    for key, title, grade, marks, objective, calculator in FORMS:
        bank.form(skill, key, title, "S4", grade, marks,
                  calc=calculator, ao=objective, model="averages",
                  state="implemented")
    return bank