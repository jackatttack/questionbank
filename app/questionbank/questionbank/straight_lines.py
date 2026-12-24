"""Straight lines: 26-stage teaching ladder (v1).

Role: generate · Part of: questionbank/straight_lines · Pure

Foundation: Stages 1-18 (Q1-Q72)
Higher:     Stages 19-25 (Q73-Q100)
Challenge:  Stage 26 (Q101-Q104)

Every builder accepts rng: None returns the authored Set A exactly;
a Random instance produces varied, exact Fraction-verified questions
that preserve each position's pedagogical role.
"""

from fractions import Fraction as F

from . import ladder_kit
from . import straight_lines_plan as plan
from .straight_lines_model import (
    fmt_num, fmt_point, fmt_equation, fmt_implicit,
    eval_line, on_line, gradient_between, intercept_from_point,
    perp_gradient, midpoint, intersect,
)


def _q(code, prompt, result, steps=None, figure=None):
    lines = list(prompt) if isinstance(prompt, (list, tuple)) else [str(prompt)]
    item = {
        "form": plan.PREFIX + code,
        "expression": lines[0],
        "prompt": lines,
        "result": str(result),
        "steps": list(steps or ()),
    }
    if figure is not None:
        item["figure"] = figure
    return item


def _grid_fig(kind, **kwargs):
    data = {"kind": "coordinate_grid", "scene": kind}
    data.update(kwargs)
    return data


# ---- Block 1: Input, output and points on a line ----------------------

def s01_input_output(rng):
    if rng is None:
        m, c, x1, x2, x3, x4 = 2, 1, 3, 0, -2, 5
    else:
        m = rng.choice((2, 3, 4))
        c = rng.choice((-3, -2, -1, 1, 2, 3, 4))
        x1 = rng.randint(2, 6)
        x2 = 0
        x3 = rng.randint(-5, -1)
        x4 = rng.randint(4, 9)
    eq = fmt_equation(m, c)
    y1, y2, y3, y4 = (eval_line(m, c, x) for x in (x1, x2, x3, x4))
    return [
        _q("input_output",
           ["For %s, put in x = %d." % (eq, x1), "Find y and write the coordinate pair (x, y)."],
           fmt_point(x1, y1),
           ["y = %d(%d) %s" % (m, x1, "+ %d" % c if c > 0 else "- %d" % abs(c)),
            "y = %s" % fmt_num(y1)]),
        _q("input_output",
           ["For %s, put in x = %d." % (eq, x2), "Find y and write the coordinate pair (x, y)."],
           fmt_point(x2, y2),
           ["When x = 0, the output is the y-intercept c.", "y = %s" % fmt_num(y2)]),
        _q("input_output",
           ["For %s, put in x = %d." % (eq, x3), "Find y and write the coordinate pair (x, y)."],
           fmt_point(x3, y3),
           ["Substitute negative x in brackets.", "y = %s" % fmt_num(y3)]),
        _q("reverse_input",
           ["For %s, the output is y = %s." % (eq, fmt_num(y4)), "What input x went in?"],
           "x = %d" % x4,
           ["Solve %s = %s" % (fmt_num(y4), eq.split("= ")[1]), "x = %d" % x4]),
    ]


def s02_coords(rng):
    if rng is None:
        a, b = 3, 4
        pts = [("A", 3, 2), ("B", -2, 4), ("C", -4, -3), ("D", 2, -3)]
        col = [(-1, -1), (0, 1), (1, 3), (2, 5)]
    else:
        a = rng.randint(2, 4)
        b = rng.choice([v for v in (2, 3, 4) if v != a])
        pts = [
            ("A", rng.randint(1, 4), rng.randint(1, 4)),
            ("B", rng.randint(-4, -1), rng.randint(1, 4)),
            ("C", rng.randint(-4, -1), rng.randint(-4, -1)),
            ("D", rng.randint(1, 4), rng.randint(-4, -1)),
        ]
        m = rng.choice((1, 2))
        c = rng.randint(-2, 1)
        col = [(x, m * x + c) for x in (-1, 0, 1, 2)]
    return [
        _q("read_quadrants",
           ["Write the coordinates of points A, B, C and D shown on the grid."],
           ", ".join("%s%s" % (n, fmt_point(x, y)) for n, x, y in pts),
           ["Read across (x) first, then up or down (y)."],
           _grid_fig("four_quadrants", points=pts)),
        _q("read_axes",
           ["Write the coordinates of points P, Q, R and S shown on the axes.",
            "Notice which coordinate is 0 on each axis."],
           "P(%d, 0), Q(0, %d), R(-%d, 0), S(0, -%d)" % (a, a, b, b),
           ["On the x-axis y = 0; on the y-axis x = 0."],
           _grid_fig("axis_points", a=a, b=b)),
        _q("plot_collinear",
           ["Plot the points %s on a 4-quadrant grid." % ", ".join(fmt_point(x, y) for x, y in col),
            "What do you notice about their positions?"],
           "They lie on a straight line.",
           ["Plot across first, then up/down."],
           _grid_fig("plot_blank")),
        _q("check_coords",
           ["A student says (0, %d) is %d right and 0 up." % (b, b),
            "Explain the mistake and give the correct position."],
           "Wrong: x = 0 and y = %d means 0 across and %d up." % (b, b),
           ["Coordinates are written (x, y), never (y, x)."]),
    ]


