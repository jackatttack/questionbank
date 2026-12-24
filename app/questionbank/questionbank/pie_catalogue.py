"""Curriculum forms for the Pie charts ladder.

Role: settings · Part of: questionbank/statistics · Pure

GCSE S2 (pie charts), with S5 where a chart describes or compares groups and R
references where ratio does the work. Everything here is shared by both tiers.
Grades are teaching estimates.
"""

from .catalogue import APPLIED, BOTH, PROBLEM, REASONING, TECHNIQUE
from .pie_plan import ANGLES, COMPARING, DRAWING, READING, TOPIC


# (skill, key, title, specification, grades, marks, objective)
FORMS = (
    (ANGLES, "half_count", "Find how many people half a pie chart shows",
     "S2", (1, 2), 1, TECHNIQUE),
    (ANGLES, "quarter_count", "Find how many people a quarter shows", "S2",
     (1, 2), 1, TECHNIQUE),
    (ANGLES, "quarter_angle", "Find the angle of a quarter sector", "S2",
     (1, 2), 1, TECHNIQUE),
    (ANGLES, "same_shares", "Explain that a pie chart shows shares", "S2",
     (2, 3), 1, REASONING),
    (ANGLES, "full_turn", "Match the whole group to a full turn", "S2",
     (1, 2), 1, TECHNIQUE),
    (ANGLES, "one_share", "Find the angle for one person", "S2", (2, 3), 1,
     TECHNIQUE),
    (ANGLES, "sector_angle", "Find the angle of a sector", "S2", (2, 3), 1,
     TECHNIQUE),
    (ANGLES, "rest_angle", "Find the angle that is left", "S2", (2, 3), 1,
     TECHNIQUE),
    (ANGLES, "sector_angles", "Find every angle with a ratio table", "S2",
     (3, 4), 3, TECHNIQUE),
    (ANGLES, "angles_check", "Check the angles of a pie chart", "S2",
     (2, 3), 1, REASONING),
    (ANGLES, "angle_from_count", "Find a sector angle from a frequency",
     "S2", (3, 4), 2, TECHNIQUE),
    (ANGLES, "wrong_unit", "Explain why an angle for one person is wrong",
     "S2", (3, 4), 1, REASONING),
    (ANGLES, "exact_unit", "Write an exact angle as a fraction", "S2",
     (4, 5), 1, TECHNIQUE),
    (ANGLES, "rounded_angles", "Round the angles of a pie chart", "S2",
     (4, 5), 2, TECHNIQUE),
    (ANGLES, "round_early", "Explain the effect of rounding too early", "S2",
     (4, 5), 1, REASONING),

    (DRAWING, "draw_sector", "Draw the first sector of a pie chart", "S2",
     (2, 3), 1, TECHNIQUE),
    (DRAWING, "next_sector", "Draw the next sector of a pie chart", "S2",
     (2, 3), 1, TECHNIQUE),
    (DRAWING, "last_sector", "Find and label the last sector", "S2", (2, 3),
     1, TECHNIQUE),
    (DRAWING, "protractor_slip", "Diagnose a protractor mistake", "S2",
     (3, 4), 1, REASONING),
    (DRAWING, "draw_pie", "Draw a pie chart", "S2", (3, 4), 4, TECHNIQUE),
    (DRAWING, "half_sector", "Recognise a sector that is half the circle",
     "S2", (2, 3), 1, REASONING),

    (READING, "fraction_of_pie", "Write a share as a fraction", "S2", (2, 3),
     1, TECHNIQUE),
    (READING, "count_difference", "Find the difference between two groups",
     "S2", (1, 2), 1, TECHNIQUE),
    (READING, "fraction_from_angle", "Write an angle as a fraction of a turn",
     "S2", (3, 4), 2, TECHNIQUE),
    (READING, "count_from_angle", "Find a frequency from a sector angle",
     "S2", (3, 4), 2, TECHNIQUE),
    (READING, "count_of_rest", "Find the frequency of the last sector", "S2",
     (3, 4), 2, TECHNIQUE),
    (READING, "whole_from_sector", "Find the whole group from one sector",
     ("S2", "R3"), (4, 5), 2, APPLIED),
    (READING, "impossible_count", "Test whether a sector is possible",
     ("S2", "S5"), (4, 5), 2, REASONING),
    (READING, "repair_angle", "Correct an angle so that it is possible",
     "S2", (5, 5), 3, PROBLEM),
    (READING, "measure_count", "Measure a sector to find a frequency", "S2",
     (3, 4), 2, TECHNIQUE),
    (READING, "ratio_of_sectors", "Compare two sectors as a ratio",
     ("S2", "R4"), (3, 4), 2, TECHNIQUE),
    (READING, "whole_from_ratio", "Find the whole group from a ratio",
     ("S2", "R5"), (4, 5), 3, PROBLEM),

    (COMPARING, "compare_share", "Compare shares in two pie charts",
     ("S2", "S5"), (3, 4), 1, REASONING),
    (COMPARING, "compare_count", "Compare frequencies in two pie charts",
     ("S2", "S5"), (4, 5), 3, REASONING),
    (COMPARING, "combined_count", "Find a frequency for two groups together",
     "S2", (4, 5), 2, APPLIED),
    (COMPARING, "combined_percent", "Find a percentage of two groups together",
     ("S2", "R9"), (4, 5), 2, APPLIED),
    (COMPARING, "combined_angle", "Find a sector angle for two groups "
     "together", "S2", (5, 5), 3, PROBLEM),
    (COMPARING, "claim", "Test a claim about two pie charts", ("S2", "S5"),
     (4, 5), 2, REASONING),
    (COMPARING, "choose_chart", "Choose a chart to compare frequencies",
     "S2", (3, 4), 1, REASONING),
)


def build(bank):
    skill = bank.skill
    skill(ANGLES, "Share a full turn between a group", "Statistics", TOPIC)
    skill(DRAWING, "Draw pie charts", "Statistics", TOPIC, (ANGLES,))
    skill(READING, "Read frequencies from pie charts", "Statistics", TOPIC,
          (ANGLES,))
    skill(COMPARING, "Compare pie charts", "Statistics", TOPIC, (READING,))
    for owner, key, title, spec, grade, marks, objective in FORMS:
        bank.form(owner, key, title, spec, grade, marks, tier=BOTH,
                  ao=objective, model="statistics", state="implemented")
    return bank
