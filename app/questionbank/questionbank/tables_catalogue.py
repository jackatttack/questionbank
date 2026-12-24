"""Curriculum forms for the Frequency tables and polygons ladder.

Role: settings · Part of: questionbank/statistics · Pure

GCSE S2 (frequency tables, two-way tables and diagrams) and S4 (averages and
spread, including estimates from grouped data). Everything here is shared by
both tiers. Grades are teaching estimates.
"""

from .catalogue import APPLIED, BOTH, REASONING, TECHNIQUE
from .tables_plan import COUNTS, GROUPS, POLYGONS, STEMS, TOPIC, TWO_WAY


# (skill, key, title, specification, grades, marks, objective)
FORMS = (
    (COUNTS, "order_list", "Put a list of repeated values in order", "S2",
     (1, 1), 1, TECHNIQUE),
    (COUNTS, "make_table", "Make a frequency table from a list", "S2",
     (1, 2), 2, TECHNIQUE),
    (COUNTS, "common_value", "Find the most common value in a list", "S4",
     (1, 2), 1, TECHNIQUE),
    (COUNTS, "check_total", "Check a frequency table against its list", "S2",
     (1, 2), 1, REASONING),
    (COUNTS, "count_table", "Count the observations in a frequency table",
     "S2", (1, 2), 1, TECHNIQUE),
    (COUNTS, "expand_table", "Write out the list behind a frequency table",
     "S2", (1, 2), 1, TECHNIQUE),
    (COUNTS, "zero_row", "Explain a frequency of zero", "S2", (1, 2), 1,
     REASONING),
    (COUNTS, "unknown_order", "Say what a frequency table does not keep",
     "S2", (1, 3), 1, REASONING),
    (COUNTS, "row_product", "Find the total for one row of a table", "S4",
     (2, 3), 1, TECHNIQUE),
    (COUNTS, "total_products", "Find a total from a frequency table", "S4",
     (3, 4), 2, TECHNIQUE),
    (COUNTS, "mean_table", "Find the mean from a frequency table", "S4",
     (3, 4), 2, TECHNIQUE),
    (COUNTS, "positions", "Find the positions a row covers", "S4", (3, 4), 1,
     TECHNIQUE),
    (COUNTS, "nth_value", "Find the value at a position", "S4", (3, 4), 1,
     TECHNIQUE),
    (COUNTS, "median_table", "Find the median from a frequency table", "S4",
     (3, 4), 2, TECHNIQUE),
    (COUNTS, "range_table", "Find the range from a frequency table", "S4",
     (2, 4), 1, TECHNIQUE),
    (COUNTS, "missing_frequency", "Find a missing frequency", "S2", (2, 3),
     1, TECHNIQUE),
    (COUNTS, "mode_table", "Find the mode from a frequency table", "S4",
     (2, 3), 1, TECHNIQUE),
    (COUNTS, "fraction_above", "Find a fraction from a frequency table",
     "S2", (3, 4), 2, TECHNIQUE),

    (TWO_WAY, "two_way", "Make a two-way table", "S2", (2, 4), 3,
     TECHNIQUE),
    (TWO_WAY, "margin_total", "Use a total in a two-way table", "S2",
     (2, 3), 1, TECHNIQUE),
    (TWO_WAY, "share_of_column", "Find a fraction of one column", "S2",
     (3, 4), 2, TECHNIQUE),
    (TWO_WAY, "share_of_row", "Find a fraction of one row", "S2", (3, 4), 2,
     TECHNIQUE),
    (TWO_WAY, "majority", "Test a claim against a two-way table", "S2",
     (3, 4), 2, REASONING),

    (STEMS, "stem_largest", "Read a value from a stem and leaf diagram",
     "S2", (2, 3), 1, TECHNIQUE),
    (STEMS, "stem_mode", "Find the mode from a stem and leaf diagram", "S4",
     (2, 3), 1, TECHNIQUE),
    (STEMS, "stem_median", "Find the median from a stem and leaf diagram",
     "S4", (3, 4), 2, TECHNIQUE),
    (STEMS, "stem_keeps", "Say what a stem and leaf diagram keeps", "S2",
     (3, 4), 1, REASONING),
    (STEMS, "stem_draw", "Draw an ordered stem and leaf diagram", "S2",
     (3, 4), 3, TECHNIQUE),
    (STEMS, "stem_range", "Find the range from a stem and leaf diagram",
     "S4", (3, 4), 1, TECHNIQUE),
    (STEMS, "stem_count", "Count values above a limit", "S2", (3, 4), 1,
     TECHNIQUE),
    (STEMS, "stem_back", "Draw a back-to-back stem and leaf diagram", "S2",
     (3, 5), 4, TECHNIQUE),
    (STEMS, "compare_medians", "Compare two medians in context", "S4",
     (4, 5), 2, APPLIED),
    (STEMS, "compare_ranges", "Compare two ranges in context", "S4", (4, 5),
     2, APPLIED),
    (STEMS, "compare_fastest", "Test a claim about one value", "S4", (3, 5),
     1, REASONING),

    (GROUPS, "class_of", "Place a value on a class boundary", "S2", (3, 4),
     1, TECHNIQUE),
    (GROUPS, "group_list", "Make a grouped frequency table", "S2", (3, 4), 2,
     TECHNIQUE),
    (GROUPS, "exact_largest", "Say what grouping hides", "S2", (3, 5), 1,
     REASONING),
    (GROUPS, "grouped_mean", "Estimate the mean from a grouped table", "S4",
     (4, 5), 3, TECHNIQUE),
    (GROUPS, "under_boundary", "Count values below a class boundary", "S2",
     (3, 4), 1, TECHNIQUE),
    (GROUPS, "inside_class", "Question a cut inside a class", "S2", (4, 5),
     2, REASONING),
    (GROUPS, "estimate_or_exact", "Compare an estimated and an exact mean",
     "S4", (4, 5), 4, REASONING),
    (GROUPS, "midpoints", "Find the midpoints of classes", "S4", (3, 4), 1,
     TECHNIQUE),
    (GROUPS, "modal_class", "Find the modal class", "S4", (3, 4), 1,
     TECHNIQUE),

    (POLYGONS, "polygon", "Draw a frequency polygon", "S2", (4, 5), 2,
     TECHNIQUE),
    (POLYGONS, "why_midpoint", "Explain where a polygon point goes", "S2",
     (4, 5), 1, REASONING),
    (POLYGONS, "polygon_pair", "Draw two frequency polygons to compare",
     "S2", (4, 5), 3, TECHNIQUE),
    (POLYGONS, "compare_centres", "Compare two grouped samples", ("S2", "S4"),
     (4, 5), 2, APPLIED),
    (POLYGONS, "mean_difference", "Estimate the difference between two means",
     "S4", (4, 5), 4, APPLIED),
    (POLYGONS, "overlap", "Test a claim about every value", ("S2", "S4"),
     (4, 5), 2, REASONING),
)


def build(bank):
    skill = bank.skill
    skill(COUNTS, "Make and read frequency tables", "Statistics", TOPIC)
    skill(TWO_WAY, "Make and read two-way tables", "Statistics", TOPIC,
          (COUNTS,))
    skill(STEMS, "Make and read stem and leaf diagrams", "Statistics", TOPIC,
          (COUNTS,))
    skill(GROUPS, "Group data and estimate from it", "Statistics", TOPIC,
          (COUNTS,))
    skill(POLYGONS, "Draw and compare frequency polygons", "Statistics",
          TOPIC, (GROUPS,))
    for owner, key, title, spec, grade, marks, objective in FORMS:
        bank.form(owner, key, title, spec, grade, marks, tier=BOTH,
                  ao=objective, model="statistics", state="implemented")
    return bank
