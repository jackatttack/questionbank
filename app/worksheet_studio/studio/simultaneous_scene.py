"""Drawings for simultaneous equations: collections of objects and lines.

Role: present · Part of: worksheet_studio/simultaneous · Pure

Looks chosen by the teacher from the two simultaneous galleries: A1 shapes,
A2 lettered counters, A3 stationery, B2 one outlined extra, C3 matching rows
and D2 columns. A square or notebook is x and a circle or pencil is y. Every
copy of an object is the same size, and size never stands for value.

    collections(figure)   rows of objects with their totals
    columns(figure)       objects above matching columns of algebra
    line_graph(figure)    straight lines on the approved graph axes

Field names are described in questionbank/simultaneous_work.py.
"""

from .geometry_scene import Scene
from .quadratic_graph_scene import QuadraticGraphScene
from .quadratic_plot_scene import MOST_LABELS, step_for


# ---- Settings (editable) ---------------------------------------------

WIDTH = 360                  # every drawing's own coordinates
STEP = 38                    # between neighbouring objects
SIZE = 14                    # half an object's width
ROW = 54                     # between rows
FIRST = 32                   # the first row's height on the page
EQUALS, TOTAL = 262, 306     # the equals sign and the total, under headings
AFTER = 34                   # from the longest row to its equals sign
LETTER, FIGURES = 19, 22     # text sizes
PEACH = "#f4d9c8"
WOOD = "#f3d7ae"

SQUARE_COLUMN, CIRCLE_COLUMN = 90, 178
GRAPH_WIDTH = 292            # inside the axis labels
GRAPH_HEIGHTS = 250, 420     # shortest and tallest
DASH = 0.55, 0.45            # drawn and missing, in squares, along one line


# ---- Objects ---------------------------------------------------------

def outline(scene, name, points, colour, role):
    scene.add(name, "area", "fill", colour=colour,
              commands=[["M", *points[0]]] + [["L", *p] for p in points[1:]] + [["Z"]])
    for i, (a, b) in enumerate(zip(points, points[1:] + points[:1])):
        scene.line("%s_edge_%d" % (name, i), a, b, role)


def notebook(scene, name, x, y):
    scene.add(name, "block", "prime", x=x - 11, y=y - 15, w=22, h=30)
    scene.line(name + "_spine", (x - 6, y - 14), (x - 6, y + 14), "construction")
    scene.line(name + "_line_1", (x - 2, y - 7), (x + 7, y - 7), "construction")
    scene.line(name + "_line_2", (x - 2, y - 3), (x + 5, y - 3), "construction")


def pencil(scene, name, x, y):
    """A pencil leaning to the right, point down."""
    cos, sin = 0.891, 0.454

    def turned(px, py):
        return [round(x + px * cos - py * sin, 2), round(y + px * sin + py * cos, 2)]

    outline(scene, name, [turned(-5, -14), turned(5, -14), turned(5, 9), turned(-5, 9)],
            PEACH, "angle")
    outline(scene, name + "_point", [turned(-5, 9), turned(5, 9), turned(0, 18)],
            WOOD, "angle")
    scene.line(name + "_end", turned(-5, -9), turned(5, -9), "angle")


def thing(scene, name, x, y, kind, look):
    if look == "shop":
        (notebook if kind == "x" else pencil)(scene, name, x, y)
        return
    if kind == "x":
        scene.add(name, "block", "prime", x=x - SIZE, y=y - SIZE, w=2 * SIZE, h=2 * SIZE)
    else:
        scene.add(name, "area", "fill", colour=PEACH, commands=[
            ["M", x - SIZE, y], ["A", SIZE, SIZE, 0, 1, 0, x + SIZE, y],
            ["A", SIZE, SIZE, 0, 1, 0, x - SIZE, y], ["Z"]])
        scene.circle(name + "_ring", (x, y), SIZE, "angle")
    if look == "letter":
        scene.label(name + "_letter", (x, y - 0.5), kind, size=LETTER)


def total(scene, name, y, value, equals=EQUALS):
    middle = equals + TOTAL - EQUALS
    scene.label(name + "_equals", (equals, y), "=", size=FIGURES)
    if value is None:
        scene.add(name + "_blank", "block", "blank", x=middle - 21, y=y - 15, w=42, h=30)
    else:
        scene.label(name + "_total", (middle, y), str(value), size=FIGURES)


def finished(scene, height):
    result = scene.result()
    result["width"], result["height"] = WIDTH, height
    return result


