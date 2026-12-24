"""Factors, multiples and primes worksheet settings and drawings.

Role: present · Part of: worksheet_studio/factors · Pure

Uses shared stage composition with independent Factors settings.
Trees, Venn diagrams and prime-power towers use factors_scene.
"""

from questionbank import factors_plan

from . import stage_paper
from . import factors_scene
from .geometry_typst import render_coordinate


TITLE = "Factors, multiples and primes"

# ---- Settings (editable) ---------------------------------------------

# Working lines by form: explanations, long listing and trees need room.
WORK_LINES = {
    "pairs": 3, "list": 4, "error": 6, "multiples": 3, "identify": 2,
    "divisibility": 5, "recognise": 3, "definition": 4, "explain": 4,
    "counterexample": 4, "test": 5, "common": 4, "listing": 7,
    "tree": 8, "product": 5, "index_form": 3, "recover": 3, "venn": 6,
    "given_factors": 5, "two": 7,
    "equal_groups": 5, "timetable": 5, "reconstruct": 6, "square_multiplier": 6,
    "cube_multiplier": 6, "tiling": 5, "packs": 5, "square_divisor": 5,
    "cube_divisor": 5, "missing_power": 6,
}


def drawing(fig, max_width, max_height):
    scene = factors_scene.build(fig)
    if fig["kind"] in ("factor_venn", "factor_towers"):
        width = max_width          # room to write in, and readable chips
    else:
        width = min(max_width, max_height * scene["width"] / scene["height"])
    return "#align(center)[%s]" % render_coordinate(scene, width)


def source(sheet, style, **options):
    return RENDERER.source(sheet, style, **options)


RENDERER = stage_paper.StagePaper(
    factors_plan, TITLE, drawing, WORK_LINES,
    shared_size=(215, 150),
    cell_size=(200, 100),
    card_size=(270, 150),
    key_size=(180, 90),
    narrow_width=125,
    steps=stage_paper.teaching_steps,
)