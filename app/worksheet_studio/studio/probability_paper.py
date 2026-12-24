"""Probability worksheet settings, notation and drawing sizes.

Role: present · Part of: worksheet_studio/probability · Pure

Shared stage composition lives in stage_paper. A line that is only a
probability, such as P(blue) = 5/10, is set as display mathematics. A □ in
it prints as an empty box for the student to fill in.
"""

import re

from questionbank import probability_plan as plan

from . import probability_scene, stage_paper
from .averages_paper import table_source
from .geometry_typst import render_coordinate


# ---- Settings (editable) ---------------------------------------------

LINES = {
    "possible": 3, "possible_error": 6, "successful": 3,
    "successful_meaning": 5, "fraction_boxes": 0, "fraction": 4,
    "fraction_error": 7, "extreme": 5, "scale_word": 2, "scale_mark": 0,
    "extreme_event": 4, "scale_error": 5, "convert_square": 3, "convert": 4,
    "convert_error": 6, "meaning_square": 2, "meaning_part": 6,
    "meaning_rest": 6, "meaning_error": 7,
    "total_one": 5, "missing": 5, "total_error": 5, "complement": 4,
    "complement_error": 6, "share_equal": 6, "share_twice": 8,
    "share_algebra": 8, "easier_event": 8,
    "find_part": 6, "find_rest": 8, "whole_number": 7, "find_total": 8,
    "total_too_small": 9, "left_total": 9, "change_count": 5, "change_add": 6,
    "change_share": 8, "compare_bags": 8,
    "expect": 5, "expect_why": 4, "expect_each": 0, "expect_error": 7,
    "expect_trials": 7, "expect_profit": 10,
    "observed_expect": 4, "relative": 4, "relative_error": 7, "judge_coin": 7,
    "predict": 7, "compare_predictions": 10, "predict_error": 7,
    "compare_evidence": 7, "try_it": 7, "best_estimate": 7,
    "pool": 7, "pool_error": 9, "settle": 6, "memory": 7,
    "biased": 7, "too_few": 7, "conditions": 7, "design_test": 9,
    "known": 5, "meanings": 9,
    "review_table": 10, "review_predict": 8, "review_difference": 10,
    "design_bag": 9,
}
# Widest a drawing is printed inside one question, in points.
WIDTHS = {"counters": 175, "dice": 215, "coins": 185, "spinner": 104,
          "scale": 225, "square": 108, "strip": 220, "bars": 215,
          "samples": 215, "dots": 215}
KEY_WIDTHS = dict(WIDTHS, counters=130, coins=150, scale=190, square=84,
                  dice=190, strip=190, bars=190, dots=175)
CELL_TABLE = 232             # a table inside a question
ABOVE_TABLE = 400

BOX = "#box(width:26pt,height:20pt,stroke:0.9pt+rust,radius:2pt)"

art = stage_paper.art


# ---- Notation --------------------------------------------------------

EVENT = re.compile(r"P\(([^()]+)\)")
RATIO = re.compile(r"(□|\d+)/(□|\d+)")


def fraction(match):
    top, bottom = ("#box[%s]" % BOX if part == "□" else part
                   for part in match.groups())
    return "$display(frac(%s, %s))$" % (top, bottom)


def inline_fraction(match):
    return "$frac(%s, %s)$" % match.groups()


def pieces(value, change):
    output, cursor = [], 0
    for match in RATIO.finditer(value):
        output.append(art.text(value[cursor:match.start()]))
        output.append("#box(baseline:35%%)[%s]" % change(match)
                      if change is fraction else change(match))
        cursor = match.end()
    output.append(art.text(value[cursor:]))
    return "".join(output)


def prose(value, size=11, colour=None):
    value = str(value).replace(" - ", " − ")
    alone = EVENT.match(value) and RATIO.search(value)
    options = "%spt" % (size + 1 if alone else size)
    if colour:
        options += ",fill:" + colour
    return "#text(%s)[%s]" % (
        options, pieces(value, fraction if alone else inline_fraction))


# ---- Drawings --------------------------------------------------------

def drawing(fig, max_width, max_height):
    if fig["kind"] == "averages_table":
        return "#v(4pt)" + table_source(fig, min(max_width, ABOVE_TABLE))
    scene = probability_scene.build(fig)
    width = min(max_width, max_height * scene["width"] / scene["height"])
    return "#align(center)[%s]" % render_coordinate(scene, width)


def for_key(fig, max_width, max_height):
    """An answer has its own, smaller, size for each kind of drawing."""
    if (max_width, max_height) == KEY:
        max_width = KEY_WIDTHS[fig["study"]]
    return drawing(fig, max_width, max_height)


def size_in_question(fig, cards):
    if fig["kind"] == "averages_table":
        return CELL_TABLE, 150
    return (250, 190) if cards else (WIDTHS[fig["study"]], 150)


KEY = (189, 131)             # asks for_key to choose the size

RENDERER = stage_paper.StagePaper(
    plan, plan.TOPIC, for_key, LINES,
    shared_size=(200, 130),
    cell_size=(200, 130),
    card_size=(250, 190),
    key_size=KEY,
    above_size=(400, 90),
    figure_size=size_in_question,
    steps=stage_paper.teaching_steps,
    prose=prose,
    key_figure_space=(8, 5),
    key_row_gap=20,
)


def source(sheet, style, **options):
    return RENDERER.source(sheet, style, **options)
