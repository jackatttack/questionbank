"""Curriculum forms for the Box plots ladder.

Role: settings · Part of: questionbank/statistics · Pure

GCSE S4 (quartiles, box plots and comparing distributions), with S3 where a
cumulative frequency graph is read. Everything here is Higher only. Grades are
teaching estimates.
"""

from .box_plan import COMPARING, DRAWING, JUDGING, READING, SUMMARY, TOPIC
from .catalogue import APPLIED, HIGHER, PROBLEM, REASONING, TECHNIQUE


# (skill, key, title, specification, grades, marks, objective)
FORMS = (
    (SUMMARY, "middle_place", "Find the middle position of a list", "S4",
     (5, 5), 1, TECHNIQUE),
    (SUMMARY, "list_median", "Find the median of an ordered list", "S4",
     (5, 6), 1, TECHNIQUE),
    (SUMMARY, "two_halves", "Split a list into two halves", "S4", (5, 6), 1,
     TECHNIQUE),
    (SUMMARY, "half_medians", "Find the median of each half", "S4", (5, 6),
     2, TECHNIQUE),
    (SUMMARY, "lower_quartile", "Find a lower quartile from a list", "S4",
     (6, 6), 1, TECHNIQUE),
    (SUMMARY, "upper_quartile", "Find an upper quartile from a list", "S4",
     (6, 6), 1, TECHNIQUE),
    (SUMMARY, "five_numbers", "Write a five-number summary", "S4", (6, 6), 2,
     TECHNIQUE),
    (SUMMARY, "both_quartiles", "Find both quartiles of a longer list", "S4",
     (6, 7), 2, TECHNIQUE),
    (SUMMARY, "list_range", "Find a range from a list", "S4", (5, 5), 1,
     TECHNIQUE),
    (SUMMARY, "list_iqr", "Find an interquartile range from a list", "S4",
     (6, 7), 2, TECHNIQUE),
    (SUMMARY, "same_median", "See that an extreme value keeps the median",
     "S4", (6, 7), 1, REASONING),
    (SUMMARY, "same_iqr",
     "See that an extreme value keeps the interquartile range", "S4", (7, 7),
     2, REASONING),
    (SUMMARY, "below_median", "Count the values below a repeated median",
     "S4", (6, 7), 1, TECHNIQUE),

    (DRAWING, "mark_ends", "Mark the smallest and largest values", "S4",
     (6, 6), 1, TECHNIQUE),
    (DRAWING, "draw_box", "Draw a box between the quartiles", "S4", (6, 6),
     1, TECHNIQUE),
    (DRAWING, "mark_median", "Mark the median in a box", "S4", (6, 6), 1,
     TECHNIQUE),
    (DRAWING, "draw_whiskers", "Draw the lines to the extreme values", "S4",
     (6, 6), 1, TECHNIQUE),
    (DRAWING, "draw_plot", "Draw a complete box plot", "S4", (6, 7), 3,
     TECHNIQUE),

    (READING, "read_ends", "Read the smallest and largest values", "S4",
     (6, 6), 1, TECHNIQUE),
    (READING, "read_median", "Read a median from a box plot", "S4", (6, 6),
     1, TECHNIQUE),
    (READING, "read_iqr", "Find an interquartile range from a box plot",
     "S4", (6, 7), 2, TECHNIQUE),
    (READING, "read_range", "Find a range from a box plot", "S4", (6, 6), 1,
     TECHNIQUE),
    (READING, "quarter_count", "Estimate a count from one part", "S4",
     (7, 7), 1, APPLIED),
    (READING, "wider_part", "Separate the width of a part from its count",
     "S4", (7, 8), 1, REASONING),
    (READING, "graph_quartiles", "Estimate quartiles from a graph",
     ("S3", "S4"), (7, 7), 3, TECHNIQUE),
    (READING, "hidden_scale", "Work out a hidden scale", "S4", (7, 8), 2,
     PROBLEM),

    (COMPARING, "faster_median", "Compare two medians", "S4", (6, 7), 2,
     APPLIED),
    (COMPARING, "smaller_iqr", "Compare two interquartile ranges", "S4",
     (7, 7), 2, APPLIED),
    (COMPARING, "smaller_range", "Compare two ranges", "S4", (6, 7), 2,
     APPLIED),
    (COMPARING, "fastest", "Compare two extreme values", "S4", (6, 7), 1,
     APPLIED),
    (COMPARING, "compare_typical", "Compare typical values in context", "S4",
     (7, 7), 2, APPLIED),
    (COMPARING, "compare_spread", "Compare variation in context", "S4",
     (7, 8), 2, APPLIED),
    (COMPARING, "longer_life", "Choose by typical value, with evidence",
     "S4", (7, 8), 2, APPLIED),
    (COMPARING, "more_consistent", "Choose by consistency, with evidence",
     "S4", (7, 8), 2, APPLIED),

    (JUDGING, "exact_count", "Say when a count cannot be exact", "S4",
     (7, 8), 1, REASONING),
    (JUDGING, "fitting_list", "Write a list that fits a box plot", "S4",
     (8, 8), 3, PROBLEM),
    (JUDGING, "keep_plot", "Change a value and keep the box plot", "S4",
     (8, 9), 2, PROBLEM),
    (JUDGING, "mean_moves", "See that a box plot does not fix the mean",
     "S4", (8, 9), 1, REASONING),
    (JUDGING, "mode_hidden", "See that a box plot hides the mode", "S4",
     (7, 8), 1, REASONING),
    (JUDGING, "class_limits", "Separate class limits from extreme values",
     ("S3", "S4"), (7, 8), 1, REASONING),
    (JUDGING, "certain_quartiles", "Say why estimated quartiles can differ",
     ("S3", "S4"), (7, 8), 1, REASONING),
    (JUDGING, "tied_half", "Explain a median that is repeated", "S4",
     (7, 8), 1, REASONING),
    (JUDGING, "every_one", "Reject a claim about every value", "S4", (7, 8),
     2, REASONING),
    (JUDGING, "shifted_range", "Explain the effect of adding to every value",
     "S4", (7, 8), 2, REASONING),
    (JUDGING, "combined_mean", "Say what a box plot cannot give", "S4",
     (8, 8), 1, REASONING),
    (JUDGING, "same_range", "Check a claim about two ranges", "S4", (7, 7),
     2, REASONING),
)


def build(bank):
    skill = bank.skill
    skill(SUMMARY, "Find quartiles and measures of spread", "Statistics",
          TOPIC)
    skill(DRAWING, "Draw box plots", "Statistics", TOPIC, (SUMMARY,))
    skill(READING, "Read box plots", "Statistics", TOPIC, (DRAWING,))
    skill(COMPARING, "Compare box plots in context", "Statistics", TOPIC,
          (READING,))
    skill(JUDGING, "Judge what a box plot can show", "Statistics", TOPIC,
          (READING,))
    for owner, key, title, spec, grade, marks, objective in FORMS:
        bank.form(owner, key, title, spec, grade, marks, tier=HIGHER,
                  ao=objective, model="statistics", state="implemented")
    return bank
