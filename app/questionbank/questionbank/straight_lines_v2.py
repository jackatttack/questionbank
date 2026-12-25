"""Straight lines v2: gradient as a rate, built one layer at a time.

Role: plan, generate · Part of: questionbank/straight_lines · Pure

Built to docs/STRAIGHT_LINES_V2.txt.

    Block A  stages 1-7    foundations and plotting (v1 kept, plan repairs)
    Block B  stages 8-17   gradient from tables, triangles and graphs
    Block C  stages 18-22  reading graphs and equations
    Block D  stages 23-30  constructing equations, Foundation review
    Block E  stages 31-34  perpendicular lines (Higher)
    Block F  stages 35-42  connected coordinate geometry, Higher review
    Block G  stages 43-44  optional challenge

Progression(30, 44, challenge_stages=2). Saved v1 sets keep rendering
through straight_lines.py and its own plan.

Every builder takes rng: None returns the authored Set A exactly; a
Random gives a fresh set that keeps each position's teaching purpose.
Graph figures carry the drawing equation privately ("plot" scenes);
graph-reading prompts never print it.
"""

from fractions import Fraction as F

from . import ladder_kit
from . import straight_lines as v1
from . import straight_lines_plan as original
from .straight_lines_model import (
    fmt_num, fmt_point, fmt_equation, fmt_implicit, eval_line)


TOPIC = original.TOPIC
KEY = original.KEY
VERSION = 2
OLDER = True         # shorter_ladders has the ladders to use now
PREFIX = original.PREFIX

GRID = (-5, 5)          # default x and y range of every plot scene
XS = (-2, -1, 0, 1, 2)  # plotting inputs


# ---- Small shared pieces ----------------------------------------------

def need(condition):
    """An unlucky draw: ladder_kit retries with another rng."""
    if not condition:
        raise ValueError("redraw")


def question(code, prompt, result, steps=(), figure=None, worked=None):
    """One question; worked is the private answer-key figure."""
    item = v1._q(code, prompt, result, steps, figure)
    if worked is not None:
        item["explanation_figure"] = worked
    return item


def units(n):
    n = abs(n)
    return "%s unit%s" % (fmt_num(n), "" if n == 1 else "s")


def at(m, c, x):
    """Integer y on y = mx + c, or a redraw."""
    y = F(m) * x + F(c)
    need(y.denominator == 1)
    return int(y)


def on_grid(x, y, y_range=GRID):
    return GRID[0] <= x <= GRID[1] and y_range[0] <= y <= y_range[1]


def lattice(m, c, y_range=GRID):
    """{x: y} for every grid corner the line passes through."""
    points = {}
    for x in range(GRID[0], GRID[1] + 1):
        y = F(m) * x + F(c)
        if y.denominator == 1 and y_range[0] <= y <= y_range[1]:
            points[x] = int(y)
    return points


def pair_on(m, c, run, rng, avoid=()):
    """Two grid corners on the line, run apart, chosen by rng."""
    points = lattice(m, c)
    starts = [x for x in sorted(points) if x + run in points and x not in avoid]
    need(starts)
    x0 = rng.choice(starts)
    return (x0, points[x0]), (x0 + run, points[x0 + run])


def first_pair(m, c, run):
    """The pair nearest the middle of the grid, for worked answers."""
    points = lattice(m, c)
    starts = [x for x in points if x + run in points]
    need(starts)
    x0 = min(starts, key=lambda x: (abs(x + run / 2), x))
    return (x0, points[x0]), (x0 + run, points[x0 + run])


def grid(lines=(), points=(), triangles=(), verticals=(), y_range=GRID,
         segments=(), right_angles=(), shaded=(), x_range=GRID):
    """A data-driven coordinate figure (scene "plot").

    lines         (m, c[, label])
    points        (x, y[, label])
    triangles     (x1, y1, x2, y2[, run_label, rise_label])
    verticals     (x[, label])
    segments      (x1, y1, x2, y2[, ticks])   finite; ticks mark equal lengths
    right_angles  (x, y, ax, ay, bx, by)      marker at (x, y) between the
                                              directions towards a and b
    shaded        ((x, y), ...)               a filled polygon
    """
    figure = {
        "kind": "coordinate_grid", "scene": "plot",
        "x_range": list(x_range), "y_range": list(y_range),
        "lines": [], "points": [], "triangles": [], "verticals": [],
    }
    for row in lines:
        spec = {"m": str(F(row[0])), "c": str(F(row[1]))}
        if len(row) > 2 and row[2]:
            spec["label"] = row[2]
        figure["lines"].append(spec)
    for row in points:
        spec = {"x": int(row[0]), "y": int(row[1])}
        if len(row) > 2 and row[2]:
            spec["label"] = row[2]
        figure["points"].append(spec)
    for row in triangles:
        spec = dict(zip(("x1", "y1", "x2", "y2"), (int(v) for v in row[:4])))
        if len(row) > 4:
            spec["run_label"], spec["rise_label"] = row[4], row[5]
        figure["triangles"].append(spec)
    for row in verticals:
        spec = {"x": int(row[0])}
        if len(row) > 1 and row[1]:
            spec["label"] = row[1]
        figure["verticals"].append(spec)
    if segments:
        figure["segments"] = []
        for row in segments:
            spec = dict(zip(("x1", "y1", "x2", "y2"), (int(v) for v in row[:4])))
            if len(row) > 4:
                spec["ticks"] = int(row[4])
            figure["segments"].append(spec)
    if right_angles:
        figure["right_angles"] = [
            dict(zip(("x", "y", "ax", "ay", "bx", "by"), (int(v) for v in row)))
            for row in right_angles]
    if shaded:
        figure["shaded"] = [[int(x), int(y)] for x, y in shaded]
    return figure


def table(xs, ys):
    """A value table with outputs; None prints as a gap to fill."""
    return {
        "kind": "value_table", "variable": "x",
        "inputs": [str(x) for x in xs],
        "outputs": ["?" if y is None else fmt_num(y) for y in ys],
    }


def listing(values):
    return ", ".join(fmt_num(v) for v in values)


# ---- Block A: foundations and plotting (stages 1-7) -------------------

def s01_input_output(rng):
    return v1.s01_input_output(rng)


def s02_coordinates(rng):
    return v1.s02_coords(rng)


def s03_membership(rng):
    rows = v1.s03_membership(rng)
    for q in rows[:3]:
        q["prompt"] = [q["prompt"][0], "Show the substitution that gives your answer."]
    return rows


def s04_horizontal_vertical(rng):
    rows = v1.s04_horiz_vert(rng)
    yc = rows[0]["result"].rsplit("y = ", 1)[1]
    xc = rows[1]["result"].rsplit("x = ", 1)[1]
    rows[0]["steps"].append("On y = %s, x can change while y stays fixed." % yc)
    rows[1]["steps"].append("On x = %s, y can change while x stays fixed." % xc)
    rows[1]["steps"].append(
        "One input x = %s matches many y-values, so this line is not a "
        "rule that turns each x into one y." % xc)
    return rows


def s05_tables(rng):
    if rng is None:
        rows = ((2, 1, (0, 1, 2, 3, 4)),
                (3, -2, (-2, -1, 0, 1, 2)),
                (-1, 5, (-1, 0, 1, 2, 3)),
                (-2, 4, (-1, 0, 1, 2, 3)))
    else:
        rows = ((rng.choice((2, 3, 4)), rng.choice((-2, 1, 2, 3)), (0, 1, 2, 3, 4)),
                (rng.choice((2, 3)), rng.choice((-4, -3, -2, -1)), (-2, -1, 0, 1, 2)),
                (-1, rng.choice((3, 4, 5, 6)), (-1, 0, 1, 2, 3)),
                (rng.choice((-2, -3)), rng.choice((2, 3, 4, 5, 6)), (-1, 0, 1, 2, 3)))
    codes = ("table_pos", "table_neg", "table_decreasing", "table_explicit_neg")
    out = []
    for code, (m, c, xs) in zip(codes, rows):
        ys = [eval_line(m, c, x) for x in xs]
        # The hidden -1 keeps v1's "y = 5 - x"; Q4 shows its coefficient.
        equation = fmt_equation(m, c, reversed_order=(m == -1 and c > 0))
        steps = ["Substitute each x-value in turn.",
                 "When x = %d, y = %s." % (xs[0], fmt_num(ys[0]))]
        if code == "table_explicit_neg":
            steps.append("The coefficient of x is %d, so y falls by %d each "
                         "time x increases by 1." % (m, -m))
        out.append(question(
            code,
            ["Complete the table of values for %s." % equation,
             "x: " + ", ".join(str(x) for x in xs)],
            "y: " + listing(ys), steps,
            {"kind": "value_table", "variable": "x", "inputs": [str(x) for x in xs]}))
    return out


def s06_plotting(rng):
    tall = (-6, 6)
    alt = (-1, 0, 1, 2, 3)
    if rng is None:
        items = (("plot_origin", 2, 0, XS), ("plot_unit", 1, 3, XS),
                 ("plot_general", 2, -1, XS), ("plot_negative", -2, 1, XS))
    else:
        general = rng.choice(((2, rng.choice((-2, -1, 1, 2)), XS),
                              (2, rng.choice((-4, -3, -2, -1)), alt)))
        negative_m = rng.choice((-1, -2))
        negative_c = rng.choice((-4, -3, -2, -1, 1, 2, 3, 4) if negative_m == -1
                                else (-2, -1, 1, 2))
        items = (("plot_origin", rng.choice((2, 3, -2, -3)), 0, XS),
                 ("plot_unit", 1, rng.choice((-4, -3, -2, -1, 1, 2, 3, 4)), XS),
                 ("plot_general",) + general,
                 ("plot_negative", negative_m, negative_c, XS))
    out = []
    for code, m, c, xs in items:
        ys = [int(eval_line(m, c, x)) for x in xs]
        for x, y in zip(xs, ys):
            need(on_grid(x, y, tall))   # never ask a student to extend the grid
        out.append(question(
            code,
            ["Complete the table for %s, then plot the points and join them "
             "with a straight line." % fmt_equation(m, c),
             "x: " + ", ".join(str(x) for x in xs)],
            "y: " + listing(ys),
            ["Plot each (x, y) pair and join them with one straight line."],
            grid(y_range=tall),
            grid(lines=((m, c),), points=list(zip(xs, ys)), y_range=tall)))
    return out


def s07_checking(rng):
    if rng is None:
        m, c, bad, delta = 2, 3, 2, 2
        m2, c2, odd, shift = 3, -1, 2, 2
        pm, pc1, pc2 = 2, 1, -3
        jm, jc = -1, 2
    else:
        m, c = rng.choice((2, 3)), rng.choice((-2, -1, 1, 2, 3))
        bad, delta = rng.randint(1, 3), rng.choice((-3, -2, 2, 3))
        m2, c2 = rng.choice((1, 2, 3)), rng.randint(-2, 2)
        odd, shift = rng.randint(0, 3), rng.choice((-2, -1, 1, 2))
        pm = rng.choice((1, 2, 3))
        pc1, pc2 = rng.sample((-4, -3, -2, -1, 1, 2, 3, 4), 2)
        need(abs(pc1 - pc2) >= 2)
        jm, jc = rng.choice((-1, -2, 2, 3)), rng.randint(-3, 3)

    # Q1: one wrong entry, named and corrected.
    xs = (-1, 0, 1, 2, 3)
    ys = [int(eval_line(m, c, x)) for x in xs]
    shown = list(ys)
    shown[bad] += delta
    fix = question(
        "fix_table",
        ["One y-value in this table for %s is wrong." % fmt_equation(m, c),
         "x: " + ", ".join(str(x) for x in xs),
         "y: " + listing(shown),
         "Find the wrong entry and write the correct value."],
        "At x = %d, y should be %d, not %d." % (xs[bad], ys[bad], shown[bad]),
        ["Substitute x = %d: y = %d." % (xs[bad], ys[bad]),
         "The outputs should go up by %d each time x increases by 1." % m])

    # Q2: four plotted points, one off the line.
    labels = "ABCD"
    marks = [(x, int(eval_line(m2, c2, x))) for x in (-1, 0, 1, 2)]
    marks[odd] = (marks[odd][0], marks[odd][1] + shift)
    for x, y in marks:
        need(on_grid(x, y))
    rule = fmt_equation(m2, c2)
    odd_x, odd_y = marks[odd]
    odd_point = question(
        "odd_point",
        ["Which of the points A, B, C and D does not lie on %s?" % rule,
         "Substitute to show your answer."],
        "%s%s. Putting x = %d into %s gives y = %d, not %d." % (
            labels[odd], fmt_point(odd_x, odd_y), odd_x, rule,
            int(eval_line(m2, c2, odd_x)), odd_y),
        ["Read each point, then put its x-value into %s." % rule],
        grid(points=[(x, y, labels[i]) for i, (x, y) in enumerate(marks)]))

    # Q3: parallel lines, compared before the word gradient exists.
    compare = question(
        "compare_parallel",
        ["The graph shows %s and %s." % (fmt_equation(pm, pc1), fmt_equation(pm, pc2)),
         "Write one thing that is the same about the two lines and one thing "
         "that is different."],
        "Same: both rise %d for every 1 across, so they never meet. "
        "Different: they cross the y-axis at %d and %d." % (pm, pc1, pc2),
        ["Compare how far each line rises for 1 across, then where each "
         "crosses the y-axis."],
        grid(lines=((pm, pc1), (pm, pc2))))

    # Q4: a genuinely correct table, judged with reasons.
    jx = (-1, 0, 1)
    jy = [int(eval_line(jm, jc, x)) for x in jx]
    judge = question(
        "judge_plot",
        ["A student completes this table for %s:" % fmt_equation(jm, jc),
         "x: -1, 0, 1",
         "y: " + listing(jy),
         "Is the table completely correct? Explain how you checked."],
        "Yes, it is correct. " + "; ".join(
            "x = %d gives y = %d" % (x, y) for x, y in zip(jx, jy)) + ".",
        ["Check every entry before deciding."])
    return [fix, odd_point, compare, judge]


# ---- Block B: gradient (stages 8-17) ----------------------------------

def s08_what_changes(rng):
    if rng is None:
        m, c, c2, m3 = 2, 1, 4, 3
    else:
        m, c = rng.choice((1, 2, 3, 4)), rng.randint(0, 4)
        c2, m3 = c + rng.randint(2, 6), m + rng.randint(1, 2)
    xs = (0, 1, 2, 3, 4)
    rows = []
    for rate, start in ((m, c), (m, c2), (m3, c)):
        ys = [rate * x + start for x in xs]
        rows.append(question(
            "change_table",
            ["Describe how y changes whenever x increases by 1."],
            "y increases by %d." % rate,
            ["%d, %d, %d, ...: each output is %d more than the one before."
             % (ys[0], ys[1], ys[2], rate)],
            table(xs, ys)))
    rows.append(question(
        "check_change",
        ["Look at the first two tables.",
         "Jo says the second line increases faster than the first because "
         "all of its y-values are larger.",
         "Is Jo correct? Explain."],
        "No. In both tables y increases by %d for every increase of 1 in x. "
        "The second line just starts higher (%d instead of %d)." % (m, c2, c),
        ["Starting higher does not change how fast y increases."]))
    return rows


