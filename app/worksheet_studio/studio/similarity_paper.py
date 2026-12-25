"""Similarity worksheet settings and drawing sizes.

Role: present · Part of: worksheet_studio/similarity · Pure

Stage composition is shared, in stage_paper. Triangles inside a picture come
from composite_scene, tables and numbers from number_notation, and everything
else from similarity_scene. Two stages ask for a prediction first, so their
first question has a page to itself and the later ones cannot give it away.
"""

import re

from questionbank import similarity_plan as plan
from questionbank.shorter_ladders import SIMILARITY

from . import composite_scene, similarity_scene, stage_paper
from . import number_notation
from .geometry_typst import coordinate_label, render_coordinate


# ---- Settings (editable) ---------------------------------------------

# Working lines for each kind of question.
LINES = {
    "pick_copy": 4, "one_side_only": 8, "turned_copy": 3, "make_copy": 5,
    "congruent_copy": 4, "wrong_side": 8, "added_length": 8,
    "repair_length": 9, "same_angle": 3, "test_angles": 10,
    "test_rectangles": 10, "test_sides": 11, "test_rhombus": 10,
    "scale_factor": 8, "scale_back": 5, "scale_up": 8, "scale_down": 9,
    "check_back": 5, "compare_lengths": 5, "percent_smaller": 9,
    "matching_side": 8, "perimeter": 9, "perimeter_why": 9, "common_unit": 4,
    "map_scale": 8, "real_length": 9, "model_length": 9,
    "matching_letters": 4, "matching_angle": 4, "missing_angles": 8,
    "shared_angle": 4, "similar_why": 11, "whole_side": 4, "small_side": 9,
    "leftover_side": 8, "triangle_side": 9, "shadow_why": 10,
    "shadow_length": 10, "shadow_limit": 9, "side_equation": 14,
    "count_tiles": 5, "area_check": 9, "area_predict": 9, "area_rule": 10,
    "compare_areas": 5, "area_scale": 10, "area_extra": 5, "area_percent": 10,
    "length_from_area": 9, "area_remaining": 8, "area_parts": 10,
    "part_of_side": 9, "area_from_total": 5, "area_difference": 14,
    "compare_faces": 9, "volume_predict": 24, "count_cubes": 5,
    "hidden_cubes": 10, "volume_rule": 10, "compare_volumes": 8, "volume_scale": 10,
    "surface_scale": 10, "mass_scale": 10, "hollow": 9, "mass_change": 10,
    "volume_one_way": 9, "paint": 9, "length_from_volume": 9, "full_loads": 9,
    "volume_left": 8, "surface_to_volume": 12, "percent_from_mass": 13,
    "cone_removed": 11, "cone_left": 8, "cone_half": 13, "mass_limit": 12,
    "capacity_per_area": 13, "square_units": 4, "convert_area": 8,
    "cube_predict": 24, "cube_count": 5, "cubic_metre": 8, "litres_cube": 10,
    "litres_metre": 8, "convert_capacity": 9, "convert_volume": 8,
    "tank_litres": 12, "square_side": 10, "plan_area": 12,
}
PREDICT_FIRST = (26, 34)     # stages whose first question has its own page

ABOVE = (440, 178)           # one drawing for the whole stage
CELL = (232, 150)            # a drawing inside one question
KEY = (228, 132)
CARD = (262, 190)
TALL = {"cone": 210}         # studies that need more height above a stage
TABLE_ABOVE = 420
TABLE_IN_CELL = 226
SMALL_BOX = "#box(width:28pt,height:15pt,stroke:0.9pt+rust,radius:2pt)"
TRIANGLES = {"ABOVE": (300, 178), "CELL": (232, 165), "KEY": (200, 130)}
LARGEST = 1.0                # keeps the text of every triangle one size
PAIR_WIDTH = 440             # two triangles side by side


# ---- Notation --------------------------------------------------------

LETTER = re.compile(r"(?<![A-Za-z])k([²³]?)(?![A-Za-z])")
POWERS = {"": "", "²": "^2", "³": "^3"}


