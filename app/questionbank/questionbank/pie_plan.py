"""Pie charts: teaching plan (v1, all 14 stages).

Role: plan · Part of: questionbank/statistics · Pure

Built to docs/STATS_PIE.txt, the third of the eight Statistics ladders in
docs/STATS_FAMILY.txt. The whole group and the whole turn are two names for
the same thing, so every angle comes from a ratio: people to degrees, and back
again. A sector shows a share, not a number of people. Stages 13 and 14 are
independent practice.
"""

TOPIC = "Pie charts"
KEY = "statistics.pie"
VERSION = 1

BLOCKS = (
    ("A", "Establish meaning", 1, 4),
    ("B", "Construct and interpret", 5, 8),
    ("C", "Reason and challenge", 9, 12),
    ("D", "Independent practice", 13, 14),
)

ANGLES = "pie.angles"
DRAWING = "pie.drawing"
READING = "pie.reading"
COMPARING = "pie.comparing"

# Which skill owns each form code used below.
SKILLS = {
    ANGLES: "half_count quarter_count quarter_angle same_shares full_turn "
            "one_share sector_angle rest_angle sector_angles angles_check "
            "angle_from_count wrong_unit exact_unit rounded_angles "
            "round_early",
    DRAWING: "draw_sector next_sector last_sector protractor_slip draw_pie "
             "half_sector",
    READING: "fraction_of_pie count_difference fraction_from_angle "
             "count_from_angle count_of_rest whole_from_sector "
             "impossible_count repair_angle measure_count ratio_of_sectors "
             "whole_from_ratio",
    COMPARING: "compare_share compare_count combined_count combined_percent "
               "combined_angle claim choose_chart",
}
OWNER = {code: skill for skill, codes in SKILLS.items()
         for code in codes.split()}

# (title, form codes, instruction printed under the stage title)
STAGES = (
    # A. Establish meaning
    ("Share one turn", "half_count quarter_count quarter_angle same_shares",
     "The whole circle stands for the whole group."),
    ("Equal slices", "full_turn one_share sector_angle rest_angle",
     "Each person gets the same angle."),
    ("The ratio table", "full_turn one_share sector_angles angles_check",
     "Both rows of the table are scaled in the same way."),
    ("From votes to angles",
     "angle_from_count angle_from_count angle_from_count wrong_unit",
     "Find the angle for one vote first."),

    # B. Construct and interpret
    ("Draw from angles",
     "draw_sector next_sector last_sector protractor_slip",
     "You need a protractor. Work clockwise from the line already drawn."),
    ("Draw from counts",
     "draw_pie half_sector fraction_of_pie count_difference",
     "Work out all the angles before you draw."),
    ("Read backwards", "fraction_from_angle count_from_angle "
     "count_from_angle count_of_rest",
     "Compare each angle with the full turn."),
    ("Recover the whole",
     "whole_from_sector count_from_angle rest_angle count_of_rest",
     "One sector tells you both an angle and a number of pupils."),

    # C. Reason and challenge
    ("Check a suspect chart",
     "fraction_from_angle whole_from_sector impossible_count repair_angle",
     "Someone says that every angle on this chart is exact. Is that "
     "possible?"),
    ("Compare two groups",
     "compare_share compare_count combined_count combined_percent",
     "The two classes are different sizes."),
    ("When the angles are not whole numbers",
     "exact_unit rounded_angles round_early draw_pie",
     "Keep exact values until the last step."),
    ("Two sports days", "count_of_rest draw_pie claim choose_chart",
     "At each sports day, each person chose one activity."),

    # D. Independent practice
    ("Pie charts: practice 1",
     "measure_count measure_count ratio_of_sectors whole_from_sector",
     "The chart is drawn exactly. You need a protractor."),
    ("Pie charts: practice 2",
     "whole_from_ratio draw_pie combined_count combined_angle",
     "Show your working."),
)


def form_id(code):
    return OWNER[code] + "." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Pie charts stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Pie charts position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]
