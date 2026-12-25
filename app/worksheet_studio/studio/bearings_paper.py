"""Bearings worksheet settings, calibrated canvases and drawings.

Role: present · Part of: worksheet_studio/bearings · Pure

StagePaper owns composition. Bearings retains physical measurement
dimensions, north lines, scales and specialist drawing behaviour.
"""

from questionbank import bearings_plan as plan

from . import stage_paper
from . import bearings_scene
from .geometry_typst import render_coordinate


TITLE = "Bearings"

# ---- Settings (editable) ---------------------------------------------

# Diagram sizes in pt: drawn at the height, unless that is wider than the cap.
SHARED_HEIGHT, SHARED_MAX_WIDTH = 190, 220    # beside a stage's questions
CELL_HEIGHT, CELL_MAX_WIDTH = 115, 210        # inside one question
MEASURE_HEIGHT, MEASURE_MAX_WIDTH = 160, 235  # big enough for a protractor
CARD_HEIGHT, CARD_MAX_WIDTH = 170, 300
KEY_HEIGHT, KEY_MAX_WIDTH = 95, 170

# Working lines by form: a word or a bearing needs one line.
WORK_LINES = {
    "displacement": 2, "direct_route": 2, "direct_distance": 5,
    "information": 4, "direction_distance": 2, "starting_point": 2,
    "north_line": 2, "clockwise": 2, "three_figure": 2, "error": 6,
    "measure": 2, "reflex": 2, "reverse": 3, "reverse_reason": 4,
    "construct": 1, "scale": 4, "interior": 6, "strategy": 5, "sketch": 3,
    "trig_bearing": 7, "components": 7, "cosine_distance": 8,
    "challenge_bearing": 9,
}
NORTH_CM = 1.5       # north line on a drawing canvas

art = stage_paper.art


def canvas(fig):
    """A drawing space of exact size in cm, so 1 cm on the page is 1 cm."""
    width, height = fig["width_cm"], fig["height_cm"]
    items = []
    for p in fig.get("points", ()):
        x, y = p["x_cm"], p["y_cm"]
        items.append("place(top+left,dx:%.3fcm - 1.6pt,dy:%.3fcm - 1.6pt,"
                     "circle(radius:1.6pt,fill:forest))" % (x, y))
        items.append("place(top+left,dx:%.3fcm - 11pt,dy:%.3fcm + 2pt,"
                     "text(11pt,fill:forest)[%s])" % (x, y, art.text(p["name"])))
        if p.get("north"):
            tip = y - NORTH_CM
            items.append("place(top+left,line(start:(%.3fcm,%.3fcm),"
                         "end:(%.3fcm,%.3fcm),stroke:0.7pt+forest))" % (x, y, x, tip))
            for side in (-1, 1):
                items.append("place(top+left,line(start:(%.3fcm + %.1fpt,%.3fcm + 4pt),"
                             "end:(%.3fcm,%.3fcm),stroke:0.7pt+forest))"
                             % (x, side * 2.5, tip, x, tip))
            items.append("place(top+left,dx:%.3fcm - 3pt,dy:%.3fcm - 12pt,"
                         "text(9pt,fill:forest)[N])" % (x, tip))
    if fig.get("scale_bar"):
        items.append("place(bottom+left,dx:6pt,dy:-6pt,"
                     "line(length:1cm,stroke:0.8pt+forest))")
        items.append("place(bottom+left,dx:6pt,dy:-15pt,text(7.5pt,fill:forest)[1 cm])")
    if fig.get("note"):
        items.append("place(bottom+right,dx:-5pt,dy:-5pt,text(8pt,fill:forest)[%s])"
                     % art.text(fig["note"]))
    return ("#align(center)[#box(width:%.2fcm,height:%.2fcm,stroke:0.5pt+pale,{\n%s\n})]"
            % (width, height, "\n".join(items)))


def drawing(fig, max_width, max_height):
    if fig["kind"] == "bearing_canvas":
        return canvas(fig)
    scene = bearings_scene.build(fig)
    width = min(max_width, max_height * scene["width"] / scene["height"])
    return "#align(center)[%s]" % render_coordinate(scene, width)


RENDERER = stage_paper.StagePaper(
    plan, TITLE, drawing, WORK_LINES,
    shared_size=(SHARED_MAX_WIDTH, SHARED_HEIGHT),
    cell_size=(CELL_MAX_WIDTH, CELL_HEIGHT),
    card_size=(CARD_MAX_WIDTH, CARD_HEIGHT),
    key_size=(KEY_MAX_WIDTH, KEY_HEIGHT),
    measure_size=(MEASURE_MAX_WIDTH, MEASURE_HEIGHT),
    common=(28,),
)


# ---- Existing public interfaces ---------------------------------------

shared_figure = stage_paper.shared_figure
grid_of = stage_paper.grid_of
work_lines = RENDERER.work_lines
practice_cell = RENDERER.practice_cell
key_cell = RENDERER.key_cell


def source(sheet, style, key=False, cards=False, grades=True, stages=None):
    return RENDERER.source(sheet, style, key, cards, grades, stages)