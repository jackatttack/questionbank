"""Frequency tables and polygons worksheet settings.

Role: present · Part of: worksheet_studio/statistics · Pure

Drawings, sizes and page composition are shared by every Statistics ladder in
statistics_paper. This module owns the working space.
"""

from questionbank import tables_plan as plan

from . import statistics_paper


# Working lines for each kind of question.
LINES = {
    "order_list": 3, "make_table": 1, "common_value": 2, "check_total": 5,
    "count_table": 4, "expand_table": 3, "zero_row": 5, "unknown_order": 5,
    "row_product": 4, "total_products": 6, "mean_table": 6, "positions": 4,
    "nth_value": 4, "median_table": 6, "range_table": 4,
    "missing_frequency": 5, "mode_table": 3, "fraction_above": 6,
    "two_way": 11, "margin_total": 3, "share_of_column": 6,
    "share_of_row": 6, "majority": 7, "stem_largest": 3, "stem_mode": 3,
    "stem_median": 6, "stem_keeps": 6, "stem_draw": 1, "stem_range": 5,
    "stem_count": 4, "stem_back": 13, "compare_medians": 8,
    "compare_ranges": 8, "compare_fastest": 6, "class_of": 3,
    "group_list": 1, "exact_largest": 6, "grouped_mean": 9,
    "under_boundary": 4, "inside_class": 7, "estimate_or_exact": 11,
    "midpoints": 2, "modal_class": 3, "polygon": 1, "why_midpoint": 5,
    "polygon_pair": 1, "compare_centres": 5, "mean_difference": 8,
    "overlap": 6,
}
RENDERER = statistics_paper.renderer(plan, LINES)


def source(sheet, style, **options):
    return RENDERER.source(sheet, style, **options)