def collections(figure):
    scene = Scene("collections")
    longest = max(len(items) for items, _ in figure["rows"])
    across = (longest - 1) * STEP + AFTER + TOTAL - EQUALS
    start = max(22, (WIDTH - across) / 2)
    equals = start + (longest - 1) * STEP + AFTER
    extra = figure.get("extra")
    for i, (items, value) in enumerate(figure["rows"]):
        y = FIRST + i * ROW
        if extra and extra[0] == i:
            # The extra object goes last, so the shared ones line up.
            x = start + (len(items) - 1) * STEP
            scene.add("extra", "block", "blank", x=x - 20, y=y - 22, w=40, h=45)
        order = arranged(items, extra if extra and extra[0] == i else None)
        for j, kind in enumerate(order):
            thing(scene, "row_%d_%d" % (i, j), start + j * STEP, y, kind, figure["look"])
        total(scene, "row_%d" % i, y, value, equals)
    return finished(scene, FIRST * 2 + ROW * (len(figure["rows"]) - 1))


def arranged(items, extra):
    """The objects in order, with an outlined one moved to the end."""
    if not extra:
        return items
    kind = "x" if items.count("x") > 1 else "y"
    place = items.rindex(kind)
    return items[:place] + items[place + 1:] + kind


def columns(figure):
    """Objects in two columns, then the algebra underneath."""
    scene = Scene("columns")
    for x, text in ((SQUARE_COLUMN, "Notebooks"), (CIRCLE_COLUMN, "Pencils"),
                    (TOTAL, "Total")):
        scene.label("head_" + text, (x, 12), text, size=13)
    y = 46
    for i, (squares, circles, value) in enumerate(figure["rows"]):
        for kind, count, middle in (("x", squares, SQUARE_COLUMN),
                                    ("y", circles, CIRCLE_COLUMN)):
            for j in range(count):
                thing(scene, "%s_%d_%d" % (kind, i, j),
                      middle + (j - (count - 1) / 2) * STEP, y, kind, "shop")
        total(scene, "row_%d" % i, y, "£%s" % value)
        y += 47
    y -= 19
    scene.line("under", (32, y), (330, y), "construction")
    y += 26
    for i, row in enumerate(figure["algebra"]):
        name = "algebra_%d" % i
        if row is None:
            scene.line(name + "_x", (62, y + 10), (118, y + 10), "guide")
            scene.line(name + "_y", (150, y + 10), (206, y + 10), "guide")
            scene.line(name + "_n", (284, y + 10), (328, y + 10), "guide")
            scene.label(name + "_equals", (EQUALS, y), "=", size=FIGURES)
        else:
            a, b, c = row
            scene.label(name + "_x", (SQUARE_COLUMN, y), "%sx" % ("" if a == 1 else a),
                        size=FIGURES)
            scene.label(name + "_y", (CIRCLE_COLUMN, y), "+ %sy" % ("" if b == 1 else b),
                        size=FIGURES)
            total(scene, name, y, c)
        y += 36
    for x in (SQUARE_COLUMN + 46, CIRCLE_COLUMN + 46):
        scene.line("column_%d" % x, (x, 22), (x, y - 16), "grid")
    return finished(scene, y - 12)


# ---- Straight lines on a grid ----------------------------------------

def clip(rule, view):
    """The part of y = mx + c inside the grid, as two points."""
    m, c = rule
    left, right, low, high = view
    ends = [left, right]
    if m:
        crossings = sorted(((low - c) / m, (high - c) / m))
        ends = [max(left, crossings[0]), min(right, crossings[1])]
    return [(x, m * x + c) for x in ends]


def line_graph(figure):
    """The first line is dark green. The second is wider and orange, and when
    they are the same line the first is dashed on top of it."""
    left, right, low, high = view = figure["view"]
    height = GRAPH_WIDTH * (high - low) / (right - left) + 60
    height = min(max(height, GRAPH_HEIGHTS[0]), GRAPH_HEIGHTS[1])
    scene = QuadraticGraphScene(
        "line_graph", (left, right), (low, high), x_step=1, y_step=1,
        x_tick=step_for(right - left, MOST_LABELS), y_tick=step_for(high - low, MOST_LABELS),
        height=round(height))
    lines = sorted(figure["lines"], key=lambda line: line["style"] == "first")
    same = len(lines) == 2 and lines[0]["rule"] == lines[1]["rule"]
    for line in lines:
        a, b = clip(line["rule"], view)
        if line["style"] == "second":
            scene.line("second", scene.at(*a), scene.at(*b), "highlight")
        elif not same:
            scene.line("first", scene.at(*a), scene.at(*b), "boundary")
        else:
            x, i = a[0], 0
            while x < b[0]:
                end = min(x + DASH[0], b[0])
                m, c = line["rule"]
                scene.line("first_%d" % i, scene.at(x, m * x + c),
                           scene.at(end, m * end + c), "boundary")
                x, i = x + sum(DASH), i + 1
    for i, (x, y) in enumerate(figure.get("points", ())):
        scene.mark("point_%d" % i, x, y, False, radius=4.5)
    return scene.result()


DRAWINGS = {"collections": collections, "columns": columns, "line_graph": line_graph}


def build(figure):
    return DRAWINGS[figure["kind"]](figure)