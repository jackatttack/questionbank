"""Quadratics worksheet settings, notation and drawings.

Role: present · Part of: worksheet_studio/quadratics · Pure

Shared stage composition with the Expanding multiplication grid and the
approved quadratic graph. mixed() sets algebra inside a sentence as
mathematics and keeps each expression on one line.
"""

import math
import re

from questionbank import quadratics_connected_plan
from questionbank import quadratics_factorising_plan, quadratics_formula_plan
from questionbank import quadratics_graphs_plan
from questionbank import quadratics_solving_plan, quadratics_square_plan

from . import expanding_print as art
from . import quadratic_connected_scene as connected_scene
from . import quadratic_formula_card as formula_card
from . import quadratic_plot_scene
from . import quadratic_solving_scene
from . import quadratic_square_scene as square_scene
from . import stage_paper
from .geometry_typst import render_coordinate
from .quadratic_graph_scene import QuadraticGraphScene, crossings, evaluate


# ---- Settings (editable) ---------------------------------------------

# Working lines. A full form name wins over its last word.
FACTORISING_LINES = {
    "products": 4, "middle": 4, "constant": 3, "signs": 3, "pairs": 5,
    "explain": 6, "attempt": 7, "fully": 7,
    "positive": 6, "negative_middle": 6, "negative_constant": 6,
    "square": 5, "error": 6, "combined": 4, "monic": 5,
    "leading": 5, "cross": 5, "arrangements": 11, "repair": 9,
    "every_value": 11, "sides": 10, "exhaust": 10,
    "signed": 11, "common_first": 9, "coefficient": 5, "common": 7,
    "algebra.factor_non_monic.positive": 11,
}
SOLVING_LINES = {
    "squares": 3, "explain_square": 5, "square": 4, "isolate": 6,
    "bracket_square": 6, "zero_number": 3, "zero_letters": 4,
    "explain_zero": 5, "zero_linear": 4, "split": 4, "brackets": 7,
    "check": 5, "error": 7, "factorise": 4, "monic": 8, "rearrange": 4,
    "rearranged": 9, "common": 7, "rational_brackets": 9, "non_monic": 12,
    "nonzero_product": 10, "nonzero_error": 12, "two_methods": 12,
    "bracket_root": 8, "hard_rearranged": 13, "form": 4, "context": 10,
    "exhaust": 11,
}
GRAPHS_LINES = {
    "output": 4, "table": 3, "changes": 2, "explain": 6, "plot_first": 3,
    "judge": 4, "plot_table": 0, "complete_plot": 3, "check_graph": 5,
    "intercepts": 3, "turning": 4, "symmetry": 4, "midpoint": 5,
    "root_count": 4, "read_graph": 3, "estimate": 4, "solve_graph": 3,
    "opening": 3, "y_intercept": 5, "x_intercepts": 6, "sketch": 7,
    "turn_algebra": 9, "inequality": 3, "intersections": 5, "find_all": 12,
    "no_solution": 5, "unresolved": 7,
}
FORMULA_LINES = {
    "coefficients": 4, "coefficient_error": 6, "calculator": 4,
    "calculator_error": 6, "substitute": 6, "entry": 6, "branch": 4,
    "explain_branch": 6, "agree": 12, "agree_both": 16, "decimals": 12,
    "decimals_general": 13, "entry_error": 7, "incomplete": 7, "standard": 5,
    "rearranged": 13, "negative": 12, "equivalent": 14, "choose": 12,
    "exact": 13, "exact_error": 8, "discriminant": 6,
    "explain_discriminant": 6, "interpret": 9,
}
SQUARE_LINES = {
    "expand": 5, "expand_error": 5, "middle": 4, "half": 4, "constant": 4,
    "constant_error": 5, "goal": 4, "adjust": 5, "bracket": 4, "monic": 8,
    "monic_error": 8, "multiplier": 4, "scaled": 4, "candidate": 5,
    "adjustment": 6, "verify": 8, "general": 10, "general_error": 8,
    "fraction": 11, "smallest": 4, "smallest_error": 6, "output": 5, "input": 4,
    "explain_minimum": 6, "extreme": 5, "extreme_error": 7, "compare": 6,
    "optimise": 11, "turning": 6, "roots": 6, "axis": 5, "sketch": 3,
    "root_count": 6, "undo": 8, "rewrite": 4, "isolate": 6, "finish": 5,
    "solve": 12, "solve_general": 14, "solve_fraction": 14, "no_solution": 10,
    "unfinished": 10, "find_all": 13, "create": 6, "prove": 12,
}
CONNECTED_LINES = {
    "compare_forms": 8, "read_form": 5, "explore": 13, "choose": 10, "exhaust": 7,
    "exact": 10, "quicker": 8, "form_area": 5, "solve_area": 7, "interpret_area": 7,
    "area": 13, "border_sides": 4, "form_border": 5, "solve_border": 13,
    "interpret_border": 9, "form_triangle": 5, "solve_triangle": 12,
    "interpret_triangle": 7, "triangle": 15, "side_expression": 4,
    "area_expression": 5, "area_square": 8, "greatest": 8, "read_meeting": 3,
    "explain_meeting": 6, "solve_meeting": 9, "coordinates": 7, "intersect": 15,
    "count_meeting": 10, "find_k": 11, "on_circle": 6, "circle_level": 9,
    "circle_line": 13, "explain_circle": 9, "rebuild": 7, "not_unique": 7,
    "rebuild_roots": 11, "rebuild_turn": 11, "claim": 9, "maximum": 11,
    "find_range": 12, "derive_divide": 8, "derive_square": 15,
    "derive_finish": 15, "derive": 30, "both_squared": 15,
    "circle_gradient": 15,
}