def s09_predicting(rng):
    if rng is None:
        (m1, c1), (m2, c2), (m3, c3) = (2, 3), (3, 1), (4, 2)
        step, m4, c4 = 2, 3, 1
    else:
        m1, c1 = rng.randint(2, 4), rng.randint(0, 5)
        m2, c2 = rng.randint(2, 5), rng.randint(0, 4)
        m3, c3 = rng.randint(2, 5), rng.randint(1, 5)
        step, m4, c4 = rng.choice((2, 3)), rng.randint(2, 4), rng.randint(0, 4)
    xs = (0, 1, 2, 3, 4)
    ask = ["Find the missing value and explain how you know."]

    def gap(m, c, xs, hole):
        ys = [m * x + c for x in xs]
        missing = ys[hole]
        ys[hole] = None
        return ys, missing

    ys, last = gap(m1, c1, xs, 4)
    q1 = question("predict_next", ask,
                  "%d. Add %d: %d + %d = %d." % (last, m1, last - m1, m1, last),
                  ["Each output is %d more than the one before." % m1], table(xs, ys))
    ys, middle = gap(m2, c2, xs, 2)
    q2 = question("predict_middle", ask,
                  "%d. Add %d: %d + %d = %d." % (middle, m2, middle - m2, m2, middle),
                  ["The outputs go up by %d each time." % m2], table(xs, ys))
    ys, first = gap(m3, c3, xs, 0)
    q3 = question("predict_back", ask,
                  "%d. Work backwards by subtracting %d: %d - %d = %d." % (
                      first, m3, first + m3, m3, first),
                  ["Going back one step in x takes %d off y." % m3], table(xs, ys))
    wide = tuple(step * k for k in range(5))
    ys, far = gap(m4, c4, wide, 4)
    q4 = question(
        "predict_step",
        ["Find the missing output.",
         "How much does y increase when x increases by just 1?"],
        "%d. A change of %d in x gives a change of %d in y, so a change of 1 "
        "in x gives %d." % (far, step, step * m4, m4),
        ["Here x goes up in steps of %d, not 1." % step,
         "%d divided by %d is %d." % (step * m4, step, m4)],
        table(wide, ys))
    return [q1, q2, q3, q4]


def s10_seeing_change(rng):
    if rng is None:
        m, c, x0 = 2, 1, -2
    else:
        m = rng.choice((1, 2))
        c = rng.randint(-5 + 2 * m, 5 - 2 * m)
        x0 = None
    points = lattice(m, c)
    for x in (-1, 0, 1, 2):
        need(x in points)
    if x0 is None:
        starts = [x for x in sorted(points) if x + 1 in points and x not in (-1, 0, 1)]
        need(starts)
        x0 = rng.choice(starts)
    line = ((m, c),)
    a, b = (0, points[0]), (1, points[1])
    far = (2, points[2])
    p, q = (x0, points[x0]), (x0 + 1, points[x0 + 1])
    left, right = (-1, points[-1]), (1, points[1])
    rise = units(m)

    q1 = question(
        "rise_supported",
        ["Starting at A, move 1 unit right to reach the x-coordinate of B.",
         "How far up must you move to reach B?"],
        "%s up." % rise,
        ["From A%s to B%s: 1 right, %s up." % (fmt_point(*a), fmt_point(*b), rise)],
        grid(lines=line, points=(a + ("A",), b + ("B",)), triangles=(a + b,)),
        grid(lines=line, points=(a + ("A",), b + ("B",)),
             triangles=(a + b + ("1", fmt_num(m)),)))
    q2 = question(
        "rise_points",
        ["How far does the line rise for a movement of 1 unit right?"],
        "%s." % rise,
        ["From %s to %s: 1 right, %s up." % (fmt_point(*p), fmt_point(*q), rise)],
        grid(lines=line, points=(p, q)),
        grid(lines=line, points=(p, q), triangles=(p + q + ("1", fmt_num(m)),)))
    q3 = question(
        "rise_scaled",
        ["How far does the line rise for a movement of 2 units right?",
         "How far is that for each unit right?"],
        "%s, then %s." % (units(2 * m), rise),
        ["%d divided by 2 is %d." % (2 * m, m)],
        grid(lines=line, points=(a, far), triangles=(a + far,)),
        grid(lines=line, points=(a, far),
             triangles=(a + far + ("2", fmt_num(2 * m)),)))
    q4 = question(
        "rise_choose",
        ["Choose two points where the line passes exactly through a corner "
         "of the grid.",
         "Show that the line rises by %s for every 1 unit right." % rise],
        "Any two such points work. For example, from %s to %s the line rises "
        "%d over a run of 2, which is %d for each unit right." % (
            fmt_point(*left), fmt_point(*right), 2 * m, m),
        ["Count the run and the rise, then divide the rise by the run."],
        grid(lines=line),
        grid(lines=line, points=(left, right),
             triangles=(left + right + ("2", fmt_num(2 * m)),)))
    return [q1, q2, q3, q4]


def gradient_steps(p, q, m):
    run, rise = q[0] - p[0], q[1] - p[1]
    return ["From %s to %s: run %d, rise %d." % (fmt_point(*p), fmt_point(*q), run, rise),
            "Gradient = rise / run = %d/%d = %s." % (rise, run, fmt_num(m))]


def s11_finding_gradient(rng):
    if rng is None:
        lines = ((1, 1), (2, -1), (3, 1), (4, -2))
        marks = [((-1, 0), (0, 1)), ((0, -1), (1, 1)), ((-1, -2), (0, 1))]
    else:
        rates = (rng.choice((1, 2)), rng.choice((2, 3)),
                 rng.choice((2, 3)), rng.choice((3, 4)))
        need(len(set(rates)) >= 3)
        lines = tuple((m, rng.randint(-3, 3)) for m in rates)
        marks = [pair_on(m, c, 1, rng) for m, c in lines[:3]]
    codes = ("grad_tri_unit", "grad_tri_unit", "grad_points", "grad_no_tri")
    hints = ("Use the marked triangle.", "Use the marked triangle.",
             "Use the two marked points.", None)
    out = []
    for i, (m, c) in enumerate(lines):
        need(len(lattice(m, c)) >= 2)
        p, q = marks[i] if i < 3 else first_pair(m, c, 1)
        prompt = ([hints[i]] if hints[i] else []) + ["Find the gradient of this line."]
        shown = grid(lines=((m, c),),
                     points=(p, q) if i < 3 else (),
                     triangles=(p + q,) if i < 2 else ())
        worked = grid(lines=((m, c),), points=(p, q),
                      triangles=(p + q + ("1", fmt_num(m)),))
        out.append(question(codes[i], prompt, "m = %s" % fmt_num(m),
                            gradient_steps(p, q, m)
                            + ["y increases by %d when x increases by 1." % m],
                            shown, worked))
    return out


def s12_triangle_size(rng):
    if rng is None:
        m, c, x0 = 2, 0, -2
    else:
        m, c, x0 = rng.choice((1, 2)), rng.randint(-3, 3), rng.randint(-4, 1)
    xs = (x0, x0 + 1, x0 + 3)
    ys = [at(m, c, x) for x in xs]
    for x, y in zip(xs, ys):
        need(on_grid(x, y))
    p0, p1, p3 = zip(xs, ys)
    line = ((m, c),)

    def tri(p, q, labelled=False):
        row = p + q
        if labelled:
            row += (fmt_num(q[0] - p[0]), fmt_num(q[1] - p[1]))
        return row

    ask = ["Use the marked triangle.", "State the rise, the run and the gradient."]
    rows = []
    for p, q in ((p0, p1), (p1, p3), (p0, p3)):
        run, rise = q[0] - p[0], q[1] - p[1]
        working = "%d" % m if run == 1 else "%d/%d = %d" % (rise, run, m)
        rows.append(question(
            "grad_ratio", ask,
            "Rise %d, run %d, gradient %s." % (rise, run, working),
            gradient_steps(p, q, m),
            grid(lines=line, points=(p, q), triangles=(tri(p, q),)),
            grid(lines=line, points=(p, q), triangles=(tri(p, q, True),))))
    rows.append(question(
        "check_triangle_size",
        ["Sam says the larger triangle gives a larger gradient because its "
         "rise is larger.",
         "Explain why Sam is wrong."],
        "The rise and the run have both doubled: %d/1 = %d/2 = %d. "
        "A straight line has the same gradient everywhere." % (m, 2 * m, m),
        ["Compare rise divided by run for both triangles."],
        grid(lines=line, points=(p0, p1, p3), triangles=(tri(p0, p1), tri(p1, p3))),
        grid(lines=line, points=(p0, p1, p3),
             triangles=(tri(p0, p1, True), tri(p1, p3, True)))))
    return rows


def marked(m, c, run, rng, x0):
    """Two corners run apart: from x0 (or the middle) for Set A, rng otherwise."""
    if rng is None and x0 is None:
        return first_pair(m, c, run)
    if rng is None:
        p, q = (x0, at(m, c, x0)), (x0 + run, at(m, c, x0 + run))
        need(on_grid(*p) and on_grid(*q))
        return p, q
    return pair_on(m, c, run, rng)


def s13_falling(rng):
    if rng is None:
        c1, c2, c3, (m4, c4) = 2, 1, 2, (-2, -1)
        m3, run3 = -3, 2
    else:
        c1, c2, c3 = rng.randint(-3, 4), rng.randint(-3, 4), rng.randint(-2, 5)
        m4, c4 = rng.choice((-2, -3)), rng.randint(-3, 3)
        # Q3 always needs a division: a run of more than 1, no triangle.
        m3, run3 = rng.choice(((-3, 2), (-2, 2), (-2, 3), (-4, 2)))
    out = []
    for m, c in ((-1, c1), (-2, c2)):
        p, q = marked(m, c, 1, rng, 0)
        out.append(question(
            "grad_neg_unit",
            ["Use the marked triangle.",
             "Give the signed change in y for each unit increase in x."],
            "Down %d for each unit right, so m = %d." % (-m, m),
            gradient_steps(p, q, m),
            grid(lines=((m, c),), points=(p, q), triangles=(p + q,)),
            grid(lines=((m, c),), points=(p, q),
                 triangles=(p + q + ("1", fmt_num(m)),))))
    p, q = marked(m3, c3, run3, rng, 0)
    change = m3 * run3
    out.append(question(
        "grad_neg",
        ["Use the two marked points.",
         "Find the change in x, the change in y and the gradient."],
        "Change in x = %d, change in y = %d. Gradient = %d/%d = %d." % (
            run3, change, change, run3, m3),
        gradient_steps(p, q, F(m3)),
        grid(lines=((m3, c3),), points=(p, q)),
        grid(lines=((m3, c3),), points=(p, q),
             triangles=(p + q + (fmt_num(run3), fmt_num(change)),))))
    need(len(lattice(m4, c4)) >= 2)
    p, q = first_pair(m4, c4, 1)
    out.append(question(
        "check_grad_sign",
        ["Alex says the gradient is %d because the line moves %d units "
         "vertically for each unit right." % (-m4, -m4),
         "Is Alex correct? Explain."],
        "No. The size is right, but the line falls from left to right, "
        "so the gradient is %d." % m4,
        ["Read from left to right: down means a negative change in y."],
        grid(lines=((m4, c4),)),
        grid(lines=((m4, c4),), points=(p, q),
             triangles=(p + q + ("1", fmt_num(m4)),))))
    return out


def fraction_question(code, prompt, m, c, rng, x0, show_points, show_triangle,
                      result=None, extra=()):
    run = m.denominator
    p, q = marked(m, c, run, rng, x0)
    line = ((m, c),)
    return question(
        code, prompt,
        result or "m = %s" % fmt_num(m),
        gradient_steps(p, q, m) + list(extra),
        grid(lines=line, points=(p, q) if show_points else (),
             triangles=(p + q,) if show_triangle else ()),
        grid(lines=line, points=(p, q),
             triangles=(p + q + (fmt_num(run), fmt_num(q[1] - p[1])),)))


def s14_fractional(rng):
    if rng is None:
        m1, m2, m3, m4 = F(1, 2), F(1, 3), F(2, 3), F(3, 2)
        c1, c2, c3, c4 = 1, -1, 1, -2
    else:
        m1 = F(1, 2)
        m2 = rng.choice((F(1, 3), F(1, 4)))
        m3 = rng.choice((F(2, 3), F(3, 4), F(2, 5), F(3, 5)))
        m4 = rng.choice((F(3, 2), F(5, 2), F(4, 3), F(5, 3)))
        c1, c2, c3, c4 = (rng.randint(-4, 3) for _ in range(4))
    need(len(lattice(m4, c4)) >= 2)
    fine = "Find the gradient as an exact fraction."
    return [
        fraction_question(
            "grad_frac_unit",
            ["Use the marked triangle.",
             "How much does y increase when x increases by %d?" % m1.denominator,
             "What is the increase for each unit of x?"],
            m1, c1, rng, 0, True, True,
            result="%d, then %s. So m = %s." % (m1.numerator, fmt_num(m1), fmt_num(m1))),
        fraction_question("grad_frac_unit", ["Use the marked triangle.", fine],
                          m2, c2, rng, 0, True, True),
        fraction_question("grad_frac_pos", ["Use the two marked points.", fine],
                          m3, c3, rng, 0, True, False),
        fraction_question("grad_frac_improper",
                          ["Find the gradient of this line as an exact fraction."],
                          m4, c4, rng, None, False, False,
                          extra=("A fractional gradient can be greater than 1.",)),
    ]


INVERSIONS = ((2, 3), (3, 2), (1, 3), (3, 4), (4, 3), (1, 2), (2, 5))


def s15_negative_fractions(rng):
    if rng is None:
        m1, m2, m3 = F(-1, 2), F(-2, 3), F(-3, 2)
        p, q = 2, 3
        c1, c2, c3, c4 = 2, 1, 1, -1
    else:
        m1 = rng.choice((F(-1, 2), F(-1, 3)))
        m2 = rng.choice((F(-2, 3), F(-3, 4), F(-2, 5)))
        m3 = rng.choice((F(-3, 2), F(-4, 3), F(-5, 2), F(-5, 3)))
        p, q = rng.choice(INVERSIONS)
        c1, c2, c3, c4 = (rng.randint(-3, 4) for _ in range(4))
    m4 = F(-p, q)
    need(len(lattice(m3, c3)) >= 2)
    fine = "Find the gradient as an exact fraction."
    x0 = 0 if rng is None else None
    return [
        fraction_question("grad_frac_neg", ["Use the marked triangle.", fine],
                          m1, c1, rng, x0, True, True),
        fraction_question("grad_frac_neg", ["Use the two marked points.", fine],
                          m2, c2, rng, x0, True, False),
        fraction_question("grad_frac_neg",
                          ["Find the gradient of this line as an exact fraction."],
                          m3, c3, rng, x0, False, False),
        fraction_question(
            "check_grad",
            ["Priya uses the two marked points and says the gradient is %s."
             % fmt_num(F(-q, p)),
             "Explain her mistake and give the correct gradient."],
            m4, c4, rng, x0, True, False,
            result="She divided the horizontal change by the vertical change. "
                   "Gradient = vertical change / horizontal change = %s."
                   % fmt_num(m4)),
    ]