def s03_membership(rng):
    if rng is None:
        m, c, x1, x3 = 2, 4, 3, -2
        mx, mc, wx, wy = 3, -1, 2, 5
    else:
        m = rng.choice((2, 3))
        c = rng.choice((-2, 1, 2, 3, 4))
        x1 = rng.randint(1, 5)
        x3 = rng.randint(-4, -1)
        mx = rng.choice((2, 3, 4))
        mc = rng.choice((-3, -1, 1, 2))
        wx = rng.randint(1, 4)
        wy = mx * wx + mc
    eq = fmt_equation(m, c)
    y1 = eval_line(m, c, x1)
    y3 = eval_line(m, c, x3)
    return [
        _q("point_on_line",
           ["Does %s lie on %s?" % (fmt_point(x1, y1), eq)],
           "Yes",
           ["Put x = %d into %s -> y = %s, which matches." % (x1, eq, fmt_num(y1))]),
        _q("point_on_line",
           ["Does %s lie on %s?" % (fmt_point(x1, y1 - 1), eq)],
           "No",
           ["Put x = %d into %s -> y = %s, not %s." % (x1, eq, fmt_num(y1), fmt_num(y1 - 1))]),
        _q("point_on_line",
           ["Does %s lie on %s?" % (fmt_point(x3, y3), eq)],
           "Yes",
           ["Put x = %d into %s -> y = %s, which matches." % (x3, eq, fmt_num(y3))]),
        _q("check_membership",
           ["To test %s on %s, a student puts x = %d and y = %d." % (fmt_point(wx, wy), fmt_equation(mx, mc), wy, wx),
            "Spot the mistake and decide correctly."],
           "Wrong order: x = %d gives y = %d, so Yes it lies on the line." % (wx, wy),
           ["The first number in (x, y) is x."]),
    ]


# ---- Block 2: Tables of values and plotting lines ---------------------

def s04_horiz_vert(rng):
    if rng is None:
        yc, xc, wrong = 3, -2, 4
    else:
        yc = rng.choice((-4, -3, -2, 2, 3, 4))
        xc = rng.choice((-4, -3, -2, 2, 3, 4))
        wrong = rng.choice((2, 3, 4, 5))
    return [
        _q("horiz_table",
           ["Write three points on the line y = %d and plot it." % yc],
           "(-2, %d), (0, %d), (2, %d) — horizontal line y = %d" % (yc, yc, yc, yc),
           ["Whatever x goes in, y is always %d." % yc],
           _grid_fig("plot_blank")),
        _q("vert_points",
           ["Write three points on the line x = %d and plot it." % xc],
           "(%d, -2), (%d, 0), (%d, 2) — vertical line x = %d" % (xc, xc, xc, xc),
           ["Every point has x = %d." % xc],
           _grid_fig("plot_blank")),
        _q("read_hv",
           ["Write the equations of the horizontal and vertical lines shown."],
           "y = %d and x = %d" % (yc, xc),
           ["Horizontal lines are y = c; vertical lines are x = c."],
           _grid_fig("horiz_vert", yc=yc, xc=xc)),
        _q("check_hv",
           ["A student draws x = %d as a horizontal line through (0, %d)." % (wrong, wrong),
            "Use two coordinates to explain why this is wrong."],
           "Wrong: (0, %d) has x = 0, not %d. x = %d is vertical through (%d, 0) and (%d, 2)." % (wrong, wrong, wrong, wrong, wrong),
           ["Check whether x actually equals %d at each point." % wrong]),
    ]


def s05_tables(rng):
    if rng is None:
        eqs = ((2, 1, (0, 1, 2, 3, 4)),
               (3, -2, (-2, -1, 0, 1, 2)),
               (-1, 5, (-1, 0, 1, 2, 3)),
               (F(1, 2), 2, (-2, 0, 2, 4)))
    else:
        eqs = (
            (rng.choice((2, 3, 4)), rng.choice((-2, 1, 2, 3)), (0, 1, 2, 3, 4)),
            (rng.choice((2, 3)), rng.choice((-4, -3, -2, -1)), (-2, -1, 0, 1, 2)),
            (rng.choice((-1, -2)), rng.choice((3, 4, 5, 6)), (-1, 0, 1, 2, 3)),
            (F(1, 2), rng.choice((-1, 1, 2, 3)), (-2, 0, 2, 4)),
        )
    codes = ("table_pos", "table_neg", "table_decreasing", "table_frac")
    out = []
    for code, (m, c, xs) in zip(codes, eqs):
        ys = [fmt_num(eval_line(m, c, x)) for x in xs]
        out.append(_q(
            code,
            ["Complete the table of values for %s." % fmt_equation(m, c, reversed_order=(m < 0 and c > 0)),
             "x: " + ", ".join(str(x) for x in xs)],
            "y: " + ", ".join(ys),
            ["Substitute each x-value in turn."],
            {"kind": "value_table", "variable": "x", "inputs": [str(x) for x in xs]},
        ))
    return out


def s06_plot_lines(rng):
    if rng is None:
        items = (("plot_origin", 2, 0), ("plot_unit", 1, 3),
                 ("plot_general", 2, -3), ("plot_negative", -2, 4))
    else:
        items = (
            ("plot_origin", rng.choice((2, 3, -2)), 0),
            ("plot_unit", 1, rng.choice((-2, -1, 1, 2, 3))),
            ("plot_general", rng.choice((2, 3)), rng.choice((-3, -2, -1, 1, 2))),
            ("plot_negative", rng.choice((-1, -2)), rng.choice((2, 3, 4))),
        )
    out = []
    xs = (-2, -1, 0, 1, 2)
    for code, m, c in items:
        ys = [fmt_num(eval_line(m, c, x)) for x in xs]
        out.append(_q(
            code,
            ["Complete the table and plot %s." % fmt_equation(m, c),
             "x: " + ", ".join(str(x) for x in xs)],
            "y: " + ", ".join(ys),
            ["Plot each (x, y) pair and join with a straight line."],
            _grid_fig("plot_blank"),
        ))
    return out


