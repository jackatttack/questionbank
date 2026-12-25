"""Standard form worksheet settings, notation and drawing sizes.

Role: present · Part of: worksheet_studio/standard_form · Pure

Shared stage composition lives in stage_paper, and the notation for powers,
long numbers (A2) and calculator displays in number_notation.
"""

import re

from questionbank import standard_form_plan as plan
from questionbank.shorter_ladders import STANDARD_FORM

from . import stage_paper, standard_form_scene
from .geometry_typst import render_coordinate
from .number_notation import SIGNS, convert, prose, runs, table_source


# ---- Settings (editable) ---------------------------------------------

# Working lines for each kind of question. A pair (stage, position) wins.
LINES = {
    "write_big": 4, "copy_big": 5, "compare_tiny": 4, "count_zeros": 5,
    "shift_up": 2, "shift_down": 2, "shift_missing": 2, "digit_value": 3,
    "digit_times": 4, "shift_rule": 6, "power_value": 2, "power_pattern": 0,
    "power_shift": 3, "power_missing": 3, "power_error": 6, "is_standard": 3,
    "large": 3, "small": 3, "ordinary_large": 4, "ordinary_small": 3,
    "internal_zeros": 3, "mistake": 5, "negative": 4, "same_product": 2,
    "missing_power": 4, "missing_coefficient": 4, "normalise": 4,
    "value_and_form": 6, "compare": 3, "order": 7, "times_as_large": 4,
    "compare_claim": 7, "add": 7, "subtract": 7, "multiply": 6, "divide": 6,
    "renormalise": 7, "group": 3, "light": 6, "calculator": 5,
    "check_working": 6, "collect": 3, "match_powers": 6, "display": 3,
    "round": 3, "round_finished": 5, "early_rounding": 7,
    "travel_time": 6, "distance": 7, "claim": 9, "units": 6, "count_fit": 8,
    "scale_model": 7, "population": 6, "density_compare": 7,
    "density_total": 8, "area": 7, "volume": 7, "estimate": 7, "rate": 8,
    "percentage": 7, "mixed": 9, "missing_index": 7, "equation": 9,
    "root_length": 9, "bound": 4, "interval": 6, "bound_perimeter": 8,
    "bound_area": 8, "bound_claim": 9, "bound_ratio": 8,
}
# Widest and tallest each drawing is printed, in points.
SIZES = {"places": (236, 90), "count": (225, 90), "powers": (300, 215),
         "scale": (118, 260), "products": (230, 170), "orbits": (225, 70)}
ABOVE = {"places": (350, 190), "powers": (330, 262)}
KEY_SIZES = {"places": (225, 150), "count": (200, 90), "powers": (205, 180),
             "products": (205, 150), "orbits": (215, 60)}
COUNT_SCALE = 0.62           # a counted digit, against its drawing
CARD_WIDTH = 262
TABLE = 400                  # the widest a table is printed

art = stage_paper.art


# ---- Drawings --------------------------------------------------------

def label(text):
    """A label on a drawing, with powers as mathematics."""
    if list(runs(text)) == [(0, len(text))]:
        return "$%s$" % convert(text)
    if text in ("=", "×"):
        return "$%s$" % SIGNS.get(text, text)
    signed = re.fullmatch(r"([×÷]) (\d+)", text)
    if signed:
        return "$%s %s$" % (SIGNS[signed.group(1)], signed.group(2))
    return art.text(text)


# Names for the places a drawing is printed, passed as its size.
INSIDE, ABOVE_ALL, IN_KEY = (1, 1), (2, 1), (3, 1)


def drawing(fig, max_width, max_height):
    where = max_width, max_height
    if fig["study"] == "table":
        wide = {INSIDE: 226, ABOVE_ALL: TABLE, IN_KEY: 220}.get(
            where, max_width)
        return "#v(3pt)" + table_source(fig["rows"], min(wide, TABLE))
    sizes = {INSIDE: SIZES, ABOVE_ALL: ABOVE, IN_KEY: KEY_SIZES}.get(where)
    scene = standard_form_scene.build(fig)
    if sizes:
        max_width, max_height = sizes.get(fig["study"], SIZES[fig["study"]])
        if fig["study"] == "count":      # the same size of digit every time
            max_width = min(max_width, scene["width"] * COUNT_SCALE)
    width = min(max_width, max_height * scene["width"] / scene["height"])
    return "#align(center)[%s]" % render_coordinate(scene, width, label)


def size_in_question(fig, cards):
    return (CARD_WIDTH, 300) if cards else INSIDE


class FirstVersion:
    """The plan of v1, for sheets that were saved with all 76 stages."""

    KEY = plan.KEY

    @staticmethod
    def instruction(stage):
        return plan.AUTHORED[stage - 1][2]


SETTINGS = dict(
    shared_size=SIZES["scale"],
    cell_size=INSIDE,
    card_size=(CARD_WIDTH, 300),
    key_size=IN_KEY,
    above_size=ABOVE_ALL,
    figure_size=size_in_question,
    steps=stage_paper.teaching_steps,
    prose=prose,
    key_figure_space=(8, 5),
    key_row_gap=18,
)
RENDERER = stage_paper.StagePaper(plan, plan.TOPIC, drawing, LINES,
                                  **SETTINGS)
FIRST = stage_paper.StagePaper(FirstVersion, plan.TOPIC, drawing, LINES,
                               **SETTINGS)

RENDERERS = {part.KEY: stage_paper.StagePaper(
    part, part.TITLE, drawing, LINES, **SETTINGS) for part in STANDARD_FORM}


def source(sheet, style, **options):
    first = sheet["ladder"] == plan.KEY and sheet.get("version") == 1
    renderer = FIRST if first else RENDERERS.get(sheet["ladder"], RENDERER)
    return renderer.source(sheet, style, **options)
