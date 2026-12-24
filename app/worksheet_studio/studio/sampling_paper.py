"""Sampling and conclusions worksheet settings.

Role: present · Part of: worksheet_studio/statistics · Pure

Drawings, sizes and page composition are shared by every Statistics ladder in
statistics_paper. This module owns the working space. Reasons in words need
several lines.
"""

from questionbank import sampling_plan as plan

from . import statistics_paper


# Working lines for each kind of question.
LINES = {
    "population": 3, "sample_size": 2, "one_observation": 3, "census": 3,
    "choose_method": 5, "sample_drawback": 4, "choose_across": 4,
    "easy_to_reach": 4, "missed_group": 4, "bigger_same": 6,
    "better_way": 6, "first_valid": 2, "outside_list": 3,
    "repeat_number": 3, "select_members": 3, "number_list": 5,
    "use_generator": 8, "repeats": 7, "first_names": 8, "step_size": 4,
    "first_three": 4, "last_item": 5, "pattern_risk": 6,
    "sampling_fraction": 4, "allocation": 11, "within_sections": 6,
    "equal_numbers": 6, "leading_question": 5, "fair_question": 7,
    "overlapping_boxes": 5, "better_boxes": 7, "sample_percent": 4,
    "scale_up": 5, "scale_rest": 4, "must_be_exact": 5, "scale_two": 5,
    "sample_gap": 4, "vary_or_bias": 5, "more_reliable": 5,
    "response_rate": 5, "too_high": 6, "two_percents": 5,
    "better_sample": 5, "certain_majority": 5, "assess_prediction": 11,
    "still_differs": 6, "no_reply_fraction": 6, "least_greatest": 8,
    "check_missing": 8,
}
RENDERER = statistics_paper.renderer(plan, LINES)


def source(sheet, style, **options):
    return RENDERER.source(sheet, style, **options)
