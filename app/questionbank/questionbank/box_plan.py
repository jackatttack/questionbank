"""Box plots: teaching plan (v1, all 14 stages).

Role: plan · Part of: questionbank/statistics · Pure

Built to docs/STATS_BOX.txt, the last of the eight Statistics ladders in
docs/STATS_FAMILY.txt, all Higher. Five values come from an ordered list, then
become a drawing. Each part of the drawing has about a quarter of the values,
whatever its width. Comparisons use one median and one measure of spread, in
context. Stages 13 and 14 are independent practice.
"""

TOPIC = "Box plots"
KEY = "statistics.box"
VERSION = 1

BLOCKS = (
    ("A", "Establish meaning", 1, 4),
    ("B", "Construct and interpret", 5, 8),
    ("C", "Reason and challenge", 9, 12),
    ("D", "Independent practice", 13, 14),
)

SUMMARY = "box.summary"
DRAWING = "box.drawing"
READING = "box.reading"
COMPARING = "box.comparing"
JUDGING = "box.judging"

# Which skill owns each form code used below.
SKILLS = {
    SUMMARY: "middle_place list_median two_halves half_medians "
             "lower_quartile upper_quartile five_numbers both_quartiles "
             "list_range list_iqr same_median same_iqr below_median",
    DRAWING: "mark_ends draw_box mark_median draw_whiskers draw_plot",
    READING: "read_ends read_median read_iqr read_range quarter_count "
             "wider_part graph_quartiles hidden_scale",
    COMPARING: "faster_median smaller_iqr smaller_range fastest "
               "compare_typical compare_spread longer_life more_consistent",
    JUDGING: "exact_count fitting_list keep_plot mean_moves mode_hidden "
             "class_limits certain_quartiles tied_half every_one "
             "shifted_range combined_mean same_range",
}
OWNER = {code: skill for skill, codes in SKILLS.items()
         for code in codes.split()}

# (title, form codes, instruction printed under the stage title)
STAGES = (
    # A. Establish meaning
    ("Find the middle", "middle_place list_median two_halves half_medians",
     "Each card is one score. The scores are in order."),
    ("Even lists", "list_median lower_quartile upper_quartile five_numbers",
     "The quartiles are the medians of the lower half and the upper half."),
    ("Spread", "list_median both_quartiles list_range list_iqr",
     "The cards show 40 waiting times, in minutes. They are in order."),
    ("Build a box plot", "mark_ends draw_box mark_median draw_whiskers",
     "Use the five values in the table. Add to the same drawing each time."),

    # B. Construct and interpret
    ("Read a box plot", "read_ends read_median read_iqr read_range",
     "The box goes from the lower quartile to the upper quartile."),
    ("Width and count",
     "quarter_count quarter_count wider_part exact_count",
     "Each of the four parts has about a quarter of the values."),
    ("One extreme value", "list_range list_range same_median same_iqr",
     "The scores are in order. Only one score changes."),
    ("Compare two races",
     "faster_median smaller_iqr smaller_range fastest",
     "A smaller time is a faster time."),

    # C. Reason and challenge
    ("Hidden information", "fitting_list keep_plot mean_moves mode_hidden",
     "Leave out the median when you split 11 scores into two halves."),
    ("From a graph",
     "graph_quartiles draw_plot class_limits certain_quartiles",
     "Read the quartiles from the graph."),
    ("Repeated values", "list_median below_median draw_plot tied_half",
     "The scores are in order."),
    ("Two shifts", "draw_plot compare_typical compare_spread every_one",
     "Give values from both groups when you compare."),

    # D. Independent practice
    ("Box plots: practice 1",
     "hidden_scale read_iqr draw_plot shifted_range",
     "Show your working."),
    ("Box plots: practice 2",
     "longer_life more_consistent combined_mean same_range",
     "Give reasons for your answers."),
)


def form_id(code):
    return OWNER[code] + "." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Box plots stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Box plots position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]