GRID_WIDTH = 190
FIGURE_WIDTHS = {"zero_product": 215, "lost_root": 215, "rectangle_area": 165,
                 "shape_choice": 175, "copies": 300, "adjustment": 215,
                 "border": 235, "border_pieces": 215, "right_triangle": 190,
                 "circle_graph": 220}
CORNER_WIDTHS = (215, 180)   # the square, then the grid beside it
ANSWER_BOX = "#box(width:1.2em,height:1.05em,baseline:18%,stroke:0.8pt+rust)"
TABLE_NAME_WIDTH = 34
TABLE_ROW = 23
GRAPH_HEIGHT = 270           # canvas units; the canvas is 360 wide
EXPRESSION_EXTRA = 1.5       # points added when a line is only algebra
LINE_WIDTH = 236             # a longer line of algebra is set smaller to fit


# ---- Algebra inside sentences ------------------------------------------

DECIMAL = r"\d+\.\d+"
UNIT = r"(?:%s|\d+/\d+|\d*[xyk]+²?|\d+²?)" % DECIMAL
COORDINATES = r"\(-?[\d./]+, -?[\d./]+\)"
BRACKETS = r"\d*x?(?:\([^()]*x[^()]*\)²?)+"
NUMBERS = r"(?:\(-?\d+\))+²?"
LETTERS = r"(?:\d*AB|A(?=$|[.,?)]| [=+]| and B| or B)|B|[pq](?!\w))"
SURD = r"\d*sqrt\(\d+(?:/\d+)?\)"
SURD_FRACTION = r"\(-?\d+ ± %s\)/\d+" % SURD
# The word "a" is only a letter of the formula beside = or a list of letters.
COEFFICIENTS = r"(?:4ac|4a²|2a|b²?|c|ax²|a(?= = |, b| goes| is | cannot|\.))"
PART = r"[-±+]?(?:%s)" % "|".join((
    SURD_FRACTION, SURD, COORDINATES, BRACKETS, NUMBERS, LETTERS,
    r"bx(?!\w)", COEFFICIENTS + r"(?!\w)", UNIT))
RUN = re.compile(r"(?<!\w)%s(?: [-+×=≈<>±] %s)*(?!\w)|±" % (PART, PART))


def closing(value, start):
    """The position of the bracket that matches the one at start, or None."""
    depth = 0
    for i in range(start, len(value)):
        depth += {"(": 1, ")": -1}.get(value[i], 0)
        if not depth:
            return i
    return None


def split(value):
    """The first root or bracketed fraction, as (kind, before, parts, after).

    sqrt(...) covers everything in its brackets. (...)/(...) and (...)/2
    are one fraction. Returns None when neither is present.
    """
    for i, letter in enumerate(value):
        if letter != "(":
            continue
        end = closing(value, i)
        if end is None:
            return None
        if value[:i].endswith("sqrt"):
            return "root", value[:i - 4], [value[i + 1:end]], value[end + 1:]
        if value[end + 1:end + 2] != "/":
            continue
        bottom = re.match(r"\d+", value[end + 2:])
        if bottom:
            return ("fraction", value[:i], [value[i + 1:end], bottom.group()],
                    value[end + 2 + bottom.end():])
        last = closing(value, end + 2) if value[end + 2:end + 3] == "(" else None
        if last:
            return ("fraction", value[:i], [value[i + 1:end], value[end + 3:last]],
                    value[last + 1:])
    return None


def convert(value):
    """Typst mathematics, with whole roots and fractions at any depth."""
    found = split(value)
    if not found:
        return convert_flat(value)
    kind, before, parts, after = found
    name = {"root": "sqrt", "fraction": "frac"}[kind]
    middle = "%s(%s)" % (name, ", ".join(convert(p) for p in parts))
    return " ".join([convert_flat(before)] * bool(before.strip()) + [middle]
                    + [convert(after)] * bool(after.strip()))


