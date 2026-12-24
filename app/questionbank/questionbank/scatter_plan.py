"""Scatter graphs: teaching plan (v1, all 14 stages).

Role: plan · Part of: questionbank/statistics · Pure

Built to docs/STATS_SCATTER.txt, the fifth of the eight Statistics ladders in
docs/STATS_FAMILY.txt. Every point is a pair that belongs together. A line of
best fit is a model of the pattern: good inside the data, doubtful outside it,
and never a proof that one thing causes the other. Stages 13 and 14 are
independent practice.
"""

TOPIC = "Scatter graphs"
KEY = "statistics.scatter"
VERSION = 1

BLOCKS = (
    ("A", "Establish meaning", 1, 4),
    ("B", "Construct and interpret", 5, 8),
    ("C", "Reason and challenge", 9, 12),
    ("D", "Independent practice", 13, 14),
)

PAIRS = "scatter.pairs"
PATTERNS = "scatter.patterns"
LINES = "scatter.lines"
LIMITS = "scatter.limits"

# Which skill owns each form code used below.
SKILLS = {
    PAIRS: "find_pair read_pair order_pairs keep_pairs read_point repeated_x "
           "add_point never_join plot_pairs longest",
    PATTERNS: "describe not_exact spot_positive spot_negative spot_none "
              "values_sign closer_line sign_of steep_strong unusual_point "
              "unusual_reason keep_or_remove curved_pattern",
    LINES: "distance_to_line best_line line_offset line_slope "
           "through_origin draw_fit estimate_y estimate_x fits_differ "
           "rate_of_line predict_equation",
    LIMITS: "better_estimates inside_range reject_prediction no_guarantee "
            "cause_or_link common_cause whole_inputs far_forecast "
            "every_extra other_causes",
}
OWNER = {code: skill for skill, codes in SKILLS.items()
         for code in codes.split()}

# (title, form codes, instruction printed under the stage title)
STAGES = (
    # A. Establish meaning
    ("Keep pairs together", "find_pair read_pair order_pairs keep_pairs",
     "Each column of the table belongs to one pupil."),
    ("One cross for each pair", "read_point repeated_x add_point never_join",
     "Each cross is one journey."),
    ("Use a scale", "plot_pairs longest describe not_exact",
     "Check what one small square is worth on each axis."),
    ("Name the pattern",
     "spot_positive spot_negative spot_none values_sign",
     "Follow the points from left to right."),

    # B. Construct and interpret
    ("Strong or weak", "closer_line sign_of steep_strong better_estimates",
     "Correlation is strong when the points are close to a straight line."),
    ("An unusual point",
     "unusual_point distance_to_line unusual_reason keep_or_remove",
     "Look for a point that is far from the pattern."),
    ("Judge a line", "best_line line_offset line_slope through_origin",
     "The three graphs show the same points with three different lines."),
    ("Draw a line of best fit",
     "draw_fit estimate_y estimate_x fits_differ",
     "Use a ruler. The line should follow the pattern with points on both "
     "sides."),

    # C. Reason and challenge
    ("Read the line both ways",
     "estimate_y estimate_x rate_of_line inside_range",
     "Check the units on the vertical axis."),
    ("The limits of a line",
     "estimate_y predict_equation reject_prediction no_guarantee",
     "An equation will give an answer even when the answer makes no sense."),
    ("Cause or link?",
     "sign_of cause_or_link common_cause curved_pattern",
     "Two things can change together without one causing the other."),
    ("Delivery rounds", "plot_pairs estimate_y whole_inputs far_forecast",
     "Draw your own line of best fit."),

    # D. Independent practice
    ("Scatter graphs: practice 1",
     "sign_of estimate_y distance_to_line inside_range",
     "Show your working and give your reasons."),
    ("Scatter graphs: practice 2",
     "plot_pairs estimate_y every_extra other_causes",
     "Show your working and give your reasons."),
)


def form_id(code):
    return OWNER[code] + "." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Scatter graphs stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Scatter graphs position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]