def s07_check_plot(rng):
    if rng is None:
        m, c = 2, 3
        bad_i = 2
        m2, c2 = 3, -1
        pm, pc1, pc2 = 2, 1, -3
        jm, jc = -1, 2
    else:
        m, c = rng.choice((2, 3)), rng.choice((1, 2, 3))
        bad_i = rng.randint(1, 3)
        m2, c2 = rng.choice((2, 3)), rng.choice((-2, -1, 1))
        pm, pc1, pc2 = rng.choice((2, 3)), rng.randint(1, 3), rng.randint(-4, -1)
        jm, jc = rng.choice((-1, -2)), rng.randint(1, 3)
    xs = (-1, 0, 1, 2, 3)
    ys = [int(eval_line(m, c, x)) for x in xs]
    wrong_ys = list(ys)
    wrong_ys[bad_i] += 2
    pts = [(x, int(eval_line(m2, c2, x))) for x in (-1, 0, 1, 2)]
    odd = (pts[2][0], pts[2][1] + 2)
    pts[2] = odd
    return [
        _q("fix_table",
           ["A table for %s has one wrong y-value:" % fmt_equation(m, c),
            "x: %s" % ", ".join(str(x) for x in xs),
            "y: %s" % ", ".join(str(y) for y in wrong_ys)],
           "At x = %d, y should be %d (not %d)." % (xs[bad_i], ys[bad_i], wrong_ys[bad_i]),
           ["Outputs should step by %d each time x increases by 1." % m]),
        _q("odd_point",
           ["Which point does NOT lie on %s?" % fmt_equation(m2, c2),
            ", ".join(fmt_point(x, y) for x, y in pts)],
           fmt_point(*odd),
           ["Check each point by substituting x into %s." % fmt_equation(m2, c2)]),
        _q("compare_parallel",
           ["Compare %s and %s on the same grid." % (fmt_equation(pm, pc1), fmt_equation(pm, pc2)),
            "State one thing that is the same and one that differs."],
           "Same steepness (m = %d, parallel); different y-intercepts (%d and %d)." % (pm, pc1, pc2),
           ["Parallel lines keep the same step."],
           _grid_fig("parallel_lines", m=fmt_num(pm), c1=fmt_num(pc1), c2=fmt_num(pc2))),
        _q("judge_plot",
           ["A student lists (-1, %d), (0, %d), (1, %d) for %s." % (
               int(eval_line(jm, jc, -1)), int(eval_line(jm, jc, 0)),
               int(eval_line(jm, jc, 1)), fmt_equation(jm, jc)),
            "Is their table completely correct?"],
           "Yes, every point satisfies %s." % fmt_equation(jm, jc),
           ["Always check every point before deciding."]),
    ]


# ---- Block 3: Reading a graph — c and m separately, then together -----

def s08_read_c(rng):
    if rng is None:
        c1, c2, c4, x4 = 3, -4, -2, 4
    else:
        c1 = rng.randint(1, 4)
        c2 = rng.randint(-4, -1)
        c4 = rng.randint(-4, -1)
        x4 = rng.randint(2, 5)
    return [
        _q("read_c_pos", ["A line crosses the y-axis at (0, %d). State the y-intercept c." % c1],
           "c = %d" % c1, ["The y-intercept is the y-value when x = 0."],
           _grid_fig("y_intercept", m="1/2", c=fmt_num(c1))),
        _q("read_c_neg", ["A line crosses the y-axis at (0, %d). State the y-intercept c." % c2],
           "c = %d" % c2, ["Read the negative sign carefully."],
           _grid_fig("y_intercept", m="1/2", c=fmt_num(c2))),
        _q("read_c_zero", ["A line passes through the origin (0, 0). State c."],
           "c = 0", ["Through the origin means c = 0."]),
        _q("read_c_contrast",
           ["A line crosses the x-axis at (%d, 0) and the y-axis at (0, %d)." % (x4, c4),
            "State the y-intercept c."],
           "c = %d" % c4, ["The y-intercept is where x = 0, not where y = 0."]),
    ]


def s09_pos_grad(rng):
    if rng is None:
        m1, m2, m3, ma, mb = 3, 3, 2, 2, 4
    else:
        m1 = rng.choice((2, 3, 4))
        m2 = rng.choice((2, 3))
        m3 = rng.choice((1, 2, 3, 4))
        ma = rng.choice((1, 2))
        mb = rng.choice((3, 4, 5))
    y1_a = -1 if m1 == 4 else 1
    c1_a = y1_a - m1
    y1_b = -2 if m2 == 3 else -1
    return [
        _q("grad_tri_unit",
           ["Use the gradient triangle shown (run = 1, rise = %d) to find m." % m1],
           "m = %d" % m1,
           ["m = rise / run = %d / 1 = %d" % (m1, m1)],
           _grid_fig("gradient_triangle", m=fmt_num(m1), c=fmt_num(c1_a),
                     x1=1, y1=y1_a, x2=2, y2=y1_a + m1,
                     run_label="+1", rise_label="+%d" % m1)),
        _q("grad_tri_scaled",
           ["Use the gradient triangle shown (run = 2, rise = %d) to find m." % (2 * m2)],
           "m = %d" % m2,
           ["m = rise / run = %d / 2 = %d" % (2 * m2, m2)],
           _grid_fig("gradient_triangle", m=fmt_num(m2), c=fmt_num(y1_b),
                     x1=0, y1=y1_b, x2=2, y2=y1_b + 2 * m2,
                     run_label="+2", rise_label="+%d" % (2 * m2))),
        _q("grad_no_tri", ["A line passes through (1, 1) and (3, %d). Find m." % (1 + 2 * m3)],
           "m = %d" % m3, ["rise = %d, run = 2 -> m = %d" % (2 * m3, m3)]),
        _q("grad_compare", ["Line A has gradient %d and Line B has gradient %d. Which is steeper?" % (ma, mb)],
           "Line B (%d > %d)" % (mb, ma), ["A larger positive gradient means a steeper climb."]),
    ]