def s16_horizontal_vertical(rng):
    if rng is None:
        k1, (a, b) = 3, (-2, 2)
        k2 = -2
        h3, (d, e) = 2, (-2, 3)
        h4, k4 = -3, 2
    else:
        k1 = rng.choice((-4, -3, -2, -1, 1, 2, 3, 4))
        a, b = sorted(rng.sample(range(-4, 5), 2))
        need(b - a >= 2)
        k2 = rng.choice([k for k in (-4, -3, -2, -1) if k != k1])
        h3 = rng.choice((-4, -3, -2, -1, 1, 2, 3, 4))
        d, e = sorted(rng.sample(range(-4, 5), 2))
        need(e - d >= 2)
        h4 = rng.choice([h for h in (-4, -3, -2, -1, 1, 2, 3, 4) if h != h3])
        k4 = rng.choice([k for k in (-4, -3, -2, -1, 1, 2, 3, 4) if k not in (k1, k2)])
    q1 = question(
        "grad_horizontal",
        ["Use the two marked points on this horizontal line.",
         "What is the vertical change? Find the gradient."],
        "Vertical change 0. Gradient = 0/%d = 0." % (b - a),
        ["Both points have y = %d, so y does not change." % k1],
        grid(lines=((0, k1),), points=((a, k1), (b, k1))))
    q2 = question(
        "check_horizontal",
        ["This horizontal line crosses the y-axis below zero.",
         "Does that mean its gradient is negative? Explain."],
        "No. Its height is %d everywhere, so y never changes. The gradient is 0."
        % k2,
        ["Gradient measures change in y, not the height of the line."],
        grid(lines=((0, k2),)))
    q3 = question(
        "grad_vertical",
        ["Use the two marked points on this vertical line.",
         "What is the horizontal change?",
         "Explain why the usual gradient calculation does not give a number."],
        "Horizontal change 0. The calculation would be %d/0, and dividing by "
        "zero is undefined. The gradient is undefined." % (e - d),
        ["Both points have x = %d, so x never increases." % h3],
        grid(verticals=((h3,),), points=((h3, d), (h3, e))))
    q4 = question(
        "check_vertical",
        ["The graph shows one vertical line and one horizontal line.",
         "A student says both lines have gradient 0 because neither slopes "
         "diagonally.",
         "Explain the difference."],
        "The horizontal line y = %d has gradient 0. The vertical line x = %d "
        "has undefined gradient: x never increases along it." % (k4, h4),
        ["Horizontal: y stays fixed. Vertical: x stays fixed."],
        grid(lines=((0, k4),), verticals=((h4,),)))
    return [q1, q2, q3, q4]


def s17_comparing(rng):
    if rng is None:
        m, ca, cb = 2, 1, -3
        (ms, cs), (mo, co), steep_label = (-3, 1), (1, 1), "A"
        p3, q3, c3 = 2, 3, -1
        p4, q4, c4 = 3, 2, 1
    else:
        m = rng.choice((1, 2, 3))
        ca, cb = rng.sample((-4, -3, -2, -1, 0, 1, 2, 3, 4), 2)
        need(abs(ca - cb) >= 2)
        ms, mo = rng.choice(((-3, 1), (-3, 2), (-2, 1)))
        cs, co = rng.randint(-3, 3), rng.randint(-3, 3)
        steep_label = rng.choice("AB")
        p3, q3 = rng.choice(((2, 3), (3, 4), (3, 2), (2, 5), (4, 3)))
        c3 = rng.randint(-3, 3)
        p4, q4 = rng.choice(((3, 2), (1, 2), (2, 3)))
        c4 = rng.randint(-3, 3)

    q1 = question(
        "grad_compare",
        ["Which line has the greater gradient, A or B, or are their gradients "
         "equal?",
         "Explain how you know."],
        "They are equal: both gradients are %d. The lines are parallel with "
        "different y-intercepts." % m,
        ["Each line rises %d for every 1 unit right." % m],
        grid(lines=((m, ca, "A"), (m, cb, "B"))))

    other_label = "B" if steep_label == "A" else "A"
    by_label = {steep_label: ms, other_label: mo}
    lines2 = ((ms, cs, steep_label), (mo, co, other_label))
    lines2 = tuple(sorted(lines2, key=lambda row: row[2]))
    q2 = question(
        "grad_steeper",
        ["Which line is steeper, A or B?", "Give the gradient of each line."],
        "%s is steeper. A has gradient %d and B has gradient %d. For the same "
        "run, %s changes by %d and %s by only %d." % (
            steep_label, by_label["A"], by_label["B"],
            steep_label, abs(ms), other_label, abs(mo)),
        ["Steepness compares the size of the change in y, whatever its sign."],
        grid(lines=lines2))

    m3 = F(p3, q3)
    need(len(lattice(m3, c3)) >= 2)
    p, q = first_pair(m3, c3, q3)
    q3_row = question(
        "grad_choose_triangle",
        ["Find the gradient of this line.",
         "Draw a gradient triangle of your choice to show your working."],
        "m = %s. Any triangle between two grid corners on the line works."
        % fmt_num(m3),
        gradient_steps(p, q, m3),
        grid(lines=((m3, c3),)),
        grid(lines=((m3, c3),), points=(p, q),
             triangles=(p + q + (fmt_num(q3), fmt_num(p3)),)))

    m4 = F(-p4, q4)
    a, b = marked(m4, c4, 2 * q4, rng, -2 if rng is None else None)
    rise, run = b[1] - a[1], b[0] - a[0]
    q4_row = question(
        "judge_gradient",
        ["A student uses the two marked points and calculates the gradient as "
         "%d/%d = %s." % (rise, run, fmt_num(m4)),
         "Is the calculation correct? Explain."],
        "Yes. Moving %d units right gives a change of %d in y, and %d/%d "
        "simplifies to %s." % (run, rise, rise, run, fmt_num(m4)),
        gradient_steps(a, b, m4),
        grid(lines=((m4, c4),), points=(a, b)),
        grid(lines=((m4, c4),), points=(a, b),
             triangles=(a + b + (fmt_num(run), fmt_num(rise)),)))
    return [q1, q2, q3_row, q4_row]


# ---- Block C: from graphs to equations (stages 18-22) -----------------

def rhs(m, c):
    """The right-hand side of y = mx + c as printed."""
    return fmt_equation(m, c).split("= ", 1)[1]


def readable(m, c, count=2):
    need(len(lattice(m, c)) >= count)


def s18_crossing(rng):
    if rng is None:
        lines = ((1, 3), (1, -4), (2, 0))
        m4, c4 = F(1, 2), -2
    else:
        lines = ((rng.choice((1, 2, -1, -2)), rng.randint(1, 4)),
                 (rng.choice((1, 2, -1, 3)), rng.randint(-4, -1)),
                 (rng.choice((2, 3, -2, F(1, 2))), 0))
        m4 = rng.choice((F(1, 2), F(-1, 2), F(1, 1), F(-1, 1), F(2, 1)))
        c4 = rng.choice((-3, -2, -1, 1, 2, 3))
    xint = -F(c4) / m4
    need(xint.denominator == 1 and GRID[0] <= xint <= GRID[1])
    need(xint != c4 and xint != 0)
    ask = ["Give the coordinate where the line crosses the y-axis, and state "
           "the value of c."]
    out = []
    codes = ("cross_pos", "cross_neg", "cross_zero")
    for i, (m, c) in enumerate(lines):
        readable(m, c)
        marks = ((0, c),) if i < 2 else ()
        out.append(question(
            codes[i], ask, "(0, %d), so c = %d." % (c, c),
            ["Every point on the y-axis has x = 0.",
             "Putting x = 0 into the rule leaves the constant, c = %d." % c],
            grid(lines=((m, c),), points=marks),
            grid(lines=((m, c),), points=((0, c),))))
    readable(m4, c4)
    out.append(question(
        "check_cross",
        ["A student says c = %d for this line." % xint,
         "Explain the mistake and give the correct value of c."],
        "(%d, 0) is where the line crosses the x-axis. The y-intercept is "
        "(0, %d), so c = %d." % (xint, c4, c4),
        ["c is the output when x = 0: read where the line meets the y-axis."],
        grid(lines=((m4, c4),)),
        grid(lines=((m4, c4),), points=((0, c4), (int(xint), 0)))))
    return out


def s19_building_rule(rng):
    if rng is None:
        m, up, down = 3, 4, -2
    else:
        m, up, down = rng.randint(2, 5), rng.randint(1, 6), rng.randint(-6, -1)
    rows = ((m, 0, "rule_origin", "increases"), (m, up, "rule_build", "increases"),
            (m, down, "rule_build", "increases"), (-m, up, "rule_falling", "decreases"))
    out = []
    for rate, start, code, verb in rows:
        check = rate * 2 + start
        out.append(question(
            code,
            ["The output is %d when x = 0." % start,
             "It %s by %d for every increase of 1 in x." % (verb, abs(rate)),
             "Write a rule connecting x and y, then check it using x = 2."],
            "%s. Check: when x = 2, y = %d." % (fmt_equation(rate, start), check),
            ["Each unit step in x changes y by %d, so x steps change it by %s."
             % (rate, rhs(rate, 0)),
             "Add the starting output %d." % start,
             "In y = mx + c, m = %d is the gradient and c = %d is the "
             "y-intercept." % (rate, start)]))
    return out


def equation_answer(m, c):
    return "m = %s and c = %s, so %s." % (fmt_num(m), fmt_num(c), fmt_equation(m, c))


def worked_reading(m, c, run=None):
    """The answer-key figure: intercept marked and a gradient triangle."""
    run = run or F(m).denominator
    p, q = first_pair(m, c, run)
    points = ((0, c), p, q) if (0, c) not in (p, q) and on_grid(0, c) else (p, q)
    return grid(lines=((m, c),), points=points,
                triangles=(p + q + (fmt_num(run), fmt_num(q[1] - p[1])),))


def s20_reading_equation(rng):
    if rng is None:
        lines = ((2, 1), (3, -2), (-1, 4), (F(1, 2), -1))
    else:
        lines = ((rng.choice((1, 2, 3)), rng.randint(1, 3)),
                 (rng.choice((2, 3)), rng.randint(-3, -1)),
                 (-1, rng.randint(1, 4)),
                 (rng.choice((F(1, 2), F(1, 3), F(2, 3), F(3, 2))),
                  rng.choice((-3, -2, -1, 1, 2))))
    for m, c in lines:
        readable(m, c)
    (m1, c1), (m2, c2), (m3, c3), (m4, c4) = lines
    p, q = (0, c1), (1, m1 + c1)
    need(on_grid(*q))
    steps = ["Read c where the line meets the y-axis.",
             "Count the rise for a run along the line to find m."]
    return [
        question("graph_eq_supported",
                 ["Use the marked point and the triangle.",
                  "Write down m, then c, then the equation of the line."],
                 equation_answer(m1, c1), steps,
                 grid(lines=((m1, c1),), points=(p, q), triangles=(p + q,)),
                 worked_reading(m1, c1)),
        question("graph_eq_point",
                 ["Use the marked point.",
                  "Find m and c, then write the equation of the line."],
                 equation_answer(m2, c2), steps,
                 grid(lines=((m2, c2),), points=((0, c2),)),
                 worked_reading(m2, c2)),
        question("graph_eq_neg_m", ["Find the equation of this line."],
                 equation_answer(m3, c3),
                 steps + ["A gradient of -1 is written -x: the 1 is hidden."],
                 grid(lines=((m3, c3),)), worked_reading(m3, c3)),
        question("graph_eq_frac", ["Find the equation of this line."],
                 equation_answer(m4, c4), steps,
                 grid(lines=((m4, c4),)), worked_reading(m4, c4)),
    ]


def s21_reading_independently(rng):
    if rng is None:
        lines = ((-2, -1), (F(2, 3), 0), (F(-3, 2), 2))
        k = -3
    else:
        lines = ((rng.choice((-2, -3)), rng.choice((-2, -1, 1, 2))),
                 (rng.choice((F(2, 3), F(1, 2), F(3, 4), F(3, 2))), 0),
                 (rng.choice((F(-3, 2), F(-2, 3), F(-1, 2), F(-4, 3))),
                  rng.choice((-2, -1, 1, 2, 3))))
        k = rng.choice((-4, -3, -2, 2, 3, 4))
    out = []
    codes = ("graph_eq_independent", "graph_eq_origin", "graph_eq_neg_frac")
    for code, (m, c) in zip(codes, lines):
        readable(m, c)
        out.append(question(code, ["Find the equation of this line."],
                            equation_answer(m, c),
                            ["Read c on the y-axis, then m from a triangle "
                             "between two grid corners."],
                            grid(lines=((m, c),)), worked_reading(m, c)))
    out.append(question(
        "check_horizontal_eq",
        ["A student says this line is y = %dx." % k, "Is the student correct? Explain."],
        "No. Every output on the line is %d, so the gradient is 0 and the "
        "equation is y = %d." % (k, k),
        ["y = %dx would pass through the origin and slope." % k],
        grid(lines=((0, k),)),
        grid(lines=((0, k),), points=((-2, k), (2, k)))))
    return out


def sketches(cases):
    """Three small unnumbered sketches; cases are (label, m sign, c sign)."""
    return {"kind": "coordinate_grid", "scene": "sketches",
            "cases": [{"label": l, "m": m, "c": c} for l, m, c in cases]}


def s22_reading_without_graph(rng):
    if rng is None:
        (m1, c1), c1b = (4, -5), 2
        (m2, c2), hidden = (3, 7), -1
        a, b = 2, 3
        letters = {"up_pos": "C", "down_pos": "A", "up_neg": "B"}
        m4, c4 = 2, 5
    else:
        m1, c1, c1b = rng.randint(2, 6), rng.randint(-9, -1), rng.randint(1, 9)
        m2, c2, hidden = rng.randint(2, 5), rng.randint(2, 9), rng.choice((-1, 1))
        a, b = rng.randint(1, 3), rng.randint(1, 4)
        letters = dict(zip(("up_pos", "down_pos", "up_neg"), rng.sample("ABC", 3)))
        m4, c4 = rng.randint(2, 5), rng.randint(2, 9)
    first = fmt_equation(m1, c1)
    second = fmt_equation(1, c1b)
    reordered = fmt_equation(-m2, c2, reversed_order=True)
    bare = fmt_equation(hidden, 0)
    equations = ((fmt_equation(a, b), "up_pos"), (fmt_equation(-a, b), "down_pos"),
                 (fmt_equation(a, -b), "up_neg"))
    signs = {"up_pos": (1, 1), "down_pos": (-1, 1), "up_neg": (1, -1)}
    cases = sorted(((letters[k],) + signs[k] for k in signs), key=lambda row: row[0])
    claim = fmt_equation(-m4, c4, reversed_order=True)
    return [
        question("eq_read_std",
                 ["State the gradient m and the y-intercept c of %s and of %s."
                  % (first, second)],
                 "%s: m = %d, c = %d. %s: m = 1, c = %d." % (first, m1, c1, second, c1b),
                 ["m is the coefficient of x; c is the constant term.",
                  "x on its own means 1x."]),
        question("eq_read_reordered",
                 ["State the gradient m and the y-intercept c of %s and of %s."
                  % (reordered, bare)],
                 "%s: m = %d, c = %d. %s: m = %d, c = 0." % (
                     reordered, -m2, c2, bare, hidden),
                 ["Rewrite %s as %s first." % (reordered, fmt_equation(-m2, c2))]),
        question("eq_match_signs",
                 ["Match each equation to sketch A, B or C. The sketches have "
                  "no numbers: use the signs of m and c.",
                  "; ".join(e for e, _ in equations)],
                 "; ".join("%s is %s" % (e, letters[k]) for e, k in equations) + ".",
                 ["A positive m rises from left to right; a positive c crosses "
                  "the y-axis above the origin."],
                 sketches(cases)),
        question("check_reordered",
                 ["A student says %s has gradient %d and y-intercept %d." % (
                     claim, c4, -m4),
                  "Explain the mistake."],
                 "Rewrite it as %s. The coefficient of x is %d, so m = %d, and "
                 "c = %d." % (fmt_equation(-m4, c4), -m4, -m4, c4),
                 ["The gradient belongs to x, wherever x is written."]),
    ]


