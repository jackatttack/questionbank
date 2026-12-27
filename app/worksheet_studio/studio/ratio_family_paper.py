"""Pages for the three newer Ratio ladders.

Role: present · Part of: worksheet_studio/ratio · Pure

Stage composition lives in stage_paper, the drawings in ratio_print and the
wording in worksheet_notation. ratio_paper prints the older single ladder.
"""

import re

from questionbank import proportion_moves, ratio_family, ratio_moves

from . import ratio_print, stage_paper, worksheet_notation


# ---- Settings (editable) ---------------------------------------------

TITLES = {
    "ratio.sharing": "Ratio and sharing",
    "proportion.full": "Proportion and rates",
    "ratio.problems": "Ratio problems",
}

# Working lines. A question that needs a written reason has the most room.
USUAL = 6
LINES = {
    # Ratio and sharing
    "counters": 2, "order": 2, "three_part": 5, "part_whole": 3,
    "part_part": 3, "from_fraction": 4, "description": 3,
    "equivalent_groups": 5, "missing_value": 3, "error": 7, "integers": 4,
    "highest_factor": 4, "units": 5, "decimals": 5, "fractions": 6,
    "unit_form": 4, "compare": 8, "equivalent_check": 6, "total_drawn": 4,
    "total": 6, "other_share": 6, "total_from_share": 7, "difference": 8,
    "combined": 8, "fractional_pile": 6, "pile_k": 7, "shares": 6,
    "combine_equal": 6, "combine_scale": 8, "add_known": 8,
    # Proportion and rates
    "ratio_table": 3, "direct": 6, "find_one": 6, "fractional_multiplier": 6,
    "recipe": 8, "limiting": 10, "exchange": 5, "best_buy": 9, "offer": 10,
    "unit_conversion": 5, "map_scale": 7, "not_proportional": 8,
    "unit_price": 6, "speed": 6, "speed_units": 7, "density": 6,
    "pressure": 6, "rate_of_work": 6, "inverse": 7, "direct_graph": 5,
    "layered": 9, "together": 11, "two_units": 8, "graph_shape": 5,
    "direct_equation": 9, "inverse_equation": 9, "direct_power": 10,
    "inverse_power": 10, "back_to_x": 11, "scaled_change": 8,
    # Ratio problems
    "from_totals": 9, "hidden_groups": 12, "whole_people": 13,
    "scaled_letters": 12, "original_from_change": 12, "invariant_part": 10,
    "invariant_total": 11, "transfer_amount": 12, "successive": 13,
    "mixtures": 13, "fraction_form": 5, "in_terms_of": 6, "linear_parts": 9,
    "construct": 8, "evaluate_fraction": 9, "hidden_ratio": 9,
    "nonlinear": 9, "all_solutions": 11, "proof": 11, "surd_common": 5,
    "surd_simplify": 8, "surd_unit_form": 11,
}
CARD = (262, 230)
CELL = (215, 175)
KEY = (190, 130)


# ---- Wording ---------------------------------------------------------

def prose(value, size=11.5):
    """The worksheet wording, with 3 : 4 kept on one line."""
    return worksheet_notation.ratio_line(
        re.sub(r"(?<=\w) : (?=[\w?])", "\u00a0:\u00a0", value), size)


# ---- Drawings --------------------------------------------------------

def drawing(figure, max_width, max_height):
    """A question's figure, or the plain drawing used in its answer."""
    shape = figure.get("drawing", figure)
    scene = ratio_print.layout(shape)
    width = min(max_width, max_height * scene["width"] / scene["height"])
    return "#align(center)[%s]" % ratio_print.render(shape, width)


# These two say their algebra as moves. Only what is printed changes.
STEPS = {"ratio.problems": ratio_moves.steps,
         "proportion.full": proportion_moves.steps}

RENDERERS = {
    ladder.KEY: stage_paper.StagePaper(
        ladder, TITLES[ladder.KEY], drawing, LINES,
        shared_size=CELL, cell_size=CELL, card_size=CARD, key_size=KEY,
        default_lines=USUAL, steps=STEPS.get(ladder.KEY, stage_paper.teaching_steps),
        prose=prose, key_figure_space=(6, 4),
        key_row_gap=16)
    for ladder in ratio_family.LADDERS
}


def source(sheet, style, **options):
    return RENDERERS[sheet["ladder"]].source(sheet, style, **options)