def s10_neg_frac_grad(rng):
    if rng is None:
        m1, m2, m3 = -2, F(1, 2), F(-2, 3)
    else:
        m1 = rng.choice((-1, -2, -3, -4))
        m2 = rng.choice((F(1, 2), F(1, 3), F(2, 3), F(3, 2)))
        m3 = rng.choice((F(-1, 2), F(-2, 3), F(-3, 2), F(-1, 3)))
    c_neg = 4 if m1 == -3 else 3
    return [
        _q("grad_neg", ["A line drops by %d for every 1 unit right. Find m." % abs(m1)],
           "m = %s" % fmt_num(m1), ["Falling left-to-right gives negative rise."],
           _grid_fig("line", m=fmt_num(m1), c=fmt_num(c_neg),
                     points=[[0, c_neg], [1, c_neg + int(m1)]])),
        _q("grad_frac_pos", ["A line rises %d for every %d units right. Find m." % (m2.numerator, m2.denominator)],
           "m = %s" % fmt_num(m2), ["m = rise / run = %s" % fmt_num(m2)],
           _grid_fig("line", m=fmt_num(m2), c="1",
                     points=[[0, 1], [m2.denominator, 1 + m2.numerator]])),
        _q("grad_frac_neg", ["A line drops %d for every %d units right. Find m." % (abs(m3.numerator), m3.denominator)],
           "m = %s" % fmt_num(m3), ["m = rise / run = %s" % fmt_num(m3)]),
        _q("check_grad",
           ["A student finds the gradient of a line rising 1 for every 2 right as 2.",
            "Explain the mistake and give the correct gradient."],
           "Wrong: they used run / rise. Gradient is rise / run = 1/2.",
           ["Always put rise (change in y) on top."]),
    ]


def s11_graph_eq(rng):
    if rng is None:
        items = (("graph_eq_pos", 2, 1), ("graph_eq_neg_c", 3, -2),
                 ("graph_eq_neg_m", -1, 4), ("graph_eq_frac", F(1, 2), -1))
    else:
        items = (
            ("graph_eq_pos", rng.choice((2, 3)), rng.randint(1, 4)),
            ("graph_eq_neg_c", rng.choice((2, 3, 4)), rng.randint(-4, -1)),
            ("graph_eq_neg_m", rng.choice((-1, -2, -3)), rng.randint(1, 4)),
            ("graph_eq_frac", rng.choice((F(1, 2), F(1, 3), F(-1, 2))), rng.randint(-3, 2)),
        )
    out = []
    for code, m, c in items:
        out.append(_q(
            code,
            ["A straight line crosses the y-axis at (0, %s) and has gradient %s." % (fmt_num(c), fmt_num(m)),
             "Write its equation in the form y = mx + c."],
            fmt_equation(m, c),
            ["Combine m = %s and c = %s." % (fmt_num(m), fmt_num(c))],
            _grid_fig("line", m=fmt_num(m), c=fmt_num(c)),
        ))
    return out


def s12_read_eq(rng):
    if rng is None:
        m1, c1, m2, c2 = 4, -5, -3, 7
    else:
        m1 = rng.choice((2, 3, 4, 5))
        c1 = rng.choice((-5, -3, -2, 2, 4))
        m2 = rng.choice((-2, -3, -4, -5))
        c2 = rng.randint(2, 9)
    return [
        _q("eq_read_std", ["State m and c for %s and %s." % (fmt_equation(m1, c1), fmt_equation(1, 2))],
           "m = %d, c = %d; and m = 1, c = 2" % (m1, c1),
           ["A hidden coefficient in front of x is 1."]),
        _q("eq_read_reordered", ["State m and c for %s and y = -x." % fmt_equation(m2, c2, reversed_order=True)],
           "m = %d, c = %d; and m = -1, c = 0" % (m2, c2),
           ["m is always the coefficient of x, even when x is second."]),
        _q("eq_match_signs",
           ["A line falls from left to right and crosses the y-axis above the origin.",
            "What are the signs of m and c?"],
           "m < 0 and c > 0",
           ["Falling means negative gradient; above origin means positive c."]),
        _q("check_reordered",
           ["A student says %s has gradient %d and y-intercept %d." % (fmt_equation(m2, c2, reversed_order=True), c2, m2),
            "Explain the mistake."],
           "Wrong: %d is the coefficient of x (so m = %d) and %d is c." % (m2, m2, c2),
           ["Find the x-term first."]),
    ]


# ---- Block 4: The core engine — find m, sub a point for c -------------

def s13_sub_c(rng):
    if rng is None:
        items = (("sub_c_pos", 3, (2, 11)), ("sub_c_neg", 2, (4, 3)),
                 ("sub_c_neg_m", -2, (-3, 1)), ("sub_c_frac", F(1, 2), (6, 5)))
    else:
        p1 = (rng.randint(1, 4), rng.randint(6, 15))
        p2 = (rng.randint(2, 5), rng.randint(1, 4))
        p3 = (rng.randint(-4, -1), rng.randint(-2, 4))
        p4x = rng.choice((2, 4, 6, 8))
        p4 = (p4x, rng.randint(2, 8))
        items = (
            ("sub_c_pos", rng.choice((2, 3)), p1),
            ("sub_c_neg", rng.choice((2, 3)), p2),
            ("sub_c_neg_m", rng.choice((-2, -3)), p3),
            ("sub_c_frac", F(1, 2), p4),
        )
    out = []
    for code, m, pt in items:
        c = intercept_from_point(m, pt)
        out.append(_q(
            code,
            ["A line has gradient m = %s and passes through %s." % (fmt_num(m), fmt_point(*pt)),
             "Substitute the point into y = mx + c to find c, then write the equation."],
            fmt_equation(m, c),
            ["%s = %s(%s) + c" % (fmt_num(pt[1]), fmt_num(m), fmt_num(pt[0])),
             "c = %s" % fmt_num(c)],
        ))
    return out


def s14_two_pt_m(rng):
    if rng is None:
        pairs = (
            ("two_pt_m_pos", (1, 3), (4, 15)),
            ("two_pt_m_neg_x", (-2, 1), (3, 11)),
            ("two_pt_m_neg", (2, 7), (5, 1)),
            ("two_pt_m_frac", (1, 2), (5, 4)),
        )
    else:
        def make_pair(m, x1, dx, y1):
            return (x1, y1), (x1 + dx, int(y1 + m * dx))
        pairs = (
            ("two_pt_m_pos", *make_pair(rng.choice((2, 3, 4)), rng.randint(1, 3), rng.randint(2, 4), rng.randint(1, 5))),
            ("two_pt_m_neg_x", *make_pair(rng.choice((2, 3)), rng.randint(-4, -1), rng.randint(3, 5), rng.randint(-2, 3))),
            ("two_pt_m_neg", *make_pair(rng.choice((-2, -3)), rng.randint(1, 3), rng.randint(2, 4), rng.randint(5, 10))),
            ("two_pt_m_frac", *make_pair(F(1, 2), rng.randint(1, 3), 4, rng.randint(1, 4))),
        )
    out = []
    for code, p1, p2 in pairs:
        m = gradient_between(p1, p2)
        out.append(_q(
            code,
            ["Find the gradient between %s and %s." % (fmt_point(*p1), fmt_point(*p2))],
            "m = %s" % fmt_num(m),
            ["m = (%d - %d) / (%d - %d) = %s" % (p2[1], p1[1], p2[0], p1[0], fmt_num(m))],
        ))
    return out


