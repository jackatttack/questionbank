"""Representing data: teaching plan (v1, all 14 stages).

Role: plan · Part of: questionbank/statistics · Pure

Built to docs/STATS_DISPLAYS.txt, the first of the eight Statistics ladders
in docs/STATS_FAMILY.txt. A list becomes marks, and marks become a chart. Each
display is asked two things: what does it make easy, and what has it lost?
Stages 13 and 14 are independent practice.
"""

TOPIC = "Representing data"
KEY = "statistics.displays"
VERSION = 1

BLOCKS = (
    ("A", "Establish meaning", 1, 4),
    ("B", "Construct and interpret", 5, 8),
    ("C", "Reason and challenge", 9, 12),
    ("D", "Independent practice", 13, 14),
)

LISTS = "displays.lists"
BARS = "displays.bars"
TIME = "displays.time"
JUDGE = "displays.judge"

# Which skill owns each form code used below.
SKILLS = {
    LISTS: "count_list tally winner lost_order dot_plot read_dot "
           "count_from_dots recover_list part_symbol read_symbols "
           "total_symbols draw_symbols find_key",
    BARS: "small_step read_bar difference draw_bar choose_scale draw_chart "
          "share why_gaps read_dual largest_gap total_dual compare_shares "
          "stack_total stack_part stack_compare stack_draw draw_dual",
    TIME: "plot_series largest_rise overall_change between_points peaks "
          "same_season next_season caution percent_change",
    JUDGE: "visible_length true_change misleading redraw choose_display "
           "lost_detail claim",
}
OWNER = {code: skill for skill, codes in SKILLS.items()
         for code in codes.split()}

# (title, form codes, instruction printed under the stage title)
STAGES = (
    # A. Establish meaning
    ("Keep the votes", "count_list tally winner lost_order",
     "Each card is one vote. The cards are in the order people voted."),
    ("One mark per child", "dot_plot read_dot count_from_dots recover_list",
     "Each card shows how many books one child has read."),
    ("A key changes everything",
     "part_symbol read_symbols total_symbols draw_symbols",
     "The key tells you what one whole symbol stands for."),
    ("Read the scale", "small_step read_bar difference draw_bar",
     "Work out what one small step is worth before you read a bar."),

    # B. Construct and interpret
    ("Build a chart", "choose_scale draw_chart share why_gaps",
     "The grid has eight spaces up the side and no numbers yet."),
    ("Two groups", "read_dual largest_gap total_dual compare_shares",
     "The chart shows how the pupils in two classes travel to school. Each "
     "pupil is counted once."),
    ("Parts of a bar", "stack_total stack_part stack_compare stack_draw",
     "Each bar is one club. The juniors are at the bottom and the seniors are "
     "on top."),
    ("Time order", "plot_series largest_rise overall_change between_points",
     "Each number is the total for one whole day."),

    # C. Reason and challenge
    ("Trend and season", "peaks same_season next_season caution",
     "The graph shows two years, with four quarters in each year."),
    ("A misleading headline", "visible_length true_change misleading redraw",
     "Look carefully at where the vertical axis starts."),
    ("Choose the display",
     "choose_display choose_display choose_display lost_detail",
     "Give a reason for each answer."),
    ("Sports day", "draw_dual total_dual compare_shares claim",
     "Everyone entered one event only."),

    # D. Independent practice
    ("Representing data: practice 1",
     "find_key percent_change stack_draw choose_display",
     "Show your working."),
    ("Representing data: practice 2",
     "true_change percent_change claim lost_detail",
     "Give evidence for each answer."),
)


def form_id(code):
    return OWNER[code] + "." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Representing data stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Representing data position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]
