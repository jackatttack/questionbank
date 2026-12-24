"""Curriculum forms for the Cumulative frequency ladder.

Role: settings · Part of: questionbank/statistics · Pure

GCSE S3 (cumulative frequency graphs), with S4 for medians and quartiles.
Everything here is Higher only. Grades are teaching estimates.
"""

from .catalogue import APPLIED, HIGHER, PROBLEM, REASONING, TECHNIQUE
from .cumulative_plan import (DRAWING, JUDGING, READING, SPREAD, TOPIC,
                              TOTALS)


# (skill, key, title, specification, grades, marks, objective)
FORMS = (
    (TOTALS, "count_below", "Count the values below a limit", "S3", (5, 6),
     1, TECHNIQUE),
    (TOTALS, "strict_limit", "Explain why a limit is not counted", "S3",
     (5, 6), 1, REASONING),
    (TOTALS, "total_after", "Find a running total", "S3", (5, 6), 1,
     TECHNIQUE),
    (TOTALS, "running_totals", "Complete a row of running totals", "S3",
     (5, 6), 1, TECHNIQUE),
    (TOTALS, "never_falls", "Explain why a running total never falls", "S3",
     (5, 6), 1, REASONING),
    (TOTALS, "add_classes", "Add classes up to a limit", "S3", (6, 6), 1,
     TECHNIQUE),
    (TOTALS, "cumulative_row", "Complete a cumulative frequency table", "S3",
     (6, 6), 1, TECHNIQUE),
    (TOTALS, "first_class", "Read the first frequency from the totals", "S3",
     (6, 6), 1, TECHNIQUE),
    (TOTALS, "undo_class", "Find a frequency from two totals", "S3", (6, 7),
     1, TECHNIQUE),
    (TOTALS, "empty_class", "Recognise an empty class", "S3", (6, 7), 1,
     REASONING),
    (TOTALS, "undo_all", "Recover a frequency table from its totals", "S3",
     (6, 7), 2, APPLIED),

    (DRAWING, "start_point", "Find the first point of the graph", "S3",
     (6, 6), 1, TECHNIQUE),
    (DRAWING, "upper_limit", "Plot a total at its upper limit", "S3", (6, 7),
     1, TECHNIQUE),
    (DRAWING, "draw_graph", "Draw a cumulative frequency graph", "S3",
     (6, 7), 3, TECHNIQUE),
    (DRAWING, "midpoint_slip", "Correct a point plotted at a midpoint", "S3",
     (6, 7), 1, REASONING),

    (READING, "read_total", "Read a plotted total", "S3", (6, 6), 1,
     TECHNIQUE),
    (READING, "read_between", "Estimate a total between two points", "S3",
     (6, 7), 1, TECHNIQUE),
    (READING, "graph_estimate", "Explain why a reading is an estimate", "S3",
     (7, 7), 1, REASONING),
    (READING, "read_time", "Find the value for a total", "S3", (6, 7), 1,
     TECHNIQUE),
    (READING, "fraction_below", "Write a reading as a fraction", "S3",
     (6, 7), 1, TECHNIQUE),
    (READING, "at_least", "Count from a limit upwards", "S3", (7, 7), 2,
     TECHNIQUE),
    (READING, "from_to", "Estimate a number between two values", "S3",
     (7, 8), 2, APPLIED),
    (READING, "percent_from_to", "Estimate a percentage between two values",
     "S3", (7, 8), 2, APPLIED),
    (READING, "percent_below", "Estimate a percentage below a value", "S3",
     (7, 7), 2, APPLIED),
    (READING, "fraction_above", "Estimate a fraction above a value", "S3",
     (7, 8), 2, APPLIED),
    (READING, "cut_off", "Find a cut-off from a percentage", "S3", (7, 8), 2,
     PROBLEM),
    (READING, "more_above", "Compare two numbers above a limit", "S3",
     (7, 7), 2, APPLIED),

    (SPREAD, "quartile_counts", "Find the totals for the quartiles",
     ("S3", "S4"), (6, 7), 1, TECHNIQUE),
    (SPREAD, "three_quartiles", "Estimate the quartiles and the median",
     ("S3", "S4"), (7, 7), 3, TECHNIQUE),
    (SPREAD, "graph_iqr", "Estimate an interquartile range", ("S3", "S4"),
     (7, 7), 2, TECHNIQUE),
    (SPREAD, "iqr_meaning", "Say what an interquartile range shows", "S4",
     (7, 8), 1, REASONING),
    (SPREAD, "exact_median", "Find an exact median from a list", "S4",
     (6, 7), 1, TECHNIQUE),
    (SPREAD, "graph_median", "Estimate a median from a graph", ("S3", "S4"),
     (7, 7), 1, TECHNIQUE),
    (SPREAD, "one_quartile", "Estimate a quartile from a graph",
     ("S3", "S4"), (7, 7), 2, TECHNIQUE),
    (SPREAD, "compare_queues", "Compare two graphs in context",
     ("S3", "S4"), (7, 8), 2, APPLIED),

    (JUDGING, "better_source", "Choose between a list and a graph",
     ("S3", "S4"), (7, 7), 1, REASONING),
    (JUDGING, "exact_longest", "Say what a graph cannot show", "S3", (7, 8),
     1, REASONING),
    (JUDGING, "certain_target", "Separate an estimate from a certainty",
     "S3", (8, 8), 3, REASONING),
    (JUDGING, "disputed_claim", "Judge a claim that is close to an estimate",
     "S3", (8, 8), 2, REASONING),
)


def build(bank):
    skill = bank.skill
    skill(TOTALS, "Find and undo running totals", "Statistics", TOPIC)
    skill(DRAWING, "Draw cumulative frequency graphs", "Statistics", TOPIC,
          (TOTALS,))
    skill(READING, "Read cumulative frequency graphs", "Statistics", TOPIC,
          (DRAWING,))
    skill(SPREAD, "Find medians and quartiles from graphs", "Statistics",
          TOPIC, (READING,))
    skill(JUDGING, "Judge what a cumulative graph can show", "Statistics",
          TOPIC, (READING,))
    for owner, key, title, spec, grade, marks, objective in FORMS:
        bank.form(owner, key, title, spec, grade, marks, tier=HIGHER,
                  ao=objective, model="statistics", state="implemented")
    return bank