def s15_two_pt_eq(rng):
    if rng is None:
        items = (
            ("two_pt_eq", (1, 5), (4, 14)),
            ("two_pt_eq_c", (0, -3), (4, 5)),
            ("two_pt_eq_neg", (-2, 9), (2, 1)),
        )
        cp1, cp2 = (3, 10), (5, 14)
    else:
        m1, c1 = rng.choice((2, 3)), rng.randint(1, 4)
        m2, c2 = rng.choice((2, 3)), rng.randint(-5, -1)
        m3, c3 = rng.choice((-2, -3)), rng.randint(2, 6)
        items = (
            ("two_pt_eq", (1, m1 + c1), (4, 4 * m1 + c1)),
            ("two_pt_eq_c", (0, c2), (3, 3 * m2 + c2)),
            ("two_pt_eq_neg", (-2, -2 * m3 + c3), (2, 2 * m3 + c3)),
        )
        cm, cc = rng.choice((2, 3)), rng.randint(1, 4)
        cp1, cp2 = (2, 2 * cm + cc), (4, 4 * cm + cc)
    out = []
    for code, p1, p2 in items:
        m = gradient_between(p1, p2)
        c = intercept_from_point(m, p1)
        out.append(_q(
            code,
            ["Find the equation of the line through %s and %s." % (fmt_point(*p1), fmt_point(*p2))],
            fmt_equation(m, c),
            ["Route 1: m = %s" % fmt_num(m), "Sub %s -> c = %s" % (fmt_point(*p1), fmt_num(c))],
        ))
    cm = gradient_between(cp1, cp2)
    cc = intercept_from_point(cm, cp1)
    out.append(_q(
        "check_sub_order",
        ["A student finds m = %s for %s and %s, then writes %d = %s(%d) + c." % (
            fmt_num(cm), fmt_point(*cp1), fmt_point(*cp2), cp1[0], fmt_num(cm), cp1[1]),
         "Spot the mistake and give the correct equation."],
        fmt_equation(cm, cc),
        ["They swapped x and y when substituting %s." % fmt_point(*cp1),
         "Correct: %d = %s(%d) + c -> c = %s" % (cp1[1], fmt_num(cm), cp1[0], fmt_num(cc))],
    ))
    return out


def s16_rearrange(rng):
    if rng is None:
        items = (("rearrange_add", 3, 1, 7),
                 ("rearrange_div", -6, 2, -10),
                 ("rearrange_both", 2, 3, 12),
                 ("rearrange_neg_y", 4, -2, 10))
    else:
        items = (
            ("rearrange_add", rng.choice((2, 3, 4)), 1, rng.randint(5, 11)),
            ("rearrange_div", -2 * rng.choice((2, 3)), 2, rng.choice((-10, -8, -6, 6, 8))),
            ("rearrange_both", rng.choice((2, 4)), rng.choice((2, 3)), rng.choice((6, 12, 18))),
            ("rearrange_neg_y", rng.choice((4, 6)), -2, rng.choice((8, 10, 12))),
        )
    out = []
    for code, a, b, d in items:
        m = F(-a, b)
        c = F(d, b)
        out.append(_q(
            code,
            ["Rearrange %s into y = mx + c and state m and c." % fmt_implicit(a, b, d)],
            "%s  (m = %s, c = %s)" % (fmt_equation(m, c), fmt_num(m), fmt_num(c)),
            ["Isolate the y-term, then divide every term by %d." % b],
        ))
    return out


def s17_parallel(rng):
    if rng is None:
        m1, m2, c2, m3, p3, a4, b4, d4, p4 = 3, 3, 5, 2, (3, 1), 2, 1, 7, (-2, 5)
    else:
        m1 = rng.choice((2, 3, 4))
        m2, c2 = rng.choice((2, 3, 4)), rng.randint(2, 7)
        m3, p3 = rng.choice((2, 3)), (rng.randint(2, 4), rng.randint(1, 5))
        a4, b4, d4 = rng.choice((2, 3)), 1, rng.randint(5, 9)
        p4 = (rng.randint(-3, -1), rng.randint(2, 6))
    c3 = intercept_from_point(m3, p3)
    m4 = F(-a4, b4)
    c4 = intercept_from_point(m4, p4)
    return [
        _q("parallel_identify",
           ["Which two lines are parallel: y = %dx + 1, 2y = %dx + 4, y = -%dx + 2?" % (m1, 2 * m1, m1)],
           "y = %dx + 1 and 2y = %dx + 4" % (m1, 2 * m1),
           ["Divide 2y = %dx + 4 by 2 to see m = %d." % (2 * m1, m1)]),
        _q("parallel_intercept",
           ["Write the equation of the line parallel to y = %dx - 4 crossing the y-axis at (0, %d)." % (m2, c2)],
           fmt_equation(m2, c2),
           ["Same gradient m = %d, and c = %d." % (m2, c2)]),
        _q("parallel_point",
           ["Find the equation of the line parallel to y = %dx + 5 passing through %s." % (m3, fmt_point(*p3))],
           fmt_equation(m3, c3),
           ["Route 2a: m = %d" % m3, "Sub %s -> c = %s" % (fmt_point(*p3), fmt_num(c3))]),
        _q("parallel_rearrange",
           ["Find the equation of the line parallel to %s passing through %s." % (fmt_implicit(a4, b4, d4), fmt_point(*p4))],
           fmt_equation(m4, c4),
           ["Rearrange to get m = %s" % fmt_num(m4), "Sub %s -> c = %s" % (fmt_point(*p4), fmt_num(c4))]),
    ]