# ---- Block D: constructing equations (stages 23-30) -------------------

def s23_starting_value(rng):
    if rng is None:
        (m1, x1, c1), (m3, x3, c3), (m4, x4, c4) = (2, 3, 5), (3, 2, 5), (2, 4, -5)
    else:
        m1, x1, c1 = rng.randint(2, 4), rng.randint(3, 4), rng.randint(1, 6)
        m3, x3, c3 = rng.randint(2, 5), rng.randint(2, 4), rng.randint(1, 6)
        m4, x4, c4 = rng.randint(2, 4), rng.randint(3, 5), rng.randint(-6, -1)
    y1, y3, y4 = m1 * x1 + c1, m3 * x3 + c3, m4 * x4 + c4
    xs = tuple(range(x1 + 1))
    filled = [m1 * x + c1 for x in xs]
    return [
        question("start_table",
                 ["A line rises by %d for every 1 unit right. When x = %d, y = %d."
                  % (m1, x1, y1),
                  "Complete the table, working backwards, and give the output "
                  "when x = 0."],
                 "%s. The output when x = 0 is %d." % (listing(filled), c1),
                 ["Each step back in x takes %d off y." % m1],
                 table(xs, [None] * x1 + [y1])),
        question("start_substitute",
                 ["The same line: gradient %d, passing through (%d, %d)." % (m1, x1, y1),
                  "Complete %d = %d(%d) + c and find c." % (y1, m1, x1)],
                 "%d = %d + c, so c = %d." % (y1, m1 * x1, c1),
                 ["This is the table's backwards working in one step."]),
        question("start_point",
                 ["A line has gradient %d and passes through (%d, %d)." % (m3, x3, y3),
                  "Put x = %d into %d = %dx + c, then find c." % (x3, y3, m3)],
                 "%d = %d(%d) + c = %d + c, so c = %d." % (y3, m3, x3, m3 * x3, c3),
                 ["The point says where the line has arrived; subtract the change "
                  "built up from x = 0."]),
        question("start_negative",
                 ["A line has gradient %d and passes through (%d, %d)." % (m4, x4, y4),
                  "Find c without a table."],
                 "%d = %d(%d) + c = %d + c, so c = %d." % (y4, m4, x4, m4 * x4, c4),
                 ["c can be negative: the line starts below zero."]),
    ]


def point_equation(code, m, x, y, extra=()):
    c = F(y) - F(m) * x
    need(c.denominator == 1)
    return question(
        code,
        ["Find the equation of the line with gradient %s that passes through %s."
         % (fmt_num(m), fmt_point(x, y))],
        "%d = %s(%d) + c, so c = %d and %s." % (
            y, fmt_num(m), x, c, fmt_equation(m, c)),
        ["Substitute the point into y = %sx + c." % fmt_num(m)] + list(extra))


def s24_gradient_and_point(rng):
    if rng is None:
        rows = ((3, 3, 13), (2, 5, 4), (-2, -3, 1), (F(1, 2), 6, 5))
    else:
        m1, x1, c1 = rng.randint(2, 4), rng.randint(2, 5), rng.randint(1, 6)
        m2, x2, c2 = rng.randint(2, 4), rng.randint(3, 6), rng.randint(-8, -1)
        m3, x3, c3 = rng.randint(-4, -2), rng.randint(-4, -1), rng.randint(-6, 6)
        m4 = rng.choice((F(1, 2), F(1, 3), F(3, 2), F(2, 3)))
        x4 = m4.denominator * rng.randint(1, 3)
        c4 = rng.choice((-3, -2, -1, 1, 2, 3, 4))
        need(c2 + m2 * x2 != 0 and c3 != 0)
        rows = ((m1, x1, m1 * x1 + c1), (m2, x2, m2 * x2 + c2),
                (m3, x3, m3 * x3 + c3), (m4, x4, int(m4 * x4 + c4)))
    codes = ("sub_c_pos", "sub_c_neg", "sub_c_neg_m", "sub_c_frac")
    out = [point_equation(code, m, x, y) for code, (m, x, y) in zip(codes, rows)]
    c = [F(y) - F(m) * x for m, x, y in rows]
    need(c[0] > 0 and c[1] < 0)
    return out


def two_points(p, q):
    return "%s and %s" % (fmt_point(*p), fmt_point(*q))


def gradient_working(p, q):
    """(y2 - y1)/(x2 - x1) = rise/run = m, from p to q, brackets on negatives."""
    def b(v):
        return "(%d)" % v if v < 0 else "%d" % v
    rise, run = q[1] - p[1], q[0] - p[0]
    return "(%d - %s)/(%d - %s) = %s/%s = %s" % (
        q[1], b(p[1]), q[0], b(p[0]), b(rise), b(run), fmt_num(F(rise, run)))


def s25_gradient_from_coordinates(rng):
    tall = (-3, 9)
    if rng is None:
        p1, q1 = (1, 2), (4, 8)
        p2, q2 = (-2, 1), (3, 11)
        p3, q3 = (2, 7), (5, 1)
        p4, q4 = (1, 2), (5, 4)
    else:
        m1, run1 = rng.choice((2, 3)), rng.choice((2, 3))
        p1 = (rng.randint(0, 2), rng.randint(-1, 2))
        q1 = (p1[0] + run1, p1[1] + m1 * run1)
        need(on_grid(*q1, y_range=tall))
        m2 = rng.randint(1, 3)
        p2 = (rng.randint(-4, -1), rng.randint(-3, 3))
        q2 = (rng.randint(1, 4), None)
        q2 = (q2[0], p2[1] + m2 * (q2[0] - p2[0]))
        m3 = rng.randint(-3, -1)
        p3 = (rng.randint(-2, 3), rng.randint(2, 9))
        run3 = rng.randint(2, 4)
        q3 = (p3[0] + run3, p3[1] + m3 * run3)
        top, bottom = rng.choice(((1, 2), (1, 3), (2, 3), (3, 2), (3, 4)))
        k = rng.choice((1, 2))
        p4 = (rng.randint(-3, 2), rng.randint(-3, 3))
        q4 = (p4[0] + bottom * k, p4[1] + top * k)
    rise1, run1 = q1[1] - p1[1], q1[0] - p1[0]
    reverse = gradient_working(q4, p4)
    return [
        question("two_pt_m_pos",
                 ["Plot %s on the grid and draw the horizontal and vertical "
                  "construction between them." % two_points(p1, q1),
                  "Find the change in x, the change in y, then the gradient."],
                 "Change in x = %d, change in y = %d, so m = %d/%d = %s." % (
                     run1, rise1, rise1, run1, fmt_num(F(rise1, run1))),
                 ["The construction is the gradient triangle."],
                 grid(y_range=tall),
                 grid(lines=((F(rise1, run1), p1[1] - F(rise1, run1) * p1[0]),),
                      points=(p1, q1), triangles=(p1 + q1 + (str(run1), str(rise1)),),
                      y_range=tall)),
        question("two_pt_m_neg_x",
                 ["Find the gradient of the line through %s." % two_points(p2, q2),
                  "Work out the change in y and the change in x first."],
                 "m = " + gradient_working(p2, q2) + ".",
                 ["Subtracting a negative x-coordinate adds its size."]),
        question("two_pt_m_neg",
                 ["Find the gradient of the line through %s." % two_points(p3, q3)],
                 "m = " + gradient_working(p3, q3) + ".",
                 ["y falls as x rises, so the gradient is negative."]),
        question("two_pt_m_frac",
                 ["Find the gradient of the line through %s." % two_points(p4, q4),
                  "Then repeat, starting from the other point. Explain why the "
                  "answers agree."],
                 "%s, and the other way %s. Reversing the direction changes the "
                 "sign of both changes, so the fraction is the same." % (
                     gradient_working(p4, q4), reverse),
                 ["Keep the same order on top and bottom: m = (y2 - y1)/(x2 - x1)."]),
    ]


def s26_equation_from_points(rng):
    if rng is None:
        (m1, c1, xa1, xb1) = (3, 2, 1, 4)
        (m2, c2, xb2) = (2, -3, 4)
        (m3, c3, xa3, xb3) = (-2, 5, -2, 2)
        (m4, c4, xa4, xb4) = (2, 4, 3, 5)
    else:
        m1, c1 = rng.randint(2, 4), rng.randint(-4, 5)
        xa1 = rng.randint(1, 3)
        xb1 = xa1 + rng.randint(2, 4)
        m2, c2, xb2 = rng.randint(2, 4), rng.randint(-6, -1), rng.randint(2, 5)
        m3, c3 = rng.randint(-4, -2), rng.randint(1, 7)
        xa3 = rng.randint(-4, -1)
        xb3 = rng.randint(1, 4)
        m4, c4 = rng.randint(2, 4), rng.randint(1, 6)
        xa4 = rng.randint(2, 4)
        xb4 = xa4 + rng.randint(1, 3)
        need(c1 != 0)
    def pt(m, c, x):
        return (x, m * x + c)
    a1, b1 = pt(m1, c1, xa1), pt(m1, c1, xb1)
    a2, b2 = (0, c2), pt(m2, c2, xb2)
    a3, b3 = pt(m3, c3, xa3), pt(m3, c3, xb3)
    a4, b4 = pt(m4, c4, xa4), pt(m4, c4, xb4)
    need(a4[1] != a4[0])

    def finish(a, b, m, c):
        return ("m = %s. Then %d = %d(%d) + c, so c = %d: %s." % (
            gradient_working(a, b), a[1], m, a[0], c, fmt_equation(m, c)))

    def check(b, m, c):
        return "Check with %s: %d(%d) + %d = %d." % (fmt_point(*b), m, b[0], c, b[1])

    return [
        question("two_pt_eq",
                 ["Find the equation of the line through %s." % two_points(a1, b1),
                  "Find m first, then c."],
                 finish(a1, b1, m1, c1), [check(b1, m1, c1)]),
        question("two_pt_eq_c",
                 ["Find the equation of the line through %s." % two_points(a2, b2)],
                 "m = %s. The point (0, %d) is on the y-axis, so c = %d: %s." % (
                     gradient_working(a2, b2), c2, c2, fmt_equation(m2, c2)),
                 ["When one point has x = 0, c can be read straight off.",
                  check(b2, m2, c2)]),
        question("two_pt_eq_neg",
                 ["Find the equation of the line through %s." % two_points(a3, b3)],
                 finish(a3, b3, m3, c3), [check(b3, m3, c3)]),
        question("check_sub_order",
                 ["For the points %s, a student finds m = %d and writes "
                  "%d = %d(%d) + c." % (two_points(a4, b4), m4, a4[0], m4, a4[1]),
                  "Identify the mistake and finish the equation correctly."],
                 "x and y have been swapped. It should be %d = %d(%d) + c, so "
                 "c = %d and %s." % (a4[1], m4, a4[0], c4, fmt_equation(m4, c4)),
                 ["In (x, y) the first number is x: it goes next to m."]),
    ]


def side(a, b):
    """'ax + by' with integer coefficients, as printed."""
    return fmt_implicit(a, b, 0).rsplit(" = ", 1)[0]


def s27_rearranging(rng):
    if rng is None:
        a1, d1 = 3, 7
        b2, m2, c2 = 2, 3, -5
        a3, b3, d3 = 2, 3, 12
        a4, b4, d4 = 4, 2, 10
    else:
        a1, d1 = rng.randint(2, 5), rng.randint(-8, 9)
        b2, m2, c2 = rng.randint(2, 4), rng.randint(2, 4), rng.randint(-5, 5)
        b3 = rng.choice((3, 4, 5))
        a3 = rng.choice([a for a in range(2, 6) if a % b3])
        d3 = b3 * rng.randint(1, 4)
        b4 = rng.choice((2, 3))
        a4, d4 = b4 * rng.randint(1, 3), b4 * rng.randint(-4, 5)
        need(d1 != 0 and c2 != 0 and d4 != 0)
    rows = [
        ("rearrange_add", "y + %dx = %d" % (a1, d1), F(-a1), F(d1),
         ["Subtract %dx from both sides." % a1]),
        ("rearrange_div", "%dy = %s" % (b2, rhs(b2 * m2, b2 * c2)), F(m2), F(c2),
         ["Divide every term by %d." % b2]),
        ("rearrange_both", "%s = %d" % (side(a3, b3), d3), F(-a3, b3), F(d3, b3),
         ["Subtract %dx from both sides: %dy = %s." % (a3, b3, rhs(-a3, d3)),
          "Divide every term by %d." % b3]),
        ("rearrange_neg_y", "%s = %d" % (side(a4, -b4), d4), F(a4, b4), F(-d4, b4),
         ["Subtract %dx from both sides: -%dy = %s." % (a4, b4, rhs(-a4, d4)),
          "Divide every term by -%d: the signs change." % b4]),
    ]
    return [question(code,
                     ["Write %s in the form y = mx + c." % text,
                      "State the gradient and the y-intercept."],
                     "%s. Gradient %s, y-intercept %s." % (
                         fmt_equation(m, c), fmt_num(m), fmt_num(c)),
                     steps)
            for code, text, m, c, steps in rows]


