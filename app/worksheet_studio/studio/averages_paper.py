"""Averages and range worksheet settings, tables and tower drawings.

Role: present · Part of: worksheet_studio/averages · Pure

Shared stage composition lives in stage_paper. This module owns
Averages-specific diagram sizes, table composition and working space.
"""

from questionbank import averages_plan as plan

from . import averages_scene
from . import stage_paper
from .geometry_typst import render_coordinate


TITLE = "Averages and range"

# ---- Settings (editable) ---------------------------------------------

# Diagram sizes in pt: drawn at the height, unless that is wider than the cap.
SHARED_HEIGHT, SHARED_MAX_WIDTH = 150, 215    # beside a stage's questions
CELL_HEIGHT, CELL_MAX_WIDTH = 100, 200        # inside one question
NARROW_MAX_WIDTH = 125                        # inside one question, beside a shared picture
CARD_HEIGHT, CARD_MAX_WIDTH = 150, 270
KEY_HEIGHT, KEY_MAX_WIDTH = 90, 180

# Working lines by form: explanations and claims need room to write.
WORK_LINES = {
    "observations": 2, "ordering": 3, "describe": 5, "conserve": 4,
    "mode": 2, "median_odd": 4, "median_even": 4, "range": 3,
    "redistribute": 4, "mean": 5, "error": 6,
    "outlier": 5, "choose": 5, "total": 3, "relationship": 3,
    "missing": 4, "change_group": 4, "two_means": 5, "combine": 5,
    "frequency_table": 3, "table_mean": 5, "table_median": 5, "grouped": 5,
    "compare": 5, "reverse": 4, "clues": 7, "enough": 7,
}

TABLE_ROW = 22                       # pt per table row
HEADER_COLUMN = 62                   # pt for a side header such as "Frequency"
TABLE_SHADE = 'rgb("#e7f0e9")'       # header cells, as in Studio's value tables

art = stage_paper.art


def drawing(fig, max_width, max_height):
    if fig["kind"] == "averages_table":
        return table_source(fig, max_width)
    scene = averages_scene.build(fig)
    width = min(max_width, max_height * scene["width"] / scene["height"])
    picture = "#align(center)[%s]" % render_coordinate(scene, width)
    if "table" in fig:
        return table_source(fig["table"], max_width) + "\n#v(6pt)\n" + picture
    return picture


def table_source(fig, width):
    """A frequency or summary table in Studio's shaded-grid style.

    Header cells are shaded; empty cells are left for the student.
    """
    rows = fig["rows"]
    columns = len(rows[0])
    if fig.get("header_column"):
        side = fig.get("header_width", HEADER_COLUMN)
        widths = [side] + [round((width - side) / (columns - 1), 2)] * (columns - 1)
    else:
        widths = [round(width / columns, 2)] * columns
    cells = []
    for r, row in enumerate(rows):
        for c, value in enumerate(row):
            header = ((r == 0 and fig.get("header_row"))
                      or (c == 0 and fig.get("header_column")))
            content = art.prose(value, 10.5, "forest" if header else None) if value else ""
            if header:
                cells.append(art.table_cell(content, widths[c], TABLE_ROW, TABLE_SHADE))
            else:
                cells.append(art.table_cell(content, widths[c], TABLE_ROW))
    return ("/* averages-table */\n#align(center)[#grid(columns:(%s),gutter:0pt,\n%s)]"
            % (",".join("%spt" % w for w in widths), ",\n".join(cells)))


shared_figure = stage_paper.shared_figure


def work_lines(original):
    return RENDERER.work_lines(original)


def practice_cell(q, original, number, cards, narrow=False):
    return RENDERER.practice_cell(q, original, number, cards, narrow)


def key_cell(q, number):
    return RENDERER.key_cell(q, number)


def grid_of(cells, columns, gap):
    return stage_paper.grid_of(cells, columns, gap)


def source(sheet, style, key=False, cards=False, grades=True, stages=None):
    return RENDERER.source(sheet, style, key, cards, grades, stages)


RENDERER = stage_paper.StagePaper(
    plan, TITLE, drawing, WORK_LINES,
    shared_size=(SHARED_MAX_WIDTH, SHARED_HEIGHT),
    cell_size=(CELL_MAX_WIDTH, CELL_HEIGHT),
    card_size=(CARD_MAX_WIDTH, CARD_HEIGHT),
    key_size=(KEY_MAX_WIDTH, KEY_HEIGHT),
    narrow_width=NARROW_MAX_WIDTH,
    steps=stage_paper.teaching_steps,
)