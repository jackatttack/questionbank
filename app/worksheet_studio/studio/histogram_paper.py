"""Histograms worksheet settings.

Role: present · Part of: worksheet_studio/statistics · Pure

Drawings, sizes and page composition are shared by every Statistics ladder in
statistics_paper. This module owns the working space.
"""

from questionbank import histogram_plan as plan

from . import statistics_paper


# Working lines for each kind of question.
LINES = {
    "count_tiles": 3, "taller_shape": 3, "equal_area": 5, "taller_bar": 3,
    "bar_frequency": 4, "denser_interval": 4, "bar_width": 3,
    "bar_height": 3, "total_area": 6, "area_check": 6,
    "count_not_tallest": 5, "height_is_rate": 5, "area_fixed": 4,
    "class_widths": 3, "per_unit": 6, "density_name": 3, "one_density": 4,
    "densities": 6, "draw_histogram": 1, "join_classes": 6,
    "cannot_split": 5, "missing_bar": 5, "missing_edge": 6,
    "square_value": 4, "rescaled_bar": 5, "step_value": 5,
    "other_frequencies": 6, "square_areas": 6, "square_share": 6,
    "whole_bars": 3, "part_bar": 6, "between_values": 7, "even_spread": 5,
    "fewest": 5, "most": 5, "could_be": 5, "exact_median": 6,
    "cumulative_table": 2, "median_area": 8, "mean_from_bars": 7,
    "methods_differ": 6, "percent_below": 8, "certain_claim": 7,
    "compare_share": 6, "longest_unknown": 6,
}
RENDERER = statistics_paper.renderer(plan, LINES)


def source(sheet, style, **options):
    return RENDERER.source(sheet, style, **options)
