"""Curriculum forms for the Scatter graphs ladder.

Role: settings · Part of: questionbank/statistics · Pure

GCSE S6 (scatter graphs, correlation, lines of best fit and their limits).
Everything here is shared by both tiers. Grades are teaching estimates.
"""

from .catalogue import APPLIED, BOTH, REASONING, TECHNIQUE
from .scatter_plan import LIMITS, LINES, PAIRS, PATTERNS, TOPIC


# (skill, key, title, specification, grades, marks, objective)
FORMS = (
    (PAIRS, "find_pair", "Find a record in a table of pairs", "S6", (1, 2),
     1, TECHNIQUE),
    (PAIRS, "read_pair", "Read the other value of a pair", "S6", (1, 2), 1,
     TECHNIQUE),
    (PAIRS, "order_pairs", "Order pairs by one value", "S6", (2, 3), 1,
     TECHNIQUE),
    (PAIRS, "keep_pairs", "Explain why pairs stay together", "S6", (2, 3), 1,
     REASONING),
    (PAIRS, "read_point", "Read a point on a scatter graph", "S6", (1, 2), 1,
     TECHNIQUE),
    (PAIRS, "repeated_x", "Read two points with the same first value", "S6",
     (2, 3), 1, TECHNIQUE),
    (PAIRS, "add_point", "Add a point to a scatter graph", "S6", (2, 3), 1,
     TECHNIQUE),
    (PAIRS, "never_join", "Explain why the points are not joined", "S6",
     (2, 3), 1, REASONING),
    (PAIRS, "plot_pairs", "Draw a scatter graph", "S6", (3, 4), 3,
     TECHNIQUE),
    (PAIRS, "longest", "Use a scatter graph to find a value", "S6", (2, 3), 1,
     TECHNIQUE),

    (PATTERNS, "describe", "Describe a relationship in context", "S6",
     (3, 4), 1, REASONING),
    (PATTERNS, "not_exact", "Explain why points are scattered", "S6", (3, 4),
     1, REASONING),
    (PATTERNS, "spot_positive", "Recognise positive correlation", "S6",
     (2, 3), 1, TECHNIQUE),
    (PATTERNS, "spot_negative", "Recognise negative correlation", "S6",
     (2, 3), 1, TECHNIQUE),
    (PATTERNS, "spot_none", "Recognise no correlation", "S6", (2, 3), 1,
     TECHNIQUE),
    (PATTERNS, "values_sign", "Separate correlation from negative values",
     "S6", (3, 4), 1, REASONING),
    (PATTERNS, "closer_line", "Compare the strength of two correlations",
     "S6", (3, 4), 1, REASONING),
    (PATTERNS, "sign_of", "State the type of correlation", "S6", (2, 4), 1,
     TECHNIQUE),
    (PATTERNS, "steep_strong", "Separate steepness from strength", "S6",
     (4, 5), 1, REASONING),
    (PATTERNS, "unusual_point", "Identify an unusual point", "S6", (3, 4), 1,
     TECHNIQUE),
    (PATTERNS, "unusual_reason", "Suggest a reason for an unusual point",
     "S6", (3, 4), 1, REASONING),
    (PATTERNS, "keep_or_remove", "Decide what to do with an unusual point",
     "S6", (4, 5), 1, REASONING),
    (PATTERNS, "curved_pattern", "Recognise a pattern that is not straight",
     "S6", (4, 5), 1, REASONING),

    (LINES, "distance_to_line", "Compare a point with the line of best fit",
     "S6", (4, 5), 2, APPLIED),
    (LINES, "best_line", "Choose the line that fits best", "S6", (3, 4), 1,
     REASONING),
    (LINES, "line_offset", "Criticise a line on one side of the points",
     "S6", (3, 4), 1, REASONING),
    (LINES, "line_slope", "Criticise the slope of a line", "S6", (3, 4), 1,
     REASONING),
    (LINES, "through_origin", "Explain that a line need not pass through "
     "(0, 0)", "S6", (4, 5), 1, REASONING),
    (LINES, "draw_fit", "Draw a line of best fit", "S6", (3, 4), 1,
     TECHNIQUE),
    (LINES, "estimate_y", "Use a line of best fit to estimate up and across",
     "S6", (3, 5), 2, TECHNIQUE),
    (LINES, "estimate_x", "Use a line of best fit to estimate across and "
     "down", "S6", (4, 5), 2, TECHNIQUE),
    (LINES, "fits_differ", "Explain why estimates can differ", "S6", (4, 5),
     1, REASONING),
    (LINES, "rate_of_line", "Interpret the slope of a line of best fit",
     "S6", (4, 5), 2, APPLIED),
    (LINES, "predict_equation", "Predict with the equation of a line", "S6",
     (4, 5), 1, TECHNIQUE),

    (LIMITS, "better_estimates", "Say which data gives better estimates",
     "S6", (4, 5), 1, REASONING),
    (LIMITS, "inside_range", "Test whether an estimate is inside the data",
     "S6", (4, 5), 1, REASONING),
    (LIMITS, "reject_prediction", "Reject a prediction outside the data",
     "S6", (4, 5), 1, REASONING),
    (LIMITS, "no_guarantee", "Separate a pattern from a guarantee", "S6",
     (4, 5), 1, REASONING),
    (LIMITS, "cause_or_link", "Separate correlation from cause", "S6",
     (4, 5), 1, REASONING),
    (LIMITS, "common_cause", "Suggest something that explains both", "S6",
     (4, 5), 1, REASONING),
    (LIMITS, "whole_inputs", "Question an input that cannot happen", "S6",
     (4, 5), 1, REASONING),
    (LIMITS, "far_forecast", "Assess a forecast far outside the data", "S6",
     (4, 5), 2, REASONING),
    (LIMITS, "every_extra", "Test a claim about every pair", "S6", (4, 5), 2,
     REASONING),
    (LIMITS, "other_causes", "Name another possible cause", "S6", (4, 5), 1,
     REASONING),
)


def build(bank):
    skill = bank.skill
    skill(PAIRS, "Plot and read pairs", "Statistics", TOPIC)
    skill(PATTERNS, "Describe correlation", "Statistics", TOPIC, (PAIRS,))
    skill(LINES, "Use a line of best fit", "Statistics", TOPIC, (PATTERNS,))
    skill(LIMITS, "Question what a scatter graph shows", "Statistics", TOPIC,
          (LINES,))
    for owner, key, title, spec, grade, marks, objective in FORMS:
        bank.form(owner, key, title, spec, grade, marks, tier=BOTH,
                  ao=objective, model="statistics", state="implemented")
    return bank