def s18_foundation_review(rng):
    if rng is None:
        mg, cg = -2, 3
        a, b, d, x, y = 2, 1, 9, 3, 3
        p1, p2 = (1, 4), (3, 10)
        mp, pp = 2, (4, 5)
    else:
        mg, cg = rng.choice((-2, -3)), rng.randint(1, 4)
        a, b, d = 2, 1, rng.randint(7, 11)
        x = rng.randint(1, 3)
        y = d - 2 * x
        m_r = rng.choice((2, 3))
        c_r = rng.randint(-2, 3)
        p1, p2 = (1, m_r + c_r), (3, 3 * m_r + c_r)
        mp, pp = rng.choice((2, 3)), (rng.randint(2, 5), rng.randint(2, 7))
    m2 = gradient_between(p1, p2)
    c2 = intercept_from_point(m2, p1)
    cp = intercept_from_point(mp, pp)
    return [
        _q("review_graph",
           ["A line passes through (0, %d) with gradient %d. Write its equation." % (cg, mg)],
           fmt_equation(mg, cg),
           ["Combine m and c."], _grid_fig("line", m=fmt_num(mg), c=fmt_num(cg))),
        _q("review_member",
           ["Does %s lie on %s?" % (fmt_point(x, y), fmt_implicit(a, b, d))],
           "Yes" if a * x + b * y == d else "No",
           ["Substitute x = %d and y = %d into the left-hand side." % (x, y)]),
        _q("review_two_pts",
           ["Find the equation of the line through %s and %s." % (fmt_point(*p1), fmt_point(*p2))],
           fmt_equation(m2, c2),
           ["Find m, then sub a point for c."]),
        _q("review_parallel",
           ["Find the line parallel to y = %dx - 1 passing through %s." % (mp, fmt_point(*pp))],
           fmt_equation(mp, cp),
           ["Same m = %d, sub %s for c." % (mp, fmt_point(*pp))]),
    ]


# ---- Block 5: Perpendicular lines & choosing your route (Higher) ------

def s19_perp_m(rng):
    if rng is None:
        m1, m2, f1, f2 = 4, -3, F(2, 5), F(-3, 2)
    else:
        m1 = rng.choice((2, 3, 4, 5))
        m2 = rng.choice((-2, -3, -4, -5))
        f1 = rng.choice((F(2, 3), F(2, 5), F(3, 4)))
        f2 = rng.choice((F(-3, 2), F(-4, 3), F(-5, 2)))
    return [
        _q("perp_m_int", ["Write the perpendicular gradient to m = %d and to m = %d." % (m1, m2)],
           "%s and %s" % (fmt_num(perp_gradient(m1)), fmt_num(perp_gradient(m2))),
           ["Flip the fraction and change the sign so m1 x m2 = -1."]),
        _q("perp_m_frac", ["Write the perpendicular gradient to m = %s and to m = %s." % (fmt_num(f1), fmt_num(f2))],
           "%s and %s" % (fmt_num(perp_gradient(f1)), fmt_num(perp_gradient(f2))),
           ["Check that each pair multiplies to -1."]),
        _q("perp_classify",
           ["Are %s and %s parallel, perpendicular or neither?" % (
               fmt_equation(m1, 2), fmt_equation(perp_gradient(m1), -1))],
           "Perpendicular",
           ["%d x (%s) = -1." % (m1, fmt_num(perp_gradient(m1)))]),
        _q("check_perp_m",
           ["A student says y = %dx + 1 and y = (1/%d)x + 1 are perpendicular." % (m1, m1),
            "Explain the mistake."],
           "Wrong: %d x (1/%d) = +1, not -1. The sign must flip to -1/%d." % (m1, m1, m1),
           ["Perpendicular gradients are negative reciprocals."]),
    ]


def s20_perp_eq(rng):
    if rng is None:
        items = (
            ("perp_eq_int", 2, (4, 5)),
            ("perp_eq_unit_frac", F(-1, 3), (2, 1)),
            ("perp_eq_frac", F(2, 3), (4, -2)),
        )
        a, b, d, pr = 3, 2, 8, (6, 1)
    else:
        items = (
            ("perp_eq_int", rng.choice((2, 4)), (rng.choice((2, 4)), rng.randint(2, 6))),
            ("perp_eq_unit_frac", rng.choice((F(-1, 2), F(-1, 3))), (rng.randint(1, 3), rng.randint(1, 4))),
            ("perp_eq_frac", rng.choice((F(2, 3), F(-2, 3))), (rng.choice((2, 4)), rng.randint(-3, 2))),
        )
        a, b, d = 3, 2, rng.choice((6, 8, 10))
        pr = (rng.choice((3, 6)), rng.randint(1, 4))
    out = []
    for code, m, pt in items:
        pm = perp_gradient(m)
        pc = intercept_from_point(pm, pt)
        out.append(_q(
            code,
            ["Find the line perpendicular to %s passing through %s." % (fmt_equation(m, 3), fmt_point(*pt))],
            fmt_equation(pm, pc),
            ["Route 2b: m = %s" % fmt_num(pm), "Sub %s -> c = %s" % (fmt_point(*pt), fmt_num(pc))],
        ))
    pm = perp_gradient(F(-a, b))
    pc = intercept_from_point(pm, pr)
    out.append(_q(
        "perp_eq_rearrange",
        ["Find the line perpendicular to %s passing through %s." % (fmt_implicit(a, b, d), fmt_point(*pr))],
        fmt_equation(pm, pc),
        ["Rearrange first: m = %s" % fmt_num(F(-a, b)), "Perp m = %s" % fmt_num(pm),
         "Sub %s -> c = %s" % (fmt_point(*pr), fmt_num(pc))],
    ))
    return out


