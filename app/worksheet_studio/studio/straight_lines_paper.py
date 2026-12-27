"""Straight lines practice, key and preview cards.

Role: present · Part of: worksheet_studio/straight_lines · Pure

Renders equations, coordinates, fractions and algebraic variables in native
Typst mathematics (matching linear_paper.py's New Computer Modern Math style),
coordinate grids via CoordinateScene + vector SVG with native Typst labels,
and value tables via substitution_paper.value_table.
"""

from fractions import Fraction as F
import json
import re

from questionbank import equation_moves, ladders, progression
from questionbank import straight_lines_plan as plan
from questionbank import straight_lines_v2
from questionbank.shorter_ladders import STRAIGHT_LINES

from . import coordinate_plot
from . import coordinate_scene
from . import expanding_print as art
from . import geometry_typst
from . import substitution_paper
from . import teaching_margin


TITLE = "Straight lines"
GRID_WIDTH = 204
# edition -> plan (stage instructions)
PLANS = {(plan.KEY, 1): plan, (plan.KEY, 2): straight_lines_v2}
PLANS.update({(part.KEY, part.VERSION): part for part in STRAIGHT_LINES})


# ---- Mathematical notation (Linear-paper standard) --------------------

_SUBS = {
    "m_AB": 'm_("AB")',
    "m_BC": 'm_("BC")',
    "m_perp": 'm_("perp")',
    "xA": "x_A",
    "xB": "x_B",
    "xM": "x_M",
    "x1": "x_1",
    "x2": "x_2",
    "y1": "y_1",
    "y2": "y_2",
    "m1": "m_1",
    "m2": "m_2",
}

_MATH_EXPR = (
    r"(?:"
    r"x²\s*\+\s*y²"
    r"|-?\([^()]+\)(?:\s*/\s*(?:\([^()]+\)|\d+))?(?:[xy])?"
    r"|-?\d*(?:/\d+)?(?:[abckm][xy]|m_(?:AB|BC|perp)|m[12]|[xy][12ABM]|rise|run|[abckmxy])[²³⁴]?"
    r"|-?\d+(?:/\d+)?"
    r")"
    r"(?:\s*(?:[+\-/]|x)\s*(?:"
    r"\([^()]+\)(?:[xy])?"
    r"|\d*(?:/\d+)?(?:[abckm][xy]|m_(?:AB|BC|perp)|m[12]|[xy][12ABM]|rise|run|[abckmxy])[²³⁴]?"
    r"|[+\-]?\d+(?:/\d+)?"
    r"))*"
)

_INLINE_RE = re.compile(
    r"("
    + _MATH_EXPR + r"\s*(?:=|<=|>=|<|>)\s*" + _MATH_EXPR
    + r"(?:\s*=\s*" + _MATH_EXPR + r")*"
    + r"|(?:(?<![A-Za-z])[A-Z])?\(\s*-?(?:\d+(?:/\d+)?|[xy])\s*,\s*-?(?:\d+(?:/\d+)?|[xy])\s*\)"
    + r"|\s*->\s*"
    + r"|(?<![A-Za-z0-9/])\(?-?(?:\d+|k)/\d+\)?(?![A-Za-z0-9/])"
    + r"|(?<![A-Za-z0-9])-\d+(?![A-Za-z0-9/])"
    + r"|(?<![A-Za-z])[xy](?=-(?:axis|value|intercept|coord|term))"
    + r"|(?<![A-Za-z])[xymck](?![A-Za-z0-9_])"
    + r")"
)

_PURE_MATH_RE = re.compile(
    r"^(?:"
    + _MATH_EXPR + r"\s*(?:=|<=|>=|<|>)\s*" + _MATH_EXPR
    + r"(?:\s*=\s*" + _MATH_EXPR + r")*"
    + r"|(?:[A-Z])?\(\s*-?(?:\d+(?:/\d+)?|[xy])\s*,\s*-?(?:\d+(?:/\d+)?|[xy])\s*\)"
    + r"|-?\d+(?:/\d+)?"
    + r")$"
)


