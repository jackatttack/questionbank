"""Frequency tables and polygons: teaching plan (v1, all 14 stages).

Role: plan · Part of: questionbank/statistics · Pure

Built to docs/STATS_TABLES.txt, the second of the eight Statistics ladders in
docs/STATS_FAMILY.txt. A list becomes a table, a stem and leaf diagram or a
grouped table. Every stage asks what can still be found from it, and what is
only an estimate. Averages teaches the arithmetic and is not repeated here.
Stages 13 and 14 are independent practice.
"""

TOPIC = "Frequency tables and polygons"
KEY = "statistics.tables"
VERSION = 1

BLOCKS = (
    ("A", "Establish meaning", 1, 4),
    ("B", "Construct and interpret", 5, 8),
    ("C", "Reason and challenge", 9, 12),
    ("D", "Independent practice", 13, 14),
)

COUNTS = "tables.counts"
TWO_WAY = "tables.two_way"
STEMS = "tables.stems"
GROUPS = "tables.groups"
POLYGONS = "tables.polygons"

# Which skill owns each form code used below.
SKILLS = {
    COUNTS: "order_list make_table common_value check_total count_table "
            "expand_table zero_row unknown_order row_product total_products "
            "mean_table positions nth_value median_table range_table "
            "missing_frequency mode_table fraction_above",
    TWO_WAY: "two_way margin_total share_of_column share_of_row majority",
    STEMS: "stem_largest stem_mode stem_median stem_keeps stem_draw "
           "stem_range stem_count stem_back compare_medians compare_ranges "
           "compare_fastest",
    GROUPS: "class_of group_list exact_largest grouped_mean under_boundary "
            "inside_class estimate_or_exact midpoints modal_class",
    POLYGONS: "polygon why_midpoint polygon_pair compare_centres "
              "mean_difference overlap",
}
OWNER = {code: skill for skill, codes in SKILLS.items()
         for code in codes.split()}

# (title, form codes, instruction printed under the stage title)
STAGES = (
    # A. Establish meaning
    ("Count repeats", "order_list make_table common_value check_total",
     "Each card shows the number of goals in one match."),
    ("Expand again", "count_table expand_table zero_row unknown_order",
     "Each card in a pack has one number on it. The table shows how many "
     "cards have each number."),
    ("Count or total", "count_table row_product total_products mean_table",
     "Think about what each row tells you before you add."),
    ("Positions", "positions nth_value median_table range_table",
     "Imagine every score written out in order, smallest first."),

    # B. Construct and interpret
    ("A missing entry",
     "missing_frequency mode_table median_table fraction_above",
     "One frequency is missing from the table."),
    ("Two variables", "two_way margin_total share_of_column share_of_row",
     "Fill in the totals first. For a fraction, decide which group it is a "
     "fraction of."),
    ("Read a stem and leaf diagram",
     "stem_largest stem_mode stem_median stem_keeps",
     "Read the key before you read any value."),
    ("Make a stem and leaf diagram",
     "stem_draw stem_range stem_count stem_median",
     "Put the leaves in order, smallest nearest the stem."),

    # C. Reason and challenge
    ("Boundaries", "class_of group_list exact_largest grouped_mean",
     "Look carefully at the signs at each end of a class."),
    ("One list, one grouped table",
     "group_list under_boundary inside_class estimate_or_exact",
     "The cards show how long 40 people waited, in minutes. The classes are "
     "not all the same width."),
    ("Midpoints", "midpoints polygon modal_class why_midpoint",
     "A frequency polygon joins points with straight lines."),
    ("Compare two samples",
     "polygon_pair compare_centres mean_difference overlap",
     "The two samples have the same number of items."),

    # D. Independent practice
    ("Tables and polygons: practice 1",
     "two_way share_of_row share_of_column majority",
     "Show your working."),
    ("Tables and polygons: practice 2",
     "stem_back compare_medians compare_ranges compare_fastest",
     "A smaller time is a faster time."),
)


def form_id(code):
    return OWNER[code] + "." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Frequency tables stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Frequency tables position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]
