"""Curriculum forms for the Representing data ladder.

Role: settings · Part of: questionbank/statistics · Pure

GCSE S2 (tables, bar charts, pictograms and line graphs), with S5 where a
display describes a group. Everything here is shared by both tiers. Grades are
teaching estimates.
"""

from .catalogue import APPLIED, BOTH, PROBLEM, REASONING, TECHNIQUE
from .displays_plan import BARS, JUDGE, LISTS, TIME, TOPIC


# (skill, key, title, specification, grades, marks, objective)
FORMS = (
    (LISTS, "count_list", "Count the observations in a list", "S2", (1, 1), 1,
     TECHNIQUE),
    (LISTS, "tally", "Make a tally chart from a list", "S2", (1, 1), 2,
     TECHNIQUE),
    (LISTS, "winner", "Compare the frequencies in a tally", "S2", (1, 1), 1,
     TECHNIQUE),
    (LISTS, "lost_order", "Say what a tally does not keep", "S5", (1, 2), 1,
     REASONING),
    (LISTS, "dot_plot", "Draw one dot for each observation", "S2", (1, 1), 2,
     TECHNIQUE),
    (LISTS, "read_dot", "Say what one dot means", "S2", (1, 2), 1, REASONING),
    (LISTS, "count_from_dots", "Count observations from a dot plot", "S2",
     (1, 2), 1, TECHNIQUE),
    (LISTS, "recover_list", "Write an ordered list from a dot plot", "S2",
     (1, 2), 1, TECHNIQUE),
    (LISTS, "part_symbol", "Find the value of part of a symbol", "S2",
     (1, 1), 1, TECHNIQUE),
    (LISTS, "read_symbols", "Read a pictogram", "S2", (1, 1), 1, TECHNIQUE),
    (LISTS, "total_symbols", "Find a total from a pictogram", "S2", (1, 2), 2,
     TECHNIQUE),
    (LISTS, "draw_symbols", "Draw a row of a pictogram", "S2", (1, 2), 1,
     TECHNIQUE),
    (LISTS, "find_key", "Find the key of a pictogram", "S2", (2, 4), 2,
     PROBLEM),

    (BARS, "small_step", "Find the value of a step on a scale", "S2", (1, 1),
     1, TECHNIQUE),
    (BARS, "read_bar", "Read a bar chart", "S2", (1, 1), 1, TECHNIQUE),
    (BARS, "difference", "Compare two bars", "S2", (1, 2), 1, TECHNIQUE),
    (BARS, "draw_bar", "Draw one bar on a given scale", "S2", (1, 2), 1,
     TECHNIQUE),
    (BARS, "choose_scale", "Choose a scale for a chart", "S2", (2, 3), 1,
     REASONING),
    (BARS, "draw_chart", "Draw a bar chart", "S2", (2, 3), 3, TECHNIQUE),
    (BARS, "share", "Write one category as a fraction of the whole", "S2",
     (2, 3), 2, TECHNIQUE),
    (BARS, "why_gaps", "Explain the gaps in a bar chart", "S2", (2, 3), 1,
     REASONING),
    (BARS, "read_dual", "Read a comparative bar chart", "S2", (1, 2), 1,
     TECHNIQUE),
    (BARS, "largest_gap", "Find the largest difference between two groups",
     "S2", (2, 3), 2, TECHNIQUE),
    (BARS, "total_dual", "Find a total from two groups", "S2", (2, 3), 1,
     TECHNIQUE),
    (BARS, "compare_shares", "Compare shares of groups of different sizes",
     ("S2", "S5"), (3, 5), 3, REASONING),
    (BARS, "stack_total", "Read the total of a composite bar", "S2", (2, 3),
     1, TECHNIQUE),
    (BARS, "stack_part", "Find one part of a composite bar", "S2", (2, 3), 1,
     TECHNIQUE),
    (BARS, "stack_compare", "Compare parts of composite bars", "S2", (3, 4),
     2, REASONING),
    (BARS, "stack_draw", "Draw a composite bar", "S2", (2, 4), 2, TECHNIQUE),
    (BARS, "draw_dual", "Draw a comparative bar chart", "S2", (2, 3), 3,
     TECHNIQUE),

    (TIME, "plot_series", "Draw a time series graph", "S2", (2, 3), 2,
     TECHNIQUE),
    (TIME, "largest_rise", "Find the largest rise in a time series", "S2",
     (2, 3), 1, TECHNIQUE),
    (TIME, "overall_change", "Find the overall change in a time series", "S2",
     (2, 3), 1, TECHNIQUE),
    (TIME, "between_points", "Say what a line between two points shows", "S2",
     (3, 4), 1, REASONING),
    (TIME, "peaks", "Find the peaks of a seasonal graph", "S2", (2, 3), 1,
     TECHNIQUE),
    (TIME, "same_season", "Compare the same season in two years", "S2",
     (3, 4), 1, TECHNIQUE),
    (TIME, "next_season", "Continue a seasonal pattern", "S2", (3, 4), 2,
     APPLIED),
    (TIME, "caution", "Question a prediction from a time series", "S5",
     (3, 4), 1, REASONING),
    (TIME, "percent_change", "Find a percentage change from a chart",
     ("S2", "R9"), (4, 5), 3, PROBLEM),

    (JUDGE, "visible_length", "Read lengths on an axis that does not start "
     "at zero", "S2", (3, 4), 1, TECHNIQUE),
    (JUDGE, "true_change", "Find an actual change from a chart", "S2", (2, 4),
     1, TECHNIQUE),
    (JUDGE, "misleading", "Explain why a chart is misleading", ("S2", "S5"),
     (3, 4), 1, REASONING),
    (JUDGE, "redraw", "Redraw a misleading chart fairly", "S2", (3, 4), 2,
     TECHNIQUE),
    (JUDGE, "choose_display", "Choose a suitable display and give a reason",
     "S2", (3, 4), 2, REASONING),
    (JUDGE, "lost_detail", "Say what a display cannot tell you",
     ("S2", "S5"), (3, 5), 1, REASONING),
    (JUDGE, "claim", "Test a claim against a chart", ("S2", "S5"), (3, 5), 2,
     REASONING),
)


def build(bank):
    skill = bank.skill
    skill(LISTS, "Organise a list and show it with marks", "Statistics", TOPIC)
    skill(BARS, "Draw and compare bar charts", "Statistics", TOPIC, (LISTS,))
    skill(TIME, "Draw and read time series", "Statistics", TOPIC, (BARS,))
    skill(JUDGE, "Choose and question displays", "Statistics", TOPIC, (BARS,))
    for owner, key, title, spec, grade, marks, objective in FORMS:
        bank.form(owner, key, title, spec, grade, marks, tier=BOTH,
                  ao=objective, model="statistics", state="implemented")
    return bank