def notation(source):
    """Translate straight-line notation into crisp Typst mathematics."""
    s = str(source).strip().replace("−", "-")
    if not s:
        return ""

    s = re.sub(r"(?<![A-Za-z])([abckm])([xy])(?![A-Za-z])", r"\1 \2", s)
    s = s.replace("²", "^2").replace("³", "^3").replace("⁴", "^4")

    s = re.sub(
        r"\((-?)(\d+)/(\d+)\)\s*([xy])",
        lambda m: "%sfrac(%s, %s) %s" % (m.group(1), m.group(2), m.group(3), m.group(4)),
        s,
    )
    s = re.sub(
        r"\(([^()]+)\)\s*/\s*\(([^()]+)\)",
        lambda m: "frac(%s, %s)" % (m.group(1).strip(), m.group(2).strip()),
        s,
    )
    s = re.sub(
        r"\(([^()]+)\)\s*/\s*(\d+|[a-zA-Z])(?![a-zA-Z0-9])",
        lambda m: "frac(%s, %s)" % (m.group(1).strip(), m.group(2)),
        s,
    )
    s = re.sub(r"\brise\s*/\s*run\b", 'frac("rise", "run")', s)
    s = re.sub(r"\brun\s*/\s*rise\b", 'frac("run", "rise")', s)
    s = re.sub(
        r"\(\s*(-?)(\d+)\s*/\s*(\d+)\s*\)",
        lambda m: "(%sfrac(%s, %s))" % (m.group(1), m.group(2), m.group(3)),
        s,
    )
    s = re.sub(
        r"(?<![A-Za-z0-9])(-?)(\d+|k)\s*/\s*(\d+)(?![A-Za-z0-9])",
        lambda m: "%sfrac(%s, %s)" % (m.group(1), m.group(2), m.group(3)),
        s,
    )
    s = re.sub(r'(?<!")\b(rise|run)\b(?!")', r'"\1"', s)
    # " x " is a times sign only between numbers or brackets (3 x 4);
    # "m x" from mx above is a product of letters, so it stays as is.
    s = re.sub(r"(?<=\d)\s+x\s+(?=[\d(])", " times ", s)

    for key, replacement in _SUBS.items():
        s = re.sub(r"\b" + re.escape(key) + r"\b", replacement, s)

    s = re.sub(r"\s+", " ", s).strip()
    return "$" + s + "$"


def is_math(value):
    return bool(_PURE_MATH_RE.fullmatch(str(value).strip()))


def maths(value, size=14, colour=None):
    options = "%spt" % size + (",fill:" + colour if colour else "")
    return "#text(%s)[%s]" % (options, notation(value))


def prose(value, size=11.5, colour=None):
    """Typeset prose with embedded equations, fractions, points and variables as Typst maths."""
    value = str(value)
    if not value:
        return ""
    parts = []
    cursor = 0
    for match in _INLINE_RE.finditer(value):
        if match.start() > cursor:
            parts.append(art.text(value[cursor:match.start()]))
        token = match.group(1)
        if token.strip() == "->":
            parts.append(" $arrow.r$ ")
        else:
            parts.append(notation(token))
        cursor = match.end()
    if cursor < len(value):
        parts.append(art.text(value[cursor:]))
    options = "%spt" % size + (",fill:" + colour if colour else "")
    return "#text(%s)[%s]" % (options, "".join(parts))


def line(value, size=12, math_size=14, colour=None):
    if is_math(value):
        return maths(value, math_size, colour)
    return prose(value, size, colour)


# ---- Figures ----------------------------------------------------------

def _grid_label(value):
    return geometry_typst.coordinate_label(value)


