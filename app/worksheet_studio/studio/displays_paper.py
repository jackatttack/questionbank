"""Representing data worksheet settings.

Role: present · Part of: worksheet_studio/statistics · Pure

Drawings, sizes and page composition are shared by every Statistics ladder in
statistics_paper. This module owns the working space.
"""

from questionbank import displays_plan as plan

from . import statistics_paper


# Working lines for each kind of question.
LINES = {
    "count_list": 2, "tally": 1, "winner": 3, "lost_order": 5, "dot_plot": 1,
    "read_dot": 3, "count_from_dots": 3, "recover_list": 3, "part_symbol": 3,
    "read_symbols": 4, "total_symbols": 5, "draw_symbols": 3, "find_key": 7,
    "small_step": 3, "read_bar": 3, "difference": 3, "draw_bar": 3,
    "choose_scale": 4, "draw_chart": 2, "share": 5, "why_gaps": 4,
    "read_dual": 2, "largest_gap": 4, "total_dual": 4, "compare_shares": 9,
    "stack_total": 2, "stack_part": 4, "stack_compare": 5, "stack_draw": 3,
    "draw_dual": 2, "plot_series": 2, "largest_rise": 5, "overall_change": 4,
    "between_points": 6, "peaks": 2, "same_season": 4, "next_season": 5,
    "caution": 5, "percent_change": 7, "visible_length": 4, "true_change": 4,
    "misleading": 6, "redraw": 1, "choose_display": 7, "lost_detail": 7,
    "claim": 8,
}
RENDERER = statistics_paper.renderer(plan, LINES)


def source(sheet, style, **options):
    return RENDERER.source(sheet, style, **options)
