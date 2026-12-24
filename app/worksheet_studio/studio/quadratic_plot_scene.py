"""Quadratic graph drawings for the worksheets.

Role: present · Part of: worksheet_studio/quadratics · Pure

Turns the plot half of a public "graph_task" figure into the approved
quadratic graph (quadratic_graph_scene). It draws exactly what the
figure lists and works out nothing that a question might be asking for.
Field names are described in questionbank/quadratics_graphs.py.
"""

from .geometry_scene import Scene
from .quadratic_graph_scene import QuadraticGraphScene


# ---- Settings (editable) ---------------------------------------------

HEIGHT = 300                 # canvas units; the canvas is 360 wide
SKETCH_HEIGHT = 285
MOST_LINES = 21              # horizontal grid lines before the step grows
MOST_LABELS = 11             # numbers along one axis
NOTE_SIZE = 15
STEPS = (1, 2, 5, 10, 20, 50)

# Where a note sits beside its point: (across, down, text anchor).
PLACES = {
    "below": (0, 18, "middle"), "above": (0, -17, "middle"),
    "below_left": (-10, 17, "middle"), "below_right": (10, 17, "middle"),
    "above_left": (-10, -15, "middle"), "above_right": (10, -15, "middle"),
    "left_low": (-9, 10, "end"), "left_high": (-9, -10, "end"),
    "right_low": (9, 10, "start"), "right_high": (9, -10, "start"),
}


def step_for(span, most):
    return next(step for step in STEPS if span / step <= most)


def tick_for(span, step):
    """Numbers always fall on a grid line."""
    return next(step * n for n in (1, 2, 5, 10) if span / (step * n) <= MOST_LABELS)


def build(plot):
    left, right, low, high = plot["view"]
    sketch = plot.get("sketch", False)
    y_step = step_for(high - low, MOST_LINES)
    scene = QuadraticGraphScene(
        "quadratic_plot", (left, right), (low, high),
        x_step=0.5 if plot.get("fine") else 1, y_step=y_step,
        x_tick=step_for(right - left, MOST_LABELS),
        y_tick=tick_for(high - low, y_step),
        sketch=sketch,
        height=plot.get("height", SKETCH_HEIGHT if sketch else HEIGHT))

    for i, level in enumerate(plot.get("levels", ())):
        scene.horizontal("level_%d" % i, level)
    for i, (x, y) in enumerate(plot.get("drops", ())):
        scene.guide("drop_%d" % i, (x, y), (x, 0))
    for i, (x, y) in enumerate(plot.get("across", ())):
        scene.guide("across_%d" % i, (x, y), (0, y))
    if "axis" in plot:
        scene.symmetry(plot["axis"])
        if sketch:
            x, _ = scene.at(plot["axis"], 0)
            scene.label("axis_name", (x, scene.bottom + 16),
                        "x = %s" % plot["axis"], size=NOTE_SIZE)

    for i, (gradient, start) in enumerate(plot.get("lines", ())):
        scene.straight("line_%d" % i, gradient, start, "boundary")
    for i, line in enumerate(plot.get("curves", ())):
        scene.curve("curve_%d" % i, line["rule"], domain=line.get("domain"))
    joined = plot.get("segments", ())
    for i, (first, last) in enumerate(zip(joined, joined[1:])):
        scene.line("segment_%d" % i, scene.at(*first), scene.at(*last), "highlight")

    for i, (x, y) in enumerate(plot.get("points", ())):
        scene.mark("point_%d" % i, x, y, False)
    for i, item in enumerate(plot.get("notes", ())):
        across, down, anchor = PLACES[item["place"]]
        scene.note("note_%d" % i, *item["at"], item["text"], dx=across, dy=down,
                   anchor=anchor, size=NOTE_SIZE)
    return scene.result()


# ---- The two shapes to choose from -----------------------------------

def shape_choice():
    """A opens upwards, B opens downwards. No axes and no scale."""
    scene = Scene("shape_choice")
    for name, middle, way in (("A", 95, 1), ("B", 265, -1)):
        previous = None
        for i in range(41):
            t = -1 + i / 20
            point = (middle + 55 * t, 62 + way * (38 - 76 * t * t))
            if previous:
                scene.line("%s_%d" % (name, i), previous, point, "highlight")
            previous = point
        scene.label(name, (middle, 122), name, size=20)
    result = scene.result()
    result["width"], result["height"] = 360, 138
    return result