def _coordinate_scene(fig):
    name = fig["scene"]
    if name == "plot":
        return coordinate_plot.plot(fig)
    if name == "sketches":
        return coordinate_plot.sketches(fig)
    if name == "four_quadrants" and "points" in fig:
        scene = coordinate_scene.CoordinateScene("lines_four_quadrants")
        for label, x, y in fig["points"]:
            dx = 12 if x >= 0 else -14
            dy = -12 if y >= 0 else 14
            scene.plot_point(
                "pt_" + str(label), x, y, str(label),
                coordinate_scene.RUST, dx, dy,
            )
        return scene.result()
    if name == "axis_points" and "a" in fig and "b" in fig:
        a, b = fig["a"], fig["b"]
        scene = coordinate_scene.CoordinateScene("lines_axis_points")
        pts = (
            ("P", a, 0, 0, -14),
            ("Q", 0, a, 14, 0),
            ("R", -b, 0, 0, -14),
            ("S", 0, -b, 14, 0),
        )
        for label, x, y, dx, dy in pts:
            colour = coordinate_scene.GREEN if x == 0 else coordinate_scene.RUST
            scene.plot_point("pt_" + label, x, y, label, colour, dx, dy)
        return scene.result()
    if name == "horiz_vert" and "yc" in fig and "xc" in fig:
        scene = coordinate_scene.CoordinateScene("lines_horiz_vert")
        scene.plot_line("line_y", 0, fig["yc"], "highlight")
        scene.plot_vertical("line_x", fig["xc"], "boundary")
        return scene.result()
    if name == "parallel_lines" and "m" in fig:
        scene = coordinate_scene.CoordinateScene("lines_parallel")
        m = F(fig["m"])
        scene.plot_line("line_a", m, F(fig["c1"]), "highlight")
        scene.plot_line("line_b", m, F(fig["c2"]), "boundary")
        return scene.result()
    if name == "y_intercept" and "c" in fig:
        scene = coordinate_scene.CoordinateScene("lines_y_intercept")
        m = F(fig.get("m", "1/2"))
        c = F(fig["c"])
        scene.plot_line("line_int", m, c, "highlight")
        scene.plot_point("c_pt", 0, c, None, coordinate_scene.RUST)
        return scene.result()
    if name == "gradient_triangle":
        scene = coordinate_scene.CoordinateScene("lines_gradient_triangle")
        m = F(fig["m"])
        c = F(fig["c"])
        x1, y1 = fig["x1"], fig["y1"]
        x2, y2 = fig["x2"], fig["y2"]
        scene.plot_line("line_grad", m, c, "highlight")
        scene.gradient_triangle(
            "tri", x1, y1, x2, y2,
            fig.get("run_label"), fig.get("rise_label"),
        )
        scene.plot_point("p1", x1, y1, None, coordinate_scene.GREEN)
        scene.plot_point("p2", x2, y2, None, coordinate_scene.GREEN)
        return scene.result()
    if name == "line" and "m" in fig:
        scene = coordinate_scene.CoordinateScene("lines_single")
        scene.plot_line("line_main", F(fig["m"]), F(fig["c"]), "highlight")
        for idx, pt in enumerate(fig.get("points", ())):
            scene.plot_point("pt_%d" % idx, pt[0], pt[1], None, coordinate_scene.GREEN)
        return scene.result()
    if name == "two_lines" and "m1" in fig:
        scene = coordinate_scene.CoordinateScene("lines_two")
        scene.plot_line("line_a", F(fig["m1"]), F(fig["c1"]), "highlight")
        scene.plot_line("line_b", F(fig["m2"]), F(fig["c2"]), "boundary")
        return scene.result()
    return coordinate_scene.layout(name, explain=False)


def render_coordinate(scene, width=GRID_WIDTH):
    return geometry_typst.render_coordinate(scene, width)


# ---- Cropped grids (v2 plot scenes) ------------------------------------

CROP_MARGIN = 1       # squares kept beyond the outermost marked point
CROP_MIN_SPAN = 5     # a cropped grid is at least this many squares across
CROP_SCALE = 1.3      # cropped squares drawn this much bigger than full-grid squares


