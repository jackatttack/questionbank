"""Box plots worksheet settings.

Role: present · Part of: worksheet_studio/statistics · Pure

Drawings, sizes and page composition are shared by every Statistics ladder in
statistics_paper. This module owns the working space.
"""

from questionbank import box_plan as plan

from . import statistics_paper


# Working lines for each kind of question.
LINES = {
    "middle_place": 2, "list_median": 3, "two_halves": 3, "half_medians": 3,
    "lower_quartile": 3, "upper_quartile": 3, "five_numbers": 3,
    "both_quartiles": 6, "list_range": 3, "list_iqr": 8, "same_median": 8,
    "same_iqr": 10, "below_median": 3, "mark_ends": 1, "draw_box": 1,
    "mark_median": 1, "draw_whiskers": 1, "draw_plot": 5, "read_ends": 2,
    "read_median": 2, "read_iqr": 2, "read_range": 2, "quarter_count": 5,
    "wider_part": 9, "graph_quartiles": 5, "hidden_scale": 8,
    "faster_median": 8, "smaller_iqr": 8, "smaller_range": 8, "fastest": 8,
    "compare_typical": 5, "compare_spread": 6, "longer_life": 8,
    "more_consistent": 8, "exact_count": 9, "fitting_list": 6,
    "keep_plot": 6, "mean_moves": 8, "mode_hidden": 8, "class_limits": 5,
    "certain_quartiles": 5, "tied_half": 7, "every_one": 6,
    "shifted_range": 8, "combined_mean": 8, "same_range": 8,
}
RENDERER = statistics_paper.renderer(plan, LINES)


def source(sheet, style, **options):
    return RENDERER.source(sheet, style, **options)
