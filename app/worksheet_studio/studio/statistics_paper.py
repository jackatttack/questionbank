"""Shared page settings and drawing sizes for the Statistics ladders.

Role: present · Part of: worksheet_studio/statistics · Pure

renderer(plan, lines) gives one ladder its StagePaper. Drawings that a stage
shares run across the page, wide enough to measure and draw on. A figure's
"with" facts are printed only when a question stands alone.
"""

import re

from . import stage_paper, statistics_scene
from .geometry_typst import render_coordinate
from .number_notation import CELL_BOX, prose, table_source


# ---- Settings (editable) ---------------------------------------------

ACROSS = 470                 # a drawing over a stage, about 166 mm
ACROSS_TALL = 262            # its height for a chart, about 92 mm
IN_CELL, IN_CELL_TALL = 236, 176
IN_KEY, IN_KEY_TALL = 226, 150
CARD, CARD_TALL = 262, 190
PANEL_WIDE, PANEL_TALL, PANEL_GAP = 190, 158, 14   # small charts in a row
TABLE_MOST = 420
TABLE_TEXT = 10.5            # smaller only when a word would not fit
LETTER = 0.52                # width of a bold letter, for a size of 1
NARROW_BOX = CELL_BOX.replace("44pt", "28pt")

INSIDE, ABOVE_ALL, KEY = (1, 1), (2, 1), (3, 1)    # places a drawing is printed


# ---- Words and tallies -----------------------------------------------

def tally(count):
    """Fives with a stroke through them, then the rest."""
    bars = ["#strike(offset:-0.28em,extent:2pt,stroke:0.9pt)[||||]"] * (
        count // 5)
    if count % 5:
        bars.append("|" * (count % 5))
    return "#h(5pt)".join(bars)


def cell(text, size):
    marks = re.fullmatch(r"tally (\d+)", text)
    return tally(int(marks.group(1))) if marks else prose(text, size)


def panel(lines):
    """A shared fact, such as a headline, in a pale panel."""
    return ('#align(center)[#box(fill:rgb("#eef4ec"),inset:(x:16pt,y:9pt),'
            "radius:4pt)[%s]]" % "#linebreak()".join(prose(line, 12)
                                                     for line in lines))


def longest(text):
    """Letters that stay on one line. A class such as 4 ≤ t < 8 never breaks."""
    if "≤" in text:
        return len(text.replace(" ", "")) + 1
    return max((len(w) for w in text.split()), default=0)


def table_text(rows, across):
    """The largest text that keeps every word inside its column."""
    count = len(rows[0])
    first = {2: 1, 3: 1.08}.get(count, 1.9)      # as in table_source
    sizes = [TABLE_TEXT]
    for row in rows:
        for c, text in enumerate(row):
            room = across * (first if c == 0 else 1) / (first + count - 1)
            word = longest(text)
            if word and not text.startswith("tally"):
                sizes.append((room - 2) / (LETTER * word))
    return min(sizes)


# ---- Drawings --------------------------------------------------------

def panel_size(count, width, large=False):
    """Side by side across a page, or one under another in a column."""
    if width < 300:
        return 1, width, PANEL_TALL * (1 if large else 0.8)
    return count, min((width - PANEL_GAP * (count - 1)) / count,
                      width if large else PANEL_WIDE), PANEL_TALL * (
                          1.25 if large else 1)


def small_charts(charts, width, size, large=False):
    columns, wide, tall = panel_size(len(charts), width, large)
    size = min(size, 9.5)
    drawn = []
    for chart in charts:
        scene = statistics_scene.build(chart, wide, tall, size)
        drawn.append('[#text(%.1fpt,weight:"bold",fill:forest)[%s]\n#v(1pt)%s]'
                     % (size + 1, prose(chart["title"], size + 1),
                        render_coordinate(scene, scene["width"])))
    return ("#align(center)[#grid(columns:(%.1fpt,)*%d,column-gutter:%dpt,"
            "row-gutter:9pt,%s)]" % (wide, columns, PANEL_GAP,
                                     ",".join(drawn)))


def one(fig, width, tall, size):
    study = fig["study"]
    if study == "given":
        return panel(fig["lines"])
    if study == "table":
        rows = fig["rows"]
        across = min(width, TABLE_MOST, 62 + 72 * len(rows[0]))
        narrow = len(rows[0]) > 3 and across < 280
        size = min(TABLE_TEXT, table_text(rows, across))
        setter = cell if size == TABLE_TEXT else (
            lambda text, _: "#text(%.1fpt)[%s]" % (size, cell(text, size)))
        return "#align(center)[%s]" % table_source(
            rows, across, setter, NARROW_BOX if narrow else CELL_BOX)
    if study == "panels":
        return small_charts(fig["charts"], width, size, fig.get("large"))
    scene = statistics_scene.build(fig, width, fig.get("tall", tall), size)
    return "#align(center)[%s]" % render_coordinate(scene, scene["width"])


def drawing(fig, max_width, max_height):
    where = max_width, max_height
    alone = where not in (INSIDE, ABOVE_ALL, KEY)
    width, tall, size = {
        ABOVE_ALL: (ACROSS, ACROSS_TALL, 11),
        INSIDE: (IN_CELL, IN_CELL_TALL, 9),
        KEY: (IN_KEY, IN_KEY_TALL, 8.5)}.get(
            where, (min(max_width, CARD), CARD_TALL, 9))
    parts = list(fig.get("with", ())) if alone else []
    parts += fig["parts"] if fig["study"] == "set" else [fig]
    return "#v(8pt)".join(one(part, width, tall, size) + "\n"
                          for part in parts)


def size_in_question(fig, cards):
    return (CARD, 300) if cards else INSIDE


def renderer(plan, lines, **settings):
    return stage_paper.StagePaper(
        plan, plan.TOPIC, drawing, lines,
        shared_size=INSIDE,
        cell_size=INSIDE,
        card_size=(CARD, 300),
        key_size=KEY,
        above_size=ABOVE_ALL,
        figure_size=size_in_question,
        steps=stage_paper.teaching_steps,
        prose=prose,
        key_figure_space=(8, 5),
        key_row_gap=18,
        **settings,
    )