def _marked(fig):
    """x and y values of everything a plot scene marks, plus the origin
    so both axes stay on the drawing."""
    xs, ys = [0], [0]
    for p in fig.get("points", ()):
        xs.append(p["x"])
        ys.append(p["y"])
    for t in list(fig.get("triangles", ())) + list(fig.get("segments", ())):
        xs.extend((t["x1"], t["x2"]))
        ys.extend((t["y1"], t["y2"]))
    for r in fig.get("right_angles", ()):
        xs.append(r["x"])
        ys.append(r["y"])
    for x, y in fig.get("shaded", ()):
        xs.append(x)
        ys.append(y)
    for v in fig.get("verticals", ()):
        xs.append(v["x"])
    return xs, ys


def _widen(lo, hi, span, limits):
    """Grow [lo, hi] to span squares without leaving limits."""
    lo, hi = max(lo, limits[0]), min(hi, limits[1])
    while hi - lo < span and (lo > limits[0] or hi < limits[1]):
        if hi < limits[1]:
            hi += 1
        if hi - lo < span and lo > limits[0]:
            lo -= 1
    return [lo, hi]


def cropped(fig):
    """A plot scene cut to the squares around what it marks, kept square.

    Blank grids, grids showing only a line (the student picks the corners)
    and grids with named lines keep their full range."""
    if fig.get("scene") != "plot":
        return fig
    if not (fig.get("points") or fig.get("triangles") or fig.get("segments")):
        return fig
    if any(spec.get("label") for spec in fig.get("lines", ())):
        return fig
    xs, ys = _marked(fig)
    x_lo, x_hi = min(xs) - CROP_MARGIN, max(xs) + CROP_MARGIN
    y_lo, y_hi = min(ys) - CROP_MARGIN, max(ys) + CROP_MARGIN
    span = max(x_hi - x_lo, y_hi - y_lo, CROP_MIN_SPAN)
    out = dict(fig)
    out["x_range"] = _widen(x_lo, x_hi, span, fig["x_range"])
    out["y_range"] = _widen(y_lo, y_hi, span, fig["y_range"])
    return out


def grid_width(fig, full_width=GRID_WIDTH):
    """Paper width that keeps one square the size it is on a full -5..5 grid
    drawn full_width wide, so a cropped grid is smaller, not zoomed in."""
    full = coordinate_scene.CoordinateScene("probe", (-5, 5), (-5, 5))
    crop = coordinate_scene.CoordinateScene(
        "probe", tuple(fig["x_range"]), tuple(fig["y_range"]))
    unit_full = full.at(1, 0)[0] - full.at(0, 0)[0]
    unit_crop = crop.at(1, 0)[0] - crop.at(0, 0)[0]
    paper_unit = float(full_width) * unit_full / full.result()["width"]
    return paper_unit * crop.result()["width"] / unit_crop


def shown_grid(fig, full_width=GRID_WIDTH):
    """Typst for a coordinate figure, cropped where that helps."""
    shown = cropped(fig)
    if shown is fig:
        width = full_width
    else:
        width = min(full_width, grid_width(shown, full_width) * CROP_SCALE)
    return render_coordinate(_coordinate_scene(shown), width)


def value_table_filled(fig, width=220):
    """A value table with its y row printed; each ? is a gap to fill."""
    inputs, outputs = fig["inputs"], fig["outputs"]
    first = 34
    other = round((width - first) / len(inputs), 2)
    shade = 'rgb("#e7f0e9")'

    def entry(value):
        if value == "?":
            return '#text(12pt,fill:rust,weight:"bold")[?]'
        return substitution_paper.maths(value, 12, "forest")

    cells = [art.table_cell(substitution_paper.maths(fig["variable"], 12, "forest"),
                            first, 26, shade)]
    cells += [art.table_cell(entry(v), other, 26, shade) for v in inputs]
    cells.append(art.table_cell(substitution_paper.maths("y", 12, "forest"),
                                first, 30, shade))
    cells += [art.table_cell(entry(v), other, 30) for v in outputs]
    columns = ",".join(["%spt" % first] + ["%spt" % other] * len(inputs))
    return "#grid(columns:(%s),gutter:0pt,\n%s)" % (columns, ",\n".join(cells))


