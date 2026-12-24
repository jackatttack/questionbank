"""Curriculum forms for the Histograms ladder.

Role: settings · Part of: questionbank/statistics · Pure

GCSE S3 (histograms with unequal classes), with S4 where an average is
estimated. Everything here is Higher only. Grades are teaching estimates.
"""

from .catalogue import APPLIED, HIGHER, PROBLEM, REASONING, TECHNIQUE
from .histogram_plan import AREA, DRAWING, ESTIMATES, SCALE, TOPIC


# (skill, key, title, specification, grades, marks, objective)
FORMS = (
    (AREA, "count_tiles", "Count the tiles in a rectangle", "S3", (5, 6), 1,
     TECHNIQUE),
    (AREA, "taller_shape", "Compare the heights of two rectangles", "S3",
     (5, 6), 1, TECHNIQUE),
    (AREA, "equal_area", "Compare two frequencies shown as areas", "S3",
     (5, 6), 1, REASONING),
    (AREA, "taller_bar", "Compare the heights of two bars", "S3", (5, 6), 1,
     TECHNIQUE),
    (AREA, "bar_frequency", "Find a frequency from the area of a bar", "S3",
     (6, 7), 1, TECHNIQUE),
    (AREA, "denser_interval", "Compare the rates in two classes", "S3",
     (6, 7), 1, REASONING),
    (AREA, "bar_width", "Read the width of a class", "S3", (6, 6), 1,
     TECHNIQUE),
    (AREA, "bar_height", "Read a frequency density", "S3", (6, 6), 1,
     TECHNIQUE),
    (AREA, "total_area", "Find the total frequency of a histogram", "S3",
     (6, 7), 2, TECHNIQUE),
    (AREA, "area_check", "Check densities with areas", "S3", (6, 7), 1,
     REASONING),
    (AREA, "count_not_tallest", "Explain why the largest class is not the "
     "tallest bar", "S3", (6, 7), 1, REASONING),
    (AREA, "height_is_rate", "Explain a frequency density that is not whole",
     "S3", (6, 7), 1, REASONING),
    (AREA, "area_fixed", "Say what stays the same when classes are joined",
     "S3", (7, 8), 1, REASONING),

    (DRAWING, "class_widths", "Find class widths", "S3", (5, 6), 1,
     TECHNIQUE),
    (DRAWING, "per_unit", "Share a frequency over a class width", "S3",
     (6, 7), 2, TECHNIQUE),
    (DRAWING, "density_name", "Name the vertical axis of a histogram", "S3",
     (6, 7), 1, TECHNIQUE),
    (DRAWING, "one_density", "Find one frequency density", "S3", (6, 7), 1,
     TECHNIQUE),
    (DRAWING, "densities", "Find frequency densities", "S3", (6, 7), 2,
     TECHNIQUE),
    (DRAWING, "draw_histogram", "Draw a histogram with unequal classes",
     "S3", (6, 7), 3, TECHNIQUE),
    (DRAWING, "join_classes", "Find the height of two joined classes", "S3",
     (7, 8), 2, APPLIED),
    (DRAWING, "cannot_split", "Explain why joined classes cannot be split",
     "S3", (7, 8), 1, REASONING),
    (DRAWING, "missing_bar", "Complete a histogram from its total", "S3",
     (7, 8), 3, APPLIED),
    (DRAWING, "missing_edge", "Find a missing class boundary", "S3", (7, 8),
     2, PROBLEM),

    (SCALE, "square_value", "Find what one small square is worth", "S3",
     (7, 7), 1, TECHNIQUE),
    (SCALE, "rescaled_bar", "Read the same bar on a new scale", "S3", (7, 8),
     1, REASONING),
    (SCALE, "step_value", "Find a missing vertical scale", "S3", (7, 8), 1,
     APPLIED),
    (SCALE, "other_frequencies", "Find frequencies from one known area",
     "S3", (7, 8), 2, APPLIED),
    (SCALE, "square_areas", "Find areas in grid squares", "S3", (6, 7), 2,
     TECHNIQUE),
    (SCALE, "square_share", "Share a total between grid squares", "S3",
     (7, 8), 1, APPLIED),

    (ESTIMATES, "whole_bars", "Add whole bars of a histogram", "S3", (6, 7),
     1, TECHNIQUE),
    (ESTIMATES, "part_bar", "Estimate a frequency from part of a bar", "S3",
     (7, 8), 2, TECHNIQUE),
    (ESTIMATES, "between_values", "Estimate a frequency between two values",
     "S3", (7, 8), 3, APPLIED),
    (ESTIMATES, "even_spread", "State the assumption behind an estimate",
     "S3", (7, 8), 1, REASONING),
    (ESTIMATES, "fewest", "Find the least possible frequency", "S3", (7, 8),
     1, REASONING),
    (ESTIMATES, "most", "Find the greatest possible frequency", "S3", (7, 8),
     1, REASONING),
    (ESTIMATES, "could_be", "Test whether a frequency is possible", "S3",
     (7, 8), 1, REASONING),
    (ESTIMATES, "exact_median", "Say why a median is only an estimate",
     ("S3", "S4"), (7, 8), 1, REASONING),
    (ESTIMATES, "cumulative_table", "Make a cumulative table from a "
     "histogram", "S3", (7, 7), 2, APPLIED),
    (ESTIMATES, "median_area", "Estimate a median from a histogram",
     ("S3", "S4"), (8, 8), 3, PROBLEM),
    (ESTIMATES, "mean_from_bars", "Estimate a mean from a histogram",
     ("S3", "S4"), (7, 8), 3, APPLIED),
    (ESTIMATES, "methods_differ", "Compare how a mean and a median are found",
     ("S3", "S4"), (8, 8), 1, REASONING),
    (ESTIMATES, "percent_below", "Estimate a percentage from a histogram",
     "S3", (7, 8), 3, APPLIED),
    (ESTIMATES, "certain_claim", "Separate certain from possible", "S3",
     (8, 8), 2, REASONING),
    (ESTIMATES, "compare_share", "Compare shares in two histograms", "S3",
     (7, 8), 2, APPLIED),
    (ESTIMATES, "longest_unknown", "Say what a histogram cannot show", "S3",
     (6, 7), 1, REASONING),
)


def build(bank):
    skill = bank.skill
    skill(AREA, "Use area as frequency", "Statistics", TOPIC)
    skill(DRAWING, "Draw histograms", "Statistics", TOPIC, (AREA,))
    skill(SCALE, "Find the scale of a histogram", "Statistics", TOPIC,
          (AREA,))
    skill(ESTIMATES, "Estimate from a histogram", "Statistics", TOPIC,
          (AREA,))
    for owner, key, title, spec, grade, marks, objective in FORMS:
        bank.form(owner, key, title, spec, grade, marks, tier=HIGHER,
                  ao=objective, model="statistics", state="implemented")
    return bank
