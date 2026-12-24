"""Pie charts worksheet settings.

Role: present · Part of: worksheet_studio/statistics · Pure

Drawings, sizes and page composition are shared by every Statistics ladder in
statistics_paper. This module owns the working space.
"""

from questionbank import pie_plan as plan

from . import statistics_paper


# Working lines for each kind of question.
LINES = {
    "half_count": 3, "quarter_count": 3, "quarter_angle": 3,
    "same_shares": 5, "full_turn": 2, "one_share": 3, "sector_angle": 4,
    "rest_angle": 4, "sector_angles": 6, "angles_check": 5,
    "angle_from_count": 6, "wrong_unit": 6, "exact_unit": 3,
    "rounded_angles": 7, "round_early": 6, "draw_sector": 1,
    "next_sector": 1, "last_sector": 4, "protractor_slip": 5, "draw_pie": 6,
    "half_sector": 3, "fraction_of_pie": 4, "count_difference": 4,
    "fraction_from_angle": 5, "count_from_angle": 5, "count_of_rest": 6,
    "whole_from_sector": 7, "impossible_count": 7, "repair_angle": 9,
    "measure_count": 5, "ratio_of_sectors": 5, "whole_from_ratio": 7,
    "compare_share": 4, "compare_count": 8, "combined_count": 7,
    "combined_percent": 7, "combined_angle": 7, "claim": 8,
    "choose_chart": 5,
}
RENDERER = statistics_paper.renderer(plan, LINES)


def source(sheet, style, **options):
    return RENDERER.source(sheet, style, **options)