def s28_what_stays_the_same(rng):
    if rng is None:
        m1, c1a, c1b = 2, 1, -3
        m2, c2a, c2b = -1, 3, -1
        m3, c3, k3, c3b, c3x = 3, 1, 2, 2, 2
        m4, c4, k4 = 2, 3, 2
        order = (0, 1, 2)
    else:
        m1 = rng.choice((1, 2, 3))
        c1a, c1b = rng.sample((-4, -3, -2, -1, 1, 2, 3, 4), 2)
        m2 = rng.choice((-1, -2))
        c2a, c2b = rng.sample((-4, -3, -2, -1, 1, 2, 3, 4), 2)
        m3, k3 = rng.randint(2, 4), rng.randint(2, 3)
        c3, c3b, c3x = rng.sample((-3, -2, -1, 1, 2, 3, 4), 3)
        m4, c4, k4 = rng.randint(2, 4), rng.randint(1, 5), rng.randint(2, 3)
        order = tuple(rng.sample((0, 1, 2), 3))
        need(abs(c1a - c1b) >= 2 and abs(c2a - c2b) >= 2)
    for m, c in ((m1, c1a), (m1, c1b), (m2, c2a), (m2, c2b)):
        readable(m, c)
    trio = [fmt_equation(m3, c3),
            "%dy = %s" % (k3, rhs(k3 * m3, k3 * c3b)),
            fmt_equation(-m3, c3x)]
    shown = [trio[i] for i in order]
    same = "%dy = %s" % (k4, rhs(k4 * m4, k4 * c4))
    return [
        question("parallel_see",
                 ["Find the gradient of line A and of line B.",
                  "What do you notice about the two lines?"],
                 "Both gradients are %d. The lines are parallel: they never meet." % m1,
                 ["Equal gradients, different y-intercepts (%d and %d)." % (c1a, c1b)],
                 grid(lines=((m1, c1a, "A"), (m1, c1b, "B"))),
                 grid(lines=((m1, c1a, "A"), (m1, c1b, "B")),
                      points=((0, c1a), (0, c1b)))),
        question("parallel_see",
                 ["Find the gradient and the y-intercept of line A and of line B."],
                 "A: m = %d, c = %d. B: m = %d, c = %d. Same gradient, different "
                 "intercepts." % (m2, c2a, m2, c2b),
                 ["Parallel lines share m; c tells them apart."],
                 grid(lines=((m2, c2a, "A"), (m2, c2b, "B"))),
                 grid(lines=((m2, c2a, "A"), (m2, c2b, "B")),
                      points=((0, c2a), (0, c2b)))),
        question("parallel_identify",
                 ["Which two of these lines are parallel?", "; ".join(shown)],
                 "%s and %s: %s is %s, so both have gradient %d." % (
                     trio[0], trio[1], trio[1], fmt_equation(m3, c3b), m3),
                 ["Rearrange into y = mx + c before comparing gradients."]),
        question("check_same_line",
                 ["A student says %s and %s are two different parallel lines."
                  % (fmt_equation(m4, c4), same),
                  "Do you agree? Explain."],
                 "No. Dividing %s by %d gives %s: they are two descriptions of the "
                 "same line." % (same, k4, fmt_equation(m4, c4)),
                 ["Parallel lines need the same gradient and a different intercept."]),
    ]


def parallel_through(code, prompt_line, m, x, y, steps):
    c = F(y) - F(m) * x
    need(c.denominator == 1)
    return question(code,
                    ["Find the equation of the line parallel to %s that passes "
                     "through %s." % (prompt_line, fmt_point(x, y))],
                    "Gradient %s. %d = %s(%d) + c, so c = %d and %s." % (
                        fmt_num(m), y, fmt_num(m), x, c, fmt_equation(m, c)),
                    steps + ["The original c is not used: the new line passes "
                             "through a different point."]), c


def s29_parallel_line(rng):
    if rng is None:
        m1, c1, new1 = 3, -4, 5
        m2, c2, (x2, y2) = 2, 5, (3, 1)
        a3, d3, (x3, y3) = 2, 7, (-2, 5)
        (p4, q4), d4, (x4, y4) = (3, 2), -8, (4, 9)
    else:
        m1, c1 = rng.randint(2, 5), rng.randint(-6, 6)
        new1 = rng.choice([v for v in range(-6, 7) if v not in (c1, 0)])
        m2, c2 = rng.randint(2, 4), rng.randint(-5, 6)
        x2, y2 = rng.randint(1, 5), rng.randint(-5, 9)
        a3, d3 = rng.randint(2, 4), rng.randint(-6, 9)
        x3, y3 = rng.randint(-4, 2), rng.randint(-4, 9)
        p4, q4 = rng.choice(((3, 2), (1, 2), (5, 2), (2, 3)))
        d4 = q4 * rng.randint(-5, 4)
        x4 = q4 * rng.randint(-2, 3)
        y4 = rng.randint(-6, 9)
    q1 = question("parallel_intercept",
                  ["Write the equation of a line parallel to %s with y-intercept %d."
                   % (fmt_equation(m1, c1), new1)],
                  fmt_equation(m1, new1),
                  ["Parallel: keep m = %d. Change c to %d." % (m1, new1)])
    q2, c_2 = parallel_through("parallel_point", fmt_equation(m2, c2), m2, x2, y2,
                               ["Parallel lines share m = %d." % m2])
    q3, c_3 = parallel_through("parallel_rearrange", "%s = %d" % (side(a3, 1), d3),
                               -a3, x3, y3,
                               ["Rearrange: y = %s, so m = %d." % (rhs(-a3, d3), -a3)])
    m4 = F(p4, q4)
    q4_row, c_4 = parallel_through("parallel_rearrange",
                                   "%dy = %s" % (q4, rhs(p4, d4)), m4, x4, y4,
                                   ["Divide by %d: m = %s." % (q4, fmt_num(m4))])
    need(m2 * x2 + c2 != y2 and -a3 * x3 + d3 != y3 and m4 * x4 + F(d4, q4) != y4)
    return [q1, q2, q3, q4_row]


def s30_foundation_review(rng):
    if rng is None:
        m1, c1 = F(-1, 2), 2
        (a2, d2), (x2, y2) = (2, 9), (3, 3)
        (m3, c3, xa3, xb3) = (3, 1, 1, 3)
        (a4, d4), (x4, y4) = (3, 5), (2, 1)
    else:
        m1 = rng.choice((F(-1, 2), F(1, 2), F(-2, 3), F(2, 3), F(-3, 2)))
        c1 = rng.choice((-2, -1, 1, 2, 3))
        a2, x2 = rng.randint(2, 4), rng.randint(1, 4)
        y2 = rng.randint(-3, 6)
        d2 = a2 * x2 + y2 + rng.choice((0, 0, -1, 1, 2))
        m3, c3 = rng.choice((-3, -2, 2, 3, 4)), rng.randint(-4, 5)
        xa3 = rng.randint(-2, 2)
        xb3 = xa3 + rng.randint(2, 3)
        a4, d4 = rng.randint(2, 4), rng.randint(-5, 8)
        x4, y4 = rng.randint(-2, 3), rng.randint(-4, 6)
    readable(m1, c1)
    on = a2 * x2 + y2 == d2
    a3, b3 = (xa3, m3 * xa3 + c3), (xb3, m3 * xb3 + c3)
    c4 = y4 + a4 * x4
    need(c4 != d4)
    return [
        question("review_graph", ["Find the equation of this line."],
                 equation_answer(m1, c1), [],
                 grid(lines=((m1, c1),)), worked_reading(m1, c1)),
        question("review_member",
                 ["Does %s lie on %s = %d? Explain." % (
                     fmt_point(x2, y2), side(a2, 1), d2)],
                 ("Yes: %d(%d) + %d = %d." if on else "No: %d(%d) + %d = %d, not %d.")
                 % ((a2, x2, y2, d2) if on else (a2, x2, y2, a2 * x2 + y2, d2)),
                 ["Substitute both coordinates into the equation."]),
        question("review_two_pts",
                 ["Find the equation of the line through %s." % two_points(a3, b3)],
                 "m = %s, c = %d: %s." % (gradient_working(a3, b3), c3,
                                          fmt_equation(m3, c3)),
                 []),
        question("review_parallel",
                 ["Find the equation of the line parallel to %s = %d that passes "
                  "through %s." % (side(a4, 1), d4, fmt_point(x4, y4))],
                 "Gradient %d. %d = %d(%d) + c, so c = %d and %s." % (
                     -a4, y4, -a4, x4, c4, fmt_equation(-a4, c4)),
                 []),
    ]


# ---- Block E: perpendicular lines (stages 31-34) ----------------------

def clockwise(a, b):
    return b, -a


def anticlockwise(a, b):
    return -b, a


def slope(a, b):
    return F(b, a)


def movement(a, b):
    return "%d %s and %d %s" % (abs(a), "right" if a > 0 else "left",
                                abs(b), "up" if b > 0 else "down")


def s31_quarter_turn(rng):
    if rng is None:
        (a1, b1), (a2, b2), (a3, b3) = (3, 2), (4, 1), (2, -3)
    else:
        a1, b1 = rng.sample((1, 2, 3, 4), 2)
        a2, b2 = rng.choice(((4, 1), (3, 1), (4, 3), (3, 2), (2, 1)))
        a3, b3 = rng.choice(((2, -3), (1, -3), (3, -4), (1, -4), (3, -2)))
    o = (0, 0)
    c1 = clockwise(a1, b1)
    c2 = clockwise(a2, b2)
    c3 = anticlockwise(a3, b3)
    for a, b in ((a1, b1), c1, (a2, b2), c2, (a3, b3), c3):
        need(on_grid(a, b) and a != 0 and b != 0)
    pairs = ((slope(a1, b1), slope(*c1)), (slope(a2, b2), slope(*c2)),
             (slope(a3, b3), slope(*c3)))
    q1 = question(
        "quarter_turn_read",
        ["OA and OB meet at a right angle at O.",
         "Describe the horizontal and vertical movement from O to A and from "
         "O to B. Find the gradient of OA and of OB."],
        "O to A: %s, gradient %s. O to B: %s, gradient %s." % (
            movement(a1, b1), fmt_num(pairs[0][0]), movement(*c1), fmt_num(pairs[0][1])),
        ["A quarter turn swaps the horizontal and vertical lengths and changes "
         "one sign."],
        grid(points=((0, 0, "O"), (a1, b1, "A"), c1 + ("B",)),
             segments=((0, 0, a1, b1), (0, 0) + c1),
             right_angles=((0, 0, a1, b1) + c1,)))
    q2 = question(
        "quarter_turn_clockwise",
        ["A movement is %s. It is drawn from O." % movement(a2, b2),
         "Turn it a quarter turn clockwise about O. Describe the new movement "
         "and give both gradients."],
        "%s. Gradients %s and %s." % (
            movement(*c2).capitalize(), fmt_num(pairs[1][0]), fmt_num(pairs[1][1])),
        ["Clockwise: (a, b) becomes (b, -a)."],
        grid(points=((0, 0, "O"),), segments=((0, 0, a2, b2),)),
        grid(points=((0, 0, "O"),), segments=((0, 0, a2, b2), (0, 0) + c2),
             right_angles=((0, 0, a2, b2) + c2,)))
    q3 = question(
        "quarter_turn_anticlockwise",
        ["A movement is %s. It is drawn from O." % movement(a3, b3),
         "Turn it a quarter turn anticlockwise about O. Describe the new "
         "movement and give both gradients."],
        "%s. Gradients %s and %s." % (
            movement(*c3).capitalize(), fmt_num(pairs[2][0]), fmt_num(pairs[2][1])),
        ["Anticlockwise: (a, b) becomes (-b, a)."],
        grid(points=((0, 0, "O"),), segments=((0, 0, a3, b3),)),
        grid(points=((0, 0, "O"),), segments=((0, 0, a3, b3), (0, 0) + c3),
             right_angles=((0, 0, a3, b3) + c3,)))
    q4 = question(
        "perp_product",
        ["Multiply each pair of gradients from the three questions above.",
         "What do you notice?"],
        "; ".join("(%s)(%s) = -1" % (fmt_num(p), fmt_num(q)) for p, q in pairs)
        + ". Every product is -1.",
        ["For a movement (a, b), a quarter turn gives (b, -a), and "
         "(b/a)(-a/b) = -1.",
         "Horizontal and vertical lines are perpendicular too, but the "
         "vertical gradient is undefined, so the product cannot be used."])
    return [q1, q2, q3, q4]


def perpendicular(m):
    return -1 / F(m)


def s32_perpendicular_gradients(rng):
    if rng is None:
        ints, fracs = (4, -3), (F(2, 5), F(-3, 2))
        kinds = ("parallel", "perpendicular", "neither")
        par, perp, neither = (3, 1, -2), (2, 3, 8), (-4, 1, F(1, 2), 5)
        claim = 3
    else:
        ints = (rng.randint(2, 6), -rng.randint(2, 6))
        fracs = (rng.choice((F(2, 5), F(3, 4), F(2, 3), F(1, 4))),
                 rng.choice((F(-3, 2), F(-5, 3), F(-4, 5), F(-1, 3))))
        kinds = tuple(rng.sample(("parallel", "perpendicular", "neither"), 3))
        par = (rng.randint(2, 4), rng.randint(-3, 3), rng.randint(-5, 5))
        perp = (rng.randint(2, 4), rng.randint(-3, 3), rng.randint(-8, 8))
        p, r = rng.choice(((-4, F(1, 2)), (3, F(1, 3)), (-2, F(-1, 2)), (2, F(1, 2))))
        neither = (p, rng.randint(-3, 3), r, rng.randint(-5, 5))
        claim = rng.randint(2, 5)
        need(par[1] != par[2])
    pairs = {
        "parallel": ("%s and %s" % (fmt_equation(par[0], par[1]), fmt_equation(par[0], par[2])),
                     "parallel (equal gradients)"),
        "perpendicular": ("%s and %dy = %s" % (fmt_equation(perp[0], perp[1]),
                                               perp[0], rhs(-1, perp[2])),
                          "perpendicular (product -1)"),
        "neither": ("%s and %s" % (fmt_equation(neither[0], neither[1]),
                                   fmt_equation(neither[2], neither[3])),
                    "neither (product %s)" % fmt_num(neither[0] * neither[2])),
    }
    need(neither[0] * neither[2] != -1 and neither[0] != neither[2])
    letters = "abc"
    return [
        question("perp_m_int",
                 ["Find the gradient of a line perpendicular to a line with "
                  "gradient %d, and to one with gradient %d." % ints],
                 "%s and %s." % tuple(fmt_num(perpendicular(m)) for m in ints),
                 ["Flip the gradient and change its sign: the product is -1."]),
        question("perp_m_frac",
                 ["Find the gradient of a line perpendicular to a line with "
                  "gradient %s, and to one with gradient %s."
                  % tuple(fmt_num(m) for m in fracs)],
                 "%s and %s." % tuple(fmt_num(perpendicular(m)) for m in fracs),
                 ["Turn the fraction upside down and change the sign."]),
        question("perp_classify",
                 ["For each pair, decide whether the lines are parallel, "
                  "perpendicular or neither."]
                 + ["%s. %s" % (letters[i], pairs[k][0]) for i, k in enumerate(kinds)],
                 "; ".join("%s. %s" % (letters[i], pairs[k][1])
                           for i, k in enumerate(kinds)) + ".",
                 ["Rearrange into y = mx + c, then compare the gradients and "
                  "their product."]),
        question("check_perp_m",
                 ["A student says gradients %d and 1/%d are perpendicular." % (claim, claim),
                  "Explain the mistake."],
                 "Their product is 1, not -1. The perpendicular gradient is -1/%d." % claim,
                 ["Perpendicular gradients multiply to -1: flip and change the sign."]),
    ]


def perpendicular_through(code, given, m, x, y, extra=(), worked=None):
    n = perpendicular(m)
    c = F(y) - n * x
    need(c.denominator == 1)
    return question(
        code,
        ["Find the equation of the line perpendicular to %s that passes "
         "through %s." % (given, fmt_point(x, y))],
        "Gradient %s. %d = %s(%d) + c, so c = %d and %s." % (
            fmt_num(n), y, fmt_num(n), x, c, fmt_equation(n, c)),
        ["The perpendicular gradient is %s, because (%s)(%s) = -1." % (
            fmt_num(n), fmt_num(m), fmt_num(n))] + list(extra),
        None, worked)


