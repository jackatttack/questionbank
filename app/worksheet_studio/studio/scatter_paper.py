"""Scatter graphs worksheet settings.

Role: present · Part of: worksheet_studio/statistics · Pure

Drawings, sizes and page composition are shared by every Statistics ladder in
statistics_paper. This module owns the working space.
"""

from questionbank import scatter_plan as plan

from . import statistics_paper


# Working lines for each kind of question.
LINES = {
    "find_pair": 2, "read_pair": 2, "order_pairs": 4, "keep_pairs": 5,
    "read_point": 2, "repeated_x": 2, "add_point": 1, "never_join": 4,
    "plot_pairs": 1, "longest": 3, "describe": 5, "not_exact": 5,
    "spot_positive": 2, "spot_negative": 2, "spot_none": 3,
    "values_sign": 5, "closer_line": 3, "sign_of": 3, "steep_strong": 6,
    "better_estimates": 5, "unusual_point": 3, "distance_to_line": 4,
    "unusual_reason": 5, "keep_or_remove": 5, "best_line": 3,
    "line_offset": 4, "line_slope": 4, "through_origin": 5, "draw_fit": 1,
    "estimate_y": 4, "estimate_x": 4, "fits_differ": 4, "rate_of_line": 5,
    "inside_range": 5, "predict_equation": 4, "reject_prediction": 5,
    "no_guarantee": 5, "cause_or_link": 6, "common_cause": 5,
    "curved_pattern": 5, "whole_inputs": 5, "far_forecast": 6,
    "every_extra": 6, "other_causes": 6,
}
RENDERER = statistics_paper.renderer(plan, LINES)


def source(sheet, style, **options):
    return RENDERER.source(sheet, style, **options)
