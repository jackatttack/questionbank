"""Find the drawing for a story that has its own movement.

Role: contracts · Part of: worksheet_studio/motion · Pure

Add a new family here and nowhere else. registry.py says which are approved.
"""
from . import (angle_board, average_board, bar_board, chance_board, chart_board, circle_board,
               counters_board,
               curve_board, expanding_board,
               factor_board,
               formula_board, fraction_board,
               index_board, inequality_board, line_board, linear_board, money_board, perimeter_board, prime_board, proportion_board, pythagoras_board,
               quadratic_board, race_board, rate_board, ratio_board, square_board, sequence_board, shape_board, simplify_board, similar_board,
               simultaneous_board, standard_board, starters_board, surd_board, transform_board, trig_board, vector_board)

FAMILIES = (linear_board, expanding_board, factor_board, simplify_board, ratio_board,
            shape_board, formula_board, inequality_board, simultaneous_board,
            proportion_board, quadratic_board, fraction_board, index_board, surd_board,
            sequence_board, counters_board, transform_board, line_board,
            circle_board, angle_board, bar_board, money_board, rate_board,
            curve_board, square_board, trig_board, vector_board,
            average_board, race_board, chart_board, chance_board, pythagoras_board,
            similar_board, standard_board, perimeter_board, prime_board,
            starters_board)
STORIES = {key: drawing for family in FAMILIES for key, drawing in family.STORIES.items()}


def story(hand, key, example):
    if example != STORIES[key].example:
        raise ValueError("Review the changed example for "+key)
    return STORIES[key].make(hand)