SHORTEST = ("Why the perpendicular is the shortest route: it meets the line "
            "at F. For any other point T on the line, the triangle from the "
            "given point to F and T has a right angle at F, so the route to T "
            "is the hypotenuse and is longer.")


def s33_perpendicular_line(rng):
    if rng is None:
        (m1, c1, x1, y1) = (2, 3, 4, 5)
        (k2, c2, x2, y2) = (3, 4, 2, 1)
        (m3, c3, x3, y3) = (F(2, 3), -1, 4, -2)
        (a4, b4, d4, x4, y4) = (3, 2, 8, 6, 1)
    else:
        m1, c1 = rng.choice((2, 3, -2, -3)), rng.randint(-3, 4)
        x1, y1 = abs(m1) * rng.randint(-1, 2), rng.randint(-4, 5)
        k2, c2 = rng.randint(2, 4), rng.randint(-3, 5)
        x2, y2 = rng.randint(-2, 3), rng.randint(-4, 5)
        m3 = rng.choice((F(2, 3), F(3, 2), F(-2, 3), F(3, 4), F(-3, 4)))
        c3 = rng.randint(-3, 3)
        x3, y3 = abs(m3.numerator) * rng.randint(-1, 2), rng.randint(-4, 4)
        a4, b4 = rng.choice(((3, 2), (2, 3), (1, 2), (4, 3), (2, 5)))
        d4 = rng.randint(-6, 10)
        x4, y4 = a4 * rng.randint(-1, 2), rng.randint(-4, 5)
        need(m1 * x1 + c1 != y1)
    m2 = F(-1, k2)
    m4 = F(-a4, b4)
    worked = None
    if on_grid(x1, y1):
        n = perpendicular(m1)
        worked = grid(lines=((m1, c1), (n, F(y1) - n * x1)), points=((x1, y1, "P"),))
    return [
        perpendicular_through("perp_eq_int", fmt_equation(m1, c1), m1, x1, y1,
                              (SHORTEST,), worked),
        perpendicular_through("perp_eq_unit_frac", fmt_equation(m2, c2), m2, x2, y2),
        perpendicular_through("perp_eq_frac", fmt_equation(m3, c3), m3, x3, y3),
        perpendicular_through("perp_eq_rearrange", "%s = %d" % (side(a4, b4), d4),
                              m4, x4, y4,
                              ("Rearrange first: y = %s, so the gradient is %s."
                               % (rhs(m4, F(d4, b4)), fmt_num(m4)),)),
    ]


def s34_information(rng):
    if rng is None:
        (p1, q1), (p2, q2) = ((2, 5), (6, 13)), ((1, 2), (5, 4))
        m2, d2, pt2 = 3, 4, (1, -2)
        mid3 = (3, 3)
        m4, c4, x4 = 2, 1, 4
        y4 = 5
    else:
        m1 = rng.randint(2, 4)
        x0 = rng.randint(1, 3)
        p1 = (x0, m1 * x0 + rng.randint(-3, 3))
        q1 = (x0 + rng.randint(2, 4), None)
        q1 = (q1[0], p1[1] + m1 * (q1[0] - p1[0]))
        m2, d2 = rng.randint(2, 4), 2 * rng.randint(-3, 3)
        pt2 = (rng.randint(-2, 3), rng.randint(-4, 4))
        run, rise = rng.choice(((4, 2), (2, 4), (3, 1), (2, 6), (4, -2)))
        start = (rng.randint(-2, 2), rng.randint(-2, 2))
        p2, q2 = start, (start[0] + run, start[1] + rise)
        mid3 = (rng.randint(-2, 4), rng.randint(-2, 4))
        m4, c4 = rng.randint(2, 4), rng.randint(-3, 4)
        x4 = m4 * rng.randint(1, 2)
        y4 = rng.randint(-3, 6)
        need(m2 * pt2[0] + F(d2, 2) != pt2[1])
    m1 = F(q1[1] - p1[1], q1[0] - p1[0])
    segment = F(q2[1] - p2[1], q2[0] - p2[0])
    n4 = perpendicular(m4)
    c_new = F(y4) - n4 * x4
    need(c_new.denominator == 1 and m4 * x4 + c4 != y4)
    return [
        question("route_two_pts",
                 ["A line passes through %s." % two_points(p1, q1),
                  "Find its gradient and say which point you could use to find c. "
                  "Do not finish the equation."],
                 "m = %s. Either point can be used for c." % gradient_working(p1, q1),
                 ["Both points lie on the line."]),
        question("route_parallel",
                 ["A line is parallel to 2y - %dx = %d and passes through %s." % (
                     2 * m2, d2, fmt_point(*pt2)),
                  "Find its gradient and say which point you would use. Do not "
                  "finish the equation."],
                 "Rearrange: y = %s, so m = %d. Use %s." % (
                     rhs(m2, F(d2, 2)), m2, fmt_point(*pt2)),
                 ["The given line's own point is not on the new line."]),
        question("route_perp_seg",
                 ["A line is perpendicular to the segment joining %s and passes "
                  "through %s." % (two_points(p2, q2), fmt_point(*mid3)),
                  "Find the gradient you need and the point you would use. Do not "
                  "finish the equation."],
                 "Segment gradient %s, so the gradient needed is %s. Use %s." % (
                     fmt_num(segment), fmt_num(perpendicular(segment)),
                     fmt_point(*mid3)),
                 ["Two steps for m: the segment's gradient, then its perpendicular."]),
        question("judge_perp_full",
                 ["Check this solution for the line perpendicular to %s through %s:"
                  % (fmt_equation(m4, c4), fmt_point(x4, y4)),
                  "m = %s; %d = (%s)(%d) + c; c = %d; %s" % (
                      fmt_num(n4), y4, fmt_num(n4), x4, c_new, fmt_equation(n4, c_new)),
                  "Is it correct? Explain how you checked."],
                 "It is completely correct. (%d)(%s) = -1, and putting x = %d into "
                 "%s gives y = %d." % (m4, fmt_num(n4), x4, fmt_equation(n4, c_new), y4),
                 ["Check the gradient product and that the point fits."]),
    ]


# ---- Block F: connected coordinate geometry (stages 35-42) ------------

def middle(p, q):
    return (F(p[0] + q[0], 2), F(p[1] + q[1], 2))


def s35_middle(rng):
    if rng is None:
        a1, b1 = (1, 2), (5, 2)
        a2, b2 = (-2, 1), (-2, 5)
        a3, b3 = (-2, -1), (4, 3)
        a4, b4 = (2, 4), (8, 10)
    else:
        y, x = rng.randint(-4, 4), rng.randint(-4, 0)
        a1, b1 = (x, y), (x + 2 * rng.randint(1, 4), y)
        x, y = rng.choice((-4, -3, -2, -1, 1, 2, 3, 4)), rng.randint(-4, 0)
        a2, b2 = (x, y), (x, y + 2 * rng.randint(1, 4))
        a3 = (rng.randint(-4, 0), rng.randint(-4, 0))
        b3 = (a3[0] + 2 * rng.randint(2, 4), a3[1] + 2 * rng.randint(1, 4))
        a4 = (rng.randint(-3, 6), rng.randint(-3, 6))
        b4 = (a4[0] + 2 * rng.randint(1, 5), a4[1] + 2 * rng.randint(1, 5))
    for p in (a1, b1, a2, b2, a3, b3):
        need(on_grid(*p))
    m1, m2, m3, m4 = (middle(a, b) for a, b in ((a1, b1), (a2, b2), (a3, b3), (a4, b4)))
    half = (F(b3[0] - a3[0], 2), F(b3[1] - a3[1], 2))

    def drawn(a, b, m=None):
        marks = [a, b] + ([tuple(int(v) for v in m)] if m else [])
        return grid(points=marks, segments=(a + b,))

    ask = "Mark the midpoint and give its coordinates."
    return [
        question("midpoint_horizontal", ["Points %s are marked." % two_points(a1, b1), ask],
                 fmt_point(*m1), ["Halfway across: the y-coordinate stays %d." % a1[1]],
                 drawn(a1, b1), drawn(a1, b1, m1)),
        question("midpoint_vertical", ["Points %s are marked." % two_points(a2, b2), ask],
                 fmt_point(*m2), ["Halfway up: the x-coordinate stays %d." % a2[0]],
                 drawn(a2, b2), drawn(a2, b2, m2)),
        question("midpoint_grid",
                 ["Points %s are marked." % two_points(a3, b3),
                  "Find the midpoint. Describe the movement from each end to it."],
                 "%s. Half of the movement (%d, %d) is (%s, %s): from %s go %s." % (
                     fmt_point(*m3), b3[0] - a3[0], b3[1] - a3[1],
                     fmt_num(half[0]), fmt_num(half[1]), fmt_point(*a3),
                     movement(int(half[0]), int(half[1]))),
                 ["The midpoint is halfway along the movement from one end to the other."],
                 drawn(a3, b3), drawn(a3, b3, m3)),
        question("midpoint_std",
                 ["Without a diagram, find the midpoint of %s." % two_points(a4, b4)],
                 fmt_point(*m4),
                 ["Average the x-coordinates and average the y-coordinates."]),
    ]


def s36_midpoints_reverse(rng):
    if rng is None:
        a1, b1 = (-3, 5), (7, -1)
        a2, b2 = (1, 2), (6, 9)
        a3, m3 = (1, 7), (4, 3)
    else:
        a1 = (rng.randint(-5, -1), rng.randint(1, 6))
        b1 = (a1[0] + 2 * rng.randint(2, 5), a1[1] - 2 * rng.randint(1, 4))
        a2 = (rng.randint(-2, 3), rng.randint(-2, 3))
        b2 = (a2[0] + rng.choice((3, 5, 7)), a2[1] + rng.choice((3, 5, 7)))
        a3 = (rng.randint(-3, 3), rng.randint(-2, 8))
        m3 = (a3[0] + rng.choice((-3, -2, 2, 3, 4)), a3[1] + rng.choice((-4, -3, 3, 2)))
        need(a3 != (0, 0))
    b3 = (2 * m3[0] - a3[0], 2 * m3[1] - a3[1])
    step = (m3[0] - a3[0], m3[1] - a3[1])
    return [
        question("midpoint_negative", ["Find the midpoint of %s." % two_points(a1, b1)],
                 fmt_point(*middle(a1, b1)),
                 ["Average each coordinate; take care with the negatives."]),
        question("midpoint_half", ["Find the midpoint of %s." % two_points(a2, b2)],
                 fmt_point(*middle(a2, b2)),
                 ["An odd total gives a half: leave it as an exact fraction."]),
        question("midpoint_reverse",
                 ["A is %s. M%s is the midpoint of AB." % (fmt_point(*a3), fmt_point(*m3)),
                  "Find B."],
                 "From A to M is (%d, %d). Repeat that movement from M: B = %s." % (
                     step[0], step[1], fmt_point(*b3)),
                 ["M is halfway, so B is the same movement again past M."]),
        question("check_double_midpoint",
                 ["A student finds B by doubling the coordinates of M, whenever M is "
                  "the midpoint of AB.",
                  "When does this give the right answer? Explain."],
                 "Only when A is the origin. In general B = 2M - A, one coordinate "
                 "at a time.",
                 ["Doubling M is the movement from the origin to M repeated."]),
    ]


def bisector_answer(a, b):
    m = middle(a, b)
    g = F(b[1] - a[1], b[0] - a[0])
    n = perpendicular(g)
    c = m[1] - n * m[0]
    return m, g, n, c


def bisector_figure(a, b, worked):
    m, g, n, c = bisector_answer(a, b)
    mid = tuple(int(v) for v in m)
    if not worked:
        return grid(points=(a + ("A",), b + ("B",)), segments=(a + b,))
    arm = (mid[0] - (b[1] - a[1]), mid[1] + (b[0] - a[0]))
    return grid(lines=((n, c),), points=(a + ("A",), b + ("B",), mid + ("M",)),
                segments=(a + mid + (1,), mid + b + (1,)),
                right_angles=(mid + b + arm,))


def s37_bisectors(rng):
    if rng is None:
        a1, b1 = (-3, -1), (3, 3)
        a2, b2 = (1, 2), (5, 10)
        a3, b3 = (2, 1), (6, 5)
        a4, b4 = (-2, 4), (4, 0)
    else:
        a1 = (rng.randint(-4, -1), rng.randint(-4, 0))
        b1 = (a1[0] + 2 * rng.randint(2, 3), a1[1] + 2 * rng.randint(1, 3))
        a2 = (rng.randint(-2, 3), rng.randint(-2, 3))
        g2 = rng.choice((2, 3, -2))
        b2 = (a2[0] + 2 * rng.randint(1, 2), None)
        b2 = (b2[0], a2[1] + g2 * (b2[0] - a2[0]))
        a3 = (rng.randint(-3, 3), rng.randint(-3, 3))
        s3 = rng.choice((2, 4, 6))
        b3 = (a3[0] + s3, a3[1] + rng.choice((s3, -s3)))
        a4 = (rng.randint(-3, 0), rng.randint(1, 5))
        b4 = (a4[0] + 2 * rng.randint(2, 3), a4[1] - 2 * rng.randint(1, 2))
    for p in (a1, b1):
        need(on_grid(*p))
    m1 = middle(a1, b1)
    worked = bisector_figure(a1, b1, True)

    def full(a, b):
        m, g, n, c = bisector_answer(a, b)
        return ("Midpoint %s, gradient of AB %s, perpendicular gradient %s: %s." % (
            fmt_point(*m), fmt_num(g), fmt_num(n), fmt_equation(n, c)))

    m4, g4, n4, c4 = bisector_answer(a4, b4)
    wrong_c = F(a4[1]) - n4 * a4[0]
    need(wrong_c != c4)
    return [
        question("bisector_sketch",
                 ["A%s and B%s are joined." % (fmt_point(*a1), fmt_point(*b1)),
                  "Mark the midpoint and sketch the perpendicular bisector. No "
                  "equation is needed."],
                 "Midpoint %s; a line through it at right angles to AB." % fmt_point(*m1),
                 ["The perpendicular bisector cuts AB in half at a right angle."],
                 bisector_figure(a1, b1, False), worked),
        question("bisector_scaffold",
                 ["A%s, B%s." % (fmt_point(*a2), fmt_point(*b2)),
                  "Find the midpoint, the gradient of AB, the perpendicular gradient "
                  "and the equation of the perpendicular bisector."],
                 full(a2, b2), ["The bisector passes through the midpoint."]),
        question("bisector_std",
                 ["Find the perpendicular bisector of A%s and B%s." % (
                     fmt_point(*a3), fmt_point(*b3))],
                 full(a3, b3), ["Midpoint, then perpendicular gradient, then c."]),
        question("check_bisector",
                 ["For A%s and B%s, a student correctly finds the perpendicular "
                  "gradient %s, then substitutes A to find c." % (
                      fmt_point(*a4), fmt_point(*b4), fmt_num(n4)),
                  "Explain the mistake and repair it."],
                 "The bisector passes through the midpoint M%s, not A. %s = %s(%s) + c, "
                 "so c = %s: %s." % (fmt_point(*m4), fmt_num(m4[1]), fmt_num(n4),
                                     fmt_num(m4[0]), fmt_num(c4), fmt_equation(n4, c4)),
                 ["A perpendicular through A is a different line."]),
    ]


