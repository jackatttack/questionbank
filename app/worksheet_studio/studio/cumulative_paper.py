"""Cumulative frequency worksheet settings.

Role: present · Part of: worksheet_studio/statistics · Pure

Drawings, sizes and page composition are shared by every Statistics ladder in
statistics_paper. This module owns the working space.
"""

from questionbank import cumulative_plan as plan

from . import statistics_paper


# Working lines for each kind of question.
LINES = {
    "count_below": 2, "strict_limit": 4, "total_after": 2,
    "running_totals": 3, "never_falls": 4, "add_classes": 2,
    "cumulative_row": 2, "first_class": 2, "undo_class": 2,
    "empty_class": 3, "undo_all": 3, "start_point": 3, "upper_limit": 3,
    "draw_graph": 5, "midpoint_slip": 5, "read_total": 3,
    "read_between": 4, "graph_estimate": 5, "read_time": 4,
    "fraction_below": 4, "at_least": 5, "from_to": 6,
    "percent_from_to": 6, "percent_below": 6, "fraction_above": 6,
    "cut_off": 6, "more_above": 5, "quartile_counts": 4,
    "three_quartiles": 5, "graph_iqr": 5, "iqr_meaning": 5,
    "exact_median": 5, "graph_median": 5, "one_quartile": 4,
    "compare_queues": 8, "better_source": 5, "exact_longest": 5,
    "certain_target": 8, "disputed_claim": 7,
}
# The owner's claim needs the table, so the table prints again beside it.
RENDERER = statistics_paper.renderer(plan, LINES, second_page={12: 2})


def source(sheet, style, **options):
    return RENDERER.source(sheet, style, **options)