def typeset(value):
    """An equation. A bracketed fraction is printed at full size."""
    source = convert(value)
    return "$display(%s)$" % source if ")/" in value else "$%s$" % source


def ems(value):
    """A generous width for a line of algebra, as a multiple of its size."""
    found = split(value)
    if found:
        kind, before, parts, after = found
        middle = (0.9 + ems(parts[0]) if kind == "root"
                  else 0.3 + max(ems(p) for p in parts))
        return ems(before) + middle + ems(after)
    signs = len(re.findall(r" [-+×÷=≈<±] ", value)) + value.count("×(")
    return (0.52 * len(re.findall(r"\w", value)) + 1.3 * value.count("□") + 0.4 * len(re.findall(r"[()²]", value))
            + 0.8 * len(re.findall(r"[-+×÷=≈<±]", value)) + 0.45 * signs)


def convert_flat(value):
    """The shared notation, with ±, ≈, □, decimals and a few more letters."""
    output = []
    for piece in re.split(r"([±≈□ABpq]|%s)" % DECIMAL, value):
        if piece in ("±", "≈", "□"):
            output.append({"±": "plus.minus", "≈": "approx", "□": ANSWER_BOX}[piece])
        elif piece in ("A", "B", "p", "q") or re.fullmatch(DECIMAL, piece):
            output.append(piece)
        elif piece.strip():
            output.append(art.convert(piece))
    return " ".join(output)


def is_algebra(value):
    if "□" in value and "x" not in value:
        return False                      # a number sentence to complete
    try:
        convert(value)
    except ValueError:
        return False
    return bool(re.search(r"[0-9xkAB]", value))


def inline(value):
    """A sentence or label with its algebra set as mathematics."""
    value = str(value)
    if is_algebra(value):
        return typeset(value)
    output, cursor = [], 0
    for match in RUN.finditer(value):
        if re.fullmatch(r"[0-9]+", match.group()):
            continue                      # ordinary numbers stay as text
        output.append(art.text(value[cursor:match.start()]))
        output.append("#box[%s]" % typeset(match.group()))
        cursor = match.end()
    output.append(art.text(value[cursor:]))
    return "".join(output)


def mixed(value, size=11, colour=None):
    """A line at one size. A line that is only algebra is slightly larger."""
    if is_algebra(str(value)):
        size = min(size + EXPRESSION_EXTRA, round(LINE_WIDTH / ems(str(value)), 1))
    options = "%spt" % size + (",fill:" + colour if colour else "")
    return "#text(%s)[%s]" % (options, inline(value))


# ---- Drawings ----------------------------------------------------------

def tick_step(span, most):
    """The smallest tidy step that needs no more than this many ticks."""
    return next(step for step in (1, 2, 5, 10, 20, 50, 100)
                if span / step <= most)


def graph_scene(coefficients):
    """The whole turning point, both x-intercepts and the y-intercept."""
    a, b, c = coefficients
    roots = crossings(coefficients, 0)
    turn = evaluate(coefficients, -b / (2 * a))

    left = min(math.floor(min(roots + [0])) - 1, -1)
    right = max(math.ceil(max(roots + [0])) + 1, 1)
    low, high = min(turn, 0), max(c, 1)
    step = tick_step(high - low, 9)
    bottom = (math.floor(low / step) - 1) * step
    top = (math.ceil(high / step) + 1) * step

    scene = QuadraticGraphScene(
        "quadratic_graph", (left, right), (bottom, top),
        x_step=1, y_step=step,
        x_tick=tick_step(right - left, 11), y_tick=step,
        height=GRAPH_HEIGHT)
    scene.curve("curve", coefficients)
    for i, root in enumerate(roots):
        scene.mark("root_%d" % i, root, 0)
    return scene.result()