def meet(m1, c1, m2, c2):
    x = F(c2 - c1) / F(m1 - m2)
    return x, F(m1) * x + c1


def s38_where_lines_meet(rng):
    if rng is None:
        (m1, c1), (m2, c2) = (1, 1), (-1, 5)
        (m3, c3), (m4, c4) = (2, 1), (-2, 5)
    else:
        xi, yi = rng.randint(1, 3), rng.randint(1, 4)
        m1, m2 = rng.choice((1, 2)), rng.choice((-1, -2))
        c1, c2 = yi - m1 * xi, yi - m2 * xi
        xj, yj = rng.randint(-2, 3), rng.randint(-2, 5)
        m3, m4 = rng.choice((1, 2, 3)), rng.choice((-1, -2, -3))
        c3, c4 = yj - m3 * xj, yj - m4 * xj
        need((xj, yj) != (xi, yi))
    xi, yi = meet(m1, c1, m2, c2)
    need(xi.denominator == 1 and 0 <= xi <= 3 and on_grid(xi, yi))
    for m, c in ((m1, c1), (m2, c2)):
        readable(m, c)
    first, second = fmt_equation(m1, c1), fmt_equation(m2, c2, reversed_order=(m2 < 0))
    xs = (0, 1, 2, 3)
    xk, yk = meet(m3, c3, m4, c4)
    need(xk.denominator == 1)
    return [
        question("intersection_graph",
                 ["The graph shows %s and %s." % (first, second),
                  "Read the coordinates of the point where they cross."],
                 fmt_point(xi, yi),
                 ["At the crossing, one input gives the same output on both lines."],
                 grid(lines=((m1, c1), (m2, c2))),
                 grid(lines=((m1, c1), (m2, c2)), points=((int(xi), int(yi)),))),
        question("intersection_table",
                 ["Complete a table of values for %s and for %s, using x = 0, 1, 2 "
                  "and 3." % (first, second),
                  "Which input gives the same output for both rules?"],
                 "%s: %s. %s: %s. Input %d gives %d on both." % (
                     first, listing(m1 * x + c1 for x in xs),
                     second, listing(m2 * x + c2 for x in xs), xi, yi),
                 ["The same input and the same output: that is the crossing point."]),
        question("intersection_solve",
                 ["For the same two lines, solve %s = %s." % (rhs(m1, c1),
                                                             second.split("= ")[1]),
                  "Explain what your answer means."],
                 "x = %d. Putting it into either equation gives y = %d, so the lines "
                 "cross at %s." % (xi, yi, fmt_point(xi, yi)),
                 ["Setting the outputs equal finds the input they share."]),
        question("intersection_eq",
                 ["Find where %s and %s cross." % (
                     fmt_equation(m3, c3), fmt_equation(m4, c4))],
                 "%s = %s, so x = %d and y = %d: %s." % (
                     rhs(m3, c3), rhs(m4, c4), xk, yk, fmt_point(xk, yk)),
                 ["Equate the two right-hand sides."]),
    ]


def s39_intersections(rng):
    if rng is None:
        (m1, c1), (m2, c2) = (3, -4), (1, 6)
        (m3, c3), (m4, c4) = (2, 1), (-1, 5)
        m5, c5, c6 = 3, 1, -2
        m7, c7, k7 = 2, 3, 2
    else:
        xi, yi = rng.randint(2, 6), rng.randint(-3, 12)
        m1, m2 = rng.choice(((3, 1), (4, 2), (5, 2), (3, -1)))
        c1, c2 = yi - m1 * xi, yi - m2 * xi
        m3, m4 = rng.choice(((2, -1), (1, -2), (3, -1), (2, -2), (4, 1)))
        c3, c4 = rng.randint(-3, 3), rng.randint(-2, 6)
        m5 = rng.randint(2, 4)
        c5, c6 = rng.sample((-4, -3, -2, -1, 1, 2, 3, 4), 2)
        m7, c7, k7 = rng.randint(2, 4), rng.randint(1, 5), rng.randint(2, 3)
    x1, y1 = meet(m1, c1, m2, c2)
    x2, y2 = meet(m3, c3, m4, c4)
    need(x1.denominator == 1 and x2.denominator > 1)
    same = "%dy = %s" % (k7, rhs(k7 * m7, k7 * c7))
    return [
        question("intersection_algebra",
                 ["Find the point where %s and %s meet." % (
                     fmt_equation(m1, c1), fmt_equation(m2, c2))],
                 "Setting %s equal to %s gives x = %d, then y = %d: %s." % (
                     rhs(m1, c1), rhs(m2, c2), x1, y1, fmt_point(x1, y1)),
                 []),
        question("intersection_fraction",
                 ["Find the point where %s and %s meet. Give exact values." % (
                     fmt_equation(m3, c3), fmt_equation(m4, c4, reversed_order=(m4 < 0)))],
                 "Setting %s equal to %s gives x = %s, then y = %s: %s." % (
                     rhs(m3, c3), rhs(m4, c4), fmt_num(x2), fmt_num(y2),
                     fmt_point(x2, y2)),
                 ["The crossing need not be at whole numbers."]),
        question("intersection_none",
                 ["Without drawing, explain why %s and %s do not meet." % (
                     fmt_equation(m5, c5), fmt_equation(m5, c6))],
                 "Same gradient, different intercepts: the lines are parallel. "
                 "Setting %s = %s gives %d = %d, which is impossible." % (
                     rhs(m5, c5), rhs(m5, c6), c5, c6),
                 ["Linked to Linear equations: no solution."]),
        question("check_identical_lines",
                 ["A student says %s and %s have no common points because their "
                  "gradients are equal." % (fmt_equation(m7, c7), same),
                  "Is the student correct? Explain."],
                 "No. Dividing %s by %d gives %s: it is the same line, so they share "
                 "infinitely many points." % (same, k7, fmt_equation(m7, c7)),
                 ["One solution, none, or infinitely many: check the intercepts too."]),
    ]


def s40_intercepts_area(rng):
    if rng is None:
        m1, c1 = 2, 4
        a2, b2, d2 = 2, 3, 12
    else:
        m1 = rng.choice((1, 2, 3))
        c1 = m1 * rng.randint(1, 3)
        need(c1 <= 6)
        a2, b2 = rng.choice(((2, 3), (3, 2), (1, 2), (2, 1), (3, 4), (4, 3), (1, 3)))
        d2 = a2 * b2 * rng.choice((1, 2))
    xint1 = F(-c1, m1)
    xi2, yi2 = F(d2, a2), F(d2, b2)
    need(xint1.denominator == 1 and xi2.denominator == 1 and yi2.denominator == 1)
    need(xi2 <= 7 and yi2 <= 7)
    implicit = "%s = %d" % (side(a2, b2), d2)
    tall = (-1, max(6, int(yi2) + 1))
    wide = (-1, max(6, int(xi2) + 1))
    area2 = xi2 * yi2 / 2
    area1 = abs(xint1) * c1 / 2
    figure3 = grid(lines=((F(-a2, b2), yi2),), y_range=tall, x_range=wide)
    worked3 = grid(lines=((F(-a2, b2), yi2),), points=((int(xi2), 0), (0, int(yi2))),
                   shaded=((0, 0), (int(xi2), 0), (0, int(yi2))),
                   y_range=tall, x_range=wide)
    return [
        question("axis_intercepts",
                 ["Find where %s crosses each axis." % fmt_equation(m1, c1)],
                 "(0, %d) and (%d, 0)." % (c1, xint1),
                 ["x = 0 gives the y-intercept; y = 0 gives the x-intercept."]),
        question("axis_intercepts_implicit",
                 ["Find where %s crosses each axis." % implicit],
                 "(%d, 0) and (0, %d)." % (xi2, yi2),
                 ["Put y = 0, then x = 0, straight into %s." % implicit]),
        question("axis_area",
                 ["The graph shows %s." % implicit,
                  "Shade the triangle enclosed by the line and the coordinate axes. "
                  "Find its area."],
                 "1/2 × %d × %d = %s square units." % (xi2, yi2, fmt_num(area2)),
                 ["The intercepts give the base and the height."],
                 figure3, worked3),
        question("axis_area_negative",
                 ["Find the area enclosed by %s and the coordinate axes."
                  % fmt_equation(m1, c1)],
                 "1/2 × %d × %d = %s square units. The x-intercept is %d, but a "
                 "length is positive." % (abs(xint1), c1, fmt_num(area1), xint1),
                 ["A negative coordinate still gives a positive length."]),
    ]


def s41_prove_recover(rng):
    if rng is None:
        m1, a1, xs1 = 3, (1, 2), (3, 6)
        b2, u2, v2 = (1, 5), (2, 4), (4, -2)
        m3, x3, k3, x3b, y3b, given3 = 3, 2, 2, 5, 11, -4
        m4, p4, x4b = -2, (1, 4), 5
    else:
        m1 = rng.randint(2, 4)
        a1 = (rng.randint(-2, 2), rng.randint(-3, 3))
        s = rng.randint(1, 3)
        xs1 = (a1[0] + s, a1[0] + s + rng.randint(1, 3))
        b2 = (rng.randint(-2, 2), rng.randint(-2, 5))
        p, q = rng.choice(((1, 2), (2, 1), (1, 3), (3, 1), (2, 3)))
        t1, t2 = rng.randint(1, 2), rng.randint(1, 2)
        u2, v2 = (p * t1, q * t1), (q * t2, -p * t2)
        m3, x3 = rng.randint(2, 4), rng.randint(-2, 3)
        x3b = x3 + rng.randint(2, 4)
        k3 = rng.randint(-4, 5)
        y3b = k3 + m3 * (x3b - x3)
        given3 = rng.choice([v for v in range(-5, 6) if v != k3 - m3 * x3])
        m4 = rng.choice((-2, 2, -3, 3))
        p4 = (rng.randint(-2, 3), rng.randint(-2, 6))
        x4b = p4[0] + abs(m4) * rng.randint(1, 2)
    pts1 = [a1] + [(x, a1[1] + m1 * (x - a1[0])) for x in xs1]
    a2 = (b2[0] - u2[0], b2[1] - u2[1])
    c2 = (b2[0] + v2[0], b2[1] + v2[1])
    g_ab, g_bc = F(u2[1], u2[0]), F(v2[1], v2[0])
    n4 = perpendicular(m4)
    k4 = p4[1] + n4 * (x4b - p4[0])
    need(k4.denominator == 1)
    A, B, C = pts1
    return [
        question("collinear_show",
                 ["Show that A%s, B%s and C%s lie on one straight line." % (
                     fmt_point(*A), fmt_point(*B), fmt_point(*C))],
                 "Gradient AB = %s and gradient BC = %s. They are equal and share B, "
                 "so A, B and C are collinear." % (
                     gradient_working(A, B), gradient_working(B, C)),
                 ["Equal gradients alone give parallel lines; the shared point makes "
                  "them one line."]),
        question("right_angle_show",
                 ["Show that A%s, B%s and C%s form a right angle at B." % (
                     fmt_point(*a2), fmt_point(*b2), fmt_point(*c2))],
                 "Gradient AB = %s, gradient BC = %s, and (%s)(%s) = -1, so AB is "
                 "perpendicular to BC." % (fmt_num(g_ab), fmt_num(g_bc),
                                           fmt_num(g_ab), fmt_num(g_bc)),
                 []),
        question("unknown_coord",
                 ["The line through (%d, k) and (%d, %d) is parallel to %s." % (
                     x3, x3b, y3b, fmt_equation(m3, given3)),
                  "Find k."],
                 "(%d - k)/%d = %d, so k = %d." % (y3b, x3b - x3, m3, k3),
                 ["Parallel: the gradient through the two points is %d." % m3]),
        question("unknown_coord_perp",
                 ["The line through %s and (%d, k) is perpendicular to %s." % (
                     fmt_point(*p4), x4b, fmt_equation(m4, 3)),
                  "Find k."],
                 "The gradient must be %s: (k - %d)/%d = %s, so k = %d." % (
                     fmt_num(n4), p4[1], x4b - p4[0], fmt_num(n4), k4),
                 ["Perpendicular to gradient %d means gradient %s." % (m4, fmt_num(n4))]),
    ]


def s42_higher_review(rng):
    if rng is None:
        a1, b1, d1, (x1, y1) = 3, 2, 6, (6, 2)
        a2, b2 = (1, 1), (5, 9)
        a3, b3, d3 = 3, 4, 24
        m4, c4, f4, k4 = 2, -1, (3, 5), -1
    else:
        a1, b1 = rng.choice(((3, 2), (2, 3), (1, 2), (3, 4), (4, 3)))
        d1 = rng.randint(-6, 12)
        x1, y1 = a1 * rng.randint(-1, 2), rng.randint(-3, 6)
        a2 = (rng.randint(-2, 3), rng.randint(-2, 3))
        b2 = (a2[0] + 2 * rng.randint(1, 3), a2[1] + 2 * rng.randint(1, 4))
        a3, b3 = rng.choice(((3, 4), (4, 3), (2, 5), (5, 2), (3, 2)))
        d3 = a3 * b3 * rng.randint(1, 2)
        m4, c4 = rng.choice((2, -2, 3)), rng.randint(-3, 3)
        fx = rng.randint(-2, 3)
        f4 = (fx, m4 * fx + c4)
        k4 = rng.choice((-2, -1, 1, 2))
    m1 = F(a1, b1)          # a1 x - b1 y = d1  ->  y = (a1/b1) x - d1/b1
    n1 = perpendicular(m1)
    c1 = F(y1) - n1 * x1
    need(c1.denominator == 1)
    mid, g2, n2, c2 = bisector_answer(a2, b2)
    xi3, yi3 = F(d3, a3), F(d3, b3)
    p4 = (f4[0] - m4 * k4, f4[1] + k4)       # f4 + k(-m, 1): perpendicular step
    n4 = perpendicular(m4)
    c_perp = F(p4[1]) - n4 * p4[0]
    return [
        question("higher_perp",
                 ["Find the equation of the line perpendicular to %s = %d that "
                  "passes through %s." % (side(a1, -b1), d1, fmt_point(x1, y1))],
                 "The given line has gradient %s, so the perpendicular gradient is "
                 "%s. c = %d: %s." % (fmt_num(m1), fmt_num(n1), c1, fmt_equation(n1, c1)),
                 []),
        question("higher_bisector",
                 ["Find the perpendicular bisector of %s." % two_points(a2, b2)],
                 "Midpoint %s, gradient %s, perpendicular gradient %s: %s." % (
                     fmt_point(*mid), fmt_num(g2), fmt_num(n2), fmt_equation(n2, c2)),
                 []),
        question("higher_area",
                 ["Find the area of the triangle bounded by %s = %d and the "
                  "coordinate axes." % (side(a3, b3), d3)],
                 "Intercepts (%d, 0) and (0, %d): 1/2 × %d × %d = %s square units." % (
                     xi3, yi3, xi3, yi3, fmt_num(xi3 * yi3 / 2)),
                 []),
        question("higher_nearest",
                 ["Find the point on %s nearest to %s." % (
                     fmt_equation(m4, c4), fmt_point(*p4)),
                  "Explain why it is the nearest point."],
                 "The shortest route is perpendicular to the line. The perpendicular "
                 "through %s is %s, and it meets the line at %s." % (
                     fmt_point(*p4), fmt_equation(n4, c_perp), fmt_point(*f4)),
                 [SHORTEST]),
    ]