def render_figure(fig):
    kind = fig["kind"]
    if kind == "coordinate_grid":
        return shown_grid(fig)
    if kind == "value_table" and "outputs" in fig:
        return value_table_filled(fig)
    if kind == "value_table":
        return substitution_paper.value_table(fig, width=220)
    raise ValueError("Unsupported straight lines figure: " + str(kind))


# ---- Pages ------------------------------------------------------------

def _stage_has_grid(group):
    return any(
        q.get("figure", {}).get("kind") == "coordinate_grid"
        for q in group["questions"]
    )


def shared_line(questions):
    """A prompt line every question in a stage repeats, or None.

    v2 prints it once under the stage instruction instead of four times."""
    if len(questions) < 2:
        return None
    for value in questions[0]["prompt"]:
        if all(value in q["prompt"] for q in questions[1:]):
            return value
    return None


def page_groups(groups, key=False, cards=False):
    count = len(groups)
    if cards:
        return [(i,) for i in range(1, count + 1)]
    if key:
        # Three text-only stages share a key page; a stage with worked
        # diagrams takes a page of its own.
        pages, run = [], []
        for i in range(1, count + 1):
            drawn = any("explanation_figure" in q for q in groups[i - 1]["questions"])
            if drawn:
                if run:
                    pages.append(tuple(run))
                    run = []
                pages.append((i,))
                continue
            run.append(i)
            if len(run) == 3:
                pages.append(tuple(run))
                run = []
        if run:
            pages.append(tuple(run))
        return pages
    pages = []
    i = 1
    while i <= count:
        if _stage_has_grid(groups[i - 1]):
            pages.append((i,))
            i += 1
        elif i + 1 <= count and not _stage_has_grid(groups[i]):
            pages.append((i, i + 1))
            i += 2
        else:
            pages.append((i,))
            i += 1
    return pages


def _boundary_banner(label, count_text, heading):
    return "\n".join([
        "#block(width:100%,above:0pt,below:10pt,"
        "inset:(top:6pt,bottom:4pt),stroke:(top:1.5pt+rust))[",
        '#text(9pt,fill:rust,weight:"bold")[%s#h(1fr)%s]'
        % (art.text(label), art.text(count_text)),
        "#v(3pt)",
        '#text(14pt,fill:forest,weight:"bold")[%s]' % art.text(heading),
        "]",
    ])


def practice_cell(q, number, hint, cards, skip=None):
    has_grid = q.get("figure", {}).get("kind") == "coordinate_grid"
    text_size = 11.5 if cards else (10.5 if has_grid else 11.5)
    math_size = 14.5 if cards else 13.5
    parts = [
        "[#block(width:100%,breakable:false)[",
        '#text(11pt,fill:rust,weight:"bold")[Q%d]' % number,
        "#v(5pt)",
    ]
    prompt = [value for value in q["prompt"] if value != skip]
    for i, value in enumerate(prompt):
        if i:
            parts.append("#v(4pt)")
        parts.append(line(value, text_size, math_size))
    if "figure" in q:
        parts.extend([
            "#v(7pt)",
            "#align(center)[%s]" % render_figure(q["figure"]),
        ])
    if not cards:
        lines = min(hint["working_lines"], 2) if has_grid else hint["working_lines"]
        parts.extend(["#v(7pt)", "#work(%d)" % lines])
    parts.append("]]")
    return "\n".join(parts)


def key_cell(q, number):
    parts = [
        "[#block(width:100%,breakable:false)[",
        '#text(10pt,fill:rust,weight:"bold")[Q%d]' % number,
        "#v(4pt)",
        line(q["result"], 11.5, 13.5, "forest"),
    ]
    worked = q.get("explanation_figure")
    if worked and worked.get("kind") == "coordinate_grid":
        parts.extend([
            "#v(5pt)",
            "#align(center)[%s]" % shown_grid(worked, 176),
        ])
    for step in q.get("steps", ()):
        parts.extend(["#v(2.5pt)", line(equation_moves.reworded(step), 9.5, 11)])
    parts.append("]]")
    return "\n".join(parts)