def prose(value, size=11, colour=None):
    """Number notation, with the scale factor k set as a letter."""
    value = str(value)
    options = "%spt%s" % (size, ",fill:" + colour if colour else "")
    output, cursor = [], 0
    for match in LETTER.finditer(value):
        if match.start() > cursor:
            output.append(number_notation.prose(
                value[cursor:match.start()], size, colour))
        output.append("#text(%s)[$k%s$]" % (options, POWERS[match.group(1)]))
        cursor = match.end()
    if not output:
        return number_notation.prose(value, size, colour)
    if cursor < len(value):
        output.append(number_notation.prose(value[cursor:], size, colour))
    return "".join(output)


def label(text):
    """A label such as x cm, with its letter set as mathematics."""
    if text in ("x cm", "x", "y"):
        return "$%s$%s" % (text[0], " cm" if " " in text else "")
    return coordinate_label(text)


# ---- Drawings --------------------------------------------------------

def plane(fig, width, height):
    """Named points, with any other givens listed beside or below them."""
    natural = composite_scene.raw_scene(fig["shape"])["width"]
    shape = composite_scene.fitted(fig["shape"], min(width, natural * LARGEST),
                                   height)
    source = render_coordinate(shape["scene"], shape["width"], label)
    if not fig["givens"]:
        return source
    lines = " \\\n".join("#text(11pt,fill:forest)[%s]" % prose(line, 11)
                         for line in fig["givens"])
    listed = "[#set par(leading:9pt)\n%s]" % lines
    if width > CELL[0]:
        return ("#grid(columns:(auto,auto),column-gutter:22pt,align:horizon,"
                "[%s],%s)" % (source, listed))
    return "#stack(dir:ttb,spacing:7pt,[%s],align(center)%s)" % (source, listed)


def drawing(fig, max_width, max_height):
    where = max_width, max_height
    if fig["study"] == "table":
        columns = len(fig["rows"][0])
        size = TABLE_ABOVE if where == ABOVE else min(max_width, TABLE_IN_CELL
                                                      + 26 * (columns - 3))
        narrow = size / columns < 80
        return "#align(center)[%s]" % number_notation.table_source(
            fig["rows"], size, prose, SMALL_BOX if narrow
            else number_notation.CELL_BOX)
    if fig["study"] == "plane":
        letters = len(fig["shape"]["names"])
        if where == ABOVE:
            max_width = PAIR_WIDTH if letters == 6 else TRIANGLES["ABOVE"][0]
        elif where in (CELL, KEY):
            max_width, max_height = TRIANGLES["CELL" if where == CELL
                                              else "KEY"]
        return "#align(center)[%s]" % plane(fig, max_width, max_height)
    if where == ABOVE:
        max_height = TALL.get(fig["study"], max_height)
    scene = similarity_scene.build(fig, max_width, max_height)
    return "#align(center)[%s]" % render_coordinate(scene, scene["width"],
                                                    label)


SETTINGS = dict(
    shared_size=CELL,
    cell_size=CELL,
    card_size=CARD,
    key_size=KEY,
    above_size=ABOVE,
    steps=stage_paper.teaching_steps,
    prose=prose,
    key_figure_space=(8, 5),
    key_row_gap=18,
)


def predictions(part):
    """PREDICT_FIRST, as the stages of one part."""
    return tuple(stage for stage in range(1, len(part.STAGES) + 1)
                 if part.place(stage) in PREDICT_FIRST)


RENDERER = stage_paper.StagePaper(
    plan, plan.TOPIC, drawing, LINES, predict_first=PREDICT_FIRST, **SETTINGS)
RENDERERS = {part.KEY: stage_paper.StagePaper(
    part, part.TITLE, drawing, LINES, predict_first=predictions(part),
    **SETTINGS) for part in SIMILARITY}


def source(sheet, style, **options):
    renderer = RENDERERS.get(sheet["ladder"], RENDERER)
    return renderer.source(sheet, style, **options)