# ---- Block G: optional challenge (stages 43-44) -----------------------

CIRCLE_POINTS = (((3, 4), 25), ((4, 3), 25), ((-3, 4), 25), ((3, -4), 25),
                 ((6, 8), 100), ((8, 6), 100), ((5, 12), 169), ((-5, 12), 169))


def s43_connected(rng):
    if rng is None:
        (x1, y1), r2 = (3, 4), 25
        a2, b2, d2 = 2, 1, 6
        (p3, q3), k3 = (4, 2), F(1, 2)
        a4, b4 = 3, 6
    else:
        (x1, y1), r2 = rng.choice(CIRCLE_POINTS)
        a2, b2 = rng.choice(((2, 1), (1, 1), (3, 1), (1, 2)))
        d2 = (a2 + b2) * rng.randint(1, 3) * b2
        p3, q3 = rng.choice(((4, 2), (2, 4), (3, 1), (2, 1), (4, 1)))
        k3 = rng.choice((F(1, 2), F(1, 1)))
        a4, b4 = rng.choice(((3, 6), (2, 4), (1, 3), (2, 5), (4, 6)))
    tangent = F(-x1, y1)
    c1 = F(r2, y1)
    xs = F(d2, a2 + b2)                  # y = a2 x meets y = d2 - b2 x
    ys = a2 * xs
    base = F(d2, b2)
    need(xs.denominator == 1)
    d3 = (-q3 * k3, p3 * k3)             # perpendicular to (p3, q3)
    need(d3[0].denominator == 1 and d3[1].denominator == 1)
    d3 = (int(d3[0]), int(d3[1]))
    c3 = (p3 + d3[0], q3 + d3[1])
    k = F(2 * b4, a4)
    need(k.denominator == 1)
    return [
        question("challenge_tangent",
                 ["Find the equation of the tangent to x² + y² = %d at %s." % (
                     r2, fmt_point(x1, y1)),
                  "State the circle fact you use."],
                 "The tangent is perpendicular to the radius. The radius has gradient "
                 "%s, so the tangent has gradient %s: %s." % (
                     fmt_num(F(y1, x1)), fmt_num(tangent), fmt_equation(tangent, c1)),
                 []),
        question("challenge_two_lines",
                 ["Find the area enclosed by %s, %s and the x-axis." % (
                     fmt_equation(a2, 0), fmt_equation(-b2, d2, reversed_order=True))],
                 "The lines meet at %s and cross the x-axis at (0, 0) and (%s, 0). "
                 "Area = 1/2 × %s × %s = %s square units." % (
                     fmt_point(xs, ys), fmt_num(base), fmt_num(base), fmt_num(ys),
                     fmt_num(base * ys / 2)),
                 []),
        question("challenge_rect",
                 ["Rectangle ABCD has A(0, 0), B%s and D%s." % (
                     fmt_point(p3, q3), fmt_point(*d3)),
                  "Find C and show that the angle at A is a right angle."],
                 "C = B + D = %s. Gradients %s and %s multiply to -1." % (
                     fmt_point(*c3), fmt_num(F(q3, p3)), fmt_num(F(d3[1], d3[0]))),
                 ["In a rectangle, A to D is the same movement as B to C."]),
        question("challenge_param",
                 ["Find k so that kx + 2y = 6 and %dx - %dy = 1 are perpendicular."
                  % (a4, b4)],
                 "Gradients -k/2 and %s. Their product must be -1, so k = %d." % (
                     fmt_num(F(a4, b4)), k),
                 []),
    ]


def s44_working_backwards(rng):
    if rng is None:
        (p1, q1) = (2, 5)
        x2, area2 = 6, 15
        a3, line3, horizontal = (2, 1), 5, True
        m4, c4, x4 = 1, 1, 1
    else:
        p1, q1 = rng.randint(1, 5), rng.randint(1, 6)
        x2, height = rng.choice((4, 5, 6, 8)), rng.randint(2, 6)
        need((x2 * height) % 2 == 0)
        area2 = x2 * height // 2
        a3 = (rng.randint(-3, 3), rng.randint(-3, 3))
        horizontal = rng.choice((True, False))
        line3 = (a3[0] if horizontal else a3[1]) + rng.choice((-3, -2, 2, 3, 4))
        m4, c4 = rng.choice((1, 2, -1, 3)), rng.randint(-2, 3)
        x4 = rng.randint(-2, 3)
    a1 = p1 + q1
    h2 = F(2 * area2, x2)
    need(h2 > 0)
    m2 = -h2 / x2
    if horizontal:
        b3 = (2 * line3 - a3[0], a3[1])
        bisector = "x = %d" % line3
    else:
        b3 = (a3[0], 2 * line3 - a3[1])
        bisector = "y = %d" % line3
    y4 = m4 * x4 + c4
    return [
        question("backwards_intercepts",
                 ["A straight line passes through %s and crosses the axes at (a, 0) "
                  "and (0, a), where a is positive." % fmt_point(p1, q1),
                  "Find a."],
                 "Equal intercepts make the gradient -1, so y = -x + a. Then "
                 "%d = -%d + a, so a = %d." % (q1, p1, a1),
                 []),
        question("backwards_area",
                 ["A line meets the positive x-axis at (%d, 0). The triangle it makes "
                  "with the positive axes has area %d square units." % (x2, area2),
                  "Find its equation."],
                 "1/2 × %d × height = %d, so the height is %s and the line passes "
                 "through (0, %s). Gradient %s: %s." % (
                     x2, area2, fmt_num(h2), fmt_num(h2), fmt_num(m2),
                     fmt_equation(m2, h2)),
                 []),
        question("backwards_reflect",
                 ["A is %s. The perpendicular bisector of AB is %s." % (
                     fmt_point(*a3), bisector),
                  "Find B."],
                 "AB is %s, so its midpoint is on %s. Reflect A in the line: B = %s." % (
                     "horizontal" if horizontal else "vertical", bisector,
                     fmt_point(*b3)),
                 []),
        question("backwards_impossible",
                 ["A is %s. The perpendicular bisector of AB is %s." % (
                     fmt_point(x4, y4), fmt_equation(m4, c4)),
                  "Find B, or explain why no distinct point B is possible."],
                 "A lies on the proposed bisector. Every point on a perpendicular "
                 "bisector is the same distance from A and B, so at A this distance "
                 "would be AB = 0. No distinct B is possible.",
                 ["Alternative: A would have to be both an end and the midpoint of a "
                  "segment of non-zero length."]),
    ]


# ---- Plan -------------------------------------------------------------

def inherited(stage):
    """A v1 stage row (title, codes, instruction) kept as it was."""
    return original.STAGES[stage - 1]


# (title, form codes, instruction printed under the stage title, builder)
STAGES = (
    inherited(1) + (s01_input_output,),
    inherited(2) + (s02_coordinates,),
    (inherited(3)[0], inherited(3)[1],
     inherited(3)[2] + " Show the substitution as your evidence.", s03_membership),
    inherited(4) + (s04_horizontal_vertical,),
    ("Completing a table of values",
     "table_pos table_neg table_decreasing table_explicit_neg",
     inherited(5)[2], s05_tables),
    inherited(6) + (s06_plotting,),
    inherited(7) + (s07_checking,),

    ("What changes?",
     "change_table change_table change_table check_change",
     "Each table comes from a straight line. Describe how y changes whenever "
     "x increases by 1.", s08_what_changes),
    ("Predicting the next output",
     "predict_next predict_middle predict_back predict_step",
     "Each table follows a straight-line rule. Find the missing values and "
     "explain how you know.", s09_predicting),
    ("Seeing the change on a graph",
     "rise_supported rise_points rise_scaled rise_choose",
     "Use the graph to describe how the output changes.", s10_seeing_change),
    ("Finding the gradient",
     "grad_tri_unit grad_tri_unit grad_points grad_no_tri",
     "The gradient m tells us how much y changes when x increases by 1. "
     "Find the gradient of each line.", s11_finding_gradient),
    ("Does the size of the triangle matter?",
     "grad_ratio grad_ratio grad_ratio check_triangle_size",
     "Use the marked triangles. Compare the vertical change with the "
     "horizontal change.", s12_triangle_size),
    ("Falling lines",
     "grad_neg_unit grad_neg_unit grad_neg check_grad_sign",
     "Read each graph from left to right. Give the signed change in y for "
     "each unit increase in x.", s13_falling),
    ("Fractional gradients",
     "grad_frac_unit grad_frac_unit grad_frac_pos grad_frac_improper",
     "Find the gradient of each line. Give exact fractions.", s14_fractional),
    ("Negative fractional gradients",
     "grad_frac_neg grad_frac_neg grad_frac_neg check_grad",
     "Find each gradient as an exact fraction.", s15_negative_fractions),
    ("Horizontal and vertical gradients",
     "grad_horizontal check_horizontal grad_vertical check_vertical",
     "Consider what happens to x and y along each line.", s16_horizontal_vertical),
    ("Comparing lines",
     "grad_compare grad_steeper grad_choose_triangle judge_gradient",
     "Use the diagrams. Show how you reached your answers.", s17_comparing),

    ("Where does the line cross?",
     "cross_pos cross_neg cross_zero check_cross",
     "Read each graph. Give the coordinate where the line crosses the y-axis "
     "and state the value of c.", s18_crossing),
    ("Building a rule",
     "rule_origin rule_build rule_build rule_falling",
     "Write a rule connecting x and y. Check the rule using x = 2.",
     s19_building_rule),
    ("Reading an equation from a graph",
     "graph_eq_supported graph_eq_point graph_eq_neg_m graph_eq_frac",
     "Find the equation of each straight line.", s20_reading_equation),
    ("Reading equations independently",
     "graph_eq_independent graph_eq_origin graph_eq_neg_frac check_horizontal_eq",
     "Find the equation of each line. Explain your answer to the last question.",
     s21_reading_independently),
    ("Reading an equation without a graph",
     "eq_read_std eq_read_reordered eq_match_signs check_reordered",
     "The gradient m is the coefficient of x. The constant term is c.",
     s22_reading_without_graph),

    ("Finding the missing starting value",
     "start_table start_substitute start_point start_negative",
     "Find the output when x = 0.", s23_starting_value),
    ("A gradient and one point",
     "sub_c_pos sub_c_neg sub_c_neg_m sub_c_frac",
     "Find the equation of each line.", s24_gradient_and_point),
    ("Finding gradient from two coordinates",
     "two_pt_m_pos two_pt_m_neg_x two_pt_m_neg two_pt_m_frac",
     "The gradient is the change in y divided by the change in x. Keep both "
     "changes in the same direction.", s25_gradient_from_coordinates),
    ("Finding the equation from two points",
     "two_pt_eq two_pt_eq_c two_pt_eq_neg check_sub_order",
     "Find m from the two points, then substitute one point to find c.",
     s26_equation_from_points),
    ("Rearranging before reading",
     "rearrange_add rearrange_div rearrange_both rearrange_neg_y",
     "Write each equation in the form y = mx + c. State the gradient and the "
     "y-intercept.", s27_rearranging),
    ("What stays the same?",
     "parallel_see parallel_see parallel_identify check_same_line",
     "Compare the gradients and y-intercepts of each pair of lines.",
     s28_what_stays_the_same),
    ("Finding a parallel line",
     "parallel_intercept parallel_point parallel_rearrange parallel_rearrange",
     "Parallel lines have the same gradient. Find m, then use the point to "
     "find c.", s29_parallel_line),
    ("Foundation review",
     "review_graph review_member review_two_pts review_parallel",
     "Answer each question. Show sufficient working to support your answer.",
     s30_foundation_review),

    ("Higher - A quarter turn",
     "quarter_turn_read quarter_turn_clockwise quarter_turn_anticlockwise perp_product",
     "Use the grid. Compare each movement with its quarter turn.",
     s31_quarter_turn),
    ("Higher - Perpendicular gradients",
     "perp_m_int perp_m_frac perp_classify check_perp_m",
     "Perpendicular gradients multiply to -1.", s32_perpendicular_gradients),
    ("Higher - A perpendicular line through a point",
     "perp_eq_int perp_eq_unit_frac perp_eq_frac perp_eq_rearrange",
     "Find the perpendicular gradient, then use the point to find c.",
     s33_perpendicular_line),
    ("Higher - What information do you need?",
     "route_two_pts route_parallel route_perp_seg judge_perp_full",
     "For the first three questions, find the gradient you need and choose a "
     "point to finish with. Do not calculate the final equation.",
     s34_information),
    ("Higher - Finding the middle",
     "midpoint_horizontal midpoint_vertical midpoint_grid midpoint_std",
     "The midpoint is halfway along the movement from one end to the other.",
     s35_middle),
    ("Higher - Midpoints in reverse",
     "midpoint_negative midpoint_half midpoint_reverse check_double_midpoint",
     "Use the movement between the points.", s36_midpoints_reverse),
    ("Higher - Perpendicular bisectors",
     "bisector_sketch bisector_scaffold bisector_std check_bisector",
     "A perpendicular bisector passes through the midpoint at right angles.",
     s37_bisectors),
    ("Higher - Finding where lines meet",
     "intersection_graph intersection_table intersection_solve intersection_eq",
     "Where two lines meet, both rules give the same output for the same input.",
     s38_where_lines_meet),
    ("Higher - Intersections and equations",
     "intersection_algebra intersection_fraction intersection_none check_identical_lines",
     "Equate the two rules. Decide how many points the lines share.",
     s39_intersections),
    ("Higher - Intercepts and area",
     "axis_intercepts axis_intercepts_implicit axis_area axis_area_negative",
     "Set x = 0 or y = 0 to find where a line crosses the axes.",
     s40_intercepts_area),
    ("Higher - Using gradients to prove and recover",
     "collinear_show right_angle_show unknown_coord unknown_coord_perp",
     "Use gradients to show each fact or to find the unknown.",
     s41_prove_recover),
    ("Higher - Review",
     "higher_perp higher_bisector higher_area higher_nearest",
     "Answer each question. Justify your conclusions.", s42_higher_review),
    ("Challenge - Connected geometry",
     "challenge_tangent challenge_two_lines challenge_rect challenge_param",
     "Optional challenge.", s43_connected),
    ("Challenge - Working backwards",
     "backwards_intercepts backwards_area backwards_reflect backwards_impossible",
     "Optional challenge.", s44_working_backwards),
)

BUILDERS = tuple(row[3] for row in STAGES)


def expected_form(stage, position):
    return PREFIX + STAGES[stage - 1][1].split()[position - 1]


def instruction(stage):
    return STAGES[stage - 1][2]


signature = ladder_kit.signature


def sections(seed):
    for title, rows in ladder_kit.vary(
            "straight_lines.v2", BUILDERS, STAGES, seed, expected_form,
            attempts=250, retry=(ValueError, ZeroDivisionError)):
        for q in rows:
            q["version"] = VERSION
        yield title, rows