def value_table(values, width):
    """An x and y table. None prints an empty box for the student."""
    xs, ys, focus = values["x"], values["y"], values.get("focus", ())
    cell = round((width - TABLE_NAME_WIDTH) / len(xs), 2)

    def box(value, across, fill=None):
        content = "" if value is None else art.maths(value, 10.5)
        return art.table_cell(content, across, TABLE_ROW, fill)

    cells = []
    for name, row in (("x", xs), ("y", ys)):
        cells.append(box(name, TABLE_NAME_WIDTH, 'rgb("#dcebe1")'))
        for i, value in enumerate(row):
            shade = ('rgb("#e7f0e9")' if name == "x" else
                     'rgb("#f7dfcf")' if i in focus else None)
            cells.append(box(value, cell, shade))
    grid = "#grid(columns:(%s),gutter:0pt,\n%s)" % (
        ",".join(["%spt" % TABLE_NAME_WIDTH] + ["%spt" % cell] * len(xs)),
        ",\n".join(cells))
    if "changes" not in values:
        return grid

    # Each change sits under the line between its two outputs.
    changes = ["[]"] + [
        box(None if step is None else "+%s" % step, cell - 6, 'rgb("#fffdf7")')
        for step in values["changes"]] + ["[]"]
    start = TABLE_NAME_WIDTH + cell / 2 + 3
    return grid + "\n#v(5pt)\n#grid(columns:(%.2fpt,%s,1fr),column-gutter:%s,\n%s)" % (
        start, ",".join(["%.2fpt" % (cell - 6)] * len(values["changes"])),
        "(0pt,%s)" % ",".join(["6pt"] * len(values["changes"])), ",\n".join(changes))


def graph_task(fig, width):
    """A value table, a graph, or the table above its graph."""
    parts = []
    if "table" in fig:
        parts.append("#block(width:%spt)[%s]" % (width, value_table(fig["table"], width)))
    if "plot" in fig:
        parts.append(render_coordinate(
            quadratic_plot_scene.build(fig["plot"]), width, typeset=inline))
    return "\n#v(9pt)\n".join(parts)


def drawing(fig, max_width, max_height):
    if fig["kind"] == "expansion_grid":
        source = art.multiplication_grid(fig, min(GRID_WIDTH, max_width))
    elif fig["kind"] == "quadratic_graph":
        source = render_coordinate(graph_scene(fig["coefficients"]), max_width)
    elif fig["kind"] == "graph_task":
        source = graph_task(fig, max_width)
    elif fig["kind"] in formula_card.CARDS:
        source = formula_card.CARDS[fig["kind"]](fig, max_width, typeset)
    elif fig["kind"] in connected_scene.CARDS:
        source = connected_scene.CARDS[fig["kind"]](fig, max_width, typeset)
    elif fig["kind"] == "missing_corner":
        source = "#grid(columns:(%spt,%spt),column-gutter:24pt,align:horizon,\n" \
                 "[%s],\n[%s])" % (*CORNER_WIDTHS, render_coordinate(
                     square_scene.build(fig), CORNER_WIDTHS[0], typeset=inline),
                     square_scene.corner_grid(fig))
    else:
        scene = (quadratic_plot_scene.shape_choice()
                 if fig["kind"] == "shape_choice"
                 else square_scene.build(fig)
                 if fig["kind"] in square_scene.DRAWINGS
                 else connected_scene.build(fig)
                 if fig["kind"] in connected_scene.DRAWINGS
                 else quadratic_solving_scene.build(fig))
        width = min(max_width, FIGURE_WIDTHS[fig["kind"]])
        source = render_coordinate(scene, width, typeset=inline)
    return "#align(center)[%s]" % source


# ---- Worksheet ---------------------------------------------------------

def source(sheet, style, **options):
    if sheet["ladder"] not in RENDERERS:
        raise ValueError("Expected a Quadratics ladder")
    return RENDERERS[sheet["ladder"]].source(sheet, style, **options)


def renderer(plan, title, lines, shared=(215, 150), cell=(215, 100),
             **settings):
    """The family's page settings, with one ladder's plan and spacing."""
    return stage_paper.StagePaper(
        plan, title, drawing, lines,
        shared_size=shared,
        shared_columns=1,
        cell_size=cell,
        card_size=(240, 150),
        key_size=(220, 165),
        steps=stage_paper.teaching_steps,
        prose=mixed,
        key_figure_space=(13, 10),
        key_row_gap=20,
        **settings,
    )


RENDERERS = {
    quadratics_factorising_plan.KEY: renderer(
        quadratics_factorising_plan, "Factorising quadratics", FACTORISING_LINES),
    quadratics_solving_plan.KEY: renderer(
        quadratics_solving_plan, "Solving quadratic equations", SOLVING_LINES),
    quadratics_graphs_plan.KEY: renderer(
        quadratics_graphs_plan, "Quadratic graphs", GRAPHS_LINES,
        shared=(285, 380), cell=(240, 200)),
    quadratics_formula_plan.KEY: renderer(
        quadratics_formula_plan, "The quadratic formula", FORMULA_LINES),
    quadratics_square_plan.KEY: renderer(
        quadratics_square_plan, "Completing the square", SQUARE_LINES,
        cell=(240, 200)),
    quadratics_connected_plan.KEY: renderer(
        quadratics_connected_plan, "Connected quadratics", CONNECTED_LINES,
        cell=(240, 200), once={14: ("Is this true?",
                                     quadratics_connected_plan.JUDGE)}),
}