def s21_choose_route(rng):
    if rng is None:
        p1, p2 = (2, 5), (6, 13)
        pm, pp = 3, (1, -2)
        s1, s2, sp = (1, 2), (5, 4), (3, 3)
        jm, jp = 2, (4, 5)
    else:
        m = rng.choice((2, 3))
        p1 = (1, rng.randint(2, 5))
        p2 = (p1[0] + 4, p1[1] + 4 * m)
        pm, pp = rng.choice((2, 3, 4)), (rng.randint(1, 3), rng.randint(-3, 2))
        s1 = (1, 2)
        s2 = (5, 4)
        sp = (3, rng.randint(2, 5))
        jm, jp = 2, (rng.choice((2, 4)), rng.randint(3, 7))
    m_seg = gradient_between(s1, s2)
    jpm = perp_gradient(m_seg) if jm == 0 else perp_gradient(jm)
    jpc = intercept_from_point(jpm, jp)
    return [
        _q("route_two_pts",
           ["Line through %s and %s." % (fmt_point(*p1), fmt_point(*p2)),
            "State which route gives m, find m, and name a point to sub for c. (Do not finish.)"],
           "Route 1 (rise/run): m = %s; sub %s or %s." % (fmt_num(gradient_between(p1, p2)), fmt_point(*p1), fmt_point(*p2)),
           ["Two points given -> Route 1."]),
        _q("route_parallel",
           ["Line parallel to 2y - %dx = 4 through %s." % (2 * pm, fmt_point(*pp)),
            "State which route gives m, find m, and name the point to sub for c."],
           "Route 2a (parallel): rearrange -> m = %d; sub %s." % (pm, fmt_point(*pp)),
           ["Parallel line given -> Route 2a."]),
        _q("route_perp_seg",
           ["Line perpendicular to segment %s to %s, through %s." % (fmt_point(*s1), fmt_point(*s2), fmt_point(*sp)),
            "State both steps needed for m, find m, and name the point to sub for c."],
           "Route 1 then 2b: segment m = %s, perp m = %s; sub %s." % (
               fmt_num(m_seg), fmt_num(perp_gradient(m_seg)), fmt_point(*sp)),
           ["Find segment gradient first, then flip and change sign."]),
        _q("judge_perp_full",
           ["A student solves 'perpendicular to y = %dx + 1 through %s':" % (jm, fmt_point(*jp)),
            "m = %s, so %d = %s(%d) + c, c = %s, equation %s." % (
                fmt_num(jpm), jp[1], fmt_num(jpm), jp[0], fmt_num(jpc), fmt_equation(jpm, jpc)),
            "Is their full solution completely correct?"],
           "Yes, every step is correct.",
           ["Always verify gradient, substitution and final equation."]),
    ]


# ---- Block 6: Connections, geometry and challenge (Higher) ------------

def s22_midpoints_axes(rng):
    if rng is None:
        a1, b1 = (2, 4), (8, 10)
        a2, m2 = (1, 7), (4, 3)
        la, lb, ld = 2, 3, 12
    else:
        a1 = (rng.randint(-4, 2), rng.randint(-4, 2))
        b1 = (a1[0] + 2 * rng.randint(2, 4), a1[1] + 2 * rng.randint(2, 4))
        a2 = (rng.randint(0, 3), rng.randint(4, 8))
        m2 = (a2[0] + rng.randint(2, 4), a2[1] - rng.randint(2, 4))
        la, lb = rng.choice(((2, 3), (3, 4), (2, 5)))
        ld = la * lb * rng.choice((1, 2))
    mid = midpoint(a1, b1)
    rev_b = (2 * m2[0] - a2[0], 2 * m2[1] - a2[1])
    xi, yi = F(ld, la), F(ld, lb)
    area = xi * yi / 2
    return [
        _q("midpoint_std",
           ["Find the midpoint of %s and %s." % (fmt_point(*a1), fmt_point(*b1))],
           fmt_point(*mid),
           ["Average the x-coordinates and average the y-coordinates."]),
        _q("midpoint_reverse",
           ["M%s is the midpoint of A%s and B. Find B." % (fmt_point(*m2), fmt_point(*a2))],
           fmt_point(*rev_b),
           ["Double the step from A to M, or solve (xA + xB)/2 = xM."]),
        _q("axis_intercepts",
           ["Find both axis intercepts of %s." % fmt_implicit(la, lb, ld)],
           "(%s, 0) and (0, %s)" % (fmt_num(xi), fmt_num(yi)),
           ["Set y = 0 for x-intercept; set x = 0 for y-intercept."]),
        _q("axis_area",
           ["Find the area of the triangle formed by %s and the coordinate axes." % fmt_implicit(la, lb, ld)],
           fmt_num(area),
           ["Area = 1/2 x %s x %s = %s" % (fmt_num(xi), fmt_num(yi), fmt_num(area))]),
    ]


def s23_bisectors(rng):
    if rng is None:
        p1, p2 = (1, 2), (5, 10)
        q1, q2 = (2, 1), (6, 5)
        r1, r2 = (-2, 4), (4, 0)
    else:
        p1, p2 = (1, 2), (5, 2 + 4 * rng.choice((1, 2)))
        q1, q2 = (2, 1), (6, 5)
        r1, r2 = (-2, 4), (4, 0)
    def bisector_eq(a, b):
        m = perp_gradient(gradient_between(a, b))
        mid = midpoint(a, b)
        return m, intercept_from_point(m, mid), mid
    m1, c1, mid1 = bisector_eq(p1, p2)
    m2, c2, mid2 = bisector_eq(q1, q2)
    m3, c3, mid3 = bisector_eq(r1, r2)
    return [
        _q("bisector_scaffold",
           ["Given A%s and B%s, find (a) midpoint M, (b) gradient of AB, (c) perpendicular gradient, (d) equation of the perpendicular bisector." % (fmt_point(*p1), fmt_point(*p2))],
           fmt_equation(m1, c1),
           ["M = %s, m_perp = %s, sub M -> c = %s" % (fmt_point(*mid1), fmt_num(m1), fmt_num(c1))]),
        _q("bisector_std",
           ["Find the equation of the perpendicular bisector of A%s and B%s." % (fmt_point(*q1), fmt_point(*q2))],
           fmt_equation(m2, c2),
           ["M = %s, m_perp = %s" % (fmt_point(*mid2), fmt_num(m2))]),
        _q("bisector_neg",
           ["Find the equation of the perpendicular bisector of A%s and B%s." % (fmt_point(*r1), fmt_point(*r2))],
           fmt_equation(m3, c3),
           ["M = %s, m_perp = %s" % (fmt_point(*mid3), fmt_num(m3))]),
        _q("check_bisector",
           ["A student finds m_perp = %s for A%s and B%s, then substitutes A instead of M%s to find c." % (fmt_num(m1), fmt_point(*p1), fmt_point(*p2), fmt_point(*mid1)),
            "Explain the mistake and give the correct equation."],
           fmt_equation(m1, c1),
           ["The perpendicular bisector passes through the midpoint M, not A."]),
    ]