def source(sheet, style, key=False, cards=False, grades=True, stages=None):
    selected = PLANS.get((sheet["ladder"], sheet["version"]))
    if selected is None:
        raise ValueError("Expected a Straight lines ladder")
    title = getattr(selected, "TITLE", TITLE)
    if key and cards:
        raise ValueError("Choose answers or preview cards")

    visible = sheet if key else ladders.student(sheet)
    groups = visible["sections"]
    banners = (not key and not cards
               and (sheet["ladder"], sheet["version"]) in progression.PUBLISHED)
    boundary = progression.transition(sheet) if banners else None
    challenge = progression.challenge(sheet) if banners else None
    estimates = (teaching_margin.estimates(sheet)
                 if grades and not cards and not key else None)

    # v2 flows stage after stage, each heading held to its first row of
    # questions; v1 keeps its fixed pages so saved sets print as before.
    flow = selected is not plan and not cards
    if flow:
        pages = [tuple(range(1, len(groups) + 1))]
    else:
        pages = page_groups(groups, key, cards)
    if stages:
        first, last = stages
        if not 1 <= first <= last <= len(groups):
            raise ValueError("Stage range outside the ladder")
        pages = [tuple(s for s in page if first <= s <= last)
                 for page in pages]
        pages = [page for page in pages if page]

    parts = [style, substitution_paper.page_style(cards, title)]

    for index, page in enumerate(pages):
        if index:
            parts.append("#pagebreak()")
        if not cards:
            parts.append(substitution_paper.heading(
                sheet["seed"], key, grades, title))

        for position, stage in enumerate(page):
            group = groups[stage - 1]
            originals = sheet["sections"][stage - 1]["questions"]
            has_grid = _stage_has_grid(group)
            shared = shared_line(group["questions"]) if flow and not key else None

            if position:
                parts.append("#v(18pt)")

            head = []
            if boundary and stage - 1 == boundary["foundation_stages"]:
                head.append(_boundary_banner(
                    "FOUNDATION COMPLETE",
                    "Q1–%d" % boundary["foundation_questions"],
                    "Higher extension",
                ))
            if challenge and stage - 1 == challenge["index"]:
                head.append(_boundary_banner(
                    "HIGHER COMPLETE",
                    "Q%d" % challenge["questions"],
                    "Optional challenge",
                ))

            if not cards:
                estimate = estimates[stage - 1] if estimates else None
                head.extend([
                    teaching_margin.marker(stage, estimate)
                    + '#text(15pt,fill:forest,weight:"bold")[%s]'
                    % art.text(group["title"]),
                    "#v(6pt)",
                    "#line(length:100%,stroke:0.6pt+pale)",
                    "#v(8pt)",
                ])
                if not key:
                    instruction = selected.instruction(stage)
                    head.append(prose(instruction, 11))
                    if shared and str(shared).strip() != str(instruction).strip():
                        head.extend(["#v(5pt)", prose(shared, 11)])
                    head.append("#v(12pt)" if has_grid else "#v(14pt)")

            cells = []
            for i, q in enumerate(group["questions"]):
                number = (stage - 1) * 4 + i + 1
                if key:
                    cells.append(key_cell(q, number))
                else:
                    cells.append(practice_cell(
                        q, number, originals[i]["layout"], cards, shared))

            columns = 1 if cards else 2
            gap = 15 if cards else 12 if key else 16 if has_grid else 22

            def grid_of(chunk):
                return ("#grid(columns:%d,column-gutter:20pt,row-gutter:%dpt,\n%s)"
                        % (columns, gap, ",\n".join(chunk)))

            if flow:
                first_row, rest = cells[:columns], cells[columns:]
                parts.append("#block(breakable:false)[\n%s\n%s\n]"
                             % ("\n".join(head), grid_of(first_row)))
                if rest:
                    parts.extend(["#v(%dpt)" % gap, grid_of(rest)])
            else:
                parts.extend(head)
                parts.append(grid_of(cells))

    return "\n".join(parts)