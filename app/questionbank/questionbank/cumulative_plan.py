"""Cumulative frequency: teaching plan (v1, all 14 stages).

Role: plan · Part of: questionbank/statistics · Pure

Built to docs/STATS_CUMULATIVE.txt, the seventh of the eight Statistics
ladders in docs/STATS_FAMILY.txt, all Higher. A running total counts everything
below a limit, so each point belongs at the upper end of its class. The graph
is then read up and across, or across and down, and every reading inside a
class is an estimate. Stages 13 and 14 are independent practice.
"""

TOPIC = "Cumulative frequency"
KEY = "statistics.cumulative"
VERSION = 1

BLOCKS = (
    ("A", "Establish meaning", 1, 4),
    ("B", "Construct and interpret", 5, 8),
    ("C", "Reason and challenge", 9, 12),
    ("D", "Independent practice", 13, 14),
)

TOTALS = "cumulative.totals"
DRAWING = "cumulative.drawing"
READING = "cumulative.reading"
SPREAD = "cumulative.spread"
JUDGING = "cumulative.judging"

# Which skill owns each form code used below.
SKILLS = {
    TOTALS: "count_below strict_limit total_after running_totals never_falls "
            "add_classes cumulative_row first_class undo_class empty_class "
            "undo_all",
    DRAWING: "start_point upper_limit draw_graph midpoint_slip",
    READING: "read_total read_between graph_estimate read_time "
             "fraction_below at_least from_to percent_from_to percent_below "
             "fraction_above cut_off more_above",
    SPREAD: "quartile_counts three_quartiles graph_iqr iqr_meaning "
            "exact_median graph_median one_quartile compare_queues",
    JUDGING: "better_source exact_longest certain_target disputed_claim",
}
OWNER = {code: skill for skill, codes in SKILLS.items()
         for code in codes.split()}

# (title, form codes, instruction printed under the stage title)
STAGES = (
    # A. Establish meaning
    ("Count up to a limit",
     "count_below count_below count_below strict_limit",
     "Each card is one time, in minutes. The times are in order."),
    ("Running totals", "total_after total_after running_totals never_falls",
     "Keep adding each new number to the total so far."),
    ("Grouped times",
     "add_classes add_classes add_classes cumulative_row",
     "Cumulative frequency is a running total of the frequencies."),
    ("Undo the totals", "first_class undo_class empty_class undo_all",
     "Subtract one total from the next to find a frequency."),

    # B. Construct and interpret
    ("Draw the graph", "start_point upper_limit draw_graph midpoint_slip",
     "Plot each total at the upper limit of its class."),
    ("Read up and across",
     "read_total read_between read_between graph_estimate",
     "Start on the horizontal axis. Go up to the graph, then across."),
    ("Read across and down", "read_time read_time read_time fraction_below",
     "Start on the vertical axis. Go across to the graph, then down."),
    ("Above and between", "at_least at_least from_to percent_from_to",
     "The graph counts from the left, so you will need to subtract."),

    # C. Reason and challenge
    ("Quartiles", "quartile_counts three_quartiles graph_iqr iqr_meaning",
     "Quartiles split the people into four equal groups."),
    ("What did grouping cost?",
     "exact_median graph_median better_source exact_longest",
     "The cards and the graph show the same people."),
    ("Compare two queues",
     "graph_median graph_iqr compare_queues more_above",
     "Both queues have the same number of people."),
    ("A delivery target",
     "draw_graph graph_median percent_below certain_target",
     "Join the points with straight lines."),

    # D. Independent practice
    ("Cumulative frequency: practice 1",
     "undo_all one_quartile one_quartile fraction_above",
     "Show your working."),
    ("Cumulative frequency: practice 2",
     "draw_graph cut_off from_to disputed_claim",
     "Show your working."),
)


def form_id(code):
    return OWNER[code] + "." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Cumulative frequency stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Cumulative frequency position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]