def s24_intersections_reasoning(rng):
    if rng is None:
        m1, c1, m2, c2 = 2, 1, -2, 5
        k = 2
    else:
        m1, c1 = 2, rng.randint(1, 2)
        m2, c2 = -2, c1 + 4
        k = rng.randint(1, 5)
    pt = intersect(m1, c1, m2, c2)
    foot_m = perp_gradient(2)
    foot_c = intercept_from_point(foot_m, (5, 4))
    foot = intersect(2, -1, foot_m, foot_c)
    return [
        _q("intersection_eq",
           ["Find the intersection of %s and %s." % (fmt_equation(m1, c1), fmt_equation(m2, c2))],
           fmt_point(*pt),
           ["Set the outputs equal and solve for x, then find y."],
           _grid_fig("two_lines", m1=fmt_num(m1), c1=fmt_num(c1),
                     m2=fmt_num(m2), c2=fmt_num(c2))),
        _q("collinear_show",
           ["Show that A(1, 2), B(3, 8) and C(6, 17) are collinear."],
           "m_AB = 3 and m_BC = 3 (shared point B), so collinear.",
           ["Equal gradients with a common point prove collinearity."]),
        _q("foot_perp",
           ["Find where the line perpendicular to y = 2x - 1 through (5, 4) meets y = 2x - 1."],
           fmt_point(*foot),
           ["Perp line: %s; solve simultaneously." % fmt_equation(foot_m, foot_c)]),
        _q("unknown_coord",
           ["The line through (2, k) and (5, %d) is parallel to y = 3x - 4. Find k." % (k + 9)],
           "k = %d" % k,
           ["(%d - k) / (5 - 2) = 3 -> k = %d" % (k + 9, k)]),
    ]


def s25_higher_review(rng):
    pm = perp_gradient(F(3, 2))
    pc = intercept_from_point(pm, (6, 2))
    bm = perp_gradient(gradient_between((1, 1), (5, 9)))
    bmid = midpoint((1, 1), (5, 9))
    bc = intercept_from_point(bm, bmid)
    return [
        _q("higher_perp",
           ["Find the line perpendicular to 3x - 2y = 6 passing through (6, 2)."],
           fmt_equation(pm, pc),
           ["Rearrange -> m = 3/2, perp m = -2/3, sub (6, 2)."]),
        _q("higher_bisector",
           ["Find the perpendicular bisector of (1, 1) and (5, 9)."],
           fmt_equation(bm, bc),
           ["M = (3, 5), m_AB = 2, perp m = -1/2."]),
        _q("higher_area",
           ["Find the area of the triangle bounded by 3x + 4y = 24 and the axes."],
           "24",
           ["Intercepts (8, 0) and (0, 6); area = 1/2 x 8 x 6 = 24."]),
        _q("higher_unknown",
           ["The line through (1, 4) and (5, k) is perpendicular to y = -2x + 3. Find k."],
           "k = 6",
           ["Perp m = 1/2, so (k - 4) / 4 = 1/2 -> k = 6."]),
    ]


def s26_challenge(rng):
    tm = perp_gradient(F(4, 3))
    tc = intercept_from_point(tm, (3, 4))
    return [
        _q("challenge_tangent",
           ["Find the equation of the tangent to the circle x² + y² = 25 at (3, 4)."],
           fmt_equation(tm, tc),
           ["Radius gradient = 4/3, tangent is perpendicular m = -3/4, sub (3, 4)."]),
        _q("challenge_two_lines",
           ["Find the area enclosed by y = 2x, y = 6 - x and the x-axis."],
           "12",
           ["Vertices (0, 0), (6, 0) and intersection (2, 4); area = 1/2 x 6 x 4 = 12."]),
        _q("challenge_rect",
           ["A rectangle has vertices A(0, 0), B(4, 2) and D(-1, 2). Find vertex C."],
           "(3, 4)",
           ["Vector AB = (4, 2); C = D + AB = (3, 4)."]),
        _q("challenge_param",
           ["Find k so that kx + 2y = 6 and 3x - 6y = 1 are perpendicular."],
           "k = 4",
           ["Gradients -k/2 and 1/2; product -k/4 = -1 -> k = 4."]),
    ]


BUILDERS = (
    s01_input_output, s02_coords, s03_membership,
    s04_horiz_vert, s05_tables, s06_plot_lines, s07_check_plot,
    s08_read_c, s09_pos_grad, s10_neg_frac_grad, s11_graph_eq, s12_read_eq,
    s13_sub_c, s14_two_pt_m, s15_two_pt_eq, s16_rearrange, s17_parallel, s18_foundation_review,
    s19_perp_m, s20_perp_eq, s21_choose_route,
    s22_midpoints_axes, s23_bisectors, s24_intersections_reasoning, s25_higher_review, s26_challenge,
)

TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION
STAGES = plan.STAGES
signature = ladder_kit.signature


def sections(seed):
    yield from ladder_kit.vary(
        "straight_lines", BUILDERS, plan.STAGES, seed, plan.expected_form